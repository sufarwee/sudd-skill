#!/usr/bin/env python3
# Sufarwee Dunyamat (SufarweeDeDev) — Full Stack & AI Developer · SEO Specialist — https://github.com/sufarwee — sufarwee@gmail.com
"""Prompt hook: answer file/git chores with no model call, or hand the model a short English version plus the reply rule.
Same script for UserPromptSubmit and SubagentStart (Claude Code, Codex, Qwen CLI) and PreInvocation (agy); emit() writes each one's format."""
# shortcut: "non-English" = any non-ASCII letter, upgrade to detect_input_lang if Latin-script languages are reported
import atexit
import json
import os
import re
import subprocess
import sys

sys.dont_write_bytecode = True
try:
    hook_in = json.load(sys.stdin)
    AGY = hook_in.get("hookEventName") == "PreInvocation"
    prompt = (hook_in.get("lastUserInput" if AGY else "prompt") or "").strip()
except (ValueError, AttributeError):
    sys.exit(0)

_sent = []
SUBAGENT_RULE = ("sudd: this brief is ready to use. Do not run sudd or distill.py. Report back to the main agent in concise English "
                 "unless the brief names a language. Keep security warnings, exact errors, paths.")


def emit(out):
    """Write one hook result. `out` is in the Claude/Codex/Qwen shape; agy gets its own strict schema."""
    if AGY:
        steps = []
        if out.get("decision") == "block":  # the only step agy 1.6 shows on a stopped turn; the model never sees it
            steps.append({"errorMessage": {"userMessage": out["reason"]}})
            # agy keeps the typed prompt in history: without this note the next turn would do the job again (a second push)
            steps.append({"systemMessage": {"systemMessage": "The user message above is already done and answered. Take no action on it."}})
        else:
            ctx = out.get("hookSpecificOutput", {}).get("additionalContext", "")
            shown = {"metadata": {"user_markdown": out["systemMessage"]}} if out.get("systemMessage") else {}
            steps.append({"systemMessage": {"systemMessage": ctx, **shown}})
        out = {"injectSteps": steps, "terminationBehavior": "terminate" if out.get("decision") == "block" else ""}
    _sent.append(1)
    sys.stdout.buffer.write((json.dumps(out, ensure_ascii=False) + "\n").encode("utf-8"))
    sys.stdout.buffer.flush()


def agy_new_user_turn():
    """agy runs this hook before every model call and on background wake-ups, always with the same lastUserInput.
    Only a call right after a typed prompt may act, so `push เลย` can never run twice."""
    if hook_in.get("invocationNum"):
        return False
    try:
        with open(hook_in.get("transcriptPath") or "", encoding="utf-8") as f:
            last = [ln for ln in f if ln.strip()][-1]
        return json.loads(last).get("type") == "USER_INPUT"
    except (OSError, ValueError, IndexError, AttributeError):
        return False


if AGY:
    atexit.register(lambda: _sent or print("{}"))  # agy wants a JSON object even when there is nothing to do
    if not agy_new_user_turn() or hook_in.get("rootConversationId", hook_in.get("conversationId")) != hook_in.get("conversationId"):
        sys.exit(0)  # the second test is true inside a subagent: its prompt comes from the main agent
if hook_in.get("hook_event_name") == "SubagentStart":  # Claude Code, Codex, Qwen CLI; fixed text, no model call
    if os.environ.get("SUDD_SUBPROCESS") != "1":
        emit({"hookSpecificOutput": {"hookEventName": "SubagentStart", "additionalContext": SUBAGENT_RULE}})
    sys.exit(0)
# the lite sub-process runs its own hooks: SUDD_SUBPROCESS stops the recursion
if os.environ.get("SUDD_SUBPROCESS") == "1" or not prompt or prompt.lower().startswith("raw:"):
    sys.exit(0)
# text written by an agent, not typed by the user: a subagent's report or a message from another session.
# Never distill it (a second copy of the report) and never read a trigger word in it (that would block the report).
if re.match(r"<(?:agent-message|task-notification|teammate-message|cross-session-message)\b", prompt):
    sys.exit(0)
# a worker started by an orchestrator: an English brief passes untouched, a non-English one is distilled, and no brief is ever run as a chore
WORKER = os.environ.get("SUDD_SWARM_WORKER") == "1"
if WORKER and prompt.isascii():
    sys.exit(0)
script = os.path.join(os.path.dirname(os.path.abspath(__file__)), "distill.py")
# name the CLI by the folder this hook runs from: env hints such as CLAUDECODE leak into a CLI started inside another one
for _dir, _name in (("/.gemini/", "agy"), ("/.codex/", "Codex"), ("/.qwen/", "Qwen CLI"), ("/.claude/", "Claude Code")):
    if _dir in script:
        os.environ.setdefault("SUDD_SOURCE", _name)


# Thai git words (whole prompt, spaces optional): handled by distill.py with no model call, never stages files
_gw = re.sub("[\u200b\u200c\u200d\ufeff]", "", prompt)
if not WORKER and re.fullmatch(r"\s*(?:/sudd\s+)?(commit\s*push|commit|push)\s*เลย\s*", _gw, re.I):
    try:
        t = subprocess.run([sys.executable, script, "--word-trigger"], input=re.sub(r"^\s*/sudd\s+", "", _gw, flags=re.I), capture_output=True, text=True,
                           timeout=110, cwd=hook_in.get("cwd") or None)
        if t.returncode == 0 and t.stdout.strip():
            emit({"decision": "block", "reason": "sudd:\n" + t.stdout.strip()})
            sys.exit(0)
    except (OSError, subprocess.SubprocessError):
        pass  # fail open

# zero-token exact-match git push/commit in Claude Code hook (shell=False, no auto-stage, never matches prose)
git_cmd = not WORKER and re.match(r"^/sudd\s+(push|commit)\b(?:\s+(.*))?$", prompt, re.I | re.S)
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
        emit({"decision": "block", "reason": "sudd:\n" + reason})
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
            emit({"decision": "block", "reason": out})
            sys.exit(0)
    except (OSError, subprocess.SubprocessError):
        pass  # fail open: the skill answers it

# /sudd reset 7|14|30|all: moves old stats to ~/.sudd/backup/; without a choice it only lists the choices
reset = not WORKER and re.match(r"^/sudd\s+reset(?:\s+(all|\d{1,4})\s*(?:d|days?|วัน)?)?\s*$", prompt, re.I)
if reset:
    try:
        t = subprocess.run([sys.executable, script, "--reset"] + ([reset.group(1)] if reset.group(1) else []), capture_output=True, text=True, timeout=20, stdin=subprocess.DEVNULL)
        out = (t.stdout or t.stderr).strip()
        if out:
            emit({"decision": "block", "reason": out})
            sys.exit(0)
    except (OSError, subprocess.SubprocessError):
        pass  # fail open: the skill answers it

if re.fullmatch(r"/sudd", prompt, re.I):  # what people type when they forgot the commands
    prompt = "/sudd help"

# read-only sudd screens need no model: run them here and show the output
TABS = {"status": "--plain", "usage": "usage", "stat": "stats", "stats": "stats", "tools": "tools", "sources": "tools", "config": "config", "setting": "config", "settings": "config"}
screen = re.match(r"^/sudd\s+(status|usage|stats?|tools|sources|config|settings?|help|commands?|log)\b\s*(.*)$", prompt, re.I | re.S)
if screen:
    name, rest = screen.group(1).lower(), screen.group(2).split()
    norm_map = {"week": "weekly", "month": "monthly", "day": "daily"}
    period = [norm_map.get(a.lower(), a.lower()) for a in rest if a.lower() in ("today", "yesterday", "day", "daily", "week", "weekly", "month", "monthly", "all")]
    days = re.match(r"(\d{1,4})\s*(?:d|days?|วัน)?(?:\s|$)", screen.group(2).strip(), re.I)  # "7", "7d", "7 days", "7วัน"
    if days and name in ("stats", "stat", "usage", "tools", "sources"):
        cmd = ["--status", "stats", days.group(1)]
    elif name in ("stats", "stat") and period and period[0] in ("today", "yesterday"):
        cmd = ["--stats", period[0]]
    elif name in ("stats", "stat") and period:
        cmd = ["--status", "stats", period[0]]
    elif name in ("help", "command", "commands") and rest and rest[0].lower() in ("trigger", "triggers"):
        cmd = ["--trigger", "list"]
    elif name in ("help", "command", "commands") and rest and rest[0].lower() == "all":
        cmd = ["--commands", "all"]
    elif name == "status" and rest and rest[0] in TABS:
        cmd = ["--status", TABS[rest[0]]]  # /sudd status usage still works
    elif name in TABS:
        cmd = ["--status", TABS[name]]
    else:
        cmd = {"help": ["--commands"], "command": ["--commands"], "commands": ["--commands"], "log": ["--log"]}[name]
    try:
        t = subprocess.run([sys.executable, script] + cmd, capture_output=True, text=True, timeout=20, stdin=subprocess.DEVNULL)
        if t.returncode == 0 and t.stdout.strip():
            emit({"decision": "block", "reason": t.stdout.strip()})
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
# A brief for /orchestvee or its agents is real work, even when it says "in folder".
ORCHESTVEE = re.search(r"^/(?:[\w-]+:)?orchestvee\b|@(?:agent-)?(?:[\w-]+:)?suddsummon-(?:opus|sonnet|haiku)\b", prompt, re.I)
# A chore is one short typed line. A pasted guide that says "in folder" and "zip" is not one: it must reach the model, not run.
ONE_LINE = len(prompt) <= 200 and "\n" not in prompt.strip() and "<pasted_content" not in prompt
if ONE_LINE and not WORKER and not ORCHESTVEE and any(isinstance(w, str) and w and w.lower() in prompt.lower() for w in trigger_words()):
    try:
        t = subprocess.run([sys.executable, script, "--word-trigger"], input=prompt, capture_output=True, text=True,
                           timeout=110, cwd=hook_in.get("cwd") or None)
        if t.returncode == 0 and t.stdout.strip():
            emit({"decision": "block", "reason": "sudd:\n" + t.stdout.strip()})
            sys.exit(0)
    except (OSError, subprocess.SubprocessError):
        pass  # fail open: the main model gets the prompt

EN_OUTPUT_DIRECTIVES = {  # sent with every prompt, so every word here costs tokens on every turn
    "L1": "sudd output rule (L1): Concise and practical. No greeting, recap, hedging or sign-off. Keep security warnings, breaking changes, edge cases.",
    "L2": "sudd output rule (L2): Max 5 terse bullets: answer, exact fix/command, key caveat. No filler, greeting or recap. Keep security warnings, breaking changes, exact errors.",
    "L3": "sudd output rule (L3): Telegraphic: code, commands, paths, facts only. No filler or greeting. Keep security warnings, breaking changes, exact errors.",
}


def load_hook_config():
    try:
        with open(_config_path(), encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, dict) else {}
    except (OSError, ValueError, AttributeError):
        return {}


if not any(ord(c) > 127 and c.isalpha() for c in prompt):  # an emoji or a curly quote does not make a prompt non-English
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
            emit(out)
        sys.exit(0)
else:
    cfg = load_hook_config()
    if os.environ.get("SUDD_PROXY"):
        # sudd_proxy.py rewrites this prompt to short English before the API sees it: do not translate twice, keep only the short output rule
        out_lvl = str(cfg.get("output_level", "L1")).strip().upper()
        if out_lvl in EN_OUTPUT_DIRECTIVES and not prompt.lower().startswith("/sudd"):
            out = {"hookSpecificOutput": {"hookEventName": "UserPromptSubmit", "additionalContext": EN_OUTPUT_DIRECTIVES[out_lvl]}}
            emit(out)
        sys.exit(0)
    # the original prompt is sent anyway, so an English copy of a short one only adds tokens and can mistranslate it
    min_chars = int(cfg.get("min_chars", 200) or 0)
    if min_chars > 0 and len(prompt) < min_chars:  # no small-model call and no English copy; the reply rule still saves output tokens
        out_lvl = str(cfg.get("output_level", "L1")).strip().upper()
        if out_lvl in EN_OUTPUT_DIRECTIVES and not prompt.lower().startswith("/sudd"):
            emit({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit", "additionalContext": EN_OUTPUT_DIRECTIVES[out_lvl]}})
        sys.exit(0)
try:
    r = subprocess.run([sys.executable, script], input=prompt, capture_output=True, text=True, timeout=45,
                       env=dict(os.environ, SUDD_HOOK="1"))  # tells distill.py that this hook shows the English version, not the main model
except (OSError, subprocess.SubprocessError):
    sys.exit(0)  # fail open: never block the user's prompt


def status_bar_on():
    """True when this CLI shows the sudd status line, so the hook need not show the numbers itself."""
    here = os.path.abspath(__file__)
    path = next((p for d, p in (("/.gemini/", "~/.gemini/antigravity-cli/settings.json"), ("/.qwen/", "~/.qwen/settings.json"), ("/.codex/", ""))
                 if d in here), "~/.claude/settings.json")
    try:
        with open(os.path.expanduser(path), encoding="utf-8") as f:
            return "distill.py --statusline" in f.read()
    except OSError:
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
        emit({"systemMessage": f"⚠️ sudd: {err_line}"})
    sys.exit(0)

lines = [x for x in r.stdout.strip().splitlines() if not x.startswith("Reply note:")]
if lines:
    bar = next((x for x in lines if x.startswith("⚡")), "")
    body = "\n".join(x for x in lines if not x.startswith("⚡"))
    out = {"hookSpecificOutput": {"hookEventName": "UserPromptSubmit",
                                  "additionalContext": "sudd: English version of this prompt. If they differ, the original wins; do not repeat it or run sudd again.\n" + body}}
    # systemMessage goes to the user only, so neither line costs the main model a token
    notes = []
    if str(cfg.get("show_distilled", False)).lower() in ("true", "on"):
        notes.append("Distilled (EN): " + " ".join(x for x in body.splitlines() if not x.startswith("Constraints:")))
    if bar and not status_bar_on():
        notes.append(bar + " · /sudd = menu")
    if notes:
        out["systemMessage"] = "\n".join(notes)
    emit(out)
