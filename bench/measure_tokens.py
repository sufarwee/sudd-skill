#!/usr/bin/env python3
# Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
"""Measure real prompt tokens before/after distillation.

Distills with SUDD_PROVIDER (default agy); counts with Gemini countTokens (free, GEMINI_API_KEY),
or, with COUNT_WITH=dashscope, with the prompt_tokens Qwen bills for a 1-token reply (DASHSCOPE_API_KEY).
"pasted" is the exact text the hotkey and the browser extension put in the chat box (spec + reply-language line).
Usage: python3 bench/measure_tokens.py [--limit N] [prompts.txt]   (one prompt per line)
"""
# shortcut: counts with Gemini's tokenizer, not Claude's; use Anthropic count_tokens before quoting Claude numbers
import json
import os
import subprocess
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor

DISTILL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "skills", "sudd", "scripts", "distill.py")
MODEL = os.environ.get("COUNT_MODEL", "qwen3.8-flash" if os.environ.get("COUNT_WITH") == "dashscope" else "gemini-flash-latest")
SAMPLES = [
    "ช่วยแก้ bug login ให้หน่อยครับ คือกดปุ่มแล้วมันหมุนค้าง ไม่ไปหน้า dashboard สักที",
    "ช่วยเช็คเรื่องปุ่มที่อยู่มุมขวาบนข้างๆ about us หน่อยครับ ใน dark mode ดีแล้ว แต่ใน light mode มันเห็นจางๆ ไม่ชัด ช่วยปรับให้ชัด โดยคุมโทนสีของเว็บให้เหมือนเดิม และเพิ่มช่องไฟกับขอบปุ่มให้ดูสมส่วน",
    "ログイン画面でボタンを押すとスピナーが止まらず、ダッシュボードに移動しません。直してください。",
    "麻烦帮我看一下结账表单，用户输入的优惠码后面带空格时会静默失败，没有任何错误提示。",
    "로그인 화면에서 버튼을 누르면 로딩이 멈추지 않고 대시보드로 이동하지 않습니다. 원인을 찾아서 고쳐 주세요.",
    "คือผมทำเว็บร้านกาแฟอยู่ครับ อยากให้ช่วยดูหน้า checkout ให้หน่อย ตอนนี้ลูกค้าใส่โค้ดส่วนลดแล้วบางทีไม่ลด เหมือนถ้ามีช่องว่างต่อท้ายจะไม่ทำงาน แล้วก็ไม่มีข้อความบอกว่าโค้ดผิดด้วย อยากให้ตัดช่องว่างออกก่อนเช็ค ถ้าโค้ดผิดให้ขึ้นข้อความสีแดงใต้ช่อง แล้วก็ช่วยเพิ่ม unit test ให้ด้วยนะครับ แต่อย่าไปแก้หน้าตาเว็บนะ ชอบแบบเดิมแล้ว ขอบคุณครับ",
    "من فضلك أصلح نموذج تسجيل الدخول، عند الضغط على الزر يستمر التحميل ولا ينتقل إلى لوحة التحكم.",
    "Could you please take a quick look at the checkout form, because when users enter a promo code with trailing spaces it just fails silently and I would really like that fixed?",
]


def count(text):
    if os.environ.get("COUNT_WITH") == "dashscope":
        req = urllib.request.Request(
            "https://dashscope-intl.aliyuncs.com/compatible-mode/v1/chat/completions",
            data=json.dumps({"model": MODEL, "max_tokens": 1, "enable_thinking": False, "messages": [{"role": "user", "content": text}]}).encode("utf-8"),
            headers={"Content-Type": "application/json", "Authorization": "Bearer " + os.environ["DASHSCOPE_API_KEY"]},
        )
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)["usage"]["prompt_tokens"]
    req = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:countTokens",
        data=json.dumps({"contents": [{"parts": [{"text": text}]}]}).encode("utf-8"),
        headers={"Content-Type": "application/json", "x-goog-api-key": os.environ["GEMINI_API_KEY"]},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)["totalTokens"]


def main():
    args = sys.argv[1:]
    limit = None
    if "--limit" in args:
        i = args.index("--limit")
        limit = int(args[i + 1])
        del args[i:i + 2]
    if args:
        with open(args[0], encoding="utf-8") as f:
            prompts = [line.strip() for line in f if line.strip()]
    else:
        prompts = SAMPLES
    key = "DASHSCOPE_API_KEY" if os.environ.get("COUNT_WITH") == "dashscope" else "GEMINI_API_KEY"
    if not os.environ.get(key):
        sys.exit(f"Set {key} first.")

    provider = os.environ.get("SUDD_PROVIDER", "agy")

    def one(prompt):
        res = subprocess.run([sys.executable, DISTILL, "--provider", provider, "--level", "L1", "--force"],
                             input=prompt, capture_output=True, text=True, timeout=180, env=dict(os.environ, SUDD_SOURCE="bench", SUDD_PRESEND="1"))
        pasted = "\n".join(x for x in res.stdout.strip().splitlines() if not x.startswith(("Reply note:", "⚡")))
        if res.returncode or not pasted or pasted == prompt:
            return None, res.stderr.strip()[:200]
        return tuple(count(t) - overhead for t in (prompt, pasted.rsplit("\n(Reply in", 1)[0], pasted)), pasted

    overhead = count("a") - 1  # chat template tokens every request carries
    before = after = full = 0
    print("| # | Prompt | Original | English spec | Pasted (spec + reply line) | Change |\n|---|---|---|---|---|---|")
    with ThreadPoolExecutor(8) as ex:
        for n, (prompt, (nums, text)) in enumerate(zip(prompts[:limit], ex.map(one, prompts[:limit])), 1):
            if not nums:
                print(f"| {n} | {prompt[:40]} | FAILED (not distilled): {text} | | | |")
                continue
            a, b, c = nums
            before, after, full = before + a, after + b, full + c
            print(f"| {n} | {prompt[:40]} | {a} | {b} | {c} | {(c - a) / a:+.0%} |")
            if limit == 1:
                print("\n--- pasted text ---\n" + text)
    if before:
        print(f"\nTOTAL {before} -> spec {after} ({(after - before) / before:+.0%}) -> pasted {full} ({(full - before) / before:+.0%}); {provider}, counted with {MODEL}")


if __name__ == "__main__":
    main()
