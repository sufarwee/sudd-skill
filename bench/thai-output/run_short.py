# Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
import json, subprocess, os, re
from concurrent.futures import ThreadPoolExecutor
r = json.load(open("res.json")); IDX = [2, 3]   # prompts 3 and 4 (0-based)
th_c = "Respond strictly in Thai (the user's input language)."
def agy(prompt, model):
    p = subprocess.run(["agy","-p",prompt,"--model",model,"--output-format","json"],capture_output=True,text=True,timeout=480,cwd="/tmp")
    try: j = json.loads(p.stdout)
    except ValueError: return {"error": (p.stdout+p.stderr)[:300]}
    u = j.get("usage",{}); return {"text":j.get("response",""),"out":u.get("output_tokens",0),"think":u.get("thinking_tokens",0),"in":u.get("input_tokens",0)}
def cl(prompt, model):
    p = subprocess.run(["claude","-p","--output-format","json","--model",model,"--tools","","--disable-slash-commands","--no-session-persistence","--system-prompt","You are a helpful assistant."],
        input=prompt,capture_output=True,text=True,timeout=480,env=dict(os.environ,SUDD_SUBPROCESS="1"),cwd="/tmp")
    try: j = json.loads(p.stdout)
    except ValueError: return {"error": (p.stdout+p.stderr)[:300]}
    if j.get("is_error"): return {"error": str(j.get("result"))[:300]}
    u = j.get("usage",{}); return {"text":j.get("result",""),"out":u.get("output_tokens",0),"usd":j.get("total_cost_usd",0)}
def trans(t): return "Translate the following English text into Thai literally. Keep code blocks, paths and numbers unchanged. Output only the translation.\n\n" + t
def one(i, kind):
    en = r[i]["en"]; en_en = en.replace(th_c, "Respond strictly in English.")
    if kind == "carbon-high":
        m1 = agy(en,"gemini-4-carbon-high"); m2a = agy(en_en,"gemini-4-carbon-high")
        m2b = agy(trans(m2a.get("text","")),"gemini-helium-low") if "error" not in m2a else {}
    else:
        m1 = cl(en,"fable"); m2a = cl(en_en,"fable")
        m2b = cl(trans(m2a.get("text","")),"haiku") if "error" not in m2a else {}
    return {"kind":kind,"prompt":r[i]["prompt"],"M1":m1,"M2a":m2a,"M2b":m2b}
jobs = [(i,k) for k in ("carbon-high","fable") for i in IDX]
with ThreadPoolExecutor(4) as ex:
    res = list(ex.map(lambda a: one(*a), jobs))
json.dump(res, open("short.json","w"), ensure_ascii=False, indent=1)
for x in res:
    print(x["kind"], x["prompt"][:30], {k:(x[k].get("error") or (x[k]["out"], x[k].get("think"), x[k].get("usd"))) for k in ("M1","M2a","M2b") if x[k]})
