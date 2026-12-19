# Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
import json, subprocess, re
from concurrent.futures import ThreadPoolExecutor
r = json.load(open("res.json"))
PRIMARY, LITE = "gemini-4-carbon-medium", "gemini-helium-low"
th_c = "Respond strictly in Thai (the user's input language)."
def usage():
    t = subprocess.run(["agy","usage"],capture_output=True,text=True).stdout
    m = re.search(r"Gemini Models\tWeekly Limit Remaining\t(\d+)%", t); return int(m.group(1)) if m else -1
def call(prompt, model):
    p = subprocess.run(["agy","-p",prompt,"--model",model,"--output-format","json"],capture_output=True,text=True,timeout=420,cwd="/tmp")
    try: j = json.loads(p.stdout)
    except ValueError: return {"error": p.stdout[:200]+p.stderr[:200]}
    u = j.get("usage",{})
    return {"text": j.get("response",""), "in": u.get("input_tokens",0), "out": u.get("output_tokens",0),
            "think": u.get("thinking_tokens",0), "cache": u.get("cache_read_tokens",0), "sec": j.get("duration_seconds")}
out = []
for x in r:
    before = usage()
    en = x["en"]; en_en = en.replace(th_c, "Respond strictly in English.")
    with ThreadPoolExecutor(3) as ex:
        f0 = ex.submit(call, "raw: " + x["prompt"], PRIMARY)
        f1 = ex.submit(call, en, PRIMARY)
        f2 = ex.submit(call, en_en, PRIMARY)
        m0, m1, m2a = f0.result(), f1.result(), f2.result()
    m2b = call("Translate the following English text into Thai literally. Keep code blocks, paths and numbers unchanged. Output only the translation.\n\n" + m2a.get("text",""), LITE)
    after = usage()
    out.append({"prompt": x["prompt"], "M0": m0, "M1": m1, "M2a": m2a, "M2b": m2b, "weekly_before": before, "weekly_after": after})
    json.dump(out, open("agy.json","w"), ensure_ascii=False, indent=1)
    print(len(out), "done, weekly", before, "->", after, flush=True)
    if after != -1 and after < 55:
        print("stopping: quota guard"); break
