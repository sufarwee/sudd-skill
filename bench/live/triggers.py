#!/usr/bin/env python3
# Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
"""Run every word trigger through the prompt hook in each CLI's own input format. No model, no network, no real stats.

A throwaway HOME, git repo and local bare remote are used, and `claude`/`agy`/`codex` are replaced by a stub that fails,
so a trigger that would need a model shows up as MODEL instead of quietly passing.
Usage: python3 bench/live/triggers.py   -> prints a Markdown table; exit 1 if any expected result is wrong.
"""
import json
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

HOOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "skills", "sudd", "scripts", "prompt_hook.py")
CASES = [  # (prompt, text the reply must hold; None = must go on to the main model)
    ("git status in folder", "## main"), ("เช็ค git status ในโฟลเดอร์", "## main"), ("git diff in folder", "app.py"),
    ("git log short in folder", "init"), ("git branch in folder", "main"),
    ("commit เลย", "chore: update"), ("push เลย", "main"), ("commit push เลย", "main"), ("commitpushเลย", "main"),
    ("/sudd commit fix: typo", "fix: typo"), ("/sudd push", "main"),
    ("หาไฟล์ README ในโฟลเดอร์", "README.md"), ("find file README in folder", "README.md"),
    ("find function greet in folder", "app.py"), ("find css class btn in folder", "style.css"),
    ("หาคำว่า hello ในโฟลเดอร์", "app.py"), ("list todo in folder", "app.py"), ("list files in folder", "app.py"),
    ("ไฟล์ใหญ่สุด ในโฟลเดอร์", "app.py"), ("มีกี่ไฟล์ ในโฟลเดอร์", "5"), ("new folder icons in folder", "Created folder"),
    ("move style.css to main.css in folder", "Moved"), ("zip assets in folder", ".zip"),
    ("/sudd stats", "Stats"), ("/sudd status", "Version"), ("/sudd help", "sudd commands"), ("/sudd trigger list", "word triggers"),
    ("raw: หาไฟล์ README ในโฟลเดอร์", None), ("ช่วยบอกหน่อยว่า push เลย ดีไหม", None), ("delete app.py", None),
]


def git(cwd, *a):
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com", *a], cwd=cwd, check=True, capture_output=True)


def run(job):
    fmt, prompt = job
    with tempfile.TemporaryDirectory() as top:
        home, repo, bin_ = (os.path.join(top, d) for d in ("home", "repo", "bin"))
        for d in (home, repo, bin_, os.path.join(repo, "assets")):
            os.makedirs(d)
        for cli in ("claude", "agy", "codex", "qwen"):
            with open(os.path.join(bin_, cli), "w") as f:
                f.write("#!/bin/sh\nexit 1\n")
            os.chmod(os.path.join(bin_, cli), 0o755)
        with open(os.path.join(home, ".gitconfig"), "w") as f:
            f.write("[user]\nname = t\nemail = t@example.com\n[push]\nautoSetupRemote = true\n")
        for name, text in (("app.py", "# TODO: tidy\ndef greet():\n    return 'hello'\n"), ("style.css", ".btn { color: red }\n"),
                           ("README.md", "# demo\n"), ("notes.txt", "n\n"), ("assets/a.txt", "a\n")):
            with open(os.path.join(repo, name), "w") as f:
                f.write(text)
        git(top, "init", "-q", "--bare", "remote.git")
        git(repo, "init", "-q", "-b", "main")
        git(repo, "add", ".")
        git(repo, "commit", "-qm", "init")
        git(repo, "remote", "add", "origin", os.path.join(top, "remote.git"))
        with open(os.path.join(repo, "app.py"), "a") as f:
            f.write("print(greet())\n")
        if "commit" in prompt or "push" in prompt:
            git(repo, "add", "app.py")
        data = {"prompt": prompt, "cwd": repo, "hook_event_name": "UserPromptSubmit"}
        if fmt == "agy":
            log = os.path.join(top, "t.jsonl")
            with open(log, "w") as f:
                f.write('{"type": "USER_INPUT"}\n')
            data = {"hookEventName": "PreInvocation", "invocationNum": 0, "lastUserInput": prompt, "cwd": repo, "transcriptPath": log}
        env = {k: v for k, v in os.environ.items() if not k.startswith(("SUDD", "CLAUDE", "ANTIGRAVITY"))}
        env.update(HOME=home, PATH=bin_ + os.pathsep + env["PATH"], SUDD_PROVIDER="claude")
        r = subprocess.run([sys.executable, HOOK], input=json.dumps(data), env=env, capture_output=True, text=True, timeout=60)
        out = json.loads(r.stdout or "{}")
        if fmt == "agy":
            if out.get("terminationBehavior") != "terminate":
                return None
            return out["injectSteps"][0]["errorMessage"]["userMessage"]
        return out.get("reason") if out.get("decision") == "block" else None


def main():
    fmts = ("claude/codex/qwen", "agy")
    jobs = [(f, p) for p, _ in CASES for f in fmts]
    with ThreadPoolExecutor(6) as ex:
        res = dict(zip(jobs, ex.map(run, jobs)))
    bad = 0
    print("| Prompt | Expected | Claude Code / Codex / Qwen format | agy format |\n|---|---|---|---|")
    for p, want in CASES:
        cells = []
        for f in fmts:
            got = res[(f, p)]
            ok = got is None if want is None else bool(got) and want in got
            bad += not ok
            cells.append(("PASS, 0 tokens" if want else "PASS") if ok else "FAIL: " + repr(got)[:120])
        print(f"| `{p}` | {'answered by the hook' if want else 'goes to the main model'} | " + " | ".join(cells) + " |")
    print(f"\n{len(jobs) - bad}/{len(jobs)} passed")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
