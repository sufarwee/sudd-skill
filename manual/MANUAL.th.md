---
title: คู่มือ sudd สำหรับผู้ใช้ทั่วไปและผู้ดูแลระบบ
author: Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
date: 30 ธันวาคม 2026 (sudd 1.19.0 และการแก้ไขที่ยังไม่ออกรุ่น)
---

# 1. sudd ทำอะไรได้บ้าง

sudd ช่วยให้ AI ในเทอร์มินัลใช้โทเคนน้อยลง มี 5 อย่างหลัก

| ความสามารถ | ตัวอย่าง | ได้ผลแค่ไหน |
|---|---|---|
| ทำงานไฟล์และ git โดยไม่เรียก AI | `หาไฟล์ README ในโฟลเดอร์`, `push เลย` | 0 โทเคน |
| สั่งให้ AI ตอบสั้น | ตั้งครั้งเดียว ใช้ทุกข้อความ | agy −47%, Qwen −54%, Claude ไม่ต่าง (ทดสอบ 2 รอบ) |
| แปลข้อความเป็นอังกฤษก่อนวางลงเว็บแชต | extension หรือปุ่มลัดบน Mac | ข้อความสั้นลง 28–62% แล้วแต่โมเดล ยังไม่รวมบรรทัดกำกับภาษา |
| ทำงานร่วมกับ subagent และ orchestrator | subagent ไม่รัน sudd ซ้ำ รายงานกลับมาครบ | ทดสอบจริงใน Claude Code (ข้อ 4.8) |
| แสดงสถิติแยกราย CLI | `/sudd stats` | ไม่ใช้โทเคนเมื่อเปิด hook |

![เส้นทางของข้อความหลังกด Enter](img/flow.png)

**สิ่งที่ sudd ทำไม่ได้:** ใน CLI มันไม่ได้ลบข้อความไทยต้นฉบับออก CLI ยังส่งต้นฉบับไปด้วย ข้อความทั่วไปจึงใช้ input เพิ่มราว 0.6–0.7% ไม่ได้ลดลง

# 2. แต่ละ CLI ลดได้เท่าไร

![กราฟ input token แยกราย CLI](img/per-cli.png)

| CLI | ถามคำถาม: ไม่ใช้ sudd | sudd ก่อนแก้ | sudd ตอนนี้ | สั่งหาไฟล์: ไม่ใช้ sudd | sudd ตอนนี้ | ความยาวคำตอบเทียบกับไม่ใช้ |
|---|---|---|---|---|---|---|
| **Claude Code** | 31,157 | 31,531 | 31,330 | 78,686 | **0** | +2% (ไม่ต่าง) |
| **Codex** | 18,570 | 104,741 | 18,569 | 47,270 | 37,389 (ต้องกด trust hook ก่อน) | +13% (hook ยังไม่ทำงาน) |
| **agy** | 21,384 | 116,476 | 21,540 | 42,928 | **0** | **−47%** |
| **Qwen CLI** | 28,189 | ไม่ได้วัด | 14,078 | 35,306 | **0** | **−54%** |

ตัวเลขคือ input token เฉลี่ย 2 รอบบน Mac เครื่องเดียว รายละเอียดอยู่ใน `bench/live/RESULTS.md`

ดูตัวเลขของเครื่องคุณเอง แยกราย CLI ด้วย `/sudd tools` (อยู่ใน `/sudd stats` ด้วย)

![หน้าจอ /sudd tools แยกราย CLI](img/tools.png)

- **Fewer**: ข้อความฉบับอังกฤษน้อยกว่าต้นฉบับกี่โทเคน (ประมาณ) ใน CLI ต้นฉบับยังถูกส่งไปด้วย จึงไม่ใช่ยอดที่ลดจริง
- **Shorter**: ข้อความฉบับอังกฤษสั้นกว่าต้นฉบับกี่ % เป็นค่าประมาณ ไม่ใช่ยอดเงินที่ลด
- **0-token jobs**: จำนวนงานที่ไม่ได้เรียก AI เลย เริ่มนับแยกราย CLI ตั้งแต่ 25 ธ.ค. 2026
- แถว `bench` คือการทดสอบ ไม่ใช่การใช้งานจริง

# 3. สำหรับผู้ใช้ทั่วไป

## 3.1 เริ่มใช้

1. เปิด CLI ที่ใช้อยู่ แล้วพิมพ์ภาษาไทยตามปกติ
2. ดูแถบ `sudd` ด้านล่าง ถ้าเห็น แปลว่าติดตั้งแล้ว
3. ลองพิมพ์ `หาไฟล์ README ในโฟลเดอร์`

**Claude Code:** คำว่า "blocked by hook" ไม่ใช่ข้อผิดพลาด หมายถึง sudd ตอบให้แล้วโดยไม่เรียก AI

![Claude Code ตอบงานหาไฟล์และคำถามทั่วไป](img/claude-code.png)

ข้อความเดิมจะค้างในช่องพิมพ์ กด `Ctrl+U` ลบก่อนพิมพ์ข้อความใหม่ ไม่อย่างนั้นข้อความจะต่อกัน

**agy:** ผลลัพธ์ขึ้นเป็นสีแดงพร้อมเครื่องหมาย ⚠ เพราะเป็นช่องทางเดียวที่ agy แสดงได้ ไม่ใช่ข้อผิดพลาด

![agy ตอบงานหาไฟล์และคำถามทั่วไป](img/agy.png)

**Qwen CLI:**

![Qwen CLI ตอบงานหาไฟล์และคำถามทั่วไป](img/qwen.png)

**Codex:** ไม่มีแถบสถานะของ sudd ให้ใช้ `/sudd stats` แทน และต้องเปิดสิทธิ์ hook ก่อน (ข้อ 4.2)

## 3.2 คำสั่งที่ใช้ 0 โทเคน

ใส่คำว่า `ในโฟลเดอร์` หรือ `in folder` ไว้ในประโยค

| อยากได้ | พิมพ์ |
|---|---|
| หาไฟล์ | `หาไฟล์ README ในโฟลเดอร์` |
| หาคำในไฟล์ | `หาคำว่า hello ในโฟลเดอร์` |
| ดูไฟล์ใหญ่สุด หรือนับไฟล์ | `ไฟล์ใหญ่สุด ในโฟลเดอร์`, `มีกี่ไฟล์ ในโฟลเดอร์` |
| สร้างโฟลเดอร์ ย้าย บีบอัด | `new folder icons in folder`, `move a.css to b.css in folder`, `zip assets in folder` |
| ดูสถานะ git | `git status in folder`, `git diff in folder`, `git log short in folder` |

คำสั่ง git ต่อไปนี้ให้พิมพ์เดี่ยวๆ ทั้งข้อความ

| พิมพ์ | ผลที่เกิดขึ้น |
|---|---|
| `commit เลย` | commit ไฟล์ที่ `git add` ไว้แล้ว |
| `push เลย` | commit ไฟล์ที่ `git add` ไว้แล้ว (ถ้ามี) **แล้ว push ทันที** |
| `commit push เลย` | เหมือน `push เลย` |
| `/sudd commit ข้อความ` | commit พร้อมข้อความที่กำหนด |

> **ระวัง:** `push เลย` ทำงานทันทีโดยไม่ถามยืนยัน ตรวจด้วย `git status in folder` ก่อนเสมอ

## 3.3 คำสั่ง /sudd ที่ใช้บ่อย

| คำสั่ง | ใช้ทำอะไร |
|---|---|
| `/sudd stats` | สถิติทั้งหมด รวมตารางแยกราย CLI |
| `/sudd tools` | เฉพาะตารางแยกราย CLI พร้อมเทียบ 7, 14 และ 30 วัน |
| `/sudd stats 7` (หรือ `14`, `30`) | เฉพาะช่วงย้อนหลัง N วัน แยกราย CLI |
| `/sudd reset 14` (หรือ `7`, `30`) | เก็บแค่ N วันล่าสุด ข้อมูลเก่ากว่านั้นย้ายไป `~/.sudd/backup/` |
| `/sudd reset all` | ล้างสถิติทั้งหมด (ย้ายไป `~/.sudd/backup/`) |
| `/sudd status` | ดูการตั้งค่า แถบสถานะ และ hook |
| `/sudd output level L0` ถึง `L3` | ความยาวคำตอบ (L0 ละเอียด, L3 สั้นที่สุด) |
| `raw: ข้อความ` | ไม่ใช้ sudd กับข้อความนี้ |
| `/sudd` | เมนูสั้นๆ พร้อมตัวอย่าง trigger |
| `/sudd help all` | รายการคำสั่งทั้งหมด |

## 3.4 ใช้กับเว็บแชต

ใช้กับ `claude.ai`, `chatgpt.com`, `gemini.google.com`, `meta.ai`, `chat.qwen.ai`, `chat.deepseek.com`, `kimi.com`, `manus.im` ผ่าน Chrome, Edge, Brave หรือ Firefox

![ขั้นตอนการใช้ extension](../web-suddskill/assets/sudd-extension-usage.th.svg)

1. เปิดเทอร์มินัล รัน `python3 ~/.claude/skills/sudd/scripts/sudd_bridge.py --autostart on` ครั้งเดียว ต่อไป sudd จะเปิดเองทุกครั้งที่เข้าเครื่อง (หยุดด้วย `--autostart off`)
2. ติดตั้ง extension ครั้งแรก: เปิด `chrome://extensions` เปิด Developer mode กด Load unpacked แล้วเลือกโฟลเดอร์ `extension` (Firefox ดูที่ [คู่มือบนเว็บ](https://sufarwee.github.io/sudd-skill/th/web-guide.html#extension))
3. พิมพ์ภาษาไทยในช่องแชต คลิกไอคอน sudd แล้วกด **ย่อเป็นอังกฤษ** หรือกด `Alt+Shift+S` (Windows, Linux) หรือ `Option+Shift+S` (Mac)
4. ตรวจข้อความอังกฤษ แล้วกดส่ง

| เว็บ | ข้อความไทยเป็นอังกฤษสั้นลง (วัดจาก CLI ของค่ายเดียวกัน) |
|---|---|
| Claude | 62% |
| ChatGPT | 40% |
| Gemini | 28% |

ข้อความสั้นมากอาจไม่คุ้ม เพราะมีบรรทัดกำกับภาษาเพิ่มราว 10 โทเคน extension ผ่านการทดสอบบนหน้าเว็บจำลอง ยังไม่ได้ทดสอบบนเว็บจริงที่ต้องล็อกอิน

# 4. สำหรับผู้ดูแลระบบ

## 4.1 ติดตั้งและเปิดใช้

```bash
npx sudd-skill                                                   # ติดตั้ง
python3 ~/.claude/skills/sudd/scripts/distill.py --hook on       # Claude Code, Codex, Qwen, agy
python3 ~/.claude/skills/sudd/scripts/distill.py --statusline on # Claude Code, agy, Qwen
```

เปิดเซสชันใหม่หลังตั้งค่า รุ่นบน npm ยังไม่มีการแก้ไขของ 25 ธ.ค. 2026 จนกว่าจะออกรุ่นใหม่ ถ้าติดตั้งจากโฟลเดอร์โปรเจกต์ให้ใช้ `node bin/install.js`

## 4.2 Codex: เปิดสิทธิ์ hook หนึ่งครั้ง

1. เปิด `codex`
2. พิมพ์ `/hooks`
3. เลือก hook ของ sudd (`prompt_hook.py`) ตรวจคำสั่ง แล้วกด trust

ก่อนทำขั้นนี้ Codex จะข้าม hook โดยไม่แจ้งเตือน และงานไฟล์ยังใช้โทเคนตามปกติ

## 4.3 ตรวจว่าทุกอย่างเปิดอยู่

![หน้าจอ /sudd status](img/status.png)

`Codex on` หมายถึงติดตั้ง hook แล้วเท่านั้น หน้าจอนี้ตรวจไม่ได้ว่ากด trust แล้วหรือยัง

## 4.4 ไฟล์สำคัญ

| ไฟล์ | เก็บอะไร |
|---|---|
| `~/.sudd/config.json` | การตั้งค่า |
| `~/.sudd/stats.json`, `history.jsonl` | สถิติ และ 60 ตัวอักษรแรกของแต่ละข้อความ |
| `~/.claude/settings.json` | hook และแถบสถานะของ Claude Code |
| `~/.codex/hooks.json` | hook ของ Codex |
| `~/.qwen/settings.json` | hook และแถบสถานะของ Qwen |
| `~/.gemini/config/hooks.json` | hook ของ agy |
| `~/.sudd/backup-20261225-4cli/` | สำเนาก่อนแก้ไขบนเครื่องนี้ |

## 4.5 ปรับให้ประหยัดขึ้น

| เป้าหมาย | วิธี |
|---|---|
| คำตอบสั้นลง | `/sudd output level L2` หรือ `L3` |
| ไม่เรียกโมเดลเล็กกับข้อความสั้น | `distill.py --min-chars 200` (ยังคงกฎตอบสั้น) |
| เพิ่มคำที่ใช้เรียกงานไฟล์ | `/sudd trigger add "ในโปรเจกต์"` |
| ปิด sudd ชั่วคราว | `/sudd hook off` แล้วเปิดเซสชันใหม่ |

## 4.6 ความปลอดภัย

- bridge ของ extension รับเฉพาะเครื่องนี้ และรับเฉพาะ browser extension กับโปรแกรมในเครื่อง เว็บไซต์เรียกไม่ได้
- งานไฟล์ไม่ลบและไม่เขียนทับ และทำงานเฉพาะในโฟลเดอร์ปัจจุบัน
- ข้อความที่ต้องย่อจะถูกส่งไปยังโมเดลเล็กของผู้ให้บริการที่ตั้งไว้ อย่าใส่รหัสผ่านหรือคีย์ในข้อความ

## 4.7 แก้ปัญหา

| อาการ | วิธีแก้ |
|---|---|
| ไม่เห็นแถบ sudd | รัน `--statusline on` แล้วเปิดเซสชันใหม่ |
| Codex ไม่ตอบงานไฟล์แบบ 0 โทเคน | กด trust ใน `/hooks` (ข้อ 4.2) |
| Codex แจ้ง `model is not supported` | เปลี่ยน `model` ใน `~/.codex/config.toml` เช่น `gpt-5.6-luna` |
| Qwen แจ้ง `404 This model is unavailable for free` | เลือกโมเดลใหม่ใน Qwen ด้วย `/model` |
| `agy -p` จบด้วย exit code 3 | เป็นปกติเมื่อ sudd ตอบแทน AI ผลลัพธ์อยู่ใน stderr |
| ขึ้น `[QUOTA]` | โควตาโมเดลเล็กเต็ม รอหรือเปลี่ยนด้วย `/sudd provider` ข้อความเดิมยังส่งได้ |

## 4.8 Subagent และ orchestrator

**Subagent ในเซสชันเดียวกัน:** ไม่ต้องตั้งค่าเพิ่มเมื่อเปิด hook แล้ว

| CLI | สิ่งที่เกิดขึ้น | ทดสอบแล้วแค่ไหน |
|---|---|---|
| Claude Code | subagent ได้กฎสั้นหนึ่งข้อ: ไม่รัน sudd ซ้ำ และรายงานกลับเป็นอังกฤษสั้นๆ รายงานถึง agent หลักครบ | ทดสอบจริง |
| Codex, Qwen CLI | เหมือนกัน Codex ต้องกด trust hook ใหม่ใน `/hooks` | เฉพาะรูปแบบข้อมูลของ hook |
| agy | hook ไม่ยุ่งกับบทสนทนาของ subagent | เฉพาะรูปแบบข้อมูลของ hook |
| OpenCode, JCode | ไม่มี hook ใช้ไฟล์กฎแทน | ยังไม่ได้ทดสอบ |

**Orchestrator ที่เปิด worker เป็นโปรเซสแยก:** ตั้ง `SUDD_SWARM_WORKER=1` ก่อนเปิด worker

```bash
D=~/.claude/skills/sudd/scripts/distill.py
python3 $D --swarm < goal.txt > brief.txt    # ย่อเป้าหมายครั้งเดียว
export SUDD_SWARM_WORKER=1
claude -p "$(cat brief.txt) You are worker A." < /dev/null
codex exec "$(cat brief.txt) You are worker B." < /dev/null
```

> **ระวัง:** ถ้าไม่ตั้งค่านี้ โจทย์ที่มีคำว่า `in folder` จะถูกทำเป็นงานไฟล์ และ worker ไม่ได้เริ่มงาน

**orchestvee: Sonnet ทำ Opus ตรวจ (Claude Code)** ตัวติดตั้งจะเพิ่มคำสั่ง `/orchestvee <งาน>` หนึ่งคำสั่ง และ subagent สามตัว เซสชันของคุณไม่สลับโมเดล และใช้ cache เดิม

| พิมพ์ | สิ่งที่เกิดขึ้น |
|---|---|
| `/orchestvee <งาน>` ในห้อง Sonnet | Sonnet ลงมือทำ แล้ว `suddsummon-opus` ตรวจและแก้ |
| `/orchestvee <งาน>` ในห้อง Opus | Opus เขียนโจทย์ `suddsummon-sonnet` ลงมือทำ แล้ว `suddsummon-opus` ตรวจและแก้ |
| `@suddsummon-opus` | เรียกแค่ Opus มาตรวจและแก้ ถ้าเติม "ไม่ต้องแก้" จะได้แค่รายงาน |
| `@suddsummon-sonnet` | เรียกแค่ Sonnet มาทำ |
| `@suddsummon-haiku` | เรียกแค่ Haiku มาทำงานง่ายๆ ซ้ำๆ เช่น จัดหรือเปลี่ยนชื่อไฟล์ ดึงข้อมูลลงตาราง |

วิธีนี้ยังใช้ token อยู่ จากงานทดสอบเล็กๆ 6 งาน (แบบละ 1 รอบ) ห้อง Opus แพงกว่าห้อง Sonnet 55% ผลงานเท่ากัน ยกเว้นโปสเตอร์ ดูตารางเต็มที่ [orchestvee](https://sufarwee.github.io/sudd-skill/th/#orchestvee) งานแก้คำหรือสไตล์จุดเดียวไม่ต้องใช้

**อัปเดตจากรุ่นก่อน 27 ธ.ค. 2026:** รัน `--hook on` อีกครั้ง (ข้อ 4.1) แล้วเปิดเซสชันใหม่

# 5. ใช้ได้และใช้ไม่ได้ตรงไหน

| เครื่องมือ | งาน 0 โทเคน | แถบสถานะ | ผลการทดสอบ |
|---|---|---|---|
| Claude Code | ได้ | ได้ | ทดสอบจริง |
| agy 1.6 ขึ้นไป | ได้ | ได้ | ทดสอบจริง |
| Qwen CLI | ได้ | ได้ | ทดสอบจริง |
| Codex CLI | ได้หลังกด trust | ไม่มี | ทดสอบ hook แยก ยังไม่ได้ทดสอบในแอปหลัง trust |
| เว็บ Claude, ChatGPT, Gemini | ไม่ได้ | ไม่มี | ทดสอบ extension บนหน้าจำลอง |
| ปุ่มลัด ⌥⇧S บน Mac | ไม่ได้ | ไม่มี | ทดสอบตัวแปลงข้อความ ยังไม่ได้ทดสอบการกดปุ่ม |
| แอป Antigravity, ChatGPT, DeepSeek Harness | ไม่ได้ | ไม่มี | ยังไม่ได้ทดสอบ |
