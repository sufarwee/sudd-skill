<div dir="rtl">

# sudd (`/sudd`)

[![Packaging & Installer Check](https://github.com/sufarwee/sudd-skill/actions/workflows/check.yml/badge.svg)](https://github.com/sufarwee/sudd-skill/actions/workflows/check.yml)
[![npm version](https://img.shields.io/npm/v/sudd-skill.svg)](https://www.npmjs.com/package/sudd-skill)
[![npm downloads](https://img.shields.io/npm/dm/sudd-skill.svg)](https://www.npmjs.com/package/sudd-skill)
[![PyPI version](https://img.shields.io/pypi/v/sudd-skill.svg)](https://pypi.org/project/sudd-skill/)
[![PyPI downloads](https://img.shields.io/pypi/dm/sudd-skill.svg)](https://pypi.org/project/sudd-skill/)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](https://github.com/sufarwee/sudd-skill/blob/main/LICENSE)

<sub>**اللغات:** [EN](https://github.com/sufarwee/sudd-skill/blob/main/README.md) | [ไทย](https://github.com/sufarwee/sudd-skill/blob/main/README.th.md) | [中文](https://github.com/sufarwee/sudd-skill/blob/main/README.zh-CN.md) | [日本語](https://github.com/sufarwee/sudd-skill/blob/main/README.ja.md) | [한국어](https://github.com/sufarwee/sudd-skill/blob/main/README.ko.md) | **العربية** | [Melayu](https://github.com/sufarwee/sudd-skill/blob/main/README.ms.md) | [Indonesia](https://github.com/sufarwee/sudd-skill/blob/main/README.id.md) | [Tiếng Việt](https://github.com/sufarwee/sudd-skill/blob/main/README.vi.md) | [Русский](https://github.com/sufarwee/sudd-skill/blob/main/README.ru.md) | [Deutsch](https://github.com/sufarwee/sudd-skill/blob/main/README.de.md) | [Français](https://github.com/sufarwee/sudd-skill/blob/main/README.fr.md) | [Italiano](https://github.com/sufarwee/sudd-skill/blob/main/README.it.md) | [Español](https://github.com/sufarwee/sudd-skill/blob/main/README.es.md)</sub>

> **اكتب طلبك بلغتك. يستلم نموذجك الرئيسي مواصفة قصيرة بالإنجليزية.**

يحوّل `sudd` الطلب المكتوب بالتايلاندية أو الصينية أو اليابانية أو العربية أو الروسية أو بإنجليزية مسهبة إلى مواصفة تقنية منظمة، باستخدام نموذج صغير يعمل على الجانب.

- **يحذف الحشو:** تُسقط التحيات وعبارات المجاملة والتكرار (من المستوى `L1` فما فوق). تبقى المتطلبات ومسارات الملفات وتفاصيل الأخطاء.
- **تحكّم في الرموز:** اضبط مستوى المدخلات ومستوى الرد كلًّا على حدة. قد تصبح المطالبات القصيرة جدًا أطول. *في الوضع التلقائي داخل المحادثة، يظل النموذج الرئيسي يستلم رسالتك الأصلية ويحمّل المهارة.*
- **دون تبديل النموذج:** لا يشغّل `/model` أبداً، فيبقى prompt cache لديك.
- **يعمل مع:** Claude Code و Antigravity (`agy`) و Gemini CLI و OpenCode و Codex و JCode و Qwen و DeepSeek Harness (Mac/Windows) و GLM و Kimi و Trae.

**المؤلف:** Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com  
**المستودع:** https://github.com/sufarwee/sudd-skill • **الرخصة:** Apache-2.0

---

## التثبيت السريع

</div>

<p align="center"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/install-npx.gif" alt="Installing sudd with npx sudd-skill" width="720"><br>
<sub><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/install-npx.webm">Full video (WebM)</a></sub></p>

<img src="https://img.shields.io/badge/1-NPX%20(Node.js)-15803D?style=for-the-badge&labelColor=0F172A" height="32" alt="1. NPX (Node.js)" />

```bash
npx sudd-skill
```

<div dir="rtl">

*الصق ← Enter ← `y` ← `1` ← `1` ← تم*

</div>

<img src="https://img.shields.io/badge/2-CURL%20%2F%20PS1-0F766E?style=for-the-badge&labelColor=0F172A" height="32" alt="2. CURL / PowerShell" />

**macOS / Linux:**
```bash
curl -fsSL https://raw.githubusercontent.com/sufarwee/sudd-skill/main/install.sh | bash
```

**Windows (PowerShell):**
```powershell
irm https://raw.githubusercontent.com/sufarwee/sudd-skill/main/install.ps1 | iex
```

<div dir="rtl">

*الصق ← Enter ← `1` ← `1` ← تم*

</div>

<img src="https://img.shields.io/badge/3-UVX%20(Python)-1D4ED8?style=for-the-badge&labelColor=0F172A" height="32" alt="3. UVX (Python)" />

```bash
uvx --from sudd-skill sudd-install
```

<div dir="rtl">

*الصق ← Enter ← `1` ← `1` ← تم*

</div>

<img src="https://img.shields.io/badge/4-PIP%20(Python)-6D28D9?style=for-the-badge&labelColor=0F172A" height="32" alt="4. PIP (Python)" />

```bash
pip install sudd-skill && sudd-install
```

<div dir="rtl">

*الصق ← Enter ← `1` ← `1` ← تم*

### خيارات التثبيت

</div>

```bash
npx sudd-skill --manual                                            # التشغيل عند /sudd فقط
npx sudd-skill --output-translate                                  # إضافة: تفعيل ترجمة المخرجات المخصصة
npx sudd-skill --provider=agy                                      # Add-on: Gemini 4 Hydrogen (agy CLI)
npx sudd-skill --installed-only                                    # التثبيت لأدوات CLI/التطبيقات المكتشفة فقط
npx sudd-skill --doctor                                            # فحص التثبيت والأذونات والتعارضات
npx sudd-skill --uninstall [--purge]                               # إزالة المهارات والقواعد التلقائية بشكل نظيف
npx sudd-skill --only=claude,agy,gemini,opencode,jcode,qwen,dsh,glm,kimi  # أدوات CLI محددة
```

<div dir="rtl">

---

## البنية وسير العمل

</div>

![sudd Workflow](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/sudd-workflow.svg)

![Claude Code opusplan & Alibaba Cloud Examples](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/sudd-claude-examples.svg)

<div dir="rtl">

## لقطات الشاشة

</div>

<table>
<tr>
<td width="33%" align="center" valign="top"><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/claude-code.webp"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/claude-code.webp" alt="/sudd in Claude Code" width="100%"></a><br><sub>Claude Code</sub></td>
<td width="33%" align="center" valign="top"><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/antigravity-cli.webp"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/antigravity-cli.webp" alt="/sudd in Antigravity CLI" width="100%"></a><br><sub>Antigravity CLI</sub></td>
<td width="33%" align="center" valign="top"><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/antigravity-app.webp"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/antigravity-app.webp" alt="/sudd in Antigravity app" width="100%"></a><br><sub>Antigravity app</sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/gemini-cli.webp"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/gemini-cli.webp" alt="/sudd in Gemini CLI" width="100%"></a><br><sub>Gemini CLI</sub></td>
<td width="33%" align="center" valign="top"><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/codex-app.webp"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/codex-app.webp" alt="/sudd in Codex (ChatGPT app)" width="100%"></a><br><sub>Codex (ChatGPT app)</sub></td>
<td width="33%" align="center" valign="top"><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/opencode-cli.webp"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/opencode-cli.webp" alt="/sudd in OpenCode CLI" width="100%"></a><br><sub>OpenCode CLI</sub></td>
</tr>
<tr>
<td width="33%" align="center" valign="top"><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/opencode-app.webp"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/opencode-app.webp" alt="/sudd in OpenCode app" width="100%"></a><br><sub>OpenCode app</sub></td>
<td width="33%" align="center" valign="top"><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/jcode.webp"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/jcode.webp" alt="/sudd in JCode" width="100%"></a><br><sub>JCode</sub></td>
<td width="33%" align="center" valign="top"><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/deepseek-harness.webp"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/deepseek-harness.webp" alt="/sudd in DeepSeek Harness" width="100%"></a><br><sub>DeepSeek Harness</sub></td>
</tr>
</table>

<div dir="rtl">

## معاينة (Claude Code و Antigravity `agy` CLI)

### Claude Code (`/model opusplan` + عملية `haiku` الفرعية)

</div>

![Claude Code sudd Preview](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/claude-code-preview.webp)

<div dir="rtl">

### Antigravity (`agy` CLI + `gemini-helium-low` وإحصائيات `-s`)

</div>

![Antigravity agy CLI sudd Preview](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/agy-cli-preview.webp)

<div dir="rtl">

---

## ما الذي يُثبَّت

- **الإعدادات:** `~/.sudd/config.json`، مشتركة بين جميع أدوات CLI. القيم الافتراضية: `level: "L1"`، `trigger_mode: "auto"`، `output_translate: false`, `output_level: "L1"`، `provider: "auto"`.
- **القاعدة التلقائية:** تُضاف مرة واحدة إلى `CLAUDE.md` و `GEMINI.md` و `AGENTS.md` و `QWEN.md`.
- **الإحصائيات:** `~/.sudd/stats.json` و `history.jsonl`.
- **المهارة** (`SKILL.md` + `distill.py`):

| الأداة | مجلد المهارة |
| :--- | :--- |
| Claude Code | `~/.claude/skills/sudd` |
| Antigravity (`agy`) | `~/.gemini/config/skills/sudd`، `~/.agents/skills/sudd` |
| Gemini CLI | `~/.agents/skills/sudd` |
| OpenCode | `~/.config/opencode/skills/sudd` |
| Codex CLI | `~/.codex/skills/sudd` |
| JCode | `~/.jcode/skills/sudd` |
| Qwen CLI | `~/.qwen/skills/sudd` |
| DeepSeek Harness / `dsh` | `~/.dsh/skills/sudd` (ومجلد بيانات التطبيق إن كان مثبتاً) |
| GLM CLI | `~/.glm/skills/sudd` |
| Kimi CLI | `~/.kimi/skills/sudd` |
| Trae | `~/.trae/skills/sudd` |

---

## كيف يعمل

### تقطير الإدخال

قد يستهلك النص التايلاندي ونصوص CJK عدد Tokens أكبر بـ 2–3× من الإنجليزية. يترجمه `sudd` ويضغطه بنموذج صغير في عملية منفصلة:

| ما تستخدمه | النموذج الصغير |
| :--- | :--- |
| Claude Code | `haiku` (`claude -p --model haiku`) |
| Antigravity | `gemini-helium-low`، مع الرجوع إلى `gemini-helium-medium` عند التعذر |
| OpenCode و Codex و Qwen و DeepSeek Harness و Trae و Kimi, Gemini CLI, JCode, GLM | `auto-lite` أو مزودك السحابي |

للحفاظ على حصة Haiku لديك، اختر Gemini 4 Hydrogen عبر `agy` CLI عند التثبيت الأول، أو باستخدام `--provider=agy`، أو بالأمر `/sudd provider agy`.

تعرض كل عملية تشغيل مقدار ما وفرته:

</div>

```text
⚡ sudd [L1] ████████░░ 76% shorter prompt (est. ~142→34 tokens) • haiku
```

<div dir="rtl">

تبقى مراجع الصور ومسارات الملفات مع خطوتها، وتُقسّم الطلبات المركبة إلى مهام مرقمة.

### ترجمة المخرجات (اختيارية)

تكلّف Output tokens في النماذج الرائدة 3–5× أكثر من Input tokens. شغّل هذه الميزة بالأمر `/sudd output on`: يجيب النموذج الرئيسي بالإنجليزية، ثم يترجم النموذج الصغير الإجابة كاملة، دون تلخيص، إلى لغتك.

عندما تكون متوقفة (الوضع الافتراضي)، يرد النموذج الرئيسي بلغتك ولا يمس `sudd` المخرجات.

يُضبط طول الرد بشكل منفصل عن مستوى الإدخال: `/sudd output level L0|L1|L2|L3`.

**قياس فعلي:** تقرير خطأ واحد بلغ على Claude Sonnet 5.5 ‏98 رمزًا بالتايلندية و42 بالإنجليزية (33 و30 على Gemini Flash)، ديسمبر 2026. يعتمد توفير المال بترجمة الردود على نموذجك وطول الرد، فخطوة الترجمة تستهلك رموزًا أيضًا.

**قياس أولي (عينة صغيرة):** استخدمت الإجابات بالإنجليزية رموز إخراج أقل بنسبة 24–50% من النموذج الرئيسي مقارنة بالتايلاندية. الترجمة العكسية لا تجدي إلا إذا كان النموذج الصغير أرخص بكثير. أبقِها معطلة حتى تقيس بنفسك. الجداول والقيود: [`bench/thai-output/RESULTS.md`](bench/thai-output/RESULTS.md)

### تجريبي: إرسال إنجليزية قصيرة إلى النموذج الرئيسي (وكيل محلي، Claude Code فقط)

`python3 ~/.claude/skills/sudd/scripts/sudd_proxy.py run claude` يشغّل وكيلاً محلياً على 127.0.0.1 يعيد كتابة آخر رسالة فقط بإنجليزية قصيرة قبل وصولها إلى الـ API، ويعيد الأدوار القديمة بالبايتات نفسها حتى يبقى prompt cache صالحاً. عند أي خطأ يُرسَل النص الأصلي. جُرّب مع `claude -p` فقط؛ agy وCodex غير مدعومين. الأرقام الفعلية: طلب Claude Code الواحد نحو 98 ألف توكن إدخال (skills وأدوات وسياق)، لذا توفر إعادة الكتابة بضع عشرات من التوكنات فقط. لا يُرسَل شيء إلا إلى Anthropic API الذي تستخدمه أصلاً.

### مزودون آخرون

لا يحتاج `distill.py` إلى أي حزم Python. اختر مزوداً بالأمر `/sudd provider <name>`:

| المزود | إعداد `provider` | النموذج الخفيف الافتراضي | المصادقة / متغير البيئة |
| :--- | :--- | :--- | :--- |
| **Antigravity (`agy` CLI)** | `agy` | `gemini-helium-low` | `agy` CLI |
| **Google AI Studio** | `google` / `aistudio` | `gemini-3.5-flash-lite` | `GEMINI_API_KEY` أو `GOOGLE_API_KEY` |
| **Google Cloud Vertex AI** | `vertex` / `vertexai` | `google/gemini-3.5-flash-lite` | `GOOGLE_CLOUD_PROJECT` + `gcloud auth` أو `VERTEX_API_KEY` |
| **Cloudflare Workers AI** | `cloudflare` / `workers-ai` | `@cf/meta/llama-3.1-8b-instruct` | `CLOUDFLARE_API_TOKEN` + `CLOUDFLARE_ACCOUNT_ID` (+ `CLOUDFLARE_GATEWAY_ID` اختياري) |
| **Local LLM (Ollama / LM Studio)** | `local` / `ollama` / `lmstudio` | `qwen2.5:7b` | لا شيء (`LOCAL_LLM_BASE` اختياري) |
| **Alibaba Cloud (DashScope CN)** | `alibaba` / `dashscope` | `qwen3.8-flash` | `DASHSCOPE_API_KEY` |
| **Alibaba Cloud (DashScope Intl)** | `alibaba-intl` | `qwen3.8-flash` | `DASHSCOPE_API_KEY` |
| **DeepSeek** | `deepseek` | `deepseek-chat` | `DEEPSEEK_API_KEY` |
| **Zhipu AI (GLM / BigModel)** | `zhipu` / `glm` | `glm-4.7-flash` | `ZHIPU_API_KEY` |
| **Moonshot AI (Kimi)** | `moonshot` / `kimi` | `moonshot-v1-8k` | `MOONSHOT_API_KEY` |
| **Volcano Engine (Doubao / Ark)** | `volcengine` / `doubao` | `doubao-lite-4k` | `ARK_API_KEY` |
| **MiniMax** | `minimax` | `MiniMax-Text-01` | `MINIMAX_API_KEY` |
| **SiliconFlow** | `siliconflow` | `Qwen/Qwen2.5-7B-Instruct` | `SILICONFLOW_API_KEY` |
| **مزود مخصص متوافق مع OpenAI** | `openai-compat` | `SUDD_MODEL` | `SUDD_API_KEY` (+ `SUDD_API_BASE`) |

مثال على Alibaba Cloud:

</div>

```bash
export DASHSCOPE_API_KEY="sk-..."
python3 ~/.claude/skills/sudd/scripts/distill.py --provider alibaba "ช่วยแก้ bug login ให้หน่อย"
```

<div dir="rtl">

> **مفاتيح API:** مرّرها كمتغيرات بيئة. لا يكتبها `sudd` في ملف إعداداته، ويحجب الأسرار في سجله. وإن أردت العمل دون أي مفتاح، استخدم `--provider=agy` أو `--provider=local`.

---

## الوكلاء الفرعيون والمنسّقون

عند تفعيل الـ hook في Claude Code وCodex وQwen CLI يتلقى كل وكيل فرعي قاعدة قصيرة: لا تشغّل sudd مرة أخرى، وقدّم التقرير بإنجليزية موجزة. تصل تقارير الوكلاء إلى الوكيل الرئيسي دون تغيير. جُرّب ذلك فعليًا في Claude Code فقط.

إذا كان المنسّق يشغّل العمال كعمليات منفصلة (`claude -p` و`codex exec` وغيرها) فاضبط `SUDD_SWARM_WORKER=1`، وإلا فقد يُعامَل نص المهمة الذي يحتوي على `in folder` كمهمة ملفات ولا يبدأ العامل:

```bash
D=~/.claude/skills/sudd/scripts/distill.py
python3 $D --swarm < goal.txt > brief.txt
export SUDD_SWARM_WORKER=1
claude -p "$(cat brief.txt) You are worker A." < /dev/null
```

عند التحديث من إصدار أقدم شغّل `/sudd hook on` مرة أخرى وافتح جلسة جديدة. [التفاصيل (بالإنجليزية)](https://github.com/sufarwee/sudd-skill/blob/main/README.md#subagents-and-orchestrators)

## طريقة الاستخدام

### مستويات الضغط (`L1` افتراضي)

| المستوى | الوضع | السلوك |
| :--- | :--- | :--- |
| **`L0`** | **Full Detail** | ترجمة إنجليزية تقنية دقيقة دون حذف أي تفصيل. |
| **`L1`** | **Balanced *(افتراضي)*** | إنجليزية محكمة بضغط خفيف؛ تحتفظ بكل المسارات والأخطاء والحالات الحدّية. |
| **`L2`** | **Key Bullets** | منظمة في 3–5 نقاط إنجليزية موجزة تحفظ كل متطلب. |
| **`L3`** | **Ultra Short** | مقطّرة في 1–3 أسطر شديدة الاختصار (طول الرد يُضبط بشكل منفصل عبر `output_level`). |

### أوامر المحادثة و CLI

</div>

```text
/sudd <prompt>             # تشغيل فوري (يعمل في الوضعين auto و manual)
/sudd L0|L2|L3 <prompt>    # تغيير مستوى الضغط لطلب واحد
/sudd set L0|L1|L2|L3      # ضبط المستوى الافتراضي في ~/.sudd/config.json
/sudd target en|same       # en = ترجمة إلى EN + ضغط (افتراضي) | same = ضغط فقط
/sudd output on|off        # تفعيل/إيقاف إضافة ترجمة المخرجات
/sudd show on|off          # عرض النسخة الإنجليزية من الطلب، للتحقق أو لتعلّم الإنجليزية (معطّل افتراضيًا). Claude Code: يعرضها hook من النموذج الصغير دون تكلفة إضافية. واجهات CLI الأخرى: يطبعها النموذج الرئيسي فتُستهلك رموز OUTPUT إضافية بسعر المخرجات لذلك النموذج (يختلف حسب المزوّد والنموذج)
/sudd trigger list|add|rm  # كلمات التفعيل: list | add <كلمة> | rm <كلمة> (مهام الملفات والويب بلا رموز، انظر Word-trigger)
/sudd output level L0|L1|L2|L3  # ضبط إسهاب الرد بشكل مستقل عن مستوى الإدخال
/sudd output lang <code>   # ضبط اللغة الهدف لترجمة المخرجات (auto|th|zh|ja|ko|...)
/sudd provider <name>      # ضبط مزود الواجهة الخلفية (auto|claude|alibaba|deepseek|zhipu|...)
/sudd auto | manual        # التبديل بين الوضع التلقائي في الخلفية ووضع /sudd فقط
/sudd log                  # السجل الأخير
/sudd stats daily|weekly|monthly  # التوفير حسب اليوم / الأسبوع / الشهر
/sudd status               # الإعدادات: المزوّد، النماذج الخفيفة، شريط الحالة، hook
/sudd usage                # الرموز الموفَّرة اليوم / أمس / الأسبوع / الشهر / آخر 7 أيام
/sudd stats                # النشاط: التتابع، أكثر الأيام نشاطًا
/sudd config               # المستويات، اللغة، ترجمة المخرجات
/sudd tools                # الرموز الموفَّرة حسب الأداة (Claude Code, agy ...)
/sudd stats today|yesterday  # الرموز الموفَّرة اليوم / أمس
/sudd stats 7|14|30         # آخر N يومًا، صف لكل CLI
/sudd                      # قائمة قصيرة بالأوامر
/sudd help all             # قائمة كل الأوامر
/sudd reset 7|14|30       # الاحتفاظ بآخر N يومًا فقط (→ ~/.sudd/backup/)
/sudd reset all           # مسح الكل (→ ~/.sudd/backup/)
/sudd statusline on|off   # إظهار شريط الحالة في Claude Code, agy, Qwen CLI أو إخفاؤه
/sudd hook on|off         # اختزال وإحصاء كل موجّه غير إنجليزي تلقائيًا (Claude Code, Codex, Qwen CLI, agy؛ افتح جلسة جديدة)
raw: <prompt>                  # تجاوز sudd لرسالة واحدة
```

<div dir="rtl">

إحصائيات الطرفية وإضافة ترجمة المخرجات والسجل (`distill.py`):

</div>

```bash
python3 ~/.claude/skills/sudd/scripts/distill.py -s                    # الإجمالي + التفصيل اليومي / الأسبوعي / الشهري
python3 ~/.claude/skills/sudd/scripts/distill.py -s daily              # التفصيل اليومي فقط (أيضاً: weekly, monthly, --json)
python3 ~/.claude/skills/sudd/scripts/distill.py -log                  # السجل الأخير (آخر 10)
python3 ~/.claude/skills/sudd/scripts/distill.py --statusline          # شريط حالة مختصر من سطر واحد (مع توفير اليوم)
python3 ~/.claude/skills/sudd/scripts/distill.py --output on           # تفعيل إضافة ترجمة المخرجات
python3 ~/.claude/skills/sudd/scripts/distill.py --translate-out --lang th "Done. Updated config."
python3 ~/.claude/skills/sudd/scripts/distill.py --dry-run "<prompt>"  # معاينة meta prompt دون استدعاء LLM
python3 ~/.claude/skills/sudd/scripts/distill.py --update              # تحديث المهارات تلقائياً (مع الاحتفاظ بالإعدادات والإحصائيات)
python3 ~/.claude/skills/sudd/scripts/distill.py --update --check      # التحقق من وجود إصدار أحدث
python3 ~/.claude/skills/sudd/scripts/distill.py -h                    # المساعدة
```

| مكان عرض الإحصاءات | CLI |
|---|---|
| شريط الحالة (`--statusline on`) | Claude Code, Antigravity (agy), Qwen CLI |
| السطر الأخير من كل رد أو `/sudd stats` | Codex CLI, Gemini CLI, OpenCode, JCode, أخرى (بلا شريط حالة مخصص) |


<div dir="rtl">

### تطبيقات سطح المكتب والويب

تشغّل هذه التطبيقات التعليمات فقط، لا `distill.py`. لا يوجد أمر `/sudd` في محادثة Gemini أو ChatGPT: اطلب ذلك بعبارة عادية.

- **ChatGPT:** الصق [`APP_PROMPT.md`](https://github.com/sufarwee/sudd-skill/blob/main/APP_PROMPT.md) في Settings → Personalization → Custom Instructions.
- **Gemini (الويب وتطبيق Mac):** في [gemini.google.com](https://gemini.google.com/)، انتقل إلى Customize (أو More) → Skills → Upload، واختر [`SKILL.md`](https://github.com/sufarwee/sudd-skill/blob/main/skills/sudd/SKILL.md). أو الصق `APP_PROMPT.md` في Gem جديد.
- **تطبيق Claude، تبويب Chat:** ارفع `SKILL.md` من [Settings → Capabilities → Skills](https://claude.ai/settings/capabilities)، أو الصق `APP_PROMPT.md` في Project.
- **تطبيق Claude، تبويب Code** (الخطط المدفوعة): يلتقط المهارة المثبتة تلقائياً.

### التحديث وإلغاء التثبيت

يحتفظ التحديث بإعداداتك وإحصائياتك.

| طريقة التثبيت | التحديث | إلغاء التثبيت |
| :--- | :--- | :--- |
| `npx` | `npx --yes sudd-skill@latest` | `npx sudd-skill --uninstall --purge` |
| `uvx` | `uvx --refresh --from sudd-skill sudd-install` | `uvx --from sudd-skill sudd-install --uninstall --purge` |
| `pip` | `pip install -U sudd-skill && sudd-install` | `sudd-install --uninstall --purge && pip uninstall -y sudd-skill` |
| `curl` / `irm` | شغّل أمر التثبيت مرة أخرى | `npx sudd-skill --uninstall --purge` (يتطلب Node.js) |

يمكنك أيضاً التحديث من أي تثبيت بالأمر `python3 ~/.claude/skills/sudd/scripts/distill.py --update` (Claude Code).

دون Node.js، احذف الملفات يدوياً، ثم أزل كتلة `SUDD_AUTO_RULE` من ملف `CLAUDE.md` أو `GEMINI.md` أو `AGENTS.md` أو `QWEN.md` لديك.

تنظيف ملفات المهارة (macOS / Linux):

</div> (+ `~/.sudd`)

```bash
rm -rf ~/.sudd ~/.claude/skills/sudd ~/.gemini/config/skills/sudd ~/.agents/skills/sudd ~/.config/opencode/skills/sudd ~/.codex/skills/sudd ~/.jcode/skills/sudd ~/.qwen/skills/sudd ~/.dsh/skills/sudd ~/.glm/skills/sudd ~/.kimi/skills/sudd ~/.trae/skills/sudd "$HOME/Library/Application Support/DeepSeek Harness/skills/sudd"
```

<div dir="rtl">

تنظيف ملفات المهارة (Windows PowerShell):

</div> (+ `~/.sudd`)

```powershell
Remove-Item -Recurse -Force "$HOME\.sudd","$HOME\.claude\skills\sudd","$HOME\.gemini\config\skills\sudd","$HOME\.agents\skills\sudd","$HOME\.config\opencode\skills\sudd","$HOME\.codex\skills\sudd","$HOME\.jcode\skills\sudd","$HOME\.qwen\skills\sudd","$HOME\.dsh\skills\sudd","$HOME\.glm\skills\sudd","$HOME\.kimi\skills\sudd","$HOME\.trae\skills\sudd","$env:APPDATA\DeepSeek Harness\skills\sudd" -ErrorAction SilentlyContinue
```

<div dir="rtl">

---

**المؤلف والمشرف:** Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com

</div>

## Word-trigger: مهام بلا رموز

أضف كلمة تفعيل (الافتراضي `in folder` أو `ในโฟลเดอร์`) إلى طلبك فتُنفَّذ مهام الملفات والويب بشيفرة Python عادية دون استدعاء النموذج الرئيسي (صفر رموز ولا يمس ذاكرة الـ prompt cache). ما لا تعرفه الشيفرة يذهب إلى أصغر نموذج بصلاحية قراءة فقط. أمثلة: `find class LoginForm in folder`, `zip src in folder`. الإدارة: `/sudd trigger list|add|rm`. الجدول الكامل: [README.md](README.md#word-trigger-file-and-web-dev-chores-that-cost-no-tokens)
### كلمات التفعيل الافتراضية والتحذيرات والحدود

`/sudd trigger list` يعرض كل كلمات التفعيل. الافتراضي: `in folder` و`ในโฟลเดอร์` وكلمات git: `commit เลย` و`push เลย` و`commit push เลย` (الطلب كاملًا: commit للملفات المرحّلة / commit ثم push؛ لا يرحّل ملفات نيابةً عنك).

- **لا تبدأ بـ `/`.** يقرأ Claude Code ‏`/...` كأمر خاص به، لذا `/push เลย` لا يعمل. المسموح فقط `/sudd ...`.
- المسافات في كلمات git لا تهم (`push เลย` و`pushเลย`)، وتُتجاهل المحارف عديمة العرض.
- يجب أن يطابق الطلب كاملًا: `push เลยนะ` ليس كلمة تفعيل، فيذهب إلى النموذج ويستهلك رموزًا.
- لا تضف كلمة تفعيل مطابقة لكلمة مهمة (`zip` و`unzip` و`mkdir` و`move` و`git status`): يحذف sudd كلمات التفعيل قبل المطابقة فتتعطل تلك المهمة.
- القائمة التي تضعها بنفسك تستبدل الافتراضية بالكامل؛ أضف بـ `/sudd trigger add "<كلمة>"`.

جديد: `move demo to demo2 in folder` / `ย้าย demo ไป demo2 ในโฟลเดอร์` يعيد التسمية داخل المجلد الحالي فقط ولا يكتب فوق شيء أبدًا.

غير ممكن بصفر رموز: الحذف، الكتابة فوق الملفات، commit برسالة خاصة (`/sudd commit <msg>`)، `git worktree`، إنشاء/حذف فرع، `stash` و`reset` و`rebase`، وكل ما ليس في الجداول. اكتب الطلب عاديًا (يستهلك رموزًا) أو نفّذه في الطرفية بـ `!<أمر>`.

<!-- sudd-v1.17-sync -->
### كيفية إضافة word trigger جديد أو إنشاؤه

**أ. إضافة كلمة trigger (بلا كود، دقيقة واحدة)**

1. اختر عبارة قصيرة ليست كلمة chore (ليست `zip` ولا `unzip` ولا `mkdir` ولا `move` ولا `git status`). مثال: `in project`
2. نفّذ `/sudd trigger add "in project"` (في Claude Code يعمل بـ 0 توكن، و`/sudd wordtrigger add ...` يعمل أيضاً)
3. تحقق: `/sudd trigger list` يعرض كل الكلمات وكلمات git وكل chore
4. استخدمها في جملة: `list todo in project`
5. احذفها متى شئت: `/sudd trigger rm "in project"`

تعمل من الأمر التالي مباشرة: بلا إعادة تشغيل ولا إعادة تثبيت. تُحفظ القائمة في `~/.sudd/config.json` ويحتفظ بها `/sudd update`.

كلمة trigger تحوّل الأمر إلى المسار المحلي فقط. ما يمكن تنفيذه تحدده الـ chores. لتعليم sudd مهمة جديدة أنشئ chore (ب).

**ب. إنشاء chore جديد (كود، للمطورين)**

1. افتح `skills/sudd/scripts/distill.py` واكتب دالة `fn(m, text, cwd) -> str` (على غرار `_mkdir` أو `_mv`)
2. أضف سطراً `(regex, fn)` إلى `CHORES`. أول تطابق يفوز، فضع القواعد المحددة قبل العامة. سمِّ المطلوب `(?P<n>...)`
3. حافظ على الأمان: داخل `cwd` فقط (`_is_within`)، لا حذف ولا استبدال، حدّد طول المخرجات، وأعد `None` عند الشك
4. أضف الأمر والسطر المتوقع إلى `test_web_dev_chores` في `tests/test_plugin_hook.py` ثم شغّل `python3 -m unittest discover -s tests`
5. انسخ السكربتات إلى `~/.claude/skills/sudd/scripts/`. يعمل من الأمر التالي بلا إعادة تشغيل: الـ hook يبدأ عملية جديدة لكل أمر

```python
def _hello(m, text, cwd):
    return f"hello {m.group('n')}"

# in CHORES, before the general rules:
(r"(?:^|\s)hello\s+(?P<n>\w+)", _hello),
```

## تطبيقات سطح المكتب والويب (v1.17.0)

- **أوامر Git بلا توكن (خطاف Claude Code 100% فقط):** `/sudd push` (أو `git push` مطابق تماماً) و `/sudd commit <msg>` (للملفات المُضافة بـ `git add` فقط). لا تعمل في `agy` أو تطبيقات سطح المكتب.
- **تطبيقات سطح المكتب (Local MCP — جزئي):** لا يوجد pre-submit hook، لذلك يدخل النص الأصلي للنموذج الرئيسي أولاً. MCP مخصّص للأدوات والإحصاءات فقط.
- **التوفير الحقيقي لتوكن الإدخال (خطط مجانية):** استخدم **macOS Hotkey (`hotkey/`, `⌥⇧S`)** لأي تطبيق أو موقع، أو **إضافة المتصفح (`extension/`: Chrome، Brave، Edge، Arc، Vivaldi، Opera، Firefox)** — تفعيل Developer mode ثم Load unpacked لمجلد `extension/` — للمواقع المدعومة فقط: `claude.ai`، `chatgpt.com`، `gemini.google.com`، `meta.ai`، `chat.qwen.ai`، `chat.deepseek.com`، `kimi.com`، `manus.im`. Firefox والتنزيلات: [الدليل (EN)](https://sufarwee.github.io/sudd-skill/web-guide.html#extension).
- **المواقع/التطبيقات الأخرى (Qwen، DeepSeek، إلخ):** وضع التعليمات فقط عبر `APP_PROMPT.md` (بلا سكربت محلي أو إحصاءات `~/.sudd/`).

<p align="center">
  <a href="https://scanqr.public-a-cloud1p.ascendmoney.io/?code=00020101021129390016A00000067701011103151400008280904485802TH530376463042D9E"><img src="https://img.shields.io/badge/%E2%98%95-Buy%20me%20a%20coffee-ff9d2e?style=for-the-badge&labelColor=0b0b0c" height="34" alt="Buy me a coffee"></a><br><br>
  <img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/web-suddskill/assets/promptpay-qr.png" width="260" alt="PromptPay QR · Sufarwee Dunyamat"><br>
  <sub>Scan with PromptPay (Thai banking apps), or tap the button for TrueMoney · Sufarwee Dunyamat</sub>
</p>
