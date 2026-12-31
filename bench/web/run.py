#!/usr/bin/env python3
# Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
"""Web benchmark, step 1: shorten one Thai question once per site with the extension's own helper code.

Writes distill.raw.json (text, characters, sudd's token estimate, seconds). Recorded as "bench" in /sudd tools.
Step 2, putting the text in each site and sending it, is done in a signed-in browser: see RESULTS.md.
"""
import json
import os
import re
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
BRIDGE = os.path.join(HERE, "..", "..", "skills", "sudd", "scripts", "sudd_bridge.py")
SITES = ["chatgpt.com", "gemini.google.com", "meta.ai", "chat.qwen.ai", "chat.deepseek.com", "kimi.com", "manus.im"]
QUESTION = ("ถ้าอยากจะให้ ai สร้าง website แบบ production เหมือน web tech อื่นๆ ไม่ ai slop ควรจะแก้ไขหรือสั่งอย่างไร "
            "เพราะใช้งาน unslop, impeccable, uxuipromax, taste skill แล้วยังไม่ได้ผล อยากจะได้เว็บแบบ ux ui ออกแบบจริงๆนะครับ")

rows = []
for site in SITES:
    t = time.time()
    p = subprocess.run([sys.executable, BRIDGE, "--test", QUESTION], capture_output=True, text=True,
                       env={**os.environ, "SUDD_SOURCE": "bench"}, timeout=120)
    seconds = round(time.time() - t, 1)
    if p.returncode:
        sys.exit(f"{site}: {p.stderr}")
    r = json.loads(p.stdout)
    before, after = map(int, re.search(r"~(\d+)→(\d+)", r["savings"]).groups())
    rows.append({"site": site, "seconds": seconds, "chars_before": len(QUESTION), "chars_after": len(r["distilled"]),
                 "est_tokens_before": before, "est_tokens_after": after, "text": r["distilled"]})
    print(rows[-1])
with open(os.path.join(HERE, "distill.raw.json"), "w", encoding="utf-8") as f:
    json.dump({"question": QUESTION, "rows": rows}, f, ensure_ascii=False, indent=1)
