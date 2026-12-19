<!-- Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com -->
# Claude Code × Alibaba Cloud Profiles (`~/.claude-profiles/`)

สรุปการจัดกลุ่มโปรไฟล์ **Claude Code** ให้ชี้ไปที่ **Alibaba Cloud Model Studio International** โดยแยกไฟล์คอนฟิกแก้ไขได้อิสระ และรองรับ `/model opusplan` (ตัวใหญ่คิด / ตัวกลางทำ / ตัวเล็กวิ่งงานย่อย)

- **Endpoint:** `https://dashscope-intl.aliyuncs.com/apps/anthropic`
- **ไฟล์ตั้งค่าร่วม:** `~/.claude-profiles/base.env` (`ANTHROPIC_BASE_URL` และ `DEFAULT_MODEL="opusplan"`)
- **แหล่งข้อมูลเปรียบเทียบ:** `/Users/sufarwee/Downloads/alibaba-80model-filtered-comparison.xlsx`

---

## โครงสร้างการทำงานของ `/model opusplan`

| Claude Tier | Env Variable | หน้าที่ |
|---|---|---|
| **Opus** (`OPUS_MODEL`) | `ANTHROPIC_DEFAULT_OPUS_MODEL` | วางแผน / คิด / วิเคราะห์งานซับซ้อน (Plan mode) |
| **Sonnet** (`SONNET_MODEL`) | `ANTHROPIC_DEFAULT_SONNET_MODEL` | ลงมือเขียนโค้ด / แก้ไฟล์จริง (Execute mode) |
| **Haiku** (`HAIKU_MODEL`) | `ANTHROPIC_DEFAULT_HAIKU_MODEL` + `CLAUDE_CODE_SUBAGENT_MODEL` | งานเร็ว / Subagent / อ่าน-สรุปย่อย |

---

## ตารางเปรียบเทียบทั้ง 6 โปรไฟล์

> อ้างอิงคะแนนและสถานะโควต้าฟรี (1M Tokens/โมเดล) จากไฟล์เปรียบเทียบ `alibaba-80model-filtered-comparison.xlsx` (เทียบตัวฐาน `Claude Fable 5.2`: SWE 92.3%, TB 4.0 67.6% / TB 4.1 65.8%)

| คำสั่ง | Plan / คิด (`OPUS_MODEL`) | Execute / ทำ (`SONNET_MODEL`) | Fast / เล็กสุด (`HAIKU_MODEL`) | จุดเด่น (SWE / TB 4.0 / ความเร็ว) | เหมาะกับงาน |
|---|---|---|---|---|---|
| `claude-qwen` | `qwen4-max` | `qwen4-35b-a3b` | `qwen3.8-flash` | Opus: 75.7% DeepSWE, 48.5% TB 4.0 (~82 t/s) · Sonnet: MoE ~70% SWE, ~130+ t/s · Haiku: 62.5% SWE-Pro, 78–150+ t/s | งานวางแผน + เอกสาร + โค้ดทั่วไป (สมดุลสุดในตระกูล Qwen) |
| `claude-qwen38` | `qwen3.8-max` | `qwen3.8-27b` | `qwen3.8-flash` | Opus: 67.7% SWE-Pro, ~42–48% TB 4.0 (~70–85 t/s) · Sonnet: ~65% SWE (~110+ t/s) · Haiku: ~78–150+ t/s | โปรไฟล์ Qwen 3.8 แยกโควต้าฟรี 1M/ตัวจาก `claude-qwen` |
| `claude-qwen37` | `qwen3.7-max` | `qwen3.7-plus` | `qwen3.7-flash` | Opus: 80.4% SWE-Verified, IFEval 94.3 (~65–80 t/s) · Sonnet: ~70% SWE (~100–120 t/s) · Haiku: ~62% SWE (~140+ t/s) | งานที่ต้องทำตามคำสั่งเป๊ะ (IFEval สูง) + สลับใช้ Plus tier |
| `claude-kimi` | `kimi-k3` | `kimi-k2.7-code` | `deepseek-v4.1-flash` | Opus: ~60–63% TB 4.0 (~50–70 t/s) · Sonnet: 78.2% SWE-Verified / 82.0% LiveCode (83–95 t/s) · Haiku: ~68–70% SWE (130+ t/s) | งาน CLI / Terminal / Agentic โค้ดหนัก ๆ (ใกล้ Fable 5.2 สุดในลิสต์) |
| `claude-deepseek` | `deepseek-v4-pro` | `deepseek-v4.1-flash` | `deepseek-v4.1-flash` | Opus: 75%+ SWE, ~45% TB 4.0 (~60–75 t/s) · Sonnet/Haiku: ~68–70% SWE, ~30% TB 4.0 (130+ t/s) | งานตรรกะ / คณิตศาสตร์ / วิเคราะห์อัลกอริทึม + วิ่งงาน JSON/โค้ดเร็ว |
| `claude-glm` | `glm-5.4` | `glm-5.3-prime` | `glm-5.2-fast-preview` | Opus: 61.8% SWE-Verified / 80.5% LiveCode, 44.2% TB 4.0 / 58.6% TB 4.1 (120 t/s) | งาน Tool-calling / Math / งานที่ต้องการความเร็วสูง (120 t/s) |

---

## สรุปการจัดกลุ่ม Qwen ย่อย (3 กลุ่ม)

| โปรไฟล์ | ไฟล์คอนฟิก | คาแรกเตอร์ |
|---|---|---|
| `claude-qwen` | `~/.claude-profiles/qwen.env` | รุ่นใหม่สุด **Qwen 4** (`qwen4-max` + MoE `qwen4-35b-a3b`) ปิดท้ายด้วย `qwen3.8-flash` |
| `claude-qwen38` | `~/.claude-profiles/qwen38.env` | รุ่น **Qwen 3.8** ล้วน (`qwen3.8-max` + `qwen3.8-27b` + `qwen3.8-flash`) มีโควต้า `qwen3.8-max-0902` สำรองอีก 1M |
| `claude-qwen37` | `~/.claude-profiles/qwen37.env` | รุ่น **Qwen 3.7** (`qwen3.7-max` + `qwen3.7-plus` + `qwen3.7-flash`) เด่นด้าน SWE-Verified (80.4%) และ IFEval (94.3) |

---

## โมเดลสำรอง (แยกโควต้าฟรี 1M Tokens) สำหรับสลับเมื่อเต็ม

| กลุ่ม | Model ID สำรองที่มีใน Key | หมายเหตุ |
|---|---|---|
| **Qwen** | `qwen3.8-max-0902`, `qwen3-coder-flash`, `qwen3.7-max-2026-06-08` | สลับแทน `OPUS_MODEL` / `SONNET_MODEL` ได้เมื่อโควต้าหลักหมด |
| **Kimi** | `kimi-k3` (ปัจจุบันมีใน `/models`) | หมายเหตุ: ตารางเปรียบเทียบระบุ `kimi-k3.1-pro` (TB 4.0 63.6%) แต่ตอนเช็ค `/compatible-mode/v1/models` บน key ปัจจุบันพบเฉพาะ `kimi-k3`, `kimi/kimi-k3`, `kimi-k2.7-code` |
| **DeepSeek** | `deepseek-v4-pro-0813`, `deepseek-v4.1-flash-1017`, `deepseek-v4.1-flash-1214`, `deepseek-v4-flash-0731` | แยกโควต้าตัวละ 1M Tokens |
| **GLM** | `glm-5.3`, `glm-5.2`, `glm-5.1` | `glm-5.3` ต่ำกว่า `glm-5.4` ราว 10 จุดและไม่มี Vision |

---

## วิธีใช้งานและแก้ไข

```bash
# โหลดฟังก์ชันเข้า shell (ทำครั้งเดียวต่อ terminal ใหม่ หรือเปิดหน้าต่างใหม่)
source ~/.zshrc

# เปิด Claude Code ตามโปรไฟล์ (เริ่มที่ /model opusplan อัตโนมัติ)
claude-qwen
claude-qwen38
claude-qwen37
claude-kimi
claude-deepseek
claude-glm

# ดูรายการโมเดลทั้งหมดของทุกโปรไฟล์
claude-profiles

# เปิดแก้ไขไฟล์โปรไฟล์ (ตัวอย่าง: qwen, qwen38, qwen37, kimi, deepseek, glm, base)
claude-profile-edit qwen
claude-profile-edit kimi
```

---

## ความปลอดภัยและการแยกสภาพแวดล้อม

- API Key อ่านจาก environment variable `DASHSCOPE_API_KEY` เท่านั้น **ไม่ได้ hardcode** ลงในไฟล์ `.env` ใด ๆ
- ฟังก์ชัน `_claude_profile` รันภายใน subshell และทำ `unset ANTHROPIC_API_KEY` เฉพาะใน subshell เพื่อไม่ให้ชนกับ `ANTHROPIC_AUTH_TOKEN`
- คำสั่ง `claude` ปกติของ Anthropic ไม่ได้รับผลกระทบจากโปรไฟล์เหล่านี้
