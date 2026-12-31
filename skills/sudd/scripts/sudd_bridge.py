#!/usr/bin/env python3
# Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
"""Local HTTP bridge for the sudd browser extension (stdlib-only, no packages).

A browser content script cannot run distill.py directly, so it POSTs the composer text
here. The server binds to 127.0.0.1 only (never exposed to the network), distills the text
with SUDD_SOURCE=extension (so saves appear under "extension" in `/sudd tools`), and
returns the clean English spec.

Run:  python3 sudd_bridge.py [--port 8765]     # port also via SUDD_BRIDGE_PORT
Auto: python3 sudd_bridge.py --autostart on|off   # start it now and at every login, or stop that
      (installers also use: refresh = restart it if it is on, off-mine = off if it runs this copy)
Test: python3 sudd_bridge.py --test "<prompt>"  # print the JSON reply without a server
"""
import errno
import json
import os
import plistlib
import re
import shutil
import subprocess
import sys
import time
import urllib.request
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
    args = [sys.executable, DISTILL_PY, "--force"]  # the user pressed a button: never skip, also for unaccented Indonesian, Malay...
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


LABEL = "io.github.sufarwee.sudd-bridge"


def autostart_file():
    home = os.path.expanduser("~")
    if sys.platform == "darwin":
        return os.path.join(home, "Library", "LaunchAgents", LABEL + ".plist")
    if os.name == "nt":
        appdata = os.environ.get("APPDATA") or os.path.join(home, "AppData", "Roaming")
        return os.path.join(appdata, "Microsoft", "Windows", "Start Menu", "Programs", "Startup", "sudd-bridge.vbs")
    return os.path.join(home, ".config", "autostart", "sudd-bridge.desktop")


def autostart_content(python, script, path):
    """The login entry for this system, as bytes. PATH is kept because the bridge calls claude, agy... by name."""
    if sys.platform == "darwin":
        return plistlib.dumps({
            "Label": LABEL, "ProgramArguments": [python, script], "RunAtLoad": True,
            "KeepAlive": {"SuccessfulExit": False}, "EnvironmentVariables": {"PATH": path},
        })
    if os.name == "nt":  # 0 = no window; Windows gives the user's PATH by itself
        return f'CreateObject("WScript.Shell").Run """{python}"" ""{script}""", 0\r\n'.encode("utf-16")
    q = lambda s: '"' + re.sub(r'(["`$\\\\])', r"\\\1", s).replace("%", "%%") + '"'  # noqa: E731 — desktop-entry quoting
    return f"[Desktop Entry]\nType=Application\nName=sudd bridge\nExec=env {q('PATH=' + path)} {q(python)} {q(script)}\n".encode()


def _healthy():
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{DEFAULT_PORT}/health", timeout=1) as r:
            return json.load(r).get("ok") is True
    except (OSError, ValueError):
        return False


def _stop(target):
    if sys.platform == "darwin":
        subprocess.run(["launchctl", "bootout", f"gui/{os.getuid()}/{LABEL}"], capture_output=True)
    elif _healthy():
        print("The running sudd bridge stops when you log out.")


def _start(target):
    if sys.platform == "darwin":
        for _ in range(10):  # right after a stop, launchd refuses for a moment
            if subprocess.run(["launchctl", "bootstrap", f"gui/{os.getuid()}", target], capture_output=True).returncode == 0:
                break
            time.sleep(0.5)
    elif os.name == "nt":
        subprocess.Popen(["wscript", target])
    else:
        subprocess.Popen([sys.executable, os.path.abspath(__file__)], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                         stderr=subprocess.DEVNULL, start_new_session=True)


def autostart(action):
    target, script = autostart_file(), os.path.abspath(__file__)
    exists = os.path.isfile(target)
    if action in ("refresh", "off-mine"):
        if not exists:
            return 0
        with open(target, "rb") as f:
            data = f.read()
        mine = script in data.decode("utf-16" if os.name == "nt" else "utf-8", "replace")
        if not mine:
            return 0
        action = "on" if action == "refresh" else "off"
    if action == "off":
        _stop(target)
        if exists:
            os.remove(target)
        print("sudd no longer starts at login." if exists else "sudd was not set to start at login.")
        return 0
    if action != "on":
        print("Usage: sudd_bridge.py --autostart on|off", file=sys.stderr)
        return 2
    if sys.prefix != sys.base_prefix:  # a venv (uvx) may be deleted later: use the Python behind it
        python = getattr(sys, "_base_executable", sys.executable)
    else:
        python = shutil.which("python3" if os.name != "nt" else "python") or sys.executable
    os.makedirs(os.path.dirname(target), exist_ok=True)
    _stop(target)
    with open(target, "wb") as f:
        f.write(autostart_content(python, script, os.environ.get("PATH", os.defpath)))
    _start(target)
    for _ in range(20):
        if _healthy():
            print("Done. sudd is running, and starts by itself every time you log in. To stop that: --autostart off")
            return 0
        time.sleep(0.25)
    print(f"sudd is set to start at login, but it does not answer on port {DEFAULT_PORT} yet.", file=sys.stderr)
    return 1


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
    if "--autostart" in argv:
        i = argv.index("--autostart")
        return autostart(argv[i + 1] if i + 1 < len(argv) else "")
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

    try:
        server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    except OSError as exc:
        if exc.errno == errno.EADDRINUSE and _healthy():
            print("sudd is already running.")
            return 0
        raise
    print(f"sudd bridge listening on http://127.0.0.1:{port} (extension: {port})")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
