#!/usr/bin/env python3
# Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
"""Local API proxy: the only way a terminal CLI can send the main model a shorter, English prompt.

A CLI hook can add text or block a prompt, but it cannot replace it. This proxy sits between the CLI and
the API, rewrites the user's newest non-English message into short English (via distill.py and the small
model), and forwards everything else untouched.

  python3 sudd_proxy.py run claude [args...]     # start proxy, run Claude Code through it, stop proxy on exit
  python3 sudd_proxy.py serve [--port 8790]      # proxy only (then: SUDD_PROXY=1 ANTHROPIC_BASE_URL=http://127.0.0.1:8790 claude)
  python3 sudd_proxy.py --test "<prompt>"        # show what would be sent, no network

Safety: binds 127.0.0.1 only; forwards to one fixed upstream host; never logs headers or text (lengths only);
any error forwards the request unchanged (fail open). Earlier turns are replayed from ~/.sudd/proxy-cache.json
so the conversation prefix stays identical and the API prompt cache keeps working.
"""
import hashlib
import http.client
import json
import os
import re
import subprocess
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

sys.dont_write_bytecode = True
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPT_DIR)

UPSTREAM = os.environ.get("SUDD_PROXY_UPSTREAM", "api.anthropic.com")
DEFAULT_PORT = int(os.environ.get("SUDD_PROXY_PORT", "8790"))
HOME = os.path.expanduser("~/.sudd")
CACHE_PATH = os.path.join(HOME, "proxy-cache.json")
LOG_PATH = os.path.join(HOME, "proxy.log")
MIN_CHARS = 12  # shorter prompts: the saving is smaller than the 4 s the small model needs
HOP = {"host", "content-length", "connection", "accept-encoding", "transfer-encoding", "keep-alive", "proxy-connection"}
THAI = re.compile(r"[\u0E00-\u0E7F]")
_lock = threading.Lock()


def _load_cache():
    try:
        with open(CACHE_PATH, encoding="utf-8") as f:
            d = json.load(f)
            return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def _save_cache(cache):
    os.makedirs(HOME, exist_ok=True)
    if len(cache) > 500:  # keep the newest 500 (dicts keep insertion order)
        cache = dict(list(cache.items())[-500:])
    tmp = CACHE_PATH + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(cache, f, ensure_ascii=False)
    os.replace(tmp, CACHE_PATH)


def _log(msg):
    try:
        os.makedirs(HOME, exist_ok=True)
        with open(LOG_PATH, "a", encoding="utf-8") as f:
            f.write(time.strftime("%Y-%m-%d %H:%M:%S ") + msg + "\n")
    except OSError:
        pass


def _key(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:24]


def needs_rewrite(text):
    t = text.strip()
    if len(t) < MIN_CHARS or t.startswith("<") or t.startswith("/") or t.lower().startswith("raw:"):
        return False
    return sum(1 for c in t if ord(c) > 127) >= 3


def translate(text):
    """Short English version of text, or None. Runs distill.py (small model); drops its footer so no tokens are added back."""
    from sudd_bridge import distill  # same-folder helper: runs distill.py and returns (body, savings)
    os.environ.setdefault("SUDD_SOURCE", "Claude Code")
    body, _ = distill(text)
    body = body.split("\nConstraints:")[0].split("Constraints:")[0].strip()
    if not body or body == text.strip():
        return None
    if THAI.search(text):
        body += " (Reply in Thai.)"
    return body


def _text_blocks(msg):
    """Yield (setter, text) for each plain text part of a user message."""
    c = msg.get("content")
    if isinstance(c, str):
        yield (lambda v, m=msg: m.__setitem__("content", v)), c
    elif isinstance(c, list):
        for b in c:
            if isinstance(b, dict) and b.get("type") == "text" and isinstance(b.get("text"), str):
                yield (lambda v, b=b: b.__setitem__("text", v)), b["text"]


def rewrite_body(data):
    """Return (new_data, info). Earlier turns come from the cache; only the newest prompt is translated."""
    msgs = data.get("messages")
    if not isinstance(msgs, list):
        return data, None
    last_user = max((i for i, m in enumerate(msgs) if isinstance(m, dict) and m.get("role") == "user"), default=-1)
    cache = _load_cache()
    changed, saved_chars, new_entries = 0, 0, {}
    for i, m in enumerate(msgs):
        if not isinstance(m, dict) or m.get("role") != "user":
            continue
        for setter, text in list(_text_blocks(m)):
            if not needs_rewrite(text):
                continue
            k = _key(text)
            new = cache.get(k)
            if new is None and i == last_user:
                try:
                    new = translate(text)
                except Exception as e:  # fail open: the original text goes through
                    _log(f"translate failed: {type(e).__name__}")
                    new = None
                new_entries[k] = new or text  # remember "no change" too, so later turns replay the same bytes
            if new and new != text:
                setter(new)
                changed += 1
                saved_chars += len(text) - len(new)
    if new_entries:
        with _lock:
            cache = _load_cache()
            cache.update(new_entries)
            _save_cache(cache)
    return data, {"changed": changed, "saved_chars": saved_chars}


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.0"  # close-delimited body: streams SSE without chunk bookkeeping

    def log_message(self, *a):
        pass

    def _forward(self):
        n = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(n) if n else b""
        info = None
        is_msg = self.command == "POST" and "/v1/messages" in self.path and "count_tokens" not in self.path and bool(body)
        if is_msg and not os.environ.get("SUDD_PROXY_PASSTHRU"):
            t0 = time.time()
            try:
                data, info = rewrite_body(json.loads(body))
                if info and info["changed"]:
                    body = json.dumps(data, ensure_ascii=False).encode("utf-8")
                    _log(f"rewrote {info['changed']} message(s), {info['saved_chars']} chars shorter, {int((time.time()-t0)*1000)} ms")
            except Exception as e:
                _log(f"rewrite skipped: {type(e).__name__}")
        headers = {k: v for k, v in self.headers.items() if k.lower() not in HOP}
        headers["Accept-Encoding"] = "identity"
        headers["Content-Length"] = str(len(body))
        conn = http.client.HTTPSConnection(UPSTREAM, timeout=900)
        try:
            conn.request(self.command, self.path, body=body, headers=headers)
            resp = conn.getresponse()
            self.send_response(resp.status)
            for k, v in resp.getheaders():
                if k.lower() not in ("transfer-encoding", "connection", "content-length"):
                    self.send_header(k, v)
            self.send_header("Connection", "close")
            self.end_headers()
            head = b""
            while True:
                chunk = resp.read1(65536) if hasattr(resp, "read1") else resp.read(65536)
                if not chunk:
                    break
                if is_msg and len(head) < 8192:
                    head += chunk
                self.wfile.write(chunk)
                self.wfile.flush()
            if is_msg:
                m = re.search(rb'"usage":\s*\{([^}]*)\}', head)
                if m:  # token counts only, never text
                    _log(f"usage req_bytes={len(body)} " + " ".join(f"{k}={v}" for k, v in re.findall(r'"(input_tokens|cache_creation_input_tokens|cache_read_input_tokens)":\s*(\d+)', m.group(1).decode())))
        except (OSError, http.client.HTTPException) as e:
            try:
                self.send_error(502, f"upstream error: {type(e).__name__}")
            except OSError:
                pass
        finally:
            conn.close()

    do_POST = do_GET = do_PUT = do_DELETE = do_PATCH = do_OPTIONS = do_HEAD = _forward


def make_server(port):
    return ThreadingHTTPServer(("127.0.0.1", port), Handler)


def main(argv):
    if len(argv) >= 2 and argv[0] == "--test":
        new = translate(argv[1]) if needs_rewrite(argv[1]) else None
        print(json.dumps({"sent": new or argv[1], "rewritten": bool(new)}, ensure_ascii=False))
        return 0
    if argv and argv[0] == "serve":
        port = int(argv[argv.index("--port") + 1]) if "--port" in argv else DEFAULT_PORT
        print(f"sudd proxy on http://127.0.0.1:{port} -> https://{UPSTREAM}  (Ctrl+C to stop)")
        make_server(port).serve_forever()
        return 0
    if argv and argv[0] == "run" and len(argv) > 1:
        srv = make_server(0)
        port = srv.server_address[1]
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        env = dict(os.environ, SUDD_PROXY="1", ANTHROPIC_BASE_URL=f"http://127.0.0.1:{port}")
        try:
            return subprocess.call(argv[1:], env=env)
        except FileNotFoundError:
            print(f"command not found: {argv[1]}", file=sys.stderr)
            return 127
        finally:
            srv.shutdown()
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
