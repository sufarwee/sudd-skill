<!--
Sufarwee Dunyamat (SufarweeDeDev) — Full Stack & AI Developer · SEO Specialist — https://github.com/sufarwee — sufarwee@gmail.com
-->
# sudd Thai output benchmark

Status: **early, small, single run.** Do not quote these numbers as a general claim. Date: 2026-12-09. sudd 1.14.0.

Question: when the user writes Thai, is it cheaper to (A) have the primary model answer in English and translate the answer back to Thai with a small model, or (B) send the distilled English prompt with "answer in Thai"?

## Modes

| Mode | Pipeline |
|---|---|
| M0 | Raw Thai prompt, Thai answer. No sudd (baseline). |
| M1 (B) | sudd distills to English, prompt says "Respond strictly in Thai". This is the default (`output_translate: false`). |
| M2 (A) | Distilled English prompt, English answer (M2a), then haiku translates it to Thai (M2b). This is `output_translate: true`. |

## Prompts (5, Thai)

1. อธิบายความแตกต่างระหว่าง npm กับ pip ให้คนเพิ่งเริ่มเขียนโปรแกรมเข้าใจ
2. เว็บของผมโหลดช้า มีวิธีตรวจหาสาเหตุอะไรบ้าง ไล่เป็นขั้นตอนให้หน่อย
3. เขียนฟังก์ชัน Python ตรวจว่าตัวเลขเป็นเลขคู่หรือไม่ พร้อมอธิบายสั้นๆ
4. ควรตั้งชื่อ branch ใน git อย่างไรให้ทีมอ่านง่าย ขอตัวอย่างหลายแบบ
5. ช่วยสรุปข้อดีข้อเสียของการใช้ Docker กับการรันตรงบนเครื่อง สำหรับโปรเจกต์เล็ก

## Summary (output tokens of the primary model, M2a = English answer vs M1 = Thai answer)

| Platform / primary model | Prompts | M1 Thai answer | M2a English answer | English answer saves | Translation step (lite model output) | Net cost change |
|---|---|---|---|---|---|---|
| Claude Code, haiku | 5 | 10,565 | 5,705 | 46% | 20,083 (haiku) | costs more (about +140%, an increase) |
| Claude Code, Opus | 5 | 6,215 | 4,151 | 33% | 20,083 (haiku) | about 8% cheaper (USD, may be noise) |
| agy, Gemini 4 Carbon Medium | 5 | 5,514 | 4,217 | 24% | 4,351 (Hydrogen Low) | not priced (quota) |
| agy, Gemini 4 Carbon High | 2 | 4,185 | 2,080 | 50% | 856 (Hydrogen Low) | not priced (quota) |
| Claude Code, Fable | 2 | 1,572 | 1,108 | 30% | 3,833 (haiku) | USD cost lower, but unreliable (see below) |
| Alibaba Cloud (Qwen) | - | not run | not run | - | - | - |

Pattern: English answers always used fewer primary output tokens. Whether the translation step pays off depends on how much cheaper the lite model is than the primary. Cheap primary (haiku): no. Opus: slightly. Fable: probably, but only 2 prompts and the cost numbers are confounded by cache writes.

## Results by platform

### Claude Code CLI (`claude -p`), primary model Opus, lite model haiku

Output tokens of the primary model, per prompt (one run each):

| # | Prompt | M0 | M1 | M2a |
|---|---|---|---|---|
| 1 | อธิบายความแตกต่างระหว่าง npm กับ pip ให้คนเพิ่งเริ่มเขียนโปรแกรมเข้าใจ | 1,406 | 1,154 | 791 |
| 2 | เว็บของผมโหลดช้า มีวิธีตรวจหาสาเหตุอะไรบ้าง ไล่เป็นขั้นตอนให้หน่อย | 1,693 | 1,951 | 1,308 |
| 3 | เขียนฟังก์ชัน Python ตรวจว่าตัวเลขเป็นเลขคู่หรือไม่ พร้อมอธิบายสั้นๆ | 649 | 518 | 242 |
| 4 | ควรตั้งชื่อ branch ใน git อย่างไรให้ทีมอ่านง่าย ขอตัวอย่างหลายแบบ | 1,703 | 1,200 | 816 |
| 5 | ช่วยสรุปข้อดีข้อเสียของการใช้ Docker กับการรันตรงบนเครื่อง สำหรับโปรเจกต์เล็ก | 1,224 | 1,392 | 994 |
| | **Total** | **6,675** | **6,215** | **4,151** |

Total cost reported by the CLI (USD, includes ~7.8k input overhead per call and cache writes):

| Pipeline | Cost |
|---|---|
| M0 raw Thai, Opus | 0.428 |
| M1: distill (haiku 0.008) + Opus Thai answer | 0.301 |
| M2: distill (0.008) + Opus English answer + haiku translation (0.016) | 0.276 |

Reading: an English answer used about 33% fewer Opus output tokens than a Thai answer (4,151 vs 6,215). After paying for the translation step the net saving versus M1 is about 8% ($0.026 per 5 prompts, about 0.5 US cent per message). That is small and may be within noise.

### Claude Code CLI, primary model haiku (all steps haiku)

| Mode | Output tokens | Cost (USD) |
|---|---|---|
| M0 | 8,605 | 0.0086 |
| M1 | 10,565 | 0.0096 |
| M2a | 5,705 | 0.0072 |
| M2b (translation) | 20,083 | 0.0161 |
| distill step | 3,893 | 0.0080 |

Reading: an English answer used about 46% fewer output tokens than a Thai answer. The translation step cost more than it saved, and the distill step also cost more than the few tokens it removed from the prompt. With a cheap primary model sudd does not save money.

### Antigravity (agy 1.5.27), primary Gemini 4 Carbon (Medium), lite Gemini 4 Hydrogen (Low)

Output tokens per call, with thinking tokens in brackets (agy reports them separately; output includes thinking). One run each, `agy -p ... --output-format json`.

| # | M0 | M1 | M2a | M2b (lite translation) |
|---|---|---|---|---|
| 1 | 1,014 (332) | 985 (131) | 675 (56) | 895 (103) |
| 2 | 2,586 (1,380) | 1,844 (627) | 1,872 (463) | 1,871 (41) |
| 3 | 300 (149) | 340 (158) | 224 (105) | 165 (29) |
| 4 | 1,209 (155) | 1,469 (777) | 784 (348) | 598 (63) |
| 5 | 944 (174) | 876 (187) | 662 (83) | 822 (39) |
| | **6,053 (2,190)** | **5,514 (1,880)** | **4,217 (1,055)** | **4,351 (275)** |

Visible answer only (output minus thinking): M0 3,863, M1 3,634, M2a 3,162, M2b 4,076.

Reading:
- English answer (M2a) used about 24% fewer primary output tokens than the Thai-answer pipeline (4,217 vs 5,514). About 13% fewer visible tokens; the rest is less thinking (1,055 vs 1,880), which is noisy.
- The translation step added 4,351 output tokens on the lite model. For the translate pipeline to be cheaper, the lite model's price per output token must be below about 30% of the primary's (4,217 p + 4,351 q < 5,514 p, so q/p < 0.30). agy bills by quota, not dollars, so this was not converted to cost.
- M1 vs M0 (distilled prompt, Thai answer vs raw Thai): 9% fewer output tokens, within noise.
- Quota used: Gemini weekly limit went from 72% to 68% for 20 calls plus one probe.

Setup notes: the English prompts were reused from the haiku run (`claude-haiku.raw.json`), not re-distilled by agy. M0 prompts were prefixed with `raw:` so the installed sudd rule in `~/.gemini/GEMINI.md` would not run on them. The M1/M2a/M2b prompts are English, so the rule did not trigger. Script: `run_agy.py`, raw data: `agy-carbon.raw.json`. The short Carbon High and Fable runs: `run_short.py`, `short-carbon-high-fable.raw.json`.

### Antigravity (agy), Gemini 4 Carbon (High), 2 short prompts (3 and 4 above)

| Prompt | M1 output (thinking) | M2a output (thinking) | M2b translation, Hydrogen Low |
|---|---|---|---|
| 3 even-number function | 1,121 (933) | 568 (447) | 175 (38) |
| 4 git branch names | 3,064 (2,045) | 1,512 (990) | 681 (39) |
| **Total** | **4,185 (2,978)** | **2,080 (1,437)** | **856 (77)** |

Reading: an English answer used about 50% fewer output tokens, mostly less thinking. Two prompts only; thinking varies a lot between runs. Weekly Gemini quota stayed at 68% (no visible change).

### Claude Code, Fable (`--model fable`), 2 short prompts (3 and 4 above), lite model haiku

| Prompt | M1 output | M1 cost USD | M2a output | M2a cost USD | M2b output (haiku) | M2b cost USD |
|---|---|---|---|---|---|---|
| 3 even-number function | 269 | 0.191 | 371 | 0.142 | 1,103 | 0.0015 |
| 4 git branch names | 1,303 | 0.232 | 737 | 0.098 | 2,730 | 0.0024 |
| **Total** | **1,572** | **0.423** | **1,108** | **0.240** | **3,833** | **0.0038** |

Reading: the English answer used about 30% fewer output tokens. The translation by haiku cost almost nothing next to Fable ($0.0038 for both). The reported USD cost fell from 0.423 to 0.244 including translation (about 42% lower), **but treat that as unreliable**: each call includes ~7.8k tokens of input overhead and prompt-cache writes, and the first call to write the cache pays more. Prompt 3's English call produced more tokens yet cost less, which shows the cost differences are not only from output. Only 2 prompts, one run each.

### Alibaba Cloud (Qwen / DashScope)

Not run yet. TODO: same 5 prompts, Qwen primary, `qwen-turbo` / `qwen3.8-flash` as lite model.

## Limits (read before using these numbers)

- 5 prompts, one run each. Variance is high: single prompts differ by 2x between runs of similar modes.
- Output token counts probably include hidden reasoning tokens of the model, not only the visible answer. Not verified. The translation and distill steps used far more tokens than their visible text length suggests.
- Costs include fixed input overhead (~7.8k tokens per `claude -p` call) and prompt-cache writes; the first call in a run is not comparable to later ones.
- Token savings on the prompt side are small (about 20 to 60 estimated tokens per message). The status bar token counts are estimates from character counts, not a real tokenizer.
- The translation step adds one extra model call (latency) and can change the meaning of code or file names.
- Thinking tokens vary a lot between runs of the same prompt (for example 29 to 777 in agy), so single-run totals move by tens of percent.
- Fable and Carbon High were tested on only 2 short prompts each (one run). Treat them as a first look, not a measurement.
- Prompts are short chat questions, not agentic coding sessions with long cached context.

## Reproduce

`bench/thai-output/run.py` (haiku run, writes `res.json`) and `run_opus.py` (reads `res.json` for the distilled prompts, writes `opus.json`). The `*.raw.json` files here are copies of those two outputs. Needs the `claude` CLI logged in and sudd installed at `~/.claude/skills/sudd`. Raw per-call data: `claude-haiku.raw.json`, `claude-opus.raw.json`. The scripts leave `~/.sudd` stats untouched (they use `--dry-run` for the meta prompt).

## Adding a platform

Copy a section under "Results by platform", keep the same 5 prompts and the same three modes, and fill in tokens and cost from that platform's own usage output.
