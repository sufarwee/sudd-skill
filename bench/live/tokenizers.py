#!/usr/bin/env python3
# Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
"""Tokens per character for the same requests in Thai and in English, from what each CLI bills.

Each text is sent 8 times over in one prompt and the cost of an almost empty prompt is subtracted, so the few tokens
of noise in the system prompt do not matter. Usage: python3 bench/live/tokenizers.py [claude,codex,agy,qwen]
"""
import json
import os
import sys
import tempfile
import subprocess
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from run import CMD, usage  # noqa: E402

N = 8
TEXT = {
    "base": "",
    "thai": "ช่วยแก้ bug login ให้หน่อยครับ คือกดปุ่มแล้วมันหมุนค้าง ไม่ไปหน้า dashboard สักที\n"
            "คือผมทำเว็บร้านกาแฟอยู่ครับ อยากให้ช่วยดูหน้า checkout ให้หน่อย ตอนนี้ลูกค้าใส่โค้ดส่วนลดแล้วบางทีไม่ลด เหมือนถ้ามีช่องว่างต่อท้ายจะไม่ทำงาน "
            "แล้วก็ไม่มีข้อความบอกว่าโค้ดผิดด้วย อยากให้ตัดช่องว่างออกก่อนเช็ค ถ้าโค้ดผิดให้ขึ้นข้อความสีแดงใต้ช่อง แล้วก็ช่วยเพิ่ม unit test ให้ด้วยนะครับ\n",
    "english": "Fix login bug: clicking the login button leaves the spinner spinning and never goes to the dashboard.\n"
               "Coffee shop checkout page: discount codes sometimes fail when they have trailing spaces, and no error is shown for a wrong code. "
               "1. Trim spaces before checking the code. 2. Show a red message under the field when the code is wrong. 3. Add unit tests.\n",
}


def one(job):
    cli, kind = job
    prompt = "raw: Reply only: ok. Ignore the text below.\n" + TEXT[kind] * N
    with tempfile.TemporaryDirectory() as cwd:
        r = subprocess.run(CMD[cli](prompt), cwd=cwd, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=100)
    return usage(cli, r.stdout)[0]


if __name__ == "__main__":
    clis = (sys.argv[1] if len(sys.argv) > 1 else "claude,codex,agy").split(",")
    jobs = [(c, k) for c in clis for k in TEXT]
    with ThreadPoolExecutor(9) as ex:
        got = dict(zip(jobs, ex.map(one, jobs)))
    print("| CLI | Thai tokens | English tokens | Real reduction | Thai tok/char | English tok/char |\n|---|---|---|---|---|---|")
    for c in clis:
        t, e = ((got[c, k] - got[c, "base"]) / N for k in ("thai", "english"))
        print(f"| {c} | {t:.0f} | {e:.0f} | {1 - e / t:.0%} | {t / len(TEXT['thai']):.2f} | {e / len(TEXT['english']):.2f} |")
