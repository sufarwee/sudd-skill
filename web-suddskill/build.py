#!/usr/bin/env python3
"""Build the Thai pages (from index.html and ../README.th.md), the SEO head of all pages and sitemap.xml.

Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
Usage: python3 web-v2/build.py   (needs the GitHub CLI for markdown rendering)
"""
import json
import pathlib
import re
import subprocess
import sys

WEB = pathlib.Path(__file__).resolve().parent
URL = "https://sufarwee.github.io/sudd-skill/"

# English text node -> Thai. A key that no longer matches stops the build, so edits to index.html cannot drift silently.
TH = {
    "Describe the bug the way you would tell a teammate, in Thai, Japanese, Arabic or rambling English. sudd": "เล่า bug เหมือนคุยกับเพื่อนร่วมทีม จะเป็นไทย ญี่ปุ่น อาหรับ หรืออังกฤษยาวๆ ก็ได้ sudd จะ",
    "distills and compresses": "กลั่นและบีบอัด",
    "it into a tidy task spec before your coding AI starts work.": "ให้เป็นสเปกงานที่ชัดเจน ก่อน AI ของคุณลงมือ",
    "Copy": "คัดลอก",
    "Your language changes the token bill": "ภาษาที่คุณพิมพ์ ทำให้ค่า token ต่างกัน",
    "This is a measurement, not a list of supported languages. The same bug report was sent in each language and the tokens counted.": "นี่คือผลวัด ไม่ใช่รายชื่อภาษาที่รองรับ รายงาน bug ข้อความเดียวกันถูกส่งในแต่ละภาษาแล้วนับ token",
    "Write in your own language": "พิมพ์ด้วยภาษาของคุณ",
    "sudd reads whatever you type, in any language the AI can read, and hands your coding AI a clear English spec. These are just a few.": "sudd อ่านสิ่งที่คุณพิมพ์ จะภาษาไหนก็ได้ที่ AI อ่านออก แล้วส่งสเปกภาษาอังกฤษที่ชัดเจนให้ AI เขียนโค้ดของคุณ นี่เป็นเพียงตัวอย่างบางส่วน",
    "Every token in and out comes off your subscription limit or your API invoice. Skills, MCP servers, agents and correction rounds already eat plenty. The language you write in changes the count too.": "ทุก token ทั้งขาเข้าและขาออกถูกหักจากโควตา subscription หรือบิล API ของคุณ ลำพัง skill, MCP, agent และการสั่งแก้หลายรอบก็กินไปมากแล้ว ภาษาที่คุณพิมพ์ก็ทำให้จำนวนต่างกันด้วย",
    "One identical bug report, measured in December 2026 with Claude Sonnet 5.5 and Gemini Flash. Other models and other text give other numbers.": "รายงาน bug ข้อความเดียวกัน วัดเมื่อธันวาคม 2026 ด้วย Claude Sonnet 5.5 และ Gemini Flash โมเดลอื่นหรือข้อความอื่นจะได้ตัวเลขต่างกัน",
    "One prompt, start to finish": "หนึ่ง prompt ตั้งแต่ต้นจนจบ",
    "The core path is on the top line. The two lighter blocks are optional extras.": "เส้นบนคือเส้นทางหลัก ส่วนบล็อกสีอ่อนสองอันเป็นตัวเลือกเสริม",
    "Tell it like a story. Get a task list.": "เล่าเป็นเรื่อง ได้เป็นรายการงาน",
    "You don't need the file or class name. Describe what you remember, and your coding agent gets a clear list to search from. Filler words are dropped from level L1 up. A clearer brief can mean fewer rounds of corrections.": "ไม่ต้องรู้ชื่อไฟล์หรือ class เล่าเท่าที่นึกออก agent จะได้รายการที่ชัดเจนไว้ค้นต่อ คำสร้อยถูกตัดตั้งแต่ระดับ L1 ขึ้นไป โจทย์ที่ชัดกว่าอาจช่วยให้สั่งแก้น้อยรอบลง",
    "Illustrative example.": "ตัวอย่างประกอบ",
    "Pick how hard it squeezes": "เลือกได้ว่าจะบีบแค่ไหน",
    "Four levels. Press": "มีสี่ระดับ กดปุ่ม",
    "to": "ถึง",
    "on your keyboard, or click.": "บนคีย์บอร์ด หรือคลิกเลือก",
    "L0 translate": "L0 แปลอย่างเดียว",
    "L1 balanced": "L1 สมดุล",
    "L2 bullets": "L2 หัวข้อย่อย",
    "L3 ultra short": "L3 สั้นที่สุด",
    "Illustrative output. Real wording depends on the small model you choose.": "ผลลัพธ์ตัวอย่าง ถ้อยคำจริงขึ้นกับโมเดลเล็กที่เลือก",
    "Your cheapest model is sitting idle.": "โมเดลที่ถูกที่สุดกำลังว่างอยู่",
    "is the shortcut: Opus plans, Sonnet builds. Haiku sits idle and costs little, so sudd gives it the translating.": "คือคำสั่งลัด ให้ Opus เป็นคนคิด Sonnet เป็นคนทำ ส่วน Haiku ว่างและราคาถูก sudd จึงให้ Haiku ทำหน้าที่แปล",
    "For harder work you can pick a model yourself, such as": "ถ้าเป็นงานที่ยากขึ้น เลือกโมเดลเองก็ได้ เช่น",
    "or": "หรือ",
    ". sudd runs as a separate process, so it never changes your": ". sudd รันเป็นโปรเซสแยก จึงไม่เปลี่ยน",
    "and your session keeps its prompt cache. Gemini, Qwen and other tools have a small model too, and the idea is the same.": "ของคุณ และ session ยังใช้ prompt cache เดิมได้ Gemini, Qwen และเครื่องมืออื่นก็มีโมเดลเล็กเช่นกัน หลักการเดียวกัน",
    "Why that matters:": "ทำไมถึงสำคัญ:",
    "a prompt cache belongs to one model. Switch to a cheaper model mid-session and it starts cold, so the whole context is paid for again.": "prompt cache ผูกกับโมเดลเดียว ถ้าสลับไปโมเดลถูกกว่ากลางคัน cache จะเริ่มใหม่ และต้องจ่ายค่า context ทั้งก้อนอีกครั้ง",
    "Cache lifetime, 5 minutes or 1 hour, is set by your tool and plan. sudd does not change it; a long pause still expires the cache.": "อายุ cache 5 นาทีหรือ 1 ชั่วโมงกำหนดโดยเครื่องมือและแพ็กเกจของคุณ sudd ไม่ได้เปลี่ยนค่านี้ ถ้าหยุดนาน cache ก็หมดอายุตามปกติ",
    "Works where you already code": "ใช้ได้ในเครื่องมือที่คุณใช้อยู่",
    "Set input and output separately": "ตั้งขาเข้าและขาออกแยกกัน",
    "Sometimes you just want the change and will check it in the real app. Ask for less back.": "บางครั้งคุณแค่อยากให้แก้ แล้วไปดูผลจากของจริง ก็ขอคำตอบให้น้อยลงได้",
    "What you send": "สิ่งที่ส่งไป",
    "What you get": "สิ่งที่ได้กลับ",
    "translated, nothing removed": "แปลครบ ไม่ตัดอะไร",
    "filler removed": "ตัดคำสร้อย",
    "3 to 5 bullets": "3 ถึง 5 หัวข้อ",
    "1 to 3 lines": "1 ถึง 3 บรรทัด",
    "detailed": "ละเอียด",
    "concise": "กระชับ",
    "bullets": "หัวข้อย่อย",
    "code only": "เฉพาะโค้ด",
    "Honest limits: very short prompts can come out longer, and distilling uses some small-model tokens. Inside a chat session your original message is already in context, so the gain there is a clearer task. To send fewer input tokens, distill in a terminal and paste the result.": "ข้อจำกัด: prompt ที่สั้นมากอาจยาวขึ้น และการกลั่นก็ใช้ token ของโมเดลเล็ก ในแชตข้อความต้นฉบับอยู่ใน context แล้ว สิ่งที่ได้คือโจทย์ที่ชัดขึ้น ถ้าอยากส่ง input น้อยลง ให้กลั่นใน terminal แล้วนำผลไปวาง",
    "On a subscription": "ใช้แบบ subscription",
    "Leave more of your usage limit for planning and building.": "เหลือโควตาไว้ให้งานคิดและงานสร้างมากขึ้น",
    "Paying per API call": "จ่ายตามการใช้ API",
    "Shorter replies mean fewer output tokens, usually the expensive side.": "คำตอบสั้นลง output token น้อยลง ซึ่งมักเป็นฝั่งที่แพงกว่า",
    "On a modest computer": "เครื่องคอมไม่แรง",
    "The script is small. The model can run in the cloud.": "script ตัวเล็ก ส่วนโมเดลรันบน cloud ได้",
    "With your own LLM": "มี LLM ของตัวเอง",
    "Point it at Ollama, LM Studio or a tuned model on any OpenAI-compatible endpoint.": "ต่อกับ Ollama, LM Studio หรือโมเดลที่ปรับแต่งเองผ่าน endpoint แบบ OpenAI-compatible",
    "Bring your own small model": "เลือกโมเดลเล็กของคุณเอง",
    "Use the CLI's own model, or send the distilling to an external one. Switch with": "ใช้โมเดลของ CLI เอง หรือส่งงานกลั่นไปโมเดลภายนอก เปลี่ยนด้วยคำสั่ง",
    "Provider": "ผู้ให้บริการ",
    "Keys stay in environment variables. They are not written to the config file.": "API key อยู่ใน environment variable ไม่ถูกเขียนลงไฟล์ config",
    "Smallest default models:": "โมเดลเล็กค่าเริ่มต้น:",
    "on Alibaba,": "บน Alibaba และ",
    "on Zhipu. You can set any other model ID.": "บน Zhipu เปลี่ยนเป็นโมเดลอื่นได้",
    "No terminal? Use it in the app": "ไม่ใช้ terminal ก็ใช้ในแอปได้",
    "The full": "ใช้",
    "with the local script and your settings. Paid plans.": "ได้เต็ม ทั้ง script และการตั้งค่าของคุณ (แพ็กเกจเสียเงิน)",
    "Upload": "อัปโหลด",
    "under Skills. Claude follows the instructions only: no local script, settings or stats.": "ในเมนู Skills แล้ว Claude จะทำตามคำสั่งในไฟล์เท่านั้น ไม่มี script การตั้งค่า หรือสถิติ",
    "There is no": "ไม่มีคำสั่ง",
    "here. On the Skills page choose Create, then Upload, and pick SKILL.md. Then ask in plain words, for example “distill this prompt”.": "ให้ไปหน้า Skills เลือก Create แล้ว Upload ไฟล์ SKILL.md จากนั้นพิมพ์สั่งธรรมดา เช่น “distill this prompt”",
    "Paste": "วาง",
    "into Settings → Personalization → Custom Instructions. No": "ใน Settings → Personalization → Custom Instructions และไม่มีคำสั่ง",
    "command.": "",
    "Two questions, then back to work": "ตอบสองคำถาม แล้วกลับไปทำงาน",
    "Run the command, pick a level, pick a backend. Settings live in one file that every tool shares.": "รันคำสั่ง เลือกระดับ เลือก backend การตั้งค่าอยู่ในไฟล์เดียวที่ทุกเครื่องมือใช้ร่วมกัน",
    "Questions people ask": "คำถามที่พบบ่อย",
    "What is sudd?": "sudd คืออะไร",
    "An open source skill for AI coding tools. A small model translates and tidies your prompt into a technical English spec before your main model works on it.": "skill โอเพนซอร์สสำหรับเครื่องมือเขียนโค้ดด้วย AI โมเดลเล็กจะแปลและเรียบเรียง prompt เป็นสเปกภาษาอังกฤษก่อนโมเดลหลักลงมือ",
    "Does it always save tokens?": "ประหยัด token ทุกครั้งไหม",
    "No. Very short prompts can get longer, and inside a chat session your original message is already in context. The clearest saving is asking for shorter replies. Measure with your own prompts.": "ไม่ prompt สั้นมากอาจยาวขึ้น และในแชตข้อความต้นฉบับอยู่ใน context แล้ว ส่วนที่ประหยัดชัดที่สุดคือการขอคำตอบให้สั้นลง ควรวัดด้วย prompt ของคุณเอง",
    "Does it switch my model?": "มีการสลับโมเดลไหม",
    "No. Translation runs in a separate process, so it never calls /model and your session keeps its prompt cache.": "ไม่ การแปลรันในโปรเซสแยก ไม่เรียก /model และ session ยังใช้ prompt cache เดิม",
    "Do I need an API key?": "ต้องมี API key ไหม",
    "Not if you use your CLI's own small model. API providers and local models are optional.": "ไม่ต้อง ถ้าใช้โมเดลเล็กของ CLI เอง ส่วน API และโมเดลในเครื่องเป็นตัวเลือก",
    "Is it free?": "ฟรีไหม",
    "The code is free under Apache-2.0. The small model still uses your own subscription, API quota or local machine.": "โค้ดฟรีภายใต้ Apache-2.0 แต่โมเดลเล็กยังใช้โควตา subscription, API หรือเครื่องของคุณ",
    "Apache-2.0. Built by": "Apache-2.0 พัฒนาโดย",
    "Docs": "เอกสาร",
    "Prompt your way.": "Prompt สไตล์คุณ",
    "Save every token.": "ประหยัด token มากขึ้น",
    "On Claude, Thai costs 2.3 times as many tokens as English. On Gemini, about 1.1 times.": "บน Claude ภาษาไทยใช้ token มากกว่าอังกฤษ 2.3 เท่า บน Gemini ประมาณ 1.1 เท่า",
    "Where your prompt goes: to the one small model you choose, and nowhere else. With Ollama or LM Studio it never leaves your computer. Stats and a 60-character preview of each prompt stay in": "prompt ไปที่โมเดลเล็กตัวเดียวที่คุณเลือก ไม่ไปที่อื่น ถ้าใช้ Ollama หรือ LM Studio ข้อมูลไม่ออกจากเครื่องเลย สถิติและตัวอย่าง prompt 60 ตัวอักษรเก็บไว้ใน",
    "Your savings, always on screen": "ยอดที่ประหยัด แสดงบนหน้าจอตลอด",
    "The status line shows what sudd has saved, under every prompt. It costs no tokens: it only reads a small local stats file.": "แถบสถานะแสดงยอดที่ sudd ประหยัดได้ใต้ทุก prompt ไม่เสีย token เพราะแค่อ่านไฟล์สถิติเล็กๆ ในเครื่อง",
    "Example. The numbers are illustrative.": "ตัวอย่าง ตัวเลขเป็นเพียงภาพประกอบ",
    "Status line": "แถบสถานะ",
    "Claude Code, Antigravity (agy) and Qwen CLI. Turn it on with": "Claude Code, Antigravity (agy) และ Qwen CLI เปิดด้วย",
    "Last line of the reply": "บรรทัดสุดท้ายของคำตอบ",
    "Codex, Gemini CLI, OpenCode, JCode and the rest, which have no custom status line.": "Codex, Gemini CLI, OpenCode, JCode และตัวอื่นที่ไม่มีแถบสถานะแบบกำหนดเอง ใช้",
    "shows the totals anywhere.": "ดูยอดรวมได้ทุกที่",
    "Install it": "ติดตั้งเลย",
    "Read the docs": "อ่านเอกสาร",
    "A drop, a flame, three powers": "หนึ่งหยด หนึ่งเปลว สามพลัง",
    "Start at the centre. The small dark drop is what is left after distilling: the long story, the detours and the filler boil away, and what matters stays.": "เริ่มมองที่ใจกลาง หยดเล็กๆ สีเข้มคือสิ่งที่เหลือหลังการกลั่น เรื่องเล่ายาว ทางอ้อม และคำสร้อยระเหยไปหมด เหลือไว้แต่สิ่งที่สำคัญ",
    "Now look at it another way. The drop is also a tiny spark, a fire that has only just caught. That spark is a developer starting out, a solo founder, a small team with a big idea and a small budget. I made sudd to feed it.": "ลองมองอีกมุม หยดนั้นคือประกายไฟดวงเล็กๆ ที่เพิ่งติด ประกายนั้นคือ dev ที่เพิ่งเริ่มต้น คนที่ทำสตาร์ตอัปคนเดียว ทีมเล็กๆ ที่มีไอเดียใหญ่แต่งบน้อย ผมทำ sudd ขึ้นมาเพื่อเติมเชื้อให้ประกายนั้น",
    "Think, build, distill": "คิด ทำ กลั่น",
    "Three powers hold the flame up: thinking, building and distilling. On Claude Code they are Opus, Sonnet and Haiku. Other tools bring their own.": "สามพลังที่พยุงเปลวไฟไว้ คือการคิด การทำ และการกลั่น บน Claude Code ก็คือ Opus, Sonnet และ Haiku เครื่องมืออื่นก็มีทีมของตัวเอง",
    "People, tools, AI": "คน เครื่องมือ AI",
    "Read them again and they are people, tools and AI. None of them lights a fire alone; together they let it grow.": "มองอีกครั้ง สามพลังนั้นคือคน เครื่องมือ และ AI ไม่มีใครจุดไฟได้ลำพัง แต่เมื่อรวมกัน ไฟก็โตขึ้นได้",
    "I made sudd to back developers all over the world, most of all the ones just starting out, whether in a startup or working alone. If one person, somewhere, gets their work done a little easier, I am glad.": "ผมทำ sudd เพื่อสนับสนุน dev ทั่วโลก โดยเฉพาะคนที่เพิ่งเริ่มต้น ไม่ว่าจะอยู่ในสตาร์ตอัปหรือทำงานคนเดียว ถ้ามีใครสักคนที่ไหนสักแห่งทำงานได้ง่ายขึ้นนิดหนึ่ง ผมก็ดีใจแล้ว",
    "Run it, press Enter, 1, 1. One shared settings file, ready in every tool.": "รันคำสั่ง กด Enter, 1, 1 ไฟล์ตั้งค่าไฟล์เดียว ใช้ได้ทุก tool",
    "Read the interview": "อ่านบทสัมภาษณ์",
    "Prompt your way. Save every token.": "Prompt สไตล์คุณ แต่ ประหยัด token มากขึ้น",
    "Language": "ภาษา",
    "Claude tokens": "token บน Claude",
    "vs English": "เทียบอังกฤษ",
    "Thai": "ไทย",
    "Hindi": "ฮินดี",
    "Arabic": "อาหรับ",
    "Korean": "เกาหลี",
    "Russian": "รัสเซีย",
    "Japanese": "ญี่ปุ่น",
    "Chinese": "จีน",
    "English": "อังกฤษ",
}


def translate(html):
    missing = []
    for en, th in TH.items():
        html, n = re.subn(r"(>\s*)" + re.escape(en) + r"(\s*<)", lambda m: m[1] + th + m[2], html)
        if not n:
            missing.append(en)
    if missing:
        sys.exit("index.html no longer has:\n  " + "\n  ".join(missing))
    return html


# (language, page) -> title (about 60 characters), description (about 155)
META = {
    ("en", ""): ("sudd: prompt translator and compressor for AI coding CLIs",
                 "Open source /sudd skill: type in any language and your AI coding agent gets a clear English spec from a small model. No model switching."),
    ("en", "docs.html"): ("sudd docs: install, update, uninstall and commands",
                          "Install sudd with npx, curl, uvx or pip. Options, update, normal and clean uninstall, every command, providers and troubleshooting."),
    ("th", ""): ("sudd: แปลและบีบอัด prompt สำหรับ AI เขียนโค้ด",
                 "skill โอเพนซอร์ส /sudd: พิมพ์ภาษาไทยได้ โมเดลเล็กทำเป็นสเปกภาษาอังกฤษที่ชัดเจนให้ AI เขียนโค้ด โดยไม่สลับโมเดลหลัก"),
    ("en", "about.html"): ("About sudd: a flame inside a drop, from the maker",
                           "Why sudd has a flame inside a drop, what its three powers mean, and why it was made for developers just starting out."),
    ("th", "about.html"): ("เกี่ยวกับ sudd: เปลวไฟในหยดน้ำ จากผู้สร้าง",
                           "ความหมายของโลโก้ sudd เปลวไฟในหยดน้ำและสามพลัง และเหตุผลที่ทำขึ้นเพื่อ dev ที่เพิ่งเริ่มต้นและมีงบน้อย"),
    ("th", "docs.html"): ("เอกสาร sudd: ติดตั้ง อัปเดต ถอน และคำสั่ง",
                          "วิธีติดตั้ง sudd ด้วย npx, curl, uvx หรือ pip ตัวเลือก การอัปเดต การถอนการติดตั้ง คำสั่งทั้งหมด และผู้ให้บริการโมเดล"),
}
ICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 96 96'%3E%3Crect width='96' height='96' rx='20' fill='%230b0b0c'/%3E%3Cg transform='translate(48 48) scale(.88) translate(-48 -48)'%3E%3Cpath d='M52 4C56 22 78 34 78 60c0 18-13 31-30 31S18 78 18 61c0-13 7-22 14-29 1 8 4 13 9 15C38 30 42 15 52 4Z' fill='%23ffc61a'/%3E%3Cpath d='M48 4C60 25 79 41 79 61a31 30 0 0 1-62 0C17 41 36 25 48 4Z' fill='%230b0b0c' transform='translate(48 85) scale(.45) translate(-48 -91)'/%3E%3C/g%3E%3C/svg%3E")


def seo(html, lang, page):
    """Replace every SEO tag in the head with one freshly built block."""
    title, desc = META[(lang, page)]
    en, th = URL + page, URL + "th/" + page
    url = th if lang == "th" else en
    version = json.loads((WEB.parent / "package.json").read_text(encoding="utf-8"))["version"]
    author = {"@type": "Person", "name": "Sufarwee Dunyamat", "alternateName": "SufarweeDeDev", "url": "https://github.com/sufarwee"}
    if page:
        graph = [
            {"@type": "Article" if page == "about.html" else "TechArticle", "headline": title, "description": desc, "url": url, "inLanguage": lang, "author": author},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "sudd", "item": url[:-len(page)]},
                {"@type": "ListItem", "position": 2, "name": {"docs.html": ("Docs", "เอกสาร"), "about.html": ("About", "เกี่ยวกับ")}[page][lang == "th"], "item": url}]},
        ]
    else:
        faq = re.findall(r"<summary>(.*?)</summary><p>(.*?)</p>", html, re.S)
        graph = [
            {"@type": "SoftwareApplication", "name": "sudd", "alternateName": "sudd", "description": desc, "url": url,
             "inLanguage": lang, "applicationCategory": "DeveloperApplication", "operatingSystem": "macOS, Linux, Windows",
             "softwareVersion": version, "license": "https://www.apache.org/licenses/LICENSE-2.0",
             "sameAs": ["https://github.com/sufarwee/sudd-skill", "https://www.npmjs.com/package/sudd-skill",
                        "https://pypi.org/project/sudd-skill/"],
             "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "author": author},
            {"@type": "FAQPage", "inLanguage": lang, "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
        ]
    image = URL + "assets/og.png"
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    locale, other = ("th_TH", "en_US") if lang == "th" else ("en_US", "th_TH")
    tags = [
        "<!--seo-->", f"<title>{title}</title>", f'<meta name="description" content="{desc}">',
        '<meta name="author" content="Sufarwee Dunyamat (SufarweeDeDev)">', '<meta name="theme-color" content="#0b0b0c">',
        f'<link rel="icon" href="{ICON}">', f'<link rel="canonical" href="{url}">',
        f'<link rel="alternate" hreflang="en" href="{en}">', f'<link rel="alternate" hreflang="th" href="{th}">',
        f'<link rel="alternate" hreflang="x-default" href="{en}">',
        f'<meta property="og:type" content="{"article" if page else "website"}">', '<meta property="og:site_name" content="sudd">',
        f'<meta property="og:url" content="{url}">', f'<meta property="og:locale" content="{locale}">',
        f'<meta property="og:locale:alternate" content="{other}">', f'<meta property="og:title" content="{title}">',
        f'<meta property="og:description" content="{desc}">', f'<meta property="og:image" content="{image}">',
        '<meta property="og:image:width" content="1200">', '<meta property="og:image:height" content="630">',
        '<meta property="og:image:alt" content="sudd: prompts in many languages distilled into one clear spec">',
        '<meta name="twitter:card" content="summary_large_image">', f'<meta name="twitter:title" content="{title}">',
        f'<meta name="twitter:description" content="{desc}">', f'<meta name="twitter:image" content="{image}">',
        f'<script type="application/ld+json">{ld}</script>', "<!--/seo-->"]
    head, rest = html.split("<style>", 1)
    head = re.sub(r"(?s)<!--seo-->.*?<!--/seo-->\n?", "", head)
    # drop any hand-written head tags so nothing appears twice
    head = re.sub(r'(?s)<script type="application/ld\+json">.*?</script>\n?|<title>.*?</title>\n?', "", head)
    head = re.sub(r'<meta (?:name="(?:description|author|theme-color|twitter:[a-z]+)"|property="og:[a-z:_]+")[^>]*>\n?', "", head)
    head = re.sub(r'<link rel="(?:canonical|alternate|icon)"[^>]*>\n?', "", head)
    head = head.replace('<link rel="preconnect"', "\n".join(tags) + '\n<link rel="preconnect"', 1)
    return head + "<style>" + rest


def sitemap():
    rows = []
    for page in ("", "docs.html", "about.html"):
        links = "".join(f'<xhtml:link rel="alternate" hreflang="{lang}" href="{URL}{prefix}{page}"/>'
                        for lang, prefix in (("en", ""), ("th", "th/")))
        rows += [f"<url><loc>{URL}{prefix}{page}</loc>{links}</url>" for prefix in ("", "th/")]
    (WEB / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(rows) + "\n</urlset>\n", encoding="utf-8")


ABOUT = {
    "en": {
        "title": "Talking with the maker: a flame inside a drop",
        "lede": "A short conversation about the logo, and why sudd exists.",
        "qa": [
            ("What does someone see the first time they look at the logo?",
             "The mark comes from a drop that has been distilled. But look again and the drop is a tiny spark, a fire that has only just caught and is about to grow. That is how I see every developer who is starting out: a small flame with a lot ahead of it."),
            ("And the three layers underneath?",
             "Three powers: think, build, distill. On Claude that is Opus, Sonnet and Haiku. Read them another way and they are people, tools and AI. Nobody lights a fire alone."),
            ("Why make sudd, and give it away free?",
             "The developer world is growing fast, but not everyone has a big budget, and many people are just starting. I want what you already have to go further. If your quota is not spent on filler words and long detours, more of your time and energy goes into your work and your ideas."),
            ("Who should use it most?",
             "People who are just starting, and people on a small budget. People who think in their own language and then have to translate before talking to an AI. I would like them to have a little more chance."),
            ("If the people using it are on another continent, can it really help?",
             "I do not know how much it will help. But if one person somewhere gets their work done a little more easily, I am glad."),
            ("Anything to add?", "The spark is yours. I only want to help it catch."),
        ],
        "alt": "sudd logo: a flame with a drop inside, standing on three layers",
    },
    "th": {
        "title": "คุยกับผู้สร้าง: เปลวไฟในหยดน้ำ",
        "lede": "บทสนทนาสั้นๆ เรื่องโลโก้ และเหตุผลที่มี sudd",
        "qa": [
            ("ใครเห็นโลโก้นี้ครั้งแรก จะเห็นอะไรครับ",
             "โลโก้มาจากหยดน้ำที่ผ่านการกลั่น แต่ลองมองอีกครั้ง หยดนั้นคือประกายไฟดวงเล็กๆ ที่เพิ่งติดและกำลังจะโต ผมมองเห็น dev ที่เพิ่งเริ่มต้นทุกคนเป็นแบบนั้น เป็นเปลวเล็กๆ ที่มีหนทางอีกไกล"),
            ("แล้วสามชั้นข้างล่างล่ะ",
             "เป็นสามพลังครับ คิด ทำ และกลั่น บน Claude ก็คือ Opus, Sonnet และ Haiku มองอีกแบบก็คือคน เครื่องมือ และ AI ไม่มีใครจุดไฟได้คนเดียว"),
            ("ทำไมถึงทำ sudd แล้วแจกฟรี",
             "โลกของ dev กำลังโตเร็ว แต่ไม่ใช่ทุกคนมีงบเยอะ หลายคนเพิ่งเริ่มต้น ผมอยากให้สิ่งที่มีอยู่ใช้ได้คุ้มขึ้น ถ้าโควตาไม่หมดไปกับคำสร้อยหรือการเล่าวน เวลากับแรงก็ไปอยู่กับงานและไอเดียได้มากขึ้น"),
            ("อยากให้ใครได้ใช้มากที่สุด",
             "คนที่เพิ่งเริ่ม และคนที่งบน้อย คนที่ต้องคิดเป็นภาษาของตัวเอง แล้วต้องมานั่งแปลก่อนส่งให้ AI ผมอยากให้เขามีโอกาสมากขึ้นสักนิดก็ยังดี"),
            ("ถ้าผู้ใช้อยู่คนละทวีปกับคุณ จะช่วยกันได้จริงหรือ",
             "ผมไม่รู้หรอกว่าจะช่วยได้แค่ไหน แต่ถ้าคนหนึ่งที่ไหนสักแห่งทำงานของเขาเสร็จได้ง่ายขึ้นนิดเดียว ผมก็ดีใจแล้ว"),
            ("สุดท้าย อยากฝากอะไร", "ประกายเป็นของคุณ ผมแค่อยากช่วยให้มันติดง่ายขึ้น"),
        ],
        "alt": "โลโก้ sudd: เปลวไฟมีหยดน้ำอยู่ข้างใน ตั้งบนสามชั้น",
    },
}


def about_html(template, lang):
    """The interview page, built inside the docs page frame (same head, nav and footer)."""
    a = ABOUT[lang]
    qa = "".join(f"<h2>{q}</h2>\n<p>{ans}</p>\n" for q, ans in a["qa"])
    body = (f'<div class="wrap about"><img src="assets/logo/mark-stack.svg" width="150" height="150" alt="{a["alt"]}">\n'
            f'<h1>{a["title"]}</h1>\n<p class="lede">{a["lede"]}</p>\n{qa}<p class="by">Sufarwee Dunyamat (SufarweeDeDev)</p></div>\n')
    start, end = template.index('<div class="wrap docs">'), template.index("<footer>")
    return template[:start] + body + template[end:]


def localise(html, page):
    """Language, URLs, switcher and relative paths for a page that lives one folder down."""
    html = html.replace('<html lang="en">', '<html lang="th">')
    html = re.sub(r'<a class="lang"[^>]*>[^<]*</a>', f'<a class="lang" href="../{page or "index.html"}" lang="en">EN</a>', html)
    html = html.replace('"../docs/assets/', '"../../docs/assets/').replace('"assets/', '"../assets/')
    # strings that live in the page scripts
    for en, th in (('textContent="Copy"', 'textContent="คัดลอก"'), ('b.textContent="Copy"', 'b.textContent="คัดลอก"'),
                   ('textContent="Copied"', 'textContent="คัดลอกแล้ว"'), ('sub:"distills"', 'sub:"กลั่น"'),
                   ('sub:"plans"', 'sub:"คิด"'), ('sub:"builds"', 'sub:"ทำ"'), ('label:"your model"', 'label:"โมเดลหลัก"'),
                   (">Copy</button>", ">คัดลอก</button>"),
                   ('["translate only","drop filler","bullet list","1–3 lines"]', '["แปลอย่างเดียว","ตัดคำสร้อย","เป็นข้อๆ","1–3 บรรทัด"]'), ('href="docs.html">Docs<', 'href="docs.html">เอกสาร<'),
                   ('href="about.html">About<', 'href="about.html">เกี่ยวกับ<'),
                   ('<span>Prompt your way. Save every token.</span>', '<span>Prompt สไตล์คุณ แต่ ประหยัด token มากขึ้น</span>')):
        html = html.replace(en, th)
    return html.replace("</style>", ":lang(th) h1,:lang(th) h2{letter-spacing:0;line-height:1.3}\n</style>")


def docs_body():
    md = (WEB.parent / "README.th.md").read_text(encoding="utf-8")
    heads = [m.start() for m in re.finditer(r"^## ", md, re.M)] + [len(md)]
    parts = [md[a:b] for a, b in zip(heads, heads[1:])]
    # skip the screenshot and preview sections: they are already on the landing page
    # parts[0] is Quick Install: keep it, minus its pictures
    parts[0] = "\n".join(line for line in parts[0].split("\n") if "docs/assets/" not in line)
    parts = [p for p in parts if "docs/assets/" not in p]
    text = "\n".join(parts)
    text = text.replace("](bench/", "](https://github.com/sufarwee/sudd-skill/blob/main/bench/")  # the page is not inside the repo tree
    text = re.sub(r'<img src="https://img\.shields\.io/badge/\d-[^>]*alt="\d\. ([^"]+)" />', r"### \1", text)
    text = re.sub(r"(?s)<p align=\"center\">.*?</p>\n", "", text)
    return subprocess.run(["gh", "api", "-X", "POST", "/markdown", "-f", "mode=markdown", "-F", "text=@-"],
                          input=text, capture_output=True, text=True, check=True).stdout


def render_docs(md, heading, label):
    """Markdown -> the docs page body: a sticky table of contents plus the article."""
    html = subprocess.run(["gh", "api", "-X", "POST", "/markdown", "-f", "mode=markdown", "-F", "text=@-"],
                          input=md, capture_output=True, text=True, check=True).stdout
    toc = []

    def anchor(m):
        text = re.sub(r"<[^>]+>", "", m[2]).strip()
        slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-") or f"s{m.start()}"
        if m[1] == "2":
            toc.append(f'<a href="#{slug}">{text}</a>')
        return f'<h{m[1]} id="{slug}">{m[2]}</h{m[1]}>'

    html = re.sub(r"(?s)<h([23])[^>]*>(.*?)</h\1>", anchor, html)
    return (f'<div class="wrap docs"><aside aria-label="{label}">{"".join(toc)}</aside>\n'
            f"<article><h1>{heading}</h1>\n{html}</article></div>\n")


def build():
    (WEB / "th").mkdir(exist_ok=True)
    # English docs come from docs.md (the Thai docs come from README.th.md below)
    docs_page = (WEB / "docs.html").read_text(encoding="utf-8")
    a, z = docs_page.index('<div class="wrap docs">'), docs_page.index("<footer>")
    (WEB / "docs.html").write_text(docs_page[:a] + render_docs((WEB / "docs.md").read_text(encoding="utf-8"), "Documentation", "On this page") + docs_page[z:], encoding="utf-8")
    for page, name in (("", "index.html"), ("docs.html", "docs.html")):
        source = WEB / name
        source.write_text(seo(source.read_text(encoding="utf-8"), "en", page), encoding="utf-8")
    index = translate((WEB / "index.html").read_text(encoding="utf-8"))
    (WEB / "th" / "index.html").write_text(seo(localise(index, ""), "th", ""), encoding="utf-8")

    docs = (WEB / "docs.html").read_text(encoding="utf-8")
    for lang, prefix in (("en", ""), ("th", "th/")):
        about = about_html(docs, lang)
        if lang == "en":
            about = about.replace('href="th/docs.html"', 'href="th/about.html"')
            (WEB / "about.html").write_text(seo(about, "en", "about.html"), encoding="utf-8")
        else:
            (WEB / "th" / "about.html").write_text(seo(localise(about, "about.html"), "th", "about.html"), encoding="utf-8")
    toc = []

    def anchor(m):
        text = re.sub(r"<[^>]+>", "", m[2]).strip()
        slug = f"s{len(toc)}-{m.start()}"
        if m[1] == "2":
            toc.append(f'<a href="#{slug}">{text}</a>')
        return f'<h{m[1]} id="{slug}">{m[2]}</h{m[1]}>'

    body = re.sub(r"(?s)<h([23])[^>]*>(.*?)</h\1>", anchor, docs_body())
    start, end = docs.index('<div class="wrap docs">'), docs.index("<footer>")
    page = (docs[:start] + f'<div class="wrap docs"><aside aria-label="ในหน้านี้">{"".join(toc)}</aside>\n'
            f"<article><h1>เอกสารการใช้งาน</h1>\n{body}</article></div>\n" + docs[end:])
    (WEB / "th" / "docs.html").write_text(seo(localise(page, "docs.html"), "th", "docs.html"), encoding="utf-8")
    sitemap()
    print("built th pages and sitemap.xml; refreshed SEO on all six pages")


if __name__ == "__main__":
    build()
