#!/usr/bin/env python3
# Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
"""UserPromptSubmit hook: distill a non-English prompt, log the stats, hand the English text to the model as context."""
# shortcut: "non-English" = any non-ASCII character, upgrade to detect_input_lang if Latin-script languages are reported
import json
import os
import re
import subprocess
import sys

sys.dont_write_bytecode = True
try:
    hook_in = json.load(sys.stdin)
    prompt = (hook_in.get("prompt") or "").strip()
except (ValueError, AttributeError):
    sys.exit(0)
# the lite sub-process runs its own hooks: SUDD_SUBPROCESS stops the recursion
if os.environ.get("SUDD_SUBPROCESS") == "1" or not prompt or prompt.lower().startswith("raw:"):
    sys.exit(0)
# swarm workers already receive a distilled English brief from the coordinator
if os.environ.get("SUDD_SWARM_WORKER") == "1" and prompt.isascii():
    sys.exit(0)
script = os.path.join(os.path.dirname(os.path.abspath(__file__)), "distill.py")


# Thai git words (whole prompt, spaces optional): handled by distill.py with no model call, never stages files
_gw = re.sub("[\u200b\u200c\u200d\ufeff]", "", prompt)
if re.fullmatch(r"\s*(?:/sudd\s+)?(commit\s*push|commit|push)\s*เลย\s*", _gw, re.I):
    try:
        t = subprocess.run([sys.executable, script, "--word-trigger"], input=re.sub(r"^\s*/sudd\s+", "", _gw, flags=re.I), capture_output=True, text=True,
                           timeout=110, cwd=hook_in.get("cwd") or None)
        if t.returncode == 0 and t.stdout.strip():
            sys.stdout.buffer.write((json.dumps({"decision": "block", "reason": "sudd:\n" + t.stdout.strip()}) + "\n").encode("utf-8"))
            sys.exit(0)
    except (OSError, subprocess.SubprocessError):
        pass  # fail open

# zero-token exact-match git push/commit in Claude Code hook (shell=False, no auto-stage, never matches prose)
git_cmd = re.match(r"^/sudd\s+(push|commit)\b(?:\s+(.*))?$", prompt, re.I | re.S)
if git_cmd:
    action, msg = git_cmd.group(1).lower(), (git_cmd.group(2) or "").strip()
    cwd = hook_in.get("cwd") or None
    try:
        if action == "push":
            r = subprocess.run(["git", "push"], cwd=cwd, capture_output=True, text=True, timeout=30, stdin=subprocess.DEVNULL)
            out = "\n".join(p.strip() for p in (r.stdout, r.stderr) if p and p.strip())
            reason = out or ("git push: up to date" if r.returncode == 0 else f"git push failed (exit {r.returncode})")
        else:
            if len(msg) >= 2 and msg[0] == msg[-1] and msg[0] in ("\"", "'"):
                msg = msg[1:-1].strip()
            if not msg:
                reason = "Usage: /sudd commit <message> (commits staged changes only; nothing auto-staged)"
            else:
                staged = subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=cwd, capture_output=True, text=True, timeout=5, stdin=subprocess.DEVNULL)
                if staged.returncode == 0:
                    reason = "git commit: nothing staged (run `git add <files>` first)"
                else:
                    r = subprocess.run(["git", "commit", "-m", msg], cwd=cwd, capture_output=True, text=True, timeout=15, stdin=subprocess.DEVNULL)
                    out = "\n".join(p.strip() for p in (r.stdout, r.stderr) if p and p.strip())
                    reason = out or ("git commit: done" if r.returncode == 0 else f"git commit failed (exit {r.returncode})")
        sys.stdout.buffer.write((json.dumps({"decision": "block", "reason": "sudd:\n" + reason}) + "\n").encode("utf-8"))
        sys.exit(0)
    except (OSError, subprocess.SubprocessError):
        pass  # fail open: the main model handles it

# /sudd trigger list|add|rm (aliases: wordtrigger, word-trigger): config only, no model
trig = re.match(r"^/sudd\s+(?:word-?)?triggers?\b\s*(.*)$", prompt, re.I | re.S)
if trig:
    try:
        t = subprocess.run([sys.executable, script, "--trigger"] + (trig.group(1).split() or ["list"]), capture_output=True, text=True, timeout=20, stdin=subprocess.DEVNULL)
        out = (t.stdout or t.stderr).strip()
        if out:
            sys.stdout.buffer.write((json.dumps({"decision": "block", "reason": out}) + "\n").encode("utf-8"))
            sys.exit(0)
    except (OSError, subprocess.SubprocessError):
        pass  # fail open: the skill answers it

# read-only sudd screens need no model: run them here and show the output
TABS = {"status": "--plain", "usage": "usage", "stat": "stats", "stats": "stats", "tools": "tools", "sources": "tools", "config": "config", "setting": "config", "settings": "config"}
screen = re.match(r"^/sudd\s+(status|usage|stats?|tools|sources|config|settings?|help|commands?|log)\b\s*(.*)$", prompt, re.I | re.S)
if screen:
    name, rest = screen.group(1).lower(), screen.group(2).split()
    norm_map = {"week": "weekly", "month": "monthly", "day": "daily"}
    period = [norm_map.get(a.lower(), a.lower()) for a in rest if a.lower() in ("today", "yesterday", "day", "daily", "week", "weekly", "month", "monthly", "all")]
    if name in ("stats", "stat") and period and period[0] in ("today", "yesterday"):
        cmd = ["--stats", period[0]]
    elif name in ("stats", "stat") and period:
        cmd = ["--status", "stats", period[0]]
    elif name == "status" and rest and rest[0] in TABS:
        cmd = ["--status", TABS[rest[0]]]  # /sudd status usage still works
    elif name in TABS:
        cmd = ["--status", TABS[name]]
    else:
        cmd = {"help": ["--commands"], "command": ["--commands"], "commands": ["--commands"], "log": ["--log"]}[name]
    try:
        t = subprocess.run([sys.executable, script] + cmd, capture_output=True, text=True, timeout=20, stdin=subprocess.DEVNULL)
        if t.returncode == 0 and t.stdout.strip():
            sys.stdout.buffer.write((json.dumps({"decision": "block", "reason": t.stdout.strip()}) + "\n").encode("utf-8"))
            sys.exit(0)
    except (OSError, subprocess.SubprocessError):
        pass  # fail open: the skill answers it


def _config_path():
    p = os.path.expanduser("~/.sudd/config.json")
    if os.path.exists(p):
        return p
    return os.path.expanduser("~/.pdistill/config.json")


def trigger_words():
    try:
        with open(_config_path(), encoding="utf-8") as f:
            words = json.load(f).get("word_triggers")
    except (OSError, ValueError, AttributeError):
        words = None
    return words if isinstance(words, list) else ["ในโฟลเดอร์", "in folder"]


# word-trigger: the lite model does the file chore and the prompt is blocked, so the main model and its prompt cache are never touched
if any(isinstance(w, str) and w and w.lower() in prompt.lower() for w in trigger_words()):
    try:
        t = subprocess.run([sys.executable, script, "--word-trigger"], input=prompt, capture_output=True, text=True,
                           timeout=110, cwd=hook_in.get("cwd") or None)
        if t.returncode == 0 and t.stdout.strip():
            sys.stdout.buffer.write((json.dumps({"decision": "block", "reason": "sudd:\n" + t.stdout.strip()}) + "\n").encode("utf-8"))
            sys.exit(0)
    except (OSError, subprocess.SubprocessError):
        pass  # fail open: the main model gets the prompt

EN_OUTPUT_DIRECTIVES = {
    "L1": (
        "sudd output rule (L1): Reply clearly, concisely, and practically. "
        "No greeting, sign-off, hedging, or question recap. "
        "Keep security warnings, breaking changes, and edge cases intact."
    ),
    "L2": (
        "sudd output rule (L2): Strict terse bullets (max 5 lines): answer/cause, exact fix/command, key caveat. "
        "Drop filler, greetings, sign-offs, hedging, and question recaps. "
        "Keep security warnings, breaking changes, exact paths/errors, and edge cases intact."
    ),
    "L3": (
        "sudd output rule (L3): Ultra-compact telegraphic mode: fragments ok, use arrows (->) for causality, "
        "drop articles, filler, greetings, sign-offs, and recaps. "
        "Output code, commands, paths, exact errors, and bare facts only. "
        "Keep security warnings and breaking changes intact."
    ),
}


def load_hook_config():
    try:
        with open(_config_path(), encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, dict) else {}
    except (OSError, ValueError, AttributeError):
        return {}


if prompt.isascii():
    cfg = load_hook_config()
    latin_on = str(cfg.get("latin_detect", False)).lower() in ("true", "on", "1")
    en_rule_on = str(cfg.get("en_output_directive", True)).lower() not in ("false", "off", "0")
    out_lvl = str(cfg.get("output_level", "L1")).strip().upper()
    should_distill_latin = False
    if latin_on and len(prompt) >= max(1, int(cfg.get("min_chars", 0) or 0)):
        # Lightweight check: defer full heuristic to distill.py only if prompt has spaces and looks non-code
        tokens = set(re.findall(r"[a-z]{2,}", prompt.lower()))
        stop_hits = (
            {"bonjour", "merci", "pouvez", "fichier", "pourquoi", "avec", "pour", "bitte", "danke", "kannst", "datei", "nicht", "hola", "gracias", "puedes", "archivo", "tolong", "bantu", "terima", "kasih", "untuk", "yang", "khong", "giup", "kiem", "tra", "sua"}
            & tokens
        )
        should_distill_latin = len(stop_hits) >= 2
    if not should_distill_latin:
        if en_rule_on and out_lvl in EN_OUTPUT_DIRECTIVES and not prompt.lower().startswith("/sudd"):
            out = {
                "hookSpecificOutput": {
                    "hookEventName": "UserPromptSubmit",
                    "additionalContext": EN_OUTPUT_DIRECTIVES[out_lvl],
                }
            }
            sys.stdout.buffer.write((json.dumps(out, ensure_ascii=False) + "\n").encode("utf-8"))
        sys.exit(0)
else:
    cfg = load_hook_config()
    if os.environ.get("SUDD_PROXY"):
        # sudd_proxy.py rewrites this prompt to short English before the API sees it: do not translate twice, keep only the short output rule
        out_lvl = str(cfg.get("output_level", "L1")).strip().upper()
        if out_lvl in EN_OUTPUT_DIRECTIVES and not prompt.lower().startswith("/sudd"):
            out = {"hookSpecificOutput": {"hookEventName": "UserPromptSubmit", "additionalContext": EN_OUTPUT_DIRECTIVES[out_lvl]}}
            sys.stdout.buffer.write((json.dumps(out, ensure_ascii=False) + "\n").encode("utf-8"))
        sys.exit(0)
    min_chars = int(cfg.get("min_chars", 0) or 0)
    if min_chars > 0 and len(prompt) < min_chars:
        sys.exit(0)
try:
    r = subprocess.run([sys.executable, script], input=prompt, capture_output=True, text=True, timeout=45,
                       env=dict(os.environ, SUDD_HOOK="1"))  # tells distill.py that this hook shows the English version, not the main model
except (OSError, subprocess.SubprocessError):
    sys.exit(0)  # fail open: never block the user's prompt


def status_bar_on():
    try:
        with open(os.path.expanduser("~/.claude/settings.json"), encoding="utf-8") as f:
            return "distill.py --statusline" in str((json.load(f).get("statusLine") or {}).get("command", ""))
    except (OSError, ValueError, AttributeError):
        return False


if r.returncode != 0:
    err_text = r.stderr or ""
    err_line = next(
        (ln.strip() for ln in err_text.splitlines() if any(tag in ln for tag in ("[QUOTA]", "[AUTH]", "[MODEL]"))),
        "",
    )
    if not err_line and any(k in err_text.lower() for k in ("429", "resource_exhausted", "quota", "rate_limit", "rate limit")):
        err_line = "[QUOTA] ใช้ API เต็มโควต้าแล้ว (HTTP 429) — รอสักครู่หรือสลับ provider/model (/sudd provider auto)"
    if err_line:
        sys.stdout.buffer.write((json.dumps({"systemMessage": f"⚠️ sudd: {err_line}"}, ensure_ascii=False) + "\n").encode("utf-8"))
    sys.exit(0)

if r.returncode == 0 and r.stdout.strip():
    lines = r.stdout.strip().splitlines()
    msg = "sudd already distilled this prompt (stats logged). Do not run sudd again; follow the English version."
    if status_bar_on():
        lines = [x for x in lines if not x.startswith("⚡")]  # the status bar shows the numbers; skip the output tokens
    else:
        msg += " End your reply with the last line below."
    out = {"hookSpecificOutput": {"hookEventName": "UserPromptSubmit", "additionalContext": msg + "\n" + "\n".join(lines)}}
    try:
        with open(_config_path(), encoding="utf-8") as f:
            show = str(json.load(f).get("show_distilled", False)).lower() in ("true", "on")
    except (OSError, ValueError, AttributeError):
        show = False
    if show:  # systemMessage goes to the user only: the small model's text is shown, the main model prints nothing extra
        body = [x for x in r.stdout.strip().splitlines() if not x.startswith(("Constraints:", "Reply note:", "⚡"))]
        out["systemMessage"] = "Distilled (EN): " + " ".join(body)
    sys.stdout.buffer.write((json.dumps(out, ensure_ascii=False) + "\n").encode("utf-8"))
