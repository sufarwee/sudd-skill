#!/usr/bin/env python3
# Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
"""Real usage numbers from each CLI's own JSON output, not estimates.

Usage: python3 bench/live/run.py <label> [--cli claude,codex,qwen,agy] [--reps 2]
Writes bench/live/<label>.raw.json. "raw" prefixes the prompt with `raw:` so sudd stays out of the way (the baseline).
Uses your real accounts and quota. Runs appear as "bench" in /sudd tools.
"""
import json
import os
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ASK = "ช่วยอธิบายให้หน่อยครับว่า git rebase ต่างจาก git merge ยังไง แล้วควรใช้ตอนไหน ถ้าทำงานกันหลายคนในทีมต้องระวังอะไรบ้าง"
CHORE = "หาไฟล์ README ในโฟลเดอร์"
CASES = {"ask_raw": "raw: " + ASK, "ask_sudd": ASK, "chore_raw": "raw: " + CHORE, "chore_sudd": CHORE}
CMD = {
    "claude": lambda p: ["claude", "-p", p, "--model", os.environ.get("BENCH_CLAUDE_MODEL", "haiku"), "--output-format", "json"],
    "codex": lambda p: ["codex", "exec", "--json", "--skip-git-repo-check", "-s", "read-only", "--ephemeral",
                        "-m", os.environ.get("BENCH_CODEX_MODEL", "gpt-5.6-luna"), p],
    "qwen": lambda p: ["qwen", "-p", p, "--output-format", "json"] + (["-m", os.environ["BENCH_QWEN_MODEL"]] if os.environ.get("BENCH_QWEN_MODEL") else []),
    "agy": lambda p: ["agy", "-p", p, "--output-format", "json"],
}


def usage(cli, out):
    """(input tokens incl. cached, output tokens, model turns, reply) from the CLI's JSON; raises on an API error."""
    if cli == "codex":
        ev = [json.loads(x) for x in out.splitlines() if x.startswith("{")]
        done = [e for e in ev if e["type"] == "turn.completed"]
        if not done:
            raise ValueError([e for e in ev if e["type"] in ("error", "turn.failed")][-1:])
        items = [e["item"] for e in ev if e["type"] == "item.completed"]
        msgs = [i["text"] for i in items if i["type"] == "agent_message"]
        u = done[-1]["usage"]
        return u["input_tokens"], u["output_tokens"], 1 + sum(i["type"] == "command_execution" for i in items), (msgs or [""])[-1]
    d = json.loads(out[out.index("[" if cli == "qwen" else "{"):])
    if cli == "qwen":
        d = d[-1]
    if d.get("is_error"):
        raise ValueError(d.get("error") or d.get("result"))
    u = d["usage"]
    # Claude and agy report cached tokens apart from input_tokens; Codex and Qwen already include them
    cached = sum(u.get(k, 0) for k in {"claude": ("cache_creation_input_tokens", "cache_read_input_tokens"), "agy": ("cache_read_tokens",)}.get(cli, ()))
    return u["input_tokens"] + cached, u["output_tokens"], d.get("num_turns"), d.get("result", d.get("response", ""))


def one(job):
    cli, case, rep = job
    row = {"cli": cli, "case": case, "rep": rep}
    with tempfile.TemporaryDirectory() as cwd:
        open(os.path.join(cwd, "README.txt"), "w").write("hi\n")
        t = time.time()
        try:
            r = subprocess.run(CMD[cli](CASES[case]), cwd=cwd, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=100,
                               env=dict(os.environ, SUDD_SOURCE="bench"))
            row["input"], row["output"], row["turns"], row["reply"] = usage(cli, r.stdout)
        except (ValueError, KeyError, IndexError, subprocess.TimeoutExpired) as e:
            row["error"] = str(e)[:400]
        row["seconds"] = round(time.time() - t, 1)
    return row


def main(a):
    opt = lambda k, d: a[a.index(k) + 1] if k in a else d
    clis, reps = opt("--cli", "claude,codex,qwen,agy").split(","), int(opt("--reps", "2"))
    jobs = [(c, k, r) for r in range(reps) for c in clis for k in CASES]
    with ThreadPoolExecutor(12) as ex:
        rows = list(ex.map(one, jobs))
    with open(os.path.join(HERE, a[0] + ".raw.json"), "w", encoding="utf-8") as f:
        json.dump(rows, f, ensure_ascii=False, indent=1)
    for r in sorted(rows, key=lambda r: (r["cli"], r["case"])):
        print(f"{r['cli']:7}{r['case']:11} in={r.get('input')} out={r.get('output')} turns={r.get('turns')} {r['seconds']}s {r.get('error', '')[:140]}")


if __name__ == "__main__":
    main(sys.argv[1:])
