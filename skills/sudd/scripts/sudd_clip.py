#!/usr/bin/env python3
# Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
"""Clipboard distiller for sudd (macOS).

The pre-send token-saver: copy Thai/non-English text, trigger this script, and your
clipboard is replaced by the crisp English spec *before* it is ever pasted into a chat
app. Because the text is distilled before it reaches Claude / Gemini / ChatGPT (desktop or
web), the main model never sees the original — so input tokens are genuinely reduced.
This is the only route that saves input tokens on closed apps (the in-app MCP/instructions
path cannot: the raw prompt reaches the main model first).

Usage:
  sudd_clip.py                     # read clipboard, distill, write English back to clipboard
  sudd_clip.py --text "<prompt>"   # distill an explicit string (no clipboard)
  sudd_clip.py --stdin             # read from stdin instead of the clipboard
  sudd_clip.py --level L2          # compression-level override for this run
  sudd_clip.py --dry-run           # print the distilled body, do not touch the clipboard
  sudd_clip.py --no-notify         # skip the macOS notification

The Swift menu-bar app (hotkey/), macOS Shortcuts, Automator, Hammerspoon or skhd all
shell out to this one script. The browser extension uses the HTTP bridge (sudd_bridge.py).
"""
import argparse
import os
import re
import shutil
import subprocess
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DISTILL_PY = os.path.join(SCRIPT_DIR, "distill.py")


def split_output(stdout):
    """Split distill.py output into (distilled_body, savings_line).

    distill.py prints the distilled text, then a 'Reply note: …' line (for the main
    model, not for a pasted prompt) and a '⚡ …' savings line. Both are dropped here so
    the clipboard carries only the clean English spec (which already ends with a
    short '(Reply in <lang>, concisely.)' line).
    """
    body_lines = []
    savings = ""
    for ln in stdout.splitlines():
        if ln.startswith("Reply note:"):
            continue
        if ln.startswith("⚡"):
            savings = ln
            continue
        body_lines.append(ln)
    return "\n".join(body_lines).strip(), savings


def _distill(text, passthrough, source):
    env = os.environ.copy()
    env.setdefault("SUDD_SOURCE", source)  # recorded under this name in `/sudd tools`
    env["NO_COLOR"] = "1"
    env["SUDD_PRESEND"] = "1"
    env.setdefault("PYTHONIOENCODING", "utf-8")
    return subprocess.run(
        [sys.executable, DISTILL_PY] + passthrough,
        input=text,
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
        timeout=180,
        env=env,
    )


def read_clipboard():
    return subprocess.run(["pbpaste"], text=True, capture_output=True).stdout


def write_clipboard(text):
    subprocess.run(["pbcopy"], input=text, text=True)


def notify(title, message):
    def esc(s):
        return s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ").strip()

    subprocess.run(
        ["osascript", "-e", f'display notification "{esc(message)}" with title "{esc(title)}"'],
        capture_output=True,
    )


def _summary(savings):
    m = re.search(r"(\d+)% shorter .*?(\(est\. ~[\d,]+→[\d,]+ tokens\))", savings)
    if m:
        return f"{m.group(1)}% shorter {m.group(2)}"
    return "distilled"


def main(argv=None):
    p = argparse.ArgumentParser(description="sudd clipboard distiller (pre-send token saving)")
    p.add_argument("--text", help="distill this string instead of the clipboard")
    p.add_argument("--stdin", action="store_true", help="read text from stdin instead of the clipboard")
    p.add_argument("--dry-run", action="store_true", help="print the distilled body, do not touch the clipboard")
    p.add_argument("--no-notify", action="store_true", help="skip the macOS notification")
    p.add_argument("--source", default=os.environ.get("SUDD_SOURCE", "hotkey"), help="source tag recorded in /sudd tools")
    p.add_argument("--level", help="compression override (L0|L1|L2|L3), passed to distill.py")
    args = p.parse_args(argv)

    passthrough = []
    if args.level:
        passthrough += ["--level", args.level]

    if args.text is not None:
        text = args.text
    elif args.stdin:
        text = sys.stdin.read()
    else:
        if shutil.which("pbpaste") is None:
            print("sudd_clip: pbpaste not found (clipboard mode is macOS-only). Use --text or --stdin.", file=sys.stderr)
            return 2
        text = read_clipboard()

    if not text or not text.strip():
        return 0  # empty clipboard: nothing to do

    proc = _distill(text, passthrough, args.source)
    if proc.returncode != 0:
        err = (proc.stderr or "").strip() or "distill failed"
        print(f"sudd_clip: {err}", file=sys.stderr)
        if shutil.which("osascript") and not args.no_notify:
            notify("sudd", "distill failed — clipboard unchanged")
        return 1

    body, savings = split_output(proc.stdout)
    if not body:
        print("sudd_clip: nothing to change (clipboard left as-is)", file=sys.stderr)
        return 0

    if args.dry_run:
        print(body)
        if savings:
            print(savings)
        return 0

    if shutil.which("pbcopy"):
        write_clipboard(body)
    else:
        print("sudd_clip: pbcopy not found — printing instead of copying:", file=sys.stderr)
        print(body)
        return 0

    print(savings or "distilled (copied to clipboard)")
    if shutil.which("osascript") and not args.no_notify:
        notify("sudd ✓", f"{_summary(savings)} — clipboard ready, press ⌘V")
    return 0


if __name__ == "__main__":
    sys.exit(main())