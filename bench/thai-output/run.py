# Sufarwee Dunyamat (SufarweeDeDev) — Full Stack & AI Developer · SEO Specialist — https://github.com/sufarwee — sufarwee@gmail.com
import json, subprocess, sys, os
from concurrent.futures import ThreadPoolExecutor
DISTILL = os.path.expanduser("~/.claude/skills/sudd/scripts/distill.py")
PROMPTS = [
 "อธิบายความแตกต่างระหว่าง npm กับ pip ให้คนเพิ่งเริ่มเขียนโปรแกรมเข้าใจ",
 "เว็บของผมโหลดช้า มีวิธีตรวจหาสาเหตุอะไรบ้าง ไล่เป็นขั้นตอนให้หน่อย",
 "เขียนฟังก์ชัน Python ตรวจว่าตัวเลขเป็นเลขคู่หรือไม่ พร้อมอธิบายสั้นๆ",
 "ควรตั้งชื่อ branch ใน git อย่างไรให้ทีมอ่านง่าย ขอตัวอย่างหลายแบบ",
 "ช่วยสรุปข้อดีข้อเสียของการใช้ Docker กับการรันตรงบนเครื่อง สำหรับโปรเจกต์เล็ก",
]
BASE = ["claude","-p","--output-format","json","--model","haiku","--tools","","--disable-slash-commands",
        "--no-session-persistence","--system-prompt","You are a helpful assistant."]
def call(prompt):
    r = subprocess.run(BASE, input=prompt, capture_output=True, text=True, timeout=180,
                       env=dict(os.environ, SUDD_SUBPROCESS="1"), cwd=os.getcwd())
    j = json.loads(r.stdout)
    u = j.get("usage", {})
    inp = u.get("input_tokens",0)+u.get("cache_read_input_tokens",0)+u.get("cache_creation_input_tokens",0)
    return {"text": j.get("result",""), "in": inp, "out": u.get("output_tokens",0), "usd": j.get("total_cost_usd",0)}
def meta(p):
    return subprocess.run([sys.executable, DISTILL, "--dry-run", p], capture_output=True, text=True).stdout.strip()
def one(p):
    d = call(meta(p))                       # distill (lite model)
    en = d["text"].strip()
    th_c = "Respond strictly in Thai (the user's input language)."
    en_th = en if "Respond strictly in" in en else en
    # M1: distilled prompt keeps its reply-in-Thai constraint; M2: force English reply
    en_en = en.replace(th_c, "Respond strictly in English.")
    m0 = call(p)
    m1 = call(en)
    m2a = call(en_en)
    m2b = call("Translate the following English text into Thai literally. Keep code blocks, paths and numbers unchanged. Output only the translation.\n\n" + m2a["text"])
    return {"prompt": p, "distill": d, "M0": m0, "M1": m1, "M2a": m2a, "M2b": m2b, "en": en}
with ThreadPoolExecutor(5) as ex:
    res = list(ex.map(one, PROMPTS))
json.dump(res, open("res.json","w"), ensure_ascii=False, indent=1)
print("done")
