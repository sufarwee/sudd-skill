<p align="center">
  <a href="https://sufarwee.github.io/sudd-skill/th/">
    <img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/web-suddskill/assets/logo/mark-stack.svg" width="96" height="96" alt="โลโก้ sudd">
  </a>
</p>
<h1 align="center">sudd (<code>/sudd</code>)</h1>
<p align="center">
  <a href="https://sufarwee.github.io/sudd-skill/th/"><img src="https://img.shields.io/badge/Website-ภาษาไทย-ffc61a?style=for-the-badge&labelColor=0b0b0c" height="30" alt="เว็บไซต์ภาษาไทย"></a>
  <a href="https://sufarwee.github.io/sudd-skill/"><img src="https://img.shields.io/badge/Website-English-232328?style=for-the-badge&labelColor=0b0b0c" height="30" alt="Website English"></a>
  <a href="https://scanqr.public-a-cloud1p.ascendmoney.io/?code=00020101021129390016A00000067701011103151400008280904485802TH530376463042D9E"><img src="https://img.shields.io/badge/%E2%98%95-%E0%B9%80%E0%B8%A5%E0%B8%B5%E0%B9%89%E0%B8%A2%E0%B8%87%E0%B8%81%E0%B8%B2%E0%B9%81%E0%B8%9F-ff9d2e?style=for-the-badge&labelColor=0b0b0c" height="30" alt="เลี้ยงกาแฟ"></a>
</p>

[![Packaging & Installer Check](https://github.com/sufarwee/sudd-skill/actions/workflows/check.yml/badge.svg)](https://github.com/sufarwee/sudd-skill/actions/workflows/check.yml)
[![npm version](https://img.shields.io/npm/v/sudd-skill.svg)](https://www.npmjs.com/package/sudd-skill)
[![npm downloads](https://img.shields.io/npm/dm/sudd-skill.svg)](https://www.npmjs.com/package/sudd-skill)
[![PyPI version](https://img.shields.io/pypi/v/sudd-skill.svg)](https://pypi.org/project/sudd-skill/)
[![PyPI downloads](https://img.shields.io/pypi/dm/sudd-skill.svg)](https://pypi.org/project/sudd-skill/)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](https://github.com/sufarwee/sudd-skill/blob/main/LICENSE)

<sub>**ภาษา:** [EN](https://github.com/sufarwee/sudd-skill/blob/main/README.md) | **ไทย** | [中文](https://github.com/sufarwee/sudd-skill/blob/main/README.zh-CN.md) | [日本語](https://github.com/sufarwee/sudd-skill/blob/main/README.ja.md) | [한국어](https://github.com/sufarwee/sudd-skill/blob/main/README.ko.md) | [العربية](https://github.com/sufarwee/sudd-skill/blob/main/README.ar.md) | [Melayu](https://github.com/sufarwee/sudd-skill/blob/main/README.ms.md) | [Indonesia](https://github.com/sufarwee/sudd-skill/blob/main/README.id.md) | [Tiếng Việt](https://github.com/sufarwee/sudd-skill/blob/main/README.vi.md) | [Русский](https://github.com/sufarwee/sudd-skill/blob/main/README.ru.md) | [Deutsch](https://github.com/sufarwee/sudd-skill/blob/main/README.de.md) | [Français](https://github.com/sufarwee/sudd-skill/blob/main/README.fr.md) | [Italiano](https://github.com/sufarwee/sudd-skill/blob/main/README.it.md) | [Español](https://github.com/sufarwee/sudd-skill/blob/main/README.es.md)</sub>

> **พิมพ์ prompt ด้วยภาษาของคุณเอง โมเดลหลักได้รับสเปกภาษาอังกฤษแบบสั้น**

`sudd` ใช้โมเดลเล็กทำงานอยู่ด้านข้าง เพื่อแปลง prompt ภาษาไทย จีน ญี่ปุ่น อาหรับ รัสเซีย หรือภาษาอังกฤษที่เยิ่นเย้อ ให้เป็นสเปกเชิงเทคนิคที่มีโครงสร้าง

- **ตัดคำฟุ่มเฟือย:** คำทักทาย คำสุภาพ และคำซ้ำถูกตัดออก (ตั้งแต่ระดับ `L1` ขึ้นไป) ส่วนความต้องการ พาธไฟล์ และรายละเอียด error ยังอยู่ครบ
- **คุม token ได้:** ตั้งระดับข้อความขาเข้าและคำตอบแยกกัน prompt ที่สั้นมากอาจยาวขึ้น *ในโหมด auto ของแชต โมเดลหลักยังได้รับข้อความต้นฉบับของคุณและโหลด skill ด้วย*
- **ไม่สลับโมเดล:** ไม่รัน `/model` เลย prompt cache ของคุณจึงยังอยู่
- **ใช้งานได้กับ:** Claude Code, Antigravity (`agy`), Gemini CLI, OpenCode, Codex, JCode, Qwen, DeepSeek Harness (Mac/Windows), GLM, Kimi และ Trae

**ผู้พัฒนา:** Sufarwee Dunyamat (SufarweeDeDev) — Full Stack & AI Developer · SEO Specialist — https://github.com/sufarwee — sufarwee@gmail.com  
**Repo:** https://github.com/sufarwee/sudd-skill • **สัญญาอนุญาต:** Apache-2.0

---

## ติดตั้งด่วน

<p align="center"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/install-npx.gif" alt="Installing sudd with npx sudd-skill" width="720"><br>
<sub><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/install-npx.webm">Full video (WebM)</a></sub></p>

<img src="https://img.shields.io/badge/1-NPX%20(Node.js)-15803D?style=for-the-badge&labelColor=0F172A" height="32" alt="1. NPX (Node.js)" />

```bash
npx sudd-skill
```

*วาง → Enter → `y` → `1` → `1` → เสร็จ*

<img src="https://img.shields.io/badge/2-CURL%20%2F%20PS1-0F766E?style=for-the-badge&labelColor=0F172A" height="32" alt="2. CURL / PowerShell" />

**macOS / Linux:**
```bash
curl -fsSL https://raw.githubusercontent.com/sufarwee/sudd-skill/main/install.sh | bash
```

**Windows (PowerShell):**
```powershell
irm https://raw.githubusercontent.com/sufarwee/sudd-skill/main/install.ps1 | iex
```

*วาง → Enter → `1` → `1` → เสร็จ*

<img src="https://img.shields.io/badge/3-UVX%20(Python)-1D4ED8?style=for-the-badge&labelColor=0F172A" height="32" alt="3. UVX (Python)" />

```bash
uvx --from sudd-skill sudd-install
```

*วาง → Enter → `1` → `1` → เสร็จ*

<img src="https://img.shields.io/badge/4-PIP%20(Python)-6D28D9?style=for-the-badge&labelColor=0F172A" height="32" alt="4. PIP (Python)" />

```bash
pip install sudd-skill && sudd-install
```

*วาง → Enter → `1` → `1` → เสร็จ*

### ตัวเลือกการติดตั้ง
```bash
npx sudd-skill --manual                                            # ทำงานเฉพาะเมื่อพิมพ์ /sudd
npx sudd-skill --output-translate                                  # Add-on: เปิดการแปลคำตอบแบบกำหนดเอง
npx sudd-skill --provider=agy                                      # Add-on: Gemini 4 Hydrogen (agy CLI)
npx sudd-skill --installed-only                                    # ติดตั้งเฉพาะ CLI/แอปที่ตรวจพบ
npx sudd-skill --doctor                                            # ตรวจการติดตั้ง สิทธิ์ไฟล์ และการชนกัน
npx sudd-skill --uninstall [--purge]                               # ถอน skill และกฎ auto อย่างสะอาด
npx sudd-skill --only=claude,agy,gemini,opencode,jcode,qwen,dsh,glm,kimi  # เฉพาะ CLI ที่ระบุ
```

---

## ฟีเจอร์ทั้งหมดในตารางเดียว

| ฟีเจอร์ | วิธีใช้ | ใช้ได้ที่ไหน | ผลที่ได้ |
|---|---|---|---|
| งานไฟล์และ git โดยไม่เรียกโมเดลหลัก | `หาไฟล์ README ในโฟลเดอร์`, `/sudd commit <ข้อความ>`, `push เลย` | Claude Code, agy, Qwen CLI และ Codex หลังกด trust hook ใน `/hooks` | 0 โทเค็นของโมเดลหลัก |
| คำตอบสั้นลง | `/sudd output level L0` ถึง `L3` | ทุก CLI ที่เปิด hook | ความยาวคำตอบในการทดสอบเล็กๆ: agy −47%, Qwen −54%, Claude Code ไม่ต่าง ส่วน Codex ยังไม่ได้วัดตอน hook ทำงาน |
| แปลงข้อความเป็นอังกฤษสั้น | อัตโนมัติเมื่อเปิด hook | Claude Code, agy, Qwen CLI, Codex (หลังกด trust) | แนบเฉพาะข้อความตั้งแต่ 200 ตัวอักษร ที่สั้นกว่านั้นได้แค่กฎตอบสั้น ต้นฉบับยังถูกส่งไปด้วย input จึงเพิ่มขึ้น (สูงสุด 1.3% ในการทดสอบ) ไม่ใช่การประหยัด input |
| Subagent และ orchestrator | อัตโนมัติ และใช้ `--swarm` กับ `SUDD_SWARM_WORKER=1` | ดูหัวข้อ "Subagent และ orchestrator" | subagent ไม่รัน sudd ซ้ำ และรายงานกลับมาครบ |
| เครื่องมือดักก่อนส่ง | Browser extension, ปุ่มลัด macOS `⌥⇧S` | `claude.ai`, `chatgpt.com`, `gemini.google.com`, `meta.ai`, `chat.qwen.ai`, `chat.deepseek.com`, `kimi.com`, `manus.im` ส่วนปุ่มลัดใช้ได้ทุกแอปบน Mac | ต้นฉบับไม่ถึงโมเดลหลัก ข้อความสั้นลง 28-62% บน Claude, GPT และ Gemini ยังไม่รวมบรรทัดกำกับภาษา |
| ตอบอังกฤษแล้วแปลกลับ | `/sudd output on` | ทุก CLI ที่มีสกิล | ค่าเริ่มต้นปิด โมเดลเล็กเป็นตัวแปล |
| สถิติและแถบสถานะ | `/sudd stats`, `/sudd tools`, `/sudd statusline on` | สถิติดูได้ทุกที่ แถบสถานะมีใน Claude Code, agy, Qwen CLI | ไม่ใช้โทเค็นโมเดลหลักเมื่อ hook เป็นตัวตอบ |
| ตัวช่วยนักพัฒนา | `distill.py --commit`, `--review`, `--compress <ไฟล์>` | ทุกเทอร์มินัล | ใช้โมเดลเล็ก |
| Local MCP server | ตัวติดตั้งเพิ่มให้ | แอป Desktop | มีเครื่องมือ `/sudd` และสถิติ แต่ไม่ลด input |
| Proxy ในเครื่อง (ทดลอง) | `sudd_proxy.py run claude` | Claude Code เท่านั้น | ลดหลักสิบโทเค็นต่อคำขอ |

## สถานะการทดสอบและขอความช่วยเหลือ

ผลวัดโทเคนจริงแยกราย CLI (25 ธ.ค. 2026): [`bench/live/RESULTS.md`](bench/live/RESULTS.md) · คู่มือพร้อมภาพ: [`manual/MANUAL.th.md`](manual/MANUAL.th.md)

ผู้เขียนมีเครื่องมือเหล่านี้ไม่ครบ ขอให้เพื่อนๆ ช่วยทดสอบตัวที่เหลือ แล้วส่งผลกลับมาเพื่อพัฒนา sudd ต่อ

| สถานะ | เครื่องมือ |
|---|---|
| ทดสอบแล้วกับคำสั่งชุด 1.14 (`/sudd status`, stats, tools) | Claude Code, OpenCode, Antigravity (`agy`), Codex CLI (`codex exec`) |
| เคยใช้ได้ในเวอร์ชันก่อน (ดูภาพด้านบน) แต่ยังไม่ได้ทดสอบคำสั่งใหม่ซ้ำ | Gemini CLI *(ปิดให้บริการ/legacy)*, แอป Codex, JCode, DeepSeek Harness |
| ยังไม่เคยทดสอบ (ไม่มีโปรแกรมหรือบัญชี) | Qwen CLI, `dsh`, GLM CLI, Kimi CLI, Trae |

**วิธีช่วย:** ติดตั้ง เปิด session ใหม่ แล้วรัน `/sudd status`, `/sudd help` และส่งพรอมต์ภาษาที่ไม่ใช่อังกฤษหนึ่งข้อความ จากนั้นเปิด issue ที่ https://github.com/sufarwee/sudd-skill/issues พร้อมบอก: ชื่อและเวอร์ชันเครื่องมือ, ระบบปฏิบัติการ, Terminal (iTerm2, Ghostty, WezTerm, Terminal.app, Windows Terminal), สิ่งที่พิมพ์, สิ่งที่เห็น (วางข้อความหรือภาพ) และสิ่งที่คาดหวัง จุดที่อยากให้สังเกต: ตาราง status ไม่ขึ้น, มีหน้าต่างขอสิทธิ์, หรือแท็บ "tools" ระบุชื่อ CLI ผิด

## สถาปัตยกรรมและขั้นตอนการทำงาน

![sudd Workflow](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/sudd-workflow.svg)

![Claude Code opusplan & Alibaba Cloud Examples](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/sudd-claude-examples.svg)

## ภาพหน้าจอ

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

## ตัวอย่างหน้าจอการทำงาน (Claude Code & Antigravity `agy` CLI)

### Claude Code (`/model opusplan` + `haiku` sub-process)
![Claude Code sudd Preview](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/claude-code-preview.webp)

### Antigravity (`agy` CLI + `gemini-helium-low` & `-s` stats)
![Antigravity agy CLI sudd Preview](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/agy-cli-preview.webp)

---

## สิ่งที่ถูกติดตั้ง

- **ไฟล์ตั้งค่า:** `~/.sudd/config.json` ใช้ร่วมกันทุก CLI ค่าเริ่มต้น: `level: "L1"`, `trigger_mode: "auto"`, `output_translate: false`, `output_level: "L1"`, `provider: "auto"`
- **กฎ auto:** เพิ่มครั้งเดียวลงใน `CLAUDE.md`, `GEMINI.md`, `AGENTS.md` และ `QWEN.md`
- **สถิติ:** `~/.sudd/stats.json` และ `history.jsonl`
- **Skill** (`SKILL.md` + `distill.py`):

| เครื่องมือ | โฟลเดอร์ skill |
| :--- | :--- |
| Claude Code | `~/.claude/skills/sudd` |
| Antigravity (`agy`) | `~/.gemini/config/skills/sudd`, `~/.agents/skills/sudd` |
| Gemini CLI | `~/.agents/skills/sudd` |
| OpenCode | `~/.config/opencode/skills/sudd` |
| Codex CLI | `~/.codex/skills/sudd` |
| JCode | `~/.jcode/skills/sudd` |
| Qwen CLI | `~/.qwen/skills/sudd` |
| DeepSeek Harness / `dsh` | `~/.dsh/skills/sudd` (และโฟลเดอร์ข้อมูลของแอป ถ้าติดตั้งไว้) |
| GLM CLI | `~/.glm/skills/sudd` |
| Kimi CLI | `~/.kimi/skills/sudd` |
| Trae | `~/.trae/skills/sudd` |

---

## หลักการทำงาน

### การย่อข้อความขาเข้า

ข้อความภาษาไทยและ CJK อาจใช้ token มากกว่าภาษาอังกฤษ 2–3× `sudd` แปลและย่อข้อความด้วยโมเดลเล็กในโปรเซสแยก:

| คุณใช้ | โมเดลเล็ก |
| :--- | :--- |
| Claude Code | `haiku` (`claude -p --model haiku`; ใช้ `ANTHROPIC_DEFAULT_HAIKU_MODEL` อัตโนมัติเมื่อตั้ง `ANTHROPIC_BASE_URL` ชี้ไป endpoint อื่น เช่น Alibaba Cloud) |
| Antigravity | `gemini-helium-low` และสำรองด้วย `gemini-helium-medium` |
| DeepSeek Harness (`dsh`) | `dsh --profile headless "<prompt>"` (สลับใช้ `DEEPSEEK_API_KEY` อัตโนมัติหากไม่มี binary หรือรันไม่ผ่าน) |
| OpenCode, Codex, Qwen, Trae, Kimi, Gemini CLI *(legacy)*, JCode, GLM | `auto-lite` หรือผู้ให้บริการ cloud ของคุณ |

หากต้องการประหยัดโควตา Haiku ให้เลือก Gemini 4 Hydrogen ผ่าน `agy` CLI ตอนติดตั้งครั้งแรก ด้วย `--provider=agy` หรือด้วย `/sudd provider agy`

ทุกครั้งที่รันจะแสดงยอดที่ประหยัดได้:

```text
⚡ sudd [L1] ████████░░ 76% shorter prompt (est. ~142→34 tokens) • haiku
```

การอ้างอิงรูปภาพและพาธไฟล์จะอยู่กับขั้นตอนของมัน และคำขอที่มีหลายเรื่องจะถูกแยกเป็นงานที่มีหมายเลข

### การแปลคำตอบ (ตัวเลือกเสริม)

output token ของโมเดลเรือธงแพงกว่า input token 3–5× เปิดฟีเจอร์นี้ด้วย `/sudd output on`: โมเดลหลักตอบเป็นภาษาอังกฤษ จากนั้นโมเดลเล็กแปลคำตอบทั้งหมดเป็นภาษาของคุณโดยไม่สรุป

เมื่อปิดอยู่ (ค่าเริ่มต้น) โมเดลหลักจะตอบเป็นภาษาของคุณ และ `sudd` ไม่ยุ่งกับ output

ความยาวคำตอบตั้งแยกจากระดับของข้อความขาเข้า: `/sudd output level L0|L1|L2|L3`

**วัดจริง:** รายงาน bug ข้อความเดียวกันบน Claude Sonnet 5.5 ภาษาไทยใช้ 98 token ภาษาอังกฤษ 42 token (บน Gemini Flash 33 และ 30) วัดเมื่อธันวาคม 2026 การแปลคำตอบจะประหยัดเงินหรือไม่ขึ้นกับโมเดลและความยาวคำตอบ เพราะขั้นตอนแปลก็ใช้ token

**เบนช์มาร์กเบื้องต้น (ตัวอย่างเล็ก):** คำตอบภาษาอังกฤษใช้ output token ของโมเดลหลักน้อยกว่าคำตอบภาษาไทย 24–50% แต่การแปลกลับเป็นไทยจะคุ้มก็ต่อเมื่อโมเดลเล็กถูกกว่าโมเดลหลักมาก แนะนำให้ปิดไว้ก่อนจนกว่าจะวัดผลกับการใช้งานของคุณเอง ดูตารางและข้อจำกัดที่ [`bench/thai-output/RESULTS.md`](bench/thai-output/RESULTS.md)

**ควรเปิด `/sudd output on` เมื่อไหร่? (`output_translate` ปิดเป็นค่าเริ่มต้น `false`):**

| รูปแบบการใช้งาน | ระดับโมเดลหลัก | ตัวแปล (`lite`) | คำแนะนำ | ผลต่อค่าใช้จ่าย / โควตา (ประมาณ) |
|---|---|---|---|---|
| **จ่ายตาม API (ค่ายเดียวกัน)** | **รุ่นบนสุด / Flagship** (เช่น Opus หรือรุ่นแพงสุดที่แพงกว่าตัวแปล ≥10×) | โมเดลเล็กในค่าย (เช่น Haiku) | เปิดได้ (**ON** `/sudd output on`) | ถูกลง ~15–38% |
| **จ่ายตาม API (ค่ายเดียวกัน)** | **รุ่นกลาง** (เช่น Sonnet, Pro รุ่นกลาง) | โมเดลเล็กในค่าย | ปิดไว้ (**OFF** *ค่าเริ่มต้น*) | ต่างแค่ ~0–3% แต่ช้าลง 1 รอบ |
| **จ่ายตาม API (ค่ายเดียวกัน)** | **รุ่นเล็ก / Mini / Flash** (เช่น Haiku, Flash) | โมเดลเล็กในค่าย | ปิดไว้ (**OFF** *ค่าเริ่มต้น*) | แพงขึ้น (+70% ขึ้นไป) |
| **แพ็กเกจ Subscription** (Pro/Max/CLI) | **รุ่นบนสุด / Flagship** (โควตาจำกัด) | โมเดลเล็กในค่าย | เปิดได้ (**ON**) | ประหยัดโควตารุ่นบนสุด ~35–50% (โยกไปใช้โควตาตัวเล็ก) |
| **แพ็กเกจ Subscription** (Pro/Max/CLI) | **รุ่นกลาง / เล็ก** | โมเดลเล็กในค่าย | ปิดไว้ (**OFF** *ค่าเริ่มต้น*) | ไม่ค่อยคุ้มกับเวลาที่เพิ่ม |
| **External Lite Model (ถูกมาก/ฟรี)** | **รุ่นบนสุด / Flagship และรุ่นกลาง** | Cloudflare Workers AI (ฟรี), GLM Flash (ฟรี), Qwen Flash, DeepSeek, Ollama | แนะนำให้เปิด (**ON** `/sudd output on`) | **ถูกลง ~35–55%** (ยืดโควตารุ่นแพงได้ ~1.5×–2×) |

### ทดลอง: ส่งอังกฤษสั้นให้โมเดลหลัก (proxy ในเครื่อง, เฉพาะ Claude Code)

`python3 ~/.claude/skills/sudd/scripts/sudd_proxy.py run claude` เปิด proxy ที่ 127.0.0.1 แปลเฉพาะพรอมต์ล่าสุดเป็นอังกฤษสั้นก่อนถึง API และส่งเทิร์นเก่าซ้ำแบบเหมือนเดิมทุกไบต์ เพื่อไม่ทำลาย prompt cache ถ้าผิดพลาดจะส่งข้อความเดิม ทดสอบกับ `claude -p` เท่านั้น ไม่รองรับ agy และ Codex ตัวเลขจริง: คำขอ Claude Code หนึ่งครั้งประมาณ 98k input token (skills, tools, บริบท) การแปลพรอมต์จึงประหยัดแค่หลักสิบ token ซึ่งน้อยมาก ไม่ส่งข้อมูลไปที่อื่นนอกจาก Anthropic API ที่ใช้อยู่แล้ว

### ผู้ให้บริการอื่น

`distill.py` ไม่ต้องใช้ Python package ใดๆ เลือกผู้ให้บริการด้วย `/sudd provider <name>`:

| ผู้ให้บริการ | ค่า `provider` | โมเดลเล็กเริ่มต้น | การยืนยันตัวตน / Env Var |
| :--- | :--- | :--- | :--- |
| **Antigravity (`agy` CLI)** | `agy` | `gemini-helium-low` | `agy` CLI |
| **Google AI Studio** | `google` / `aistudio` | `gemini-3.5-flash-lite` | `GEMINI_API_KEY` หรือ `GOOGLE_API_KEY` |
| **Google Cloud Vertex AI** | `vertex` / `vertexai` | `google/gemini-3.5-flash-lite` | `GOOGLE_CLOUD_PROJECT` + `gcloud auth` หรือ `VERTEX_API_KEY` |
| **Cloudflare Workers AI** | `cloudflare` / `workers-ai` | `@cf/meta/llama-3.1-8b-instruct` | `CLOUDFLARE_API_TOKEN` + `CLOUDFLARE_ACCOUNT_ID` (+ `CLOUDFLARE_GATEWAY_ID` ไม่บังคับ) |
| **Local LLM (Ollama / LM Studio)** | `local` / `ollama` / `lmstudio` | `qwen2.5:7b` | ไม่ต้องใช้ (`LOCAL_LLM_BASE` ไม่บังคับ) |
| **Alibaba Cloud (DashScope CN)** | `alibaba` / `dashscope` | `qwen3.8-flash` | `DASHSCOPE_API_KEY` |
| **Alibaba Cloud (DashScope Intl)** | `alibaba-intl` | `qwen3.8-flash` | `DASHSCOPE_API_KEY` |
| **OpenRouter** | `openrouter` | `auto` (เช็ค `/auth/key`: ฟรีใช้ `openrouter/free`, จ่ายเงินใช้ `google/gemini-2.5-flash-lite`, fallback HTTP 402) | `OPENROUTER_API_KEY` |
| **DeepSeek** | `deepseek` | `deepseek-chat` | `DEEPSEEK_API_KEY` |
| **Zhipu AI (GLM / BigModel)** | `zhipu` / `glm` | `glm-4.7-flash` | `ZHIPU_API_KEY` |
| **Moonshot AI (Kimi)** | `moonshot` / `kimi` | `moonshot-v1-8k` | `MOONSHOT_API_KEY` |
| **Volcano Engine (Doubao / Ark)** | `volcengine` / `doubao` | `doubao-lite-4k` | `ARK_API_KEY` |
| **MiniMax** | `minimax` | `MiniMax-Text-01` | `MINIMAX_API_KEY` |
| **SiliconFlow** | `siliconflow` | `Qwen/Qwen2.5-7B-Instruct` | `SILICONFLOW_API_KEY` |
| **Custom OpenAI-Compatible** | `openai-compat` | `SUDD_MODEL` | `SUDD_API_KEY` (+ `SUDD_API_BASE`) |

ตัวอย่างบน Alibaba Cloud:
```bash
export DASHSCOPE_API_KEY="sk-..."
python3 ~/.claude/skills/sudd/scripts/distill.py --provider alibaba "ช่วยแก้ bug login ให้หน่อย"
```

> **API key:** ส่งผ่าน environment variable `sudd` ไม่เขียน key ลงในไฟล์ตั้งค่า และปิดบังข้อมูลลับในประวัติ หากไม่ต้องการใช้ key เลย ให้ใช้ `--provider=agy` หรือ `--provider=local`

---

## เริ่มที่นี่: พิมพ์คำสั่งอย่างไร

sudd ไม่มีเมนูให้เลือกเลข 1 หรือ 2 ทุกหน้าจอและทุกงานคือ **คำที่คุณพิมพ์เอง** ดูแถวที่ตรงกับสิ่งที่อยากทำ:

| อยากทำอะไร | พิมพ์ว่า | Token |
|---|---|---|
| ดูการตั้งค่า การใช้งาน สถิติ | `/sudd status`, `/sudd config`, `/sudd usage`, `/sudd tools`, `/sudd stats` | 0 (เปิด hook) |
| หาหรือแสดงไฟล์ ค้นโค้ด zip | ประโยคปกติที่มี **คำ trigger** `ในโฟลเดอร์` เช่น `หา function login ในโฟลเดอร์` | 0 |
| commit หรือ push | `commit เลย`, `push เลย`, `commit push เลย` | 0 |
| ทำแบบเดียวกันจาก terminal | `python3 ~/.claude/skills/sudd/scripts/distill.py --status` | 0 |
| อย่างอื่น | พิมพ์ได้เลย ภาษาอะไรก็ได้ | ปกติ |

แท็บบนหน้าจอ status (`Status  Config  Usage  Tools  Stats`) เป็นแค่ป้ายชื่อ ไม่ใช่ปุ่ม จะเปิดหน้าไหนให้พิมพ์ชื่อต่อจาก `/sudd` เช่น `/sudd config`

**Word-trigger คืออะไร?** คือคำในประโยค (ค่าเริ่มต้น `ในโฟลเดอร์` หรือ `in folder`) ที่บอก sudd ว่าให้ทำงานนี้ในเครื่อง ไม่ต้องเรียกโมเดล ดูรายการงานทั้งหมดที่ [Word-trigger](#s4-15950) คำสั่ง commit และ push ดูที่ [Git words](#git-words) คำสั่งแชตดูที่ [คำสั่งในแชตและ CLI](#s6-22369)

| พิมพ์ | ผลลัพธ์ |
|---|---|
| `list todo in folder` | ทุกบรรทัด `TODO` / `FIXME` |
| `find function login in folder` | ตำแหน่งที่ประกาศ `login` |
| `zip src in folder` | สร้าง `src.zip` ใหม่ ไม่ทับของเดิม |
| `files older than 30 days in folder` | รายงานเท่านั้น sudd ไม่ลบให้ |

เพิ่มคำ trigger ของคุณเองด้วย `/sudd trigger add "<คำ>"` ดูรายการด้วย `/sudd trigger list` คำสั่งลบอย่าง `!rm <folder>` ไม่มีโดยตั้งใจ: sudd รายงานอย่างเดียว ลบไฟล์ให้ตัดสินใจเอง

## Word-trigger: งานไฟล์และงานเว็บที่ไม่เสียโทเค็น

ใส่คำ trigger (ค่าเริ่มต้น `in folder` หรือ `ในโฟลเดอร์`) ในพรอมต์ แล้ว hook จะตอบให้ **โดยไม่เรียกโมเดลหลัก** ไม่เสียโทเค็นของโมเดลหลัก และ prompt cache 5 นาที / 1 ชั่วโมงไม่ถูกแตะ ต้องเปิด hook ก่อน (`/sudd hook on`) พิมพ์ `raw:` นำหน้าเพื่อข้าม จัดการคำด้วย `/sudd trigger list|add <คำ>|rm <คำ>` ตอนติดตั้งมีคำถามให้เลือกเปิดหรือปิด

**ไม่เสียโทเค็นเลย (Python ล้วน ใช้ได้ทุก provider อ่านอย่างเดียว ยกเว้น zip/unzip):**

| พิมพ์ | ผลลัพธ์ |
|---|---|
| `find file notes in folder` | ไฟล์ที่ชื่อมีคำว่า `notes` |
| `find class LoginForm in folder` | ที่ประกาศ `class` / `interface` / `struct` |
| `หาคำว่า ส่งฟอร์ม ในโฟลเดอร์นี้อยู่ไฟล์ไหน` หรือ `"ส่งฟอร์ม" in folder` | ทุกบรรทัดที่มีคำนั้น พร้อม path และเลขบรรทัด |
| `find css class btn-primary in folder` | ที่กำหนด `.btn-primary` (css/scss/less) และที่ใช้งาน |
| `find div class card in folder` | `<div class="card">` (tag อื่นได้ เช่น span, a, button, li, h1) |
| `find id top in folder` | `id="top"` และ `#top {` |
| `find component Navbar in folder` | ที่ประกาศ และที่ใช้ `<Navbar` |
| `find function submitForm in folder` | ที่ประกาศ `function` / `def` / arrow function |
| `find api /api/users in folder` | ที่มี route หรือ URL นั้น |
| `find env DATABASE_URL in folder` | `.env` และโค้ดที่อ่านค่านี้ |
| `who imports Navbar in folder` | บรรทัด `import` / `require` / `from` |
| `find event click in folder` | `onClick=`, `addEventListener('click'`, `@click` |
| `img without alt in folder` | `<img>` ที่ไม่มี `alt` |
| `find meta description in folder` | `<meta name="description">` |
| `find package axios in folder` | `package.json`, `pyproject.toml`, `requirements.txt` ... |
| `list todo in folder` | บรรทัด `TODO` / `FIXME` |
| `list files in folder` | โครงสร้างไฟล์ลึก 3 ระดับ |
| `recent files in folder` / `largest files in folder` | 20 ไฟล์ล่าสุด / ใหญ่สุด |
| `how many files in folder` | จำนวนไฟล์ และ 10 นามสกุลที่พบมากสุด |
| `files older than 30 days in folder` | รายงานเท่านั้น **คุณ** เป็นคนตัดสินใจลบเอง |
| `all .css in folder` | ทุกไฟล์ที่มีนามสกุลนั้น |
| `zip src in folder` / `unzip src.zip in folder` | สร้าง `.zip` ใหม่ / โฟลเดอร์ใหม่ ไม่ทับของเดิม ข้าม `.git`, `node_modules` |
| `/sudd status`, `stats`, `help`, `commands`, `log` | แสดงหน้าจอจาก hook |
| `/sudd push` หรือ `git push ในโฟลเดอร์` (เป๊ะๆ) | `git push` แบบ 0 token (**เปิด hook: Claude Code, agy, Qwen, Codex**; ไม่เผลอรันจากประโยคทั่วไป) |
| `commit เลย` / `push เลย` / `commit push เลย` (ทั้งบรรทัด) | commit ไฟล์ที่ stage แล้ว แล้ว push แบบ 0 token ข้อความ commit สร้างจากชื่อไฟล์ ไม่ stage ให้เอง (ดู [Git words](#git-words-commit-เลย-push-เลย-commit-push-เลย)) |
| `/sudd commit <msg>` | `git commit` แบบ 0 token (**เปิด hook: Claude Code, agy, Qwen, Codex**; commit เฉพาะไฟล์ที่ stage แล้ว) |

งานอื่นที่มีคำ trigger (เช่น "รูปไหนใส่หมวกแดง ในโฟลเดอร์") จะส่งให้โมเดลเล็กสุดแบบอ่านอย่างเดียว: Haiku บน Claude Code, `gpt-5.6-luna` บน Codex (โมเดลของบัญชีฟรี เปลี่ยนได้ที่ `word_trigger_model`) ส่วน `agy` ยังใช้ไม่ได้ เพราะโหมดไม่โต้ตอบปฏิเสธคำสั่ง shell ถ้าโมเดลเล็กล้มเหลว พรอมต์จะไปถึงโมเดลหลักตามปกติ จึงไม่มีอะไรหาย

ข้อจำกัด: ใช้ regex ทีละบรรทัด จึงไม่เจอ tag ที่ขึ้นหลายบรรทัด และ class ที่สร้างในโค้ด (`"btn-" + type`) ผลลัพธ์จำกัด 50 บรรทัด ข้ามไฟล์ใหญ่กว่า 2 MB และไฟล์ที่ไม่ใช่ข้อความ ไม่ลบหรือย้ายไฟล์ใดๆ

**เพิ่มงานใหม่** (ดู `CONTRIBUTING.md`):

1. เขียน `fn(m, text, cwd) -> str` ใน `skills/sudd/scripts/distill.py`
2. เพิ่มแถว `(regex, fn)` ใน `CHORES`

### Git words: `commit เลย`, `push เลย`, `commit push เลย`

พิมพ์คำเหล่านี้เป็น prompt ทั้งบรรทัด เพื่อ commit หรือ push แบบ 0 token ผ่าน skill (`distill.py`) ไม่ต้องให้โมเดลหลักทำ

| พิมพ์ | ทำอะไร |
|---|---|
| `commit เลย` | commit เฉพาะไฟล์ที่ stage แล้ว |
| `push เลย` | commit ไฟล์ที่ stage แล้ว (ถ้ามี) แล้ว push |
| `commit push เลย` | commit ไฟล์ที่ stage แล้ว แล้ว push |

**วิธีใช้ใน terminal**

1. เปิด Claude Code ในโฟลเดอร์โปรเจกต์ (`claude`)
2. stage ไฟล์ที่จะส่งเอง เช่น `git add index.html style.css`
3. พิมพ์ `commit เลย`, `push เลย` หรือ `commit push เลย` แล้วกด Enter

![commit เลย](web-suddskill/assets/shots/trigger-commit.webp)

![commit push เลย](web-suddskill/assets/shots/trigger-commit-push.webp)

![push เลย](web-suddskill/assets/shots/trigger-push.webp)

**ข้อควรรู้**
- ไม่ stage ไฟล์ให้เอง ถ้าไม่มีไฟล์ที่ stage ไว้ `commit เลย` จะแจ้งว่า nothing staged
- ข้อความ commit สร้างอัตโนมัติจากชื่อไฟล์ เช่น `chore: update 2 files (index.html, style.css)` เพราะขั้นนี้ไม่ใช้โมเดล ถ้าจะตั้งข้อความเอง ใช้ `/sudd commit <msg>`
- ต้องพิมพ์ให้ตรงทั้งบรรทัด เช่น `push เลยนะ` จะไม่ trigger และไปถึงโมเดลตามปกติ (เสีย token)
- ถ้าเคยตั้งรายการ trigger เองไว้ ให้เพิ่มคำด้วย `/sudd trigger add "push เลย"` (ผู้ใช้ใหม่ได้คำเหล่านี้เป็นค่าเริ่มต้น)
- ใช้ในเครื่องมืออื่นผ่าน skill ได้: `printf '%s' 'push เลย' | python3 <skill_dir>/scripts/distill.py --word-trigger`

### คำ trigger ค่าเริ่มต้น ข้อควรระวัง และสิ่งที่ทำไม่ได้

พิมพ์ `/sudd trigger list` เพื่อดูคำ trigger ทั้งหมดที่ใช้อยู่ ติดตั้งใหม่จะได้ 5 คำนี้:

| คำค่าเริ่มต้น | ใช้ทำอะไร |
|---|---|
| `in folder` | งานไฟล์และงานเว็บในประโยค (อังกฤษ) |
| `ในโฟลเดอร์` | เหมือนกัน แต่เป็นภาษาไทย |
| `commit เลย` | commit ไฟล์ที่ stage แล้ว (ทั้ง prompt) |
| `push เลย` | commit ไฟล์ที่ stage แล้ว (ถ้ามี) แล้ว push (ทั้ง prompt) |
| `commit push เลย` | commit แล้ว push (ทั้ง prompt) |

> **คำเตือน**
> - **ห้ามขึ้นต้นด้วย `/`** Claude Code ถือว่า `/...` เป็น slash command ของตัวมันเอง `/push เลย` จึงใช้ไม่ได้ มีแค่คำสั่งของ sudd เองที่ใช้ `/` ได้: `/sudd push`, `/sudd commit <msg>`, `/sudd trigger ...`
> - **วรรคในคำ git ไม่มีผล** `push เลย`, `pushเลย` และ `commitpushเลย` ใช้ได้หมด และตัวอักษรไร้ความกว้าง (zero-width space) ที่บางแป้นพิมพ์แทรกมาก็ถูกข้าม
> - **ต้องตรงทั้งบรรทัด** `push เลยนะ` หรือ `ช่วย push เลย` ไม่ใช่ trigger จะไปถึงโมเดลและเสีย token
> - **ห้ามเพิ่มคำ trigger ที่ซ้ำกับคำของงาน** เช่น `zip`, `unzip`, `mkdir`, `move`, `git status` เพราะ sudd ลบคำ trigger ออกจากข้อความก่อนจับคู่ งานนั้นจะจับคู่ไม่ได้แล้วตกไปที่โมเดล
> - **รายการที่ตั้งเองจะแทนที่ค่าเริ่มต้นทั้งหมด** หลังจากนั้นคำค่าเริ่มต้นใหม่ๆ จะไม่ถูกเพิ่มให้ ต้องใช้ `/sudd trigger add "<คำ>"`

**งานเพิ่ม ใช้คำ trigger เดิม**

| พิมพ์ | ทำอะไร |
|---|---|
| `move demo to demo2 in folder` หรือ `ย้าย demo ไป demo2 ในโฟลเดอร์` | เปลี่ยนชื่อหรือย้ายภายในโฟลเดอร์ปัจจุบันเท่านั้น ถ้าปลายทางมีอยู่แล้วจะหยุด (ไม่ทับของเดิม) |

**สิ่งที่ทำแบบ 0 token ไม่ได้**

งาน 0 token ทุกอย่างเป็นโค้ด Python ตายตัวใน `CHORES` sudd ไม่สร้างคำสั่ง shell จากประโยคของคุณ (เสี่ยง command injection) ดังนั้นทำได้เฉพาะงานที่อยู่ในตารางด้านบน สิ่งเหล่านี้ไม่มี:

- ลบไฟล์หรือโฟลเดอร์ (sudd รายงานอย่างเดียว เช่น `files older than 30 days in folder`)
- ทับไฟล์หรือโฟลเดอร์ที่มีอยู่ หรือย้ายออกนอกโฟลเดอร์ปัจจุบัน
- commit พร้อมข้อความที่เขียนเอง ผ่านคำ trigger (ใช้ `/sudd commit <msg>`)
- `git worktree`, สร้างหรือลบ branch, `git stash`, `git reset`, `git rebase`
- คำสั่งอื่นใดที่ไม่อยู่ในตาราง

ถ้าต้องการงานเหล่านี้ พิมพ์เป็นประโยคปกติ (โมเดลหลักทำให้ เสีย token และขออนุญาตคุณ) หรือรันใน terminal ด้วย `!<คำสั่ง>`

### วิธีเพิ่มหรือสร้าง word trigger ใหม่

**ก. เพิ่มคำ trigger (ไม่ต้องเขียนโค้ด ใช้เวลา 1 นาที)**

1. เลือกวลีสั้นๆ ที่ไม่ซ้ำกับคำของงาน (ห้ามใช้ `zip`, `unzip`, `mkdir`, `move`, `git status`) เช่น `in project`
2. พิมพ์ `/sudd trigger add "in project"` (ใน Claude Code ทำงานแบบ 0 token ใช้ `/sudd wordtrigger add ...` ก็ได้)
3. ตรวจด้วย `/sudd trigger list` จะแสดงคำทั้งหมด คำ git และงานทั้งหมด
4. ใช้ในประโยค: `list todo in project`
5. ลบเมื่อไรก็ได้: `/sudd trigger rm "in project"`

ใช้ได้ตั้งแต่ prompt ถัดไปทันที ไม่ต้อง restart หรือติดตั้งใหม่ รายการถูกเก็บใน `~/.sudd/config.json` และ `/sudd update` ไม่ลบทิ้ง

คำ trigger แค่สลับ prompt ไปเส้นทางในเครื่อง ส่วนที่ทำได้จริงถูกกำหนดโดยงาน (chore) ถ้าอยากสอน sudd งานใหม่ ให้สร้าง chore (ข้อ ข)

**ข. สร้าง chore ใหม่ (เขียนโค้ด สำหรับนักพัฒนา)**

1. เปิด `skills/sudd/scripts/distill.py` เขียนฟังก์ชัน `fn(m, text, cwd) -> str` (ดูแบบอย่างจาก `_mkdir` หรือ `_mv`)
2. เพิ่มแถว `(regex, fn)` ใน `CHORES` ตัวแรกที่ตรงชนะ จึงวางกฎเฉพาะก่อนกฎทั่วไป ตั้งชื่อสิ่งที่ค้นหาเป็น `(?P<n>...)`
3. ทำให้ปลอดภัย: อยู่ในโฟลเดอร์ปัจจุบัน (`_is_within`), ห้ามลบหรือทับ, จำกัดความยาวผลลัพธ์, ถ้าไม่แน่ใจให้ return `None`
4. เพิ่ม prompt และบรรทัดที่คาดหวังใน `test_web_dev_chores` ที่ `tests/test_plugin_hook.py` แล้วรัน `python3 -m unittest discover -s tests`
5. copy สคริปต์ไปที่ `~/.claude/skills/sudd/scripts/` ใช้ได้ตั้งแต่ prompt ถัดไปทันที ไม่ต้อง restart เพราะ hook เริ่มโปรเซสใหม่ทุกครั้งที่ส่ง prompt

```python
def _hello(m, text, cwd):
    return f"hello {m.group('n')}"

# ใน CHORES ก่อนกฎทั่วไป:
(r"(?:^|\s)hello\s+(?P<n>\w+)", _hello),
```

**ต้อง restart เมื่อไร?** เฉพาะตอนเปิด hook ครั้งแรก (`/sudd hook on`) เพราะ Claude Code อ่านค่า hook ตอนเริ่ม session ให้เปิด session ใหม่ครั้งเดียว ส่วนการเพิ่มคำหรือแก้ chore ไม่ต้อง restart **คำเตือน:** `/sudd update` หรือการติดตั้งใหม่จะเขียนสคริปต์ทับ chore ที่เขียนไว้เฉพาะใน `~/.claude/skills/sudd/scripts/` จะหาย ให้เก็บไว้ใน repo (ส่ง pull request) แล้วติดตั้งจาก repo

จากนั้น `hello world in folder` จะตอบ `hello world` โดยไม่เรียกโมเดล ใช้ได้เช่นกัน: `/sudd commit push เลย` และ `/sudd wordtrigger list` (รับคำนำหน้า `/sudd`)

## Subagent และ orchestrator

เมื่อเปิด hook (`/sudd hook on`) sudd จะแยกข้อความที่คุณพิมพ์ออกจากข้อความที่ agent ส่งหากัน

| CLI | Subagent ที่ agent หลักเรียก | ทดสอบแล้วแค่ไหน |
|---|---|---|
| Claude Code | ได้กฎสั้นหนึ่งข้อตอนเริ่ม (hook `SubagentStart`): ไม่ต้องรัน sudd ซ้ำ และรายงานกลับเป็นอังกฤษสั้นๆ รายงานถึง agent หลักครบโดยไม่ถูกแก้ | ทดสอบจริง รุ่น 2.1.358 |
| Codex, Qwen CLI | กฎและ hook เดียวกัน Codex จะให้กด trust hook ใหม่ใน `/hooks` | ทดสอบเฉพาะรูปแบบข้อมูลของ hook ยังไม่ได้รันจริง |
| agy | hook ไม่ยุ่งกับบทสนทนาของ subagent | ทดสอบเฉพาะรูปแบบข้อมูลของ hook ยังไม่ได้รันจริง |
| OpenCode, JCode และอื่นๆ | ไม่มี hook ของ sudd ใช้ไฟล์กฎที่ติดตั้งไว้บอกโมเดลว่าไม่ต้องรัน sudd กับข้อความทั่วไป | ยังไม่ได้ทดสอบ |

**Worker ที่เปิดเป็นโปรเซสแยก** orchestrator ที่รัน `claude -p`, `codex exec`, `qwen -p` หรือ `agy -p` จะดูเหมือนคนพิมพ์เอง จึงต้องบอก sudd ด้วย `SUDD_SWARM_WORKER=1`

```bash
D=~/.claude/skills/sudd/scripts/distill.py
python3 $D --swarm < goal.txt > brief.txt          # เป้าหมายเดียว -> โจทย์อังกฤษชุดเดียว แบ่งตาม worker
export SUDD_SWARM_WORKER=1                         # ทุก CLI ที่เปิดต่อจากนี้คือ worker
claude -p "$(cat brief.txt) You are worker A." < /dev/null
codex exec "$(cat brief.txt) You are worker B." < /dev/null
```

- **โจทย์ภาษาอังกฤษ:** ผ่านไปเลย ไม่เรียกโมเดลเล็ก **โจทย์ภาษาอื่น:** ได้ฉบับอังกฤษสั้นตามปกติ
- **โจทย์ของ worker จะไม่ถูกทำเป็นงานไฟล์หรืองาน git** ถ้าไม่ตั้งค่านี้ โจทย์อย่าง "Read note.txt in folder live" จะถูก word trigger ตอบแทน และ worker ไม่ได้เริ่มงาน
- ใช้ได้กับ orchestrator ที่ส่งต่อ environment ให้ CLI ที่มันเปิด ยังไม่ได้ทดสอบกับผลิตภัณฑ์ใดโดยเฉพาะ
- ตั้งค่านี้เฉพาะจุดที่เปิด worker เพราะในเซสชันที่ตั้งไว้ `push เลย` และงาน `ในโฟลเดอร์` จะไม่ทำงานเช่นกัน
- worker หลายตัวใช้ `~/.sudd/` ร่วมกันได้ การเขียนสถิติมีการล็อกไฟล์

**orchestvee: Sonnet ทำ Opus ตรวจ (Claude Code)** ตัวติดตั้งจะเพิ่มคำสั่ง `/orchestvee <งาน>` หนึ่งคำสั่ง และ subagent สามตัว เซสชันของคุณไม่สลับโมเดล และใช้ cache เดิม

| พิมพ์ | สิ่งที่เกิดขึ้น |
|---|---|
| `/orchestvee <งาน>` ในห้อง Sonnet | Sonnet ลงมือทำ แล้ว `suddsummon-opus` ตรวจและแก้ |
| `/orchestvee <งาน>` ในห้อง Opus | Opus เขียนโจทย์ `suddsummon-sonnet` ลงมือทำ แล้ว `suddsummon-opus` ตรวจและแก้ |
| `@suddsummon-opus` | เรียกแค่ Opus มาตรวจและแก้ ถ้าเติม "ไม่ต้องแก้" จะได้แค่รายงาน |
| `@suddsummon-sonnet` | เรียกแค่ Sonnet มาทำ |
| `@suddsummon-haiku` | เรียกแค่ Haiku มาทำงานง่ายๆ ซ้ำๆ เช่น จัดหรือเปลี่ยนชื่อไฟล์ ดึงข้อมูลลงตาราง |

วิธีนี้ยังใช้ token อยู่ จากงานทดสอบเล็กๆ 6 งาน (แบบละ 1 รอบ) ห้อง Opus แพงกว่าห้อง Sonnet 55% ผลงานเท่ากัน ยกเว้นโปสเตอร์ ดูตารางเต็มที่ [orchestvee](https://sufarwee.github.io/sudd-skill/th/#orchestvee) งานแก้คำหรือสไตล์จุดเดียวไม่ต้องใช้

**อัปเดตจากรุ่นเก่า?** รัน `/sudd hook on` อีกครั้งแล้วเปิดเซสชันใหม่ เพราะ hook ของ subagent เป็นรายการใหม่

## วิธีใช้

### ระดับการย่อ (ค่าเริ่มต้น `L1`)
| ระดับ | โหมด | การทำงาน |
| :--- | :--- | :--- |
| **`L0`** | **Full Detail** | แปลเป็นภาษาอังกฤษเชิงเทคนิคอย่างแม่นยำ ไม่ตัดรายละเอียดใดๆ |
| **`L1`** | **Balanced *(ค่าเริ่มต้น)*** | ภาษาอังกฤษกระชับ ย่อเบาๆ เก็บพาธ error และ edge case ทั้งหมด |
| **`L2`** | **Key Bullets** | จัดเป็น bullet ภาษาอังกฤษสั้นๆ 3–5 ข้อ โดยเก็บความต้องการครบทุกข้อ |
| **`L3`** | **Ultra Short** | กลั่นเหลือ 1–3 บรรทัดแบบกระชับสุด (ความยาวคำตอบตั้งแยกด้วย `output_level`) |

### คำสั่งในแชตและ CLI
```text
/sudd <prompt>             # รันทันที (ใช้ได้ทั้งโหมด auto และ manual)
/sudd L0|L2|L3 <prompt>    # เปลี่ยนระดับการย่อเฉพาะ prompt นี้
/sudd set L0|L1|L2|L3      # ตั้งระดับเริ่มต้นใน ~/.sudd/config.json
/sudd target en|same       # en = แปลเป็น EN + ย่อ (ค่าเริ่มต้น) | same = ย่ออย่างเดียว
/sudd output on|off        # เปิด/ปิด add-on แปลคำตอบ
/sudd show on|off          # แสดงข้อความอังกฤษของพรอมต์ เพื่อตรวจแปลหรือเรียนภาษา (ปิดเป็นค่าเริ่มต้น) Claude Code: hook แสดงจากโมเดลเล็ก ไม่เสียเพิ่ม CLI อื่น: โมเดลหลักพิมพ์ จึงเสียโทเค็น output เพิ่ม ตามราคา output ของแต่ละโมเดล (ต่างกันตามยี่ห้อ)
/sudd trigger list|add|rm  # คำ trigger: list | add <คำ> | rm <คำ> (งานไฟล์และงานเว็บที่ไม่เสียโทเค็น ดูหัวข้อ Word-trigger)
/sudd output level L0|L1|L2|L3  # ตั้งความละเอียดของคำตอบแยกจากระดับขาเข้า
/sudd output lang <code>   # ตั้งภาษาปลายทางของการแปลคำตอบ (auto|th|zh|ja|ko|...)
/sudd provider <name>      # ตั้งผู้ให้บริการเบื้องหลัง (auto|claude|alibaba|deepseek|zhipu|...)
/sudd auto | manual        # สลับระหว่างโหมดทำงานอัตโนมัติ กับเฉพาะ /sudd
/sudd log                  # ประวัติการกลั่นล่าสุด
/sudd stats daily|weekly|monthly  # ยอดประหยัดรายวัน / สัปดาห์ / เดือน
/sudd status               # ตั้งค่า: provider, โมเดลเล็ก, แถบสถานะ, hook
/sudd usage                # token ที่ประหยัด วันนี้ / เมื่อวาน / สัปดาห์ / เดือน / 7 วันล่าสุด
/sudd stats                # กิจกรรม: สตรีก, วันที่ใช้มากสุด
/sudd config               # ระดับ, ภาษา, การแปลผลลัพธ์
/sudd tools                # token ที่ประหยัดแยกตามเครื่องมือ (Claude Code, agy ...)
/sudd stats today|yesterday  # token ที่ประหยัดวันนี้ / เมื่อวาน
/sudd stats 7|14|30         # ย้อนหลัง N วัน แยกราย CLI (Claude Code, Codex, Qwen CLI, agy)
/sudd                      # เมนูสั้นๆ พร้อมตัวอย่าง trigger
/sudd help all             # รายการคำสั่งทั้งหมด
/sudd reset 7|14|30       # เก็บแค่ N วันล่าสุด (ข้อมูลเก่าย้ายไป ~/.sudd/backup/)
/sudd reset all           # ล้างทั้งหมด (ข้อมูลเก่าย้ายไป ~/.sudd/backup/)
/sudd statusline on|off   # แสดงหรือซ่อนแถบสถานะใน Claude Code, agy, Qwen CLI
/sudd hook on|off         # ย่อและนับทุกพรอมต์ที่ไม่ใช่ภาษาอังกฤษโดยอัตโนมัติ (Claude Code, Codex, Qwen CLI, agy; เปิดเซสชันใหม่)
raw: <prompt>                  # ข้าม sudd เฉพาะข้อความเดียว
```

โครงสร้างการทำงานสำหรับนักพัฒนา: [readflows.md](readflows.md) (hook, ช่องทางส่งข้อความ, บทเรียนเรื่อง sandbox)

สถิติ, add-on แปลคำตอบ และประวัติใน terminal (`distill.py`):
```bash
python3 ~/.claude/skills/sudd/scripts/distill.py -s                    # ภาพรวม + แยกรายวัน / สัปดาห์ / เดือน
python3 ~/.claude/skills/sudd/scripts/distill.py -s daily              # เฉพาะรายวัน (หรือ: weekly, monthly, --json)
python3 ~/.claude/skills/sudd/scripts/distill.py -log                  # ประวัติล่าสุด (10 รายการ)
python3 ~/.claude/skills/sudd/scripts/distill.py --statusline          # status bar 1 บรรทัด (พร้อมยอดประหยัดวันนี้)
python3 ~/.claude/skills/sudd/scripts/distill.py --output on           # เปิด add-on แปลคำตอบ
python3 ~/.claude/skills/sudd/scripts/distill.py --translate-out --lang th "Done. Updated config."
python3 ~/.claude/skills/sudd/scripts/distill.py --dry-run "<prompt>"  # ดู meta prompt โดยไม่เรียก LLM
python3 ~/.claude/skills/sudd/scripts/distill.py --update              # อัปเดต skill อัตโนมัติ (คง config และสถิติ)
python3 ~/.claude/skills/sudd/scripts/distill.py --update --check      # ตรวจหาเวอร์ชันใหม่
python3 ~/.claude/skills/sudd/scripts/distill.py -h                    # วิธีใช้
```

| ที่ดูสถิติ | CLI |
|---|---|
| แถบสถานะ (`--statusline on`) | Claude Code, Antigravity (agy), Qwen CLI |
| บรรทัดท้ายของแต่ละคำตอบ หรือ `/sudd stats` | Codex CLI, Gemini CLI, OpenCode, JCode, อื่นๆ (ไม่รองรับ status line แบบกำหนดเอง) |


### แอป Desktop และ Web

แอปเหล่านี้ทำงานตามคำสั่งในข้อความเท่านั้น ไม่ได้รัน `distill.py` Gemini และ ChatGPT แบบแชตไม่มีคำสั่ง `/sudd` ให้พิมพ์สั่งเป็นข้อความธรรมดา

- **ChatGPT:** วาง [`APP_PROMPT.md`](https://github.com/sufarwee/sudd-skill/blob/main/APP_PROMPT.md) ใน Settings → Personalization → Custom Instructions
- **Gemini (เว็บและแอป Mac):** ที่ [gemini.google.com](https://gemini.google.com/) ไปที่ Customize (หรือ More) → Skills → Upload แล้วเลือก [`SKILL.md`](https://github.com/sufarwee/sudd-skill/blob/main/skills/sudd/SKILL.md) หรือวาง `APP_PROMPT.md` ลงใน Gem ใหม่
- **แอป Claude แท็บ Chat:** อัปโหลด `SKILL.md` ที่ [Settings → Capabilities → Skills](https://claude.ai/settings/capabilities) หรือวาง `APP_PROMPT.md` ลงใน Project
- **แอป Claude แท็บ Code** (แพ็กเกจแบบชำระเงิน): ใช้ skill ที่ติดตั้งไว้โดยอัตโนมัติ

**แอปแชทประหยัด token จริงแค่ไหน?** พรอมต์ดิบเข้าโมเดลหลักก่อนเสมอ ทาง instructions/MCP ในแอปจึง **ไม่ลด input token** (รอบนั้นแพงขึ้นเล็กน้อย) ส่วนที่ลดได้จริงทุกที่คือ output discipline (`/sudd output level L0–L3` — ตอบสั้น/ถูกภาษา) และ chores ที่รัน local

**Pre-send tools (ลด input จริง ใช้แผนฟรีได้):** ดักกลั่น **ก่อน** ข้อความเข้าระบบ โมเดลหลักไม่เห็นต้นฉบับเลย

| เครื่องมือ | ใช้ที่ไหน | วิธีใช้ |
|---|---|---|
| **Menu-bar hotkey** ([`hotkey/`](hotkey/README.md)) | Claude, Gemini, ChatGPT, DeepSeek Harness, Antigravity (ทุกแอป desktop) | ก๊อปข้อความ → กด **⌥⇧S** → คลิปบอร์ดเป็นอังกฤษ → **⌘V** |
| **Browser extension** ([`extension/`](extension/README.md)) | Chrome, Edge, Brave, Arc, Vivaldi, Opera และ Firefox บน `claude.ai`, `chatgpt.com`, `gemini.google.com`, `meta.ai`, `chat.qwen.ai`, `chat.deepseek.com`, `kimi.com`, `manus.im` | เปิดไอคอน sudd แล้วกดปุ่ม หรือกด **Alt+Shift+S** (Mac: **⌥⇧S**) เพื่อเปลี่ยนข้อความในช่องพิมพ์ก่อนส่ง [ดาวน์โหลดและวิธีใช้](https://sufarwee.github.io/sudd-skill/th/web-guide.html#extension) Firefox ต้องใช้ sudd 1.20.0 ขึ้นไป |

ทั้งสองเรียก `distill.py` เดียวกับ CLI บันทึกสถิติแยกเป็น `hotkey` / `extension` ใน `/sudd tools` และใช้ provider ราคาถูก/ฟรีที่คุณตั้งไว้ เปิด bridge ของ extension ครั้งเดียว (ต่อไปเปิดเองตอนเข้าเครื่อง) ด้วย `python3 ~/.claude/skills/sudd/scripts/sudd_bridge.py --autostart on` สร้าง hotkey ด้วย `hotkey/build.sh` ทุกอย่างอยู่บนเครื่องคุณ

### อัปเดตและถอนการติดตั้ง

การอัปเดตคง config และสถิติของคุณไว้

| ติดตั้งด้วย | อัปเดต | ถอนการติดตั้ง |
| :--- | :--- | :--- |
| `npx` | `npx --yes sudd-skill@latest` | `npx sudd-skill --uninstall --purge` |
| `uvx` | `uvx --refresh --from sudd-skill sudd-install` | `uvx --from sudd-skill sudd-install --uninstall --purge` |
| `pip` | `pip install -U sudd-skill && sudd-install` | `sudd-install --uninstall --purge && pip uninstall -y sudd-skill` |
| `curl` / `irm` | รันคำสั่งติดตั้งอีกครั้ง | `npx sudd-skill --uninstall --purge` (ต้องมี Node.js) |

คุณอัปเดตจากการติดตั้งแบบใดก็ได้ด้วย `python3 ~/.claude/skills/sudd/scripts/distill.py --update` (Claude Code)

หากไม่มี Node.js ให้ลบไฟล์ด้วยตนเอง แล้วลบบล็อก `SUDD_AUTO_RULE` ออกจาก `CLAUDE.md`, `GEMINI.md`, `AGENTS.md` หรือ `QWEN.md`

ลบไฟล์ skill (macOS / Linux) (+ `~/.sudd`):
```bash
rm -rf ~/.sudd ~/.claude/skills/sudd ~/.gemini/config/skills/sudd ~/.agents/skills/sudd ~/.config/opencode/skills/sudd ~/.codex/skills/sudd ~/.jcode/skills/sudd ~/.qwen/skills/sudd ~/.dsh/skills/sudd ~/.glm/skills/sudd ~/.kimi/skills/sudd ~/.trae/skills/sudd "$HOME/Library/Application Support/DeepSeek Harness/skills/sudd"
```
ลบไฟล์ skill (Windows PowerShell) (+ `~/.sudd`):
```powershell
Remove-Item -Recurse -Force "$HOME\.sudd","$HOME\.claude\skills\sudd","$HOME\.gemini\config\skills\sudd","$HOME\.agents\skills\sudd","$HOME\.config\opencode\skills\sudd","$HOME\.codex\skills\sudd","$HOME\.jcode\skills\sudd","$HOME\.qwen\skills\sudd","$HOME\.dsh\skills\sudd","$HOME\.glm\skills\sudd","$HOME\.kimi\skills\sudd","$HOME\.trae\skills\sudd","$env:APPDATA\DeepSeek Harness\skills\sudd" -ErrorAction SilentlyContinue
```

---

**ผู้พัฒนาและผู้ดูแล:** Sufarwee Dunyamat (SufarweeDeDev) — Full Stack & AI Developer · SEO Specialist — https://github.com/sufarwee — sufarwee@gmail.com

<p align="center">
  <a href="https://scanqr.public-a-cloud1p.ascendmoney.io/?code=00020101021129390016A00000067701011103151400008280904485802TH530376463042D9E"><img src="https://img.shields.io/badge/%E2%98%95-%E0%B9%80%E0%B8%A5%E0%B8%B5%E0%B9%89%E0%B8%A2%E0%B8%87%E0%B8%81%E0%B8%B2%E0%B9%81%E0%B8%9F-ff9d2e?style=for-the-badge&labelColor=0b0b0c" height="34" alt="เลี้ยงกาแฟ"></a><br><br>
  <img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/web-suddskill/assets/promptpay-qr.png" width="260" alt="PromptPay QR · Sufarwee Dunyamat"><br>
  <sub>สแกน QR พร้อมเพย์ หรือกดปุ่มเพื่อโอนผ่าน TrueMoney · Sufarwee Dunyamat</sub>
</p>
