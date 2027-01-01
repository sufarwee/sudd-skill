# README.tech.md — คู่มือสถาปัตยกรรมและการทำงานทางเทคนิค (สำหรับผู้ดูแลโปรเจกต์)

> เอกสารนี้แยกจาก `README.md` / `README.th.md` (สำหรับผู้ใช้ทั่วไป) เพื่ออธิบายกลไกภายใน กฎความปลอดภัย และจุดแก้ไขโค้ดของ **sudd**

สำหรับแผนภาพการไหลของ hook ภาษาอังกฤษดูเพิ่มได้ที่ [readflows.md](readflows.md)

---

## 1. โครงสร้างไฟล์หลัก

| ไฟล์ | หน้าที่ |
|---|---|
| `skills/sudd/scripts/distill.py` | Core engine (stdlib only): distill, lite-model providers, stats/history, status screens, local chores, `--commit`, `--review`, `--compress`, `--hook`, `--statusline` |
| `skills/sudd/scripts/prompt_hook.py` | Router สำหรับ `UserPromptSubmit` hook (Claude Code): ตัดสินใจว่าจะ `block` (0 token), ส่ง `additionalContext`, หรือเรียก `distill.py` |
| `skills/sudd/SKILL.md` | คำสั่ง/กฎสำหรับ CLI ที่ไม่มี hook (พยายามทำให้สั้นเพื่อลด context token) |
| `skills/sudd/scripts/sudd_bridge.py` | ตัวเชื่อมของ browser extension ที่ `127.0.0.1:8765`: `POST /distill`, `POST /stats` (ตัวเลขเท่านั้น), `GET /health` รับเฉพาะ `chrome-extension://`, `moz-extension://` และโปรแกรมในเครื่อง เว็บเรียกไม่ได้ `--autostart on\|off` ให้เปิดเองตอนเข้าเครื่อง (LaunchAgent, Startup folder หรือ XDG autostart) ตัวติดตั้งใช้ `--browser` |
| `extension/` | Browser extension (EN/TH) แพ็กเป็น Chrome, Edge, Firefox ด้วย `extension/build.sh` |
| `skills/sudd/config.json` | ค่าเริ่มต้นของ config (ถูกคัดลอกไป `~/.sudd/config.json` ตอนติดตั้ง) |
| `~/.sudd/{config.json,stats.json,history.jsonl}` | State กลางที่ทุก CLI, extension และ hotkey ใช้ร่วมกัน แยกแถวตามแหล่งที่มา |
| `~/.sudd/backup/` | ข้อมูลที่ย้ายออกโดย `--reset 7\|14\|30\|all` (`--reset` เฉยๆ ไม่ล้าง แค่แสดงตัวเลือก) |

---

## 2. การทำงานของ Hook Router (`prompt_hook.py`)

ลำดับการตัดสินใจเมื่อผู้ใช้กด Enter:
1. ถ้า `SUDD_SUBPROCESS=1`, prompt ว่าง, หรือขึ้นต้นด้วย `raw:` → `exit 0` (ไม่แตะต้อง)
2. ถ้าตรง `/sudd status|usage|stats|tools|config|help|log|reset` (`stats 7|14|30`, `reset 7|14|30|all`) → เรียก `distill.py` แล้วตอบ `{"decision": "block", "reason": ...}` (**0 main-model token**)
3. ถ้าพบ `word_triggers` → เรียก `distill.py --word-trigger` (ลอง `local_chore()` ก่อน ถ้าไม่ตรงค่อยตกไป lite model) → `decision: block`
   - `local_chore()` ตรวจคำ git ทั้งบรรทัดก่อน (`commit เลย`, `push เลย`, `commit push เลย`: วรรคไม่มีผล ตัด zero-width ทิ้ง ไม่ stage ให้) แล้วจึงลบคำ trigger ออกและจับคู่ `CHORES` (ตัวแรกที่ตรงชนะ รวมงาน `move A to B` ที่ล็อกในโฟลเดอร์ปัจจุบัน ไม่ทับของเดิม)
   - ข้อควรระวัง: ห้ามตั้งคำ trigger ซ้ำกับคำของงาน (เช่น `zip`) เพราะถูกลบก่อนจับคู่ และห้ามขึ้นต้น prompt ด้วย `/`
   - หมายเหตุ: คำ git ภาษาไทยทั้งบรรทัด (`commit เลย`, `push เลย`, `commit push เลย`) ถูกจับใน `prompt_hook.py` แล้ว จึงเป็น 0 token บน CLI ที่มี hook
4. ถ้า `prompt.isascii()`:
   - ถ้า `latin_detect: true` และเข้าข่ายภาษาสคริปต์ละติน → ส่งต่อไป `distill.py`
   - นอกนั้น ถ้า `en_output_directive: true` และ `output_level` เป็น `L2` หรือ `L3` → ส่ง `hookSpecificOutput.additionalContext` **ข้อความคงที่** (ไม่ทำให้ Prompt Cache หลุด)
5. ถ้าเป็น Non-English:
   - เช็ค `min_chars` (ไม่ได้ตั้ง = 200): ถ้าสั้นกว่า ส่งแค่กฎตอบสั้น ไม่เรียก lite model ไม่แนบฉบับอังกฤษ
   - เรียก `distill.py` (พร้อม `SUDD_HOOK=1`) → คืน `additionalContext` (และ `systemMessage` ถ้า `show_distilled: true`)

---

## 3. รายละเอียดฟีเจอร์เพิ่มประสิทธิภาพ 5 ข้อ (2026-12-19)

### 3.1 Anti-drift `OUTPUT_LEVEL_DIRECTIVES`
- อยู่ใน `skills/sudd/scripts/distill.py` (`OUTPUT_LEVEL_DIRECTIVES`)
- `L1` (default) ยังเป็นสไตล์สุภาพ/อ่านง่ายสำหรับมือใหม่
- `L2` / `L3` บังคับตัด greeting, sign-off, hedging, question recap และระบุข้อยกเว้นชัดเจนให้คง **security warnings, breaking changes, exact error text, edge cases**

### 3.2 English / ASCII Output Directive (`en_output_directive`)
- อยู่ใน `skills/sudd/scripts/prompt_hook.py` (`EN_OUTPUT_DIRECTIVES`)
- ใช้ข้อความคงที่ต่อระดับ (`L2`/`L3`) เท่านั้น เพื่อรักษา Prompt Cache prefix
- เปิด/ปิดได้ด้วย `distill.py --en-output on|off` (ค่าเริ่มต้น `true`, ทำงานเฉพาะ `L2`/`L3`)

### 3.3 Dev-Workflow Sub-commands (ไม่ทำให้ `SKILL.md` บวม)
- `--commit [--dry-run]`: อ่าน `git diff --staged` (หรือ stdin) → ขอ Conventional Commit 1 บรรทัด (max 72 chars)
- `--review [--dry-run]`: อ่าน `git diff` (หรือ stdin) → บังคับรูปแบบ `file:line [high|med|low] issue -> fix`
- `--compress <file> [--apply] [--dry-run]`:
  - **Dry-run เป็นค่าเริ่มต้น** แสดง unified diff และ % token ที่ลดได้
  - มี `_compress_safety_check()` ตรวจจำนวน code fence (` ``` `) และ anchor/path ในบรรทัดที่มี `NEVER` / `DO NOT` / `MUST NOT` / `STRICT`
  - เขียนไฟล์จริงเฉพาะเมื่อระบุ `--apply` และสร้าง `<file>.bak-sudd` เสมอ

### 3.4 Smart Skip / Cost-Guard & Opt-in Latin Detection
- `min_chars` (ไม่ได้ตั้ง = `200` เฉพาะใน CLI hook, `0` = แปลทุกข้อความ): ตั้งค่าผ่าน `distill.py --min-chars <n>` เพื่อข้าม prompt ที่สั้นเกินไปจนไม่คุ้มค่าเรียก lite model
- `latin_detect` (default `false`): **Opt-in** เท่านั้น เพื่อกัน false positive กับ prompt โค้ดภาษาอังกฤษ (`de`, `fr`, `es`, `pt`, `id`, `ms`, `vi`) ตั้งค่าผ่าน `distill.py --latin-detect on|off`

### 3.5 Safe Read-Only Zero-Token `CHORES`
- เพิ่ม `_git_status`, `_git_log`, `_git_branch` ผ่าน `_run_readonly_git()`
- ใช้ `subprocess.run(["git"] + args, ...)` (`shell=False`, `timeout=5`, ไม่รับข้อความผู้ใช้ต่อเข้า arguments)
- ใช้ trigger phrase เฉพาะเจาะจงเพื่อลดโอกาส false block

---

## 4. Config Keys & Provider Routing (`~/.sudd/config.json`)

| Key | Default | คำสั่งตั้งค่า / หมายเหตุ |
|---|---|---|
| `en_output_directive` | `true` | `distill.py --en-output on\|off` |
| `min_chars` | ไม่ได้ตั้ง (hook ใช้ `200`) | `distill.py --min-chars <n>` |
| `latin_detect` | `false` | `distill.py --latin-detect on\|off` |
| `openrouter_translate_model` | `"auto"` | เช็ค `GET /auth/key` (cache SHA-256 10 นาทีใน `~/.sudd/openrouter_tier.json`) → free tier ใช้ `openrouter/free`, paid tier ใช้ `openrouter_paid_model` (`google/gemini-2.5-flash-lite`), fallback `openrouter/free` เมื่อเจอ HTTP 402 |
| `dsh_translate_model` | `"deepseek-chat"` | `dsh` / `dsh-cli` เรียก `dsh --profile headless <prompt>` (fallback อัตโนมัติไป `DEEPSEEK_API_KEY` ที่ `api.deepseek.com/v1` หากไม่มี binary หรือรันไม่ผ่าน) |
| `claude_translate_model` | `"haiku"` | เมื่อมี `ANTHROPIC_BASE_URL` และ `ANTHROPIC_DEFAULT_HAIKU_MODEL` (เช่น โปรไฟล์ Alibaba Cloud) จะส่ง `ANTHROPIC_DEFAULT_HAIKU_MODEL` แทน `"haiku"` เพื่อไม่ให้พัง `/model opusplan` และ Prompt Cache |

*(หมายเหตุ: Gemini CLI ปิดให้บริการแล้ว; Kimi CLI รองรับ custom `[status_line]` ใน `tui.toml`)*

---

## 5. การรัน Test

```bash
python3 -m unittest discover -s tests -v
```
