#!/usr/bin/env python3
# Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
"""Local HTTP bridge for the sudd browser extension (stdlib-only, no packages).

A browser content script cannot run distill.py directly, so it POSTs the composer text
here. The server binds to 127.0.0.1 only (never exposed to the network), distills the text
with SUDD_SOURCE=extension (so saves appear under "extension" in `/sudd tools`), and
returns the clean English spec.

Run:  python3 sudd_bridge.py [--port 8765]     # port also via SUDD_BRIDGE_PORT
Test: python3 sudd_bridge.py --test "<prompt>"  # print the JSON reply without a server
"""
import json
import os
import subprocess
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPT_DIR)
from sudd_clip import split_output  # noqa: E402  (same-folder helper, stdlib only)

DISTILL_PY = os.path.join(SCRIPT_DIR, "distill.py")
DEFAULT_PORT = 8765
EXTENSIONS = ("chrome-extension://", "moz-extension://")  # Chrome, Edge, Brave... and Firefox


def distill(text, level=None):
    env = os.environ.copy()
    env.setdefault("SUDD_SOURCE", "extension")
    env["NO_COLOR"] = "1"
    env["SUDD_PRESEND"] = "1"
    env.setdefault("PYTHONIOENCODING", "utf-8")
    args = [sys.executable, DISTILL_PY]
    if level:
        args += ["--level", level]
    proc = subprocess.run(
        args, input=text, text=True, encoding="utf-8", errors="replace",
        capture_output=True, timeout=180, env=env,
    )
    if proc.returncode != 0:
        raise RuntimeError((proc.stderr or "distill failed").strip())
    body, savings = split_output(proc.stdout)
    if not body:
        raise RuntimeError("nothing to change")
    return body, savings


def stats():
    """Numbers only (no prompt text): {"level": "L1", "days": {"7": {"Claude Code": [prompts, before, after, 0-token jobs]}}}."""
    proc = subprocess.run([sys.executable, DISTILL_PY, "-s", "--json", "--by-cli"], capture_output=True, text=True, encoding="utf-8", timeout=20)
    if proc.returncode != 0:
        raise RuntimeError((proc.stderr or "stats failed").strip())
    return json.loads(proc.stdout)


class Handler(BaseHTTPRequestHandler):
    def _allowed(self):
        """Only the extension (or a local tool, which sends no Origin) may call this: any web page can reach 127.0.0.1
        and would otherwise spend the user's quota. The Host check stops DNS rebinding."""
        origin = self.headers.get("Origin") or ""
        host = (self.headers.get("Host") or "").rsplit(":", 1)[0]
        if host in ("127.0.0.1", "localhost") and (not origin or origin.startswith(EXTENSIONS)):
            return True
        self._json(403, {"error": "origin not allowed"})
        return False

    def _cors(self):
        origin = self.headers.get("Origin") or ""
        if origin.startswith(EXTENSIONS):
            self.send_header("Access-Control-Allow-Origin", origin)
        self.send_header("Access-Control-Allow-Methods", "POST, GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")

    def _json(self, code, payload):
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self._cors()
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_OPTIONS(self):
        self.send_response(204)
        self._cors()
        self.end_headers()

    def do_GET(self):
        if self.path in ("/health", "/healthz"):
            self._json(200, {"ok": True})
        else:
            self._json(404, {"error": "not found"})

    def do_POST(self):
        if not self._allowed():
            return
        if self.path == "/stats":  # POST, not GET: only POST always carries the Origin that _allowed() checks
            try:
                self._json(200, stats())
            except Exception as exc:  # noqa: BLE001
                self._json(500, {"error": str(exc)})
            return
        if self.path != "/distill":
            self._json(404, {"error": "not found"})
            return
        try:
            length = int(self.headers.get("Content-Length", 0))
            payload = json.loads(self.rfile.read(length) or b"{}")
            text = payload.get("text", "")
            if not text or not text.strip():
                raise ValueError("empty text")
            body, savings = distill(text, payload.get("level"))
            self._json(200, {"distilled": body, "savings": savings})
        except Exception as exc:  # noqa: BLE001 — return a clean JSON error to the extension
            self._json(500, {"error": str(exc)})

    def log_message(self, *args):  # keep the console quiet
        pass


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if "--test" in argv:
        i = argv.index("--test")
        text = argv[i + 1] if i + 1 < len(argv) else sys.stdin.read()
        try:
            body, savings = distill(text, None)
            print(json.dumps({"distilled": body, "savings": savings}, ensure_ascii=False))
            return 0
        except Exception as exc:  # noqa: BLE001
            print(json.dumps({"error": str(exc)}, ensure_ascii=False), file=sys.stderr)
            return 1

    port = DEFAULT_PORT
    if "--port" in argv:
        port = int(argv[argv.index("--port") + 1])
    port = int(os.environ.get("SUDD_BRIDGE_PORT", port))

    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"sudd bridge listening on http://127.0.0.1:{port} (extension: {port})")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())