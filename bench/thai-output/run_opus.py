# Sufarwee Dunyamat (SufarweeDeDev) — Full Stack & AI Developer · SEO Specialist — https://github.com/sufarwee — sufarwee@gmail.com
import json, subprocess, os
from concurrent.futures import ThreadPoolExecutor
r = json.load(open("res.json"))
BASE = ["claude","-p","--output-format","json","--model","opus","--tools","","--disable-slash-commands",
        "--no-session-persistence","--system-prompt","You are a helpful assistant."]
def call(prompt):
    p = subprocess.run(BASE, input=prompt, capture_output=True, text=True, timeout=300, env=dict(os.environ, SUDD_SUBPROCESS="1"))
    j = json.loads(p.stdout); u = j.get("usage", {})
    return {"out": u.get("output_tokens",0), "usd": j.get("total_cost_usd",0), "chars": len(j.get("result",""))}
th_c = "Respond strictly in Thai (the user's input language)."
def one(x):
    en = x["en"]
    return {"M0": call(x["prompt"]), "M1": call(en), "M2a": call(en.replace(th_c, "Respond strictly in English."))}
with ThreadPoolExecutor(5) as ex:
    o = list(ex.map(one, r))
json.dump(o, open("opus.json","w"), indent=1)
T = lambda k: (sum(i[k]["out"] for i in o), round(sum(i[k]["usd"] for i in o), 4))
print({k: T(k) for k in ("M0","M1","M2a")})
dist = round(sum(x["distill"]["usd"] for x in r), 4); tr = round(sum(x["M2b"]["usd"] for x in r), 4)
print("distill(haiku)", dist, "translate(haiku)", tr)
print("baseline raw Thai opus:", T("M0")[1])
print("B distill + opus Thai reply:", round(dist + T("M1")[1], 4))
print("A distill + opus EN reply + haiku translate:", round(dist + T("M2a")[1] + tr, 4))
