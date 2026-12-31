# sudd (`/sudd`)

[![Packaging & Installer Check](https://github.com/sufarwee/sudd-skill/actions/workflows/check.yml/badge.svg)](https://github.com/sufarwee/sudd-skill/actions/workflows/check.yml)
[![npm version](https://img.shields.io/npm/v/sudd-skill.svg)](https://www.npmjs.com/package/sudd-skill)
[![npm downloads](https://img.shields.io/npm/dm/sudd-skill.svg)](https://www.npmjs.com/package/sudd-skill)
[![PyPI version](https://img.shields.io/pypi/v/sudd-skill.svg)](https://pypi.org/project/sudd-skill/)
[![PyPI downloads](https://img.shields.io/pypi/dm/sudd-skill.svg)](https://pypi.org/project/sudd-skill/)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](https://github.com/sufarwee/sudd-skill/blob/main/LICENSE)

<sub>**Ngôn ngữ:** [EN](https://github.com/sufarwee/sudd-skill/blob/main/README.md) | [ไทย](https://github.com/sufarwee/sudd-skill/blob/main/README.th.md) | [中文](https://github.com/sufarwee/sudd-skill/blob/main/README.zh-CN.md) | [日本語](https://github.com/sufarwee/sudd-skill/blob/main/README.ja.md) | [한국어](https://github.com/sufarwee/sudd-skill/blob/main/README.ko.md) | [العربية](https://github.com/sufarwee/sudd-skill/blob/main/README.ar.md) | [Melayu](https://github.com/sufarwee/sudd-skill/blob/main/README.ms.md) | [Indonesia](https://github.com/sufarwee/sudd-skill/blob/main/README.id.md) | **Tiếng Việt** | [Русский](https://github.com/sufarwee/sudd-skill/blob/main/README.ru.md) | [Deutsch](https://github.com/sufarwee/sudd-skill/blob/main/README.de.md) | [Français](https://github.com/sufarwee/sudd-skill/blob/main/README.fr.md) | [Italiano](https://github.com/sufarwee/sudd-skill/blob/main/README.it.md) | [Español](https://github.com/sufarwee/sudd-skill/blob/main/README.es.md)</sub>

> **Viết prompt bằng ngôn ngữ của bạn. Model chính nhận được một bản đặc tả ngắn bằng tiếng Anh.**

`sudd` biến prompt bằng tiếng Thái, Trung, Nhật, Ả Rập, Nga hoặc tiếng Anh dài dòng thành đặc tả kỹ thuật có cấu trúc, nhờ một model nhỏ chạy bên cạnh.

- **Cắt bỏ từ thừa:** lời chào, lời lịch sự và nội dung lặp lại bị loại bỏ (từ mức `L1` trở lên). Yêu cầu, đường dẫn file và chi tiết lỗi được giữ lại.
- **Kiểm soát token:** đặt riêng mức đầu vào và mức trả lời. Prompt rất ngắn có thể dài ra. *Ở chế độ tự động trong chat, model chính vẫn nhận tin nhắn gốc của bạn và nạp skill.*
- **Không đổi model:** không bao giờ chạy `/model`, nên prompt cache của bạn vẫn còn.
- **Hoạt động với:** Claude Code, Antigravity (`agy`), Gemini CLI, OpenCode, Codex, JCode, Qwen, DeepSeek Harness (Mac/Windows), GLM, Kimi và Trae.

**Tác giả:** Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com  
**Repo:** https://github.com/sufarwee/sudd-skill • **Giấy phép:** Apache-2.0

---

## Cài Đặt Nhanh

<p align="center"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/install-npx.gif" alt="Installing sudd with npx sudd-skill" width="720"><br>
<sub><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/install-npx.webm">Full video (WebM)</a></sub></p>

<img src="https://img.shields.io/badge/1-NPX%20(Node.js)-15803D?style=for-the-badge&labelColor=0F172A" height="32" alt="1. NPX (Node.js)" />

```bash
npx sudd-skill
```

*Dán → Enter → `y` → `1` → `1` → Xong*

<img src="https://img.shields.io/badge/2-CURL%20%2F%20PS1-0F766E?style=for-the-badge&labelColor=0F172A" height="32" alt="2. CURL / PowerShell" />

**macOS / Linux:**
```bash
curl -fsSL https://raw.githubusercontent.com/sufarwee/sudd-skill/main/install.sh | bash
```

**Windows (PowerShell):**
```powershell
irm https://raw.githubusercontent.com/sufarwee/sudd-skill/main/install.ps1 | iex
```

*Dán → Enter → `1` → `1` → Xong*

<img src="https://img.shields.io/badge/3-UVX%20(Python)-1D4ED8?style=for-the-badge&labelColor=0F172A" height="32" alt="3. UVX (Python)" />

```bash
uvx --from sudd-skill sudd-install
```

*Dán → Enter → `1` → `1` → Xong*

<img src="https://img.shields.io/badge/4-PIP%20(Python)-6D28D9?style=for-the-badge&labelColor=0F172A" height="32" alt="4. PIP (Python)" />

```bash
pip install sudd-skill && sudd-install
```

*Dán → Enter → `1` → `1` → Xong*

### Tùy Chọn Cài Đặt
```bash
npx sudd-skill --manual                                            # Chỉ chạy khi gọi /sudd
npx sudd-skill --output-translate                                  # Add-on: bật dịch đầu ra tùy chỉnh
npx sudd-skill --provider=agy                                      # Add-on: Gemini 4 Hydrogen (agy CLI)
npx sudd-skill --installed-only                                    # Chỉ cài cho CLI/Ứng dụng được phát hiện
npx sudd-skill --doctor                                            # Kiểm tra cài đặt, quyền và xung đột
npx sudd-skill --uninstall [--purge]                               # Gỡ sạch skill và auto-rule
npx sudd-skill --only=claude,agy,gemini,opencode,jcode,qwen,dsh,glm,kimi  # Các CLI cụ thể
```

---

## Kiến Trúc & Quy Trình

![sudd Workflow](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/sudd-workflow.svg)

![Claude Code opusplan & Alibaba Cloud Examples](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/sudd-claude-examples.svg)

## Ảnh Chụp Màn Hình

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

## Xem Trước (Claude Code & Antigravity `agy` CLI)

### Claude Code (`/model opusplan` + sub-process `haiku`)
![Claude Code sudd Preview](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/claude-code-preview.webp)

### Antigravity (`agy` CLI + `gemini-helium-low` & thống kê `-s`)
![Antigravity agy CLI sudd Preview](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/agy-cli-preview.webp)

---

## Những Gì Được Cài Đặt

- **Cấu hình:** `~/.sudd/config.json`, dùng chung cho mọi CLI. Mặc định: `level: "L1"`, `trigger_mode: "auto"`, `output_translate: false`, `output_level: "L1"`, `provider: "auto"`.
- **Auto rule:** được thêm một lần vào `CLAUDE.md`, `GEMINI.md`, `AGENTS.md` và `QWEN.md`.
- **Thống kê:** `~/.sudd/stats.json` và `history.jsonl`.
- **Skill** (`SKILL.md` + `distill.py`):

| Công cụ | Thư mục skill |
| :--- | :--- |
| Claude Code | `~/.claude/skills/sudd` |
| Antigravity (`agy`) | `~/.gemini/config/skills/sudd`, `~/.agents/skills/sudd` |
| Gemini CLI | `~/.agents/skills/sudd` |
| OpenCode | `~/.config/opencode/skills/sudd` |
| Codex CLI | `~/.codex/skills/sudd` |
| JCode | `~/.jcode/skills/sudd` |
| Qwen CLI | `~/.qwen/skills/sudd` |
| DeepSeek Harness / `dsh` | `~/.dsh/skills/sudd` (và thư mục dữ liệu của ứng dụng, nếu đã cài) |
| GLM CLI | `~/.glm/skills/sudd` |
| Kimi CLI | `~/.kimi/skills/sudd` |
| Trae | `~/.trae/skills/sudd` |

---

## Cách Hoạt Động

### Chắt lọc đầu vào

Văn bản tiếng Thái và CJK có thể tốn token gấp 2–3× so với tiếng Anh. `sudd` dịch và nén chúng bằng một model nhỏ trong một tiến trình riêng:

| Bạn dùng | Model nhỏ |
| :--- | :--- |
| Claude Code | `haiku` (`claude -p --model haiku`) |
| Antigravity | `gemini-helium-low`, dự phòng sang `gemini-helium-medium` |
| OpenCode, Codex, Qwen, DeepSeek Harness, Trae, Kimi, Gemini CLI, JCode, GLM | `auto-lite` hoặc nhà cung cấp cloud của bạn |

Để tiết kiệm hạn mức Haiku, hãy chọn Gemini 4 Hydrogen qua `agy` CLI khi cài lần đầu, bằng `--provider=agy`, hoặc bằng `/sudd provider agy`.

Mỗi lần chạy đều hiển thị lượng đã tiết kiệm:

```text
⚡ sudd [L1] ████████░░ 76% shorter prompt (est. ~142→34 tokens) • haiku
```

Tham chiếu hình ảnh và đường dẫn file được giữ đúng bước của chúng, và yêu cầu gộp nhiều việc được tách thành các tác vụ đánh số.

### Dịch đầu ra (tùy chọn)

Token đầu ra của các model hàng đầu đắt hơn token đầu vào 3–5×. Bật bằng `/sudd output on`: model chính trả lời bằng tiếng Anh, sau đó model nhỏ dịch toàn bộ câu trả lời, không tóm tắt, sang ngôn ngữ của bạn.

Khi tắt (mặc định), model chính trả lời bằng ngôn ngữ của bạn và `sudd` không can thiệp vào đầu ra.

Độ dài câu trả lời được đặt riêng, tách khỏi mức đầu vào: `/sudd output level L0|L1|L2|L3`.

**Đo thực tế:** cùng một báo lỗi trên Claude Sonnet 5.5 tốn 98 token tiếng Thái và 42 token tiếng Anh (trên Gemini Flash là 33 và 30), tháng 12/2026. Dịch câu trả lời có tiết kiệm hay không tùy model và độ dài; bước dịch cũng tốn token.

**Benchmark ban đầu (mẫu nhỏ):** câu trả lời tiếng Anh dùng ít token đầu ra của mô hình chính hơn 24–50% so với tiếng Thái. Dịch ngược chỉ có lợi khi mô hình nhỏ rẻ hơn nhiều. Hãy để tắt cho đến khi bạn tự đo. Bảng và giới hạn: [`bench/thai-output/RESULTS.md`](bench/thai-output/RESULTS.md)

### Thử nghiệm: gửi tiếng Anh ngắn cho model chính (proxy cục bộ, chỉ Claude Code)

`python3 ~/.claude/skills/sudd/scripts/sudd_proxy.py run claude` chạy một proxy cục bộ tại 127.0.0.1, chỉ viết lại prompt mới nhất thành tiếng Anh ngắn trước khi tới API, và phát lại các lượt cũ giống hệt từng byte để prompt cache còn hợp lệ. Khi có lỗi, văn bản gốc được gửi đi. Chỉ thử với `claude -p`; agy và Codex không được hỗ trợ. Số liệu thật: một yêu cầu Claude Code khoảng 98k token đầu vào (skills, công cụ, ngữ cảnh), nên việc viết lại chỉ tiết kiệm vài chục token. Không gửi gì ngoài API Anthropic bạn đã dùng.

### Nhà cung cấp khác

`distill.py` không cần gói Python nào. Chọn nhà cung cấp bằng `/sudd provider <name>`:

| Nhà cung cấp | `provider` trong cấu hình | Model lite mặc định | Xác thực / Biến môi trường |
| :--- | :--- | :--- | :--- |
| **Antigravity (`agy` CLI)** | `agy` | `gemini-helium-low` | `agy` CLI |
| **Google AI Studio** | `google` / `aistudio` | `gemini-3.5-flash-lite` | `GEMINI_API_KEY` hoặc `GOOGLE_API_KEY` |
| **Google Cloud Vertex AI** | `vertex` / `vertexai` | `google/gemini-3.5-flash-lite` | `GOOGLE_CLOUD_PROJECT` + `gcloud auth` hoặc `VERTEX_API_KEY` |
| **Cloudflare Workers AI** | `cloudflare` / `workers-ai` | `@cf/meta/llama-3.1-8b-instruct` | `CLOUDFLARE_API_TOKEN` + `CLOUDFLARE_ACCOUNT_ID` (+ `CLOUDFLARE_GATEWAY_ID` tùy chọn) |
| **Local LLM (Ollama / LM Studio)** | `local` / `ollama` / `lmstudio` | `qwen2.5:7b` | Không cần (`LOCAL_LLM_BASE` tùy chọn) |
| **Alibaba Cloud (DashScope CN)** | `alibaba` / `dashscope` | `qwen3.8-flash` | `DASHSCOPE_API_KEY` |
| **Alibaba Cloud (DashScope Intl)** | `alibaba-intl` | `qwen3.8-flash` | `DASHSCOPE_API_KEY` |
| **DeepSeek** | `deepseek` | `deepseek-chat` | `DEEPSEEK_API_KEY` |
| **Zhipu AI (GLM / BigModel)** | `zhipu` / `glm` | `glm-4.7-flash` | `ZHIPU_API_KEY` |
| **Moonshot AI (Kimi)** | `moonshot` / `kimi` | `moonshot-v1-8k` | `MOONSHOT_API_KEY` |
| **Volcano Engine (Doubao / Ark)** | `volcengine` / `doubao` | `doubao-lite-4k` | `ARK_API_KEY` |
| **MiniMax** | `minimax` | `MiniMax-Text-01` | `MINIMAX_API_KEY` |
| **SiliconFlow** | `siliconflow` | `Qwen/Qwen2.5-7B-Instruct` | `SILICONFLOW_API_KEY` |
| **Tùy chỉnh (tương thích OpenAI)** | `openai-compat` | `SUDD_MODEL` | `SUDD_API_KEY` (+ `SUDD_API_BASE`) |

Ví dụ trên Alibaba Cloud:
```bash
export DASHSCOPE_API_KEY="sk-..."
python3 ~/.claude/skills/sudd/scripts/distill.py --provider alibaba "ช่วยแก้ bug login ให้หน่อย"
```

> **API key:** truyền qua biến môi trường. `sudd` không ghi chúng vào cấu hình, và che các thông tin bí mật trong lịch sử. Nếu không muốn dùng key nào, hãy dùng `--provider=agy` hoặc `--provider=local`.

---

## Subagent và trình điều phối

Khi bật hook, mỗi subagent trong Claude Code, Codex và Qwen CLI nhận một quy tắc ngắn: không chạy lại sudd và báo cáo bằng tiếng Anh ngắn gọn. Báo cáo của agent đến agent chính nguyên vẹn. Mới chỉ chạy thử thực tế trên Claude Code.

Nếu trình điều phối khởi chạy worker thành tiến trình riêng (`claude -p`, `codex exec`...), hãy đặt `SUDD_SWARM_WORKER=1`. Nếu không, yêu cầu có chứa `in folder` có thể bị xử lý như việc với tệp và worker không bắt đầu:

```bash
D=~/.claude/skills/sudd/scripts/distill.py
python3 $D --swarm < goal.txt > brief.txt
export SUDD_SWARM_WORKER=1
claude -p "$(cat brief.txt) You are worker A." < /dev/null
```

Khi cập nhật từ phiên bản cũ, chạy lại `/sudd hook on` và mở phiên mới. [Chi tiết (tiếng Anh)](https://github.com/sufarwee/sudd-skill/blob/main/README.md#subagents-and-orchestrators)

## Cách Sử Dụng

### Mức Độ Nén (Mặc định `L1`)
| Mức | Chế độ | Hành vi |
| :--- | :--- | :--- |
| **`L0`** | **Đầy đủ chi tiết** | Dịch chính xác sang tiếng Anh kỹ thuật, không lược bỏ chi tiết nào. |
| **`L1`** | **Cân bằng *(Mặc định)*** | Tiếng Anh gọn, nén nhẹ; giữ mọi đường dẫn, lỗi và edge case. |
| **`L2`** | **Gạch đầu dòng chính** | Cấu trúc thành 3–5 gạch đầu dòng tiếng Anh ngắn gọn, giữ đủ mọi yêu cầu. |
| **`L3`** | **Cực ngắn** | Chắt lọc còn 1–3 dòng cực kỳ cô đọng (độ dài câu trả lời đặt riêng bằng `output_level`). |

### Lệnh Trong Chat & CLI
```text
/sudd <prompt>             # Chạy ngay (hoạt động ở cả chế độ auto và manual)
/sudd L0|L2|L3 <prompt>    # Ghi đè mức nén cho một prompt
/sudd set L0|L1|L2|L3      # Đặt mức mặc định trong ~/.sudd/config.json
/sudd target en|same       # en = dịch sang EN + nén (mặc định) | same = chỉ nén
/sudd output on|off        # Bật/tắt add-on dịch đầu ra
/sudd show on|off          # Hiện bản tiếng Anh của prompt, để kiểm tra hoặc học tiếng Anh (mặc định tắt). Claude Code: hook hiển thị từ mô hình nhỏ, không tốn thêm. CLI khác: mô hình chính in ra, tốn thêm token OUTPUT theo giá output của mô hình (khác nhau theo nhà cung cấp và mô hình)
/sudd trigger list|add|rm  # Từ kích hoạt: list | add <từ> | rm <từ> (tác vụ tệp và web không tốn token, xem Word-trigger)
/sudd output level L0|L1|L2|L3  # Đặt độ dài câu trả lời độc lập với mức đầu vào
/sudd output lang <code>   # Đặt ngôn ngữ đích để dịch đầu ra (auto|th|zh|ja|ko|...)
/sudd provider <name>      # Đặt nhà cung cấp backend (auto|claude|alibaba|deepseek|zhipu|...)
/sudd auto | manual        # Chuyển giữa chế độ auto chạy nền và chỉ chạy khi gọi /sudd
/sudd log                  # Lịch sử gần đây
/sudd stats daily|weekly|monthly  # Tiết kiệm theo ngày / tuần / tháng
/sudd status               # Cài đặt: nhà cung cấp, mô hình nhẹ, thanh trạng thái, hook
/sudd usage                # Token đã tiết kiệm hôm nay / hôm qua / tuần / tháng / 7 ngày gần nhất
/sudd stats                # Hoạt động: chuỗi ngày, ngày dùng nhiều nhất
/sudd config               # Mức, ngôn ngữ, dịch đầu ra
/sudd tools                # Token tiết kiệm theo công cụ (Claude Code, agy ...)
/sudd stats today|yesterday  # Token tiết kiệm hôm nay / hôm qua
/sudd stats 7|14|30         # N ngày gần nhất, mỗi CLI một dòng
/sudd                      # Menu ngắn
/sudd help all             # Danh sách tất cả lệnh
/sudd reset 7|14|30       # Chỉ giữ N ngày gần nhất (→ ~/.sudd/backup/)
/sudd reset all           # Xóa tất cả (→ ~/.sudd/backup/)
/sudd statusline on|off   # Hiện hoặc ẩn thanh trạng thái trong Claude Code, agy, Qwen CLI
/sudd hook on|off         # Tự động rút gọn và đếm mọi prompt không phải tiếng Anh (Claude Code, Codex, Qwen CLI, agy; mở phiên mới)
raw: <prompt>                  # Bỏ qua sudd cho một tin nhắn
```

Thống kê trên terminal, add-on dịch đầu ra và lịch sử (`distill.py`):
```bash
python3 ~/.claude/skills/sudd/scripts/distill.py -s                    # Tổng + phân tích theo ngày / tuần / tháng
python3 ~/.claude/skills/sudd/scripts/distill.py -s daily              # Chỉ phân tích theo ngày (còn có: weekly, monthly, --json)
python3 ~/.claude/skills/sudd/scripts/distill.py -log                  # Lịch sử gần đây (10 mục cuối)
python3 ~/.claude/skills/sudd/scripts/distill.py --statusline          # Thanh trạng thái gọn 1 dòng (kèm mức tiết kiệm hôm nay)
python3 ~/.claude/skills/sudd/scripts/distill.py --output on           # Bật add-on dịch đầu ra
python3 ~/.claude/skills/sudd/scripts/distill.py --translate-out --lang th "Done. Updated config."
python3 ~/.claude/skills/sudd/scripts/distill.py --dry-run "<prompt>"  # Xem trước meta prompt mà không gọi LLM
python3 ~/.claude/skills/sudd/scripts/distill.py --update              # Tự cập nhật skill (giữ cấu hình và thống kê)
python3 ~/.claude/skills/sudd/scripts/distill.py --update --check      # Kiểm tra phiên bản mới hơn
python3 ~/.claude/skills/sudd/scripts/distill.py -h                    # Trợ giúp
```

| Nơi xem thống kê | CLI |
|---|---|
| Thanh trạng thái (`--statusline on`) | Claude Code, Antigravity (agy), Qwen CLI |
| Dòng cuối của mỗi câu trả lời hoặc `/sudd stats` | Codex CLI, Gemini CLI, OpenCode, JCode, khác (không hỗ trợ status line tùy chỉnh) |


### Ứng dụng desktop và web

Các ứng dụng này chỉ chạy phần hướng dẫn, không chạy `distill.py`. Chat của Gemini và ChatGPT không có lệnh `/sudd`: hãy yêu cầu bằng lời bình thường.

- **ChatGPT:** dán [`APP_PROMPT.md`](https://github.com/sufarwee/sudd-skill/blob/main/APP_PROMPT.md) vào Settings → Personalization → Custom Instructions.
- **Gemini (web và ứng dụng Mac):** tại [gemini.google.com](https://gemini.google.com/), vào Customize (hoặc More) → Skills → Upload, rồi chọn [`SKILL.md`](https://github.com/sufarwee/sudd-skill/blob/main/skills/sudd/SKILL.md). Hoặc dán `APP_PROMPT.md` vào một Gem mới.
- **Ứng dụng Claude, tab Chat:** tải `SKILL.md` lên tại [Settings → Capabilities → Skills](https://claude.ai/settings/capabilities), hoặc dán `APP_PROMPT.md` vào một Project.
- **Ứng dụng Claude, tab Code** (gói trả phí): tự động nhận skill đã cài.

### Cập nhật và gỡ cài đặt

Cập nhật giữ nguyên cấu hình và thống kê của bạn.

| Cài bằng | Cập nhật | Gỡ cài đặt |
| :--- | :--- | :--- |
| `npx` | `npx --yes sudd-skill@latest` | `npx sudd-skill --uninstall --purge` |
| `uvx` | `uvx --refresh --from sudd-skill sudd-install` | `uvx --from sudd-skill sudd-install --uninstall --purge` |
| `pip` | `pip install -U sudd-skill && sudd-install` | `sudd-install --uninstall --purge && pip uninstall -y sudd-skill` |
| `curl` / `irm` | chạy lại lệnh cài đặt | `npx sudd-skill --uninstall --purge` (cần Node.js) |

Bạn cũng có thể cập nhật từ bất kỳ kiểu cài đặt nào bằng `python3 ~/.claude/skills/sudd/scripts/distill.py --update` (Claude Code).

Nếu không có Node.js, hãy xóa file thủ công, rồi xóa khối `SUDD_AUTO_RULE` khỏi `CLAUDE.md`, `GEMINI.md`, `AGENTS.md` hoặc `QWEN.md` của bạn.

Dọn file skill (macOS / Linux) (+ `~/.sudd`):
```bash
rm -rf ~/.sudd ~/.claude/skills/sudd ~/.gemini/config/skills/sudd ~/.agents/skills/sudd ~/.config/opencode/skills/sudd ~/.codex/skills/sudd ~/.jcode/skills/sudd ~/.qwen/skills/sudd ~/.dsh/skills/sudd ~/.glm/skills/sudd ~/.kimi/skills/sudd ~/.trae/skills/sudd "$HOME/Library/Application Support/DeepSeek Harness/skills/sudd"
```
Dọn file skill (Windows PowerShell) (+ `~/.sudd`):
```powershell
Remove-Item -Recurse -Force "$HOME\.sudd","$HOME\.claude\skills\sudd","$HOME\.gemini\config\skills\sudd","$HOME\.agents\skills\sudd","$HOME\.config\opencode\skills\sudd","$HOME\.codex\skills\sudd","$HOME\.jcode\skills\sudd","$HOME\.qwen\skills\sudd","$HOME\.dsh\skills\sudd","$HOME\.glm\skills\sudd","$HOME\.kimi\skills\sudd","$HOME\.trae\skills\sudd","$env:APPDATA\DeepSeek Harness\skills\sudd" -ErrorAction SilentlyContinue
```

---

**Tác giả & Người duy trì:** Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com

## Word-trigger: tác vụ không tốn token

Thêm từ kích hoạt (mặc định `in folder` / `ในโฟลเดอร์`) vào prompt, tác vụ tệp và web sẽ do Python thuần xử lý, không gọi mô hình chính (0 token, prompt cache không bị đụng tới). Việc code không nhận ra sẽ chuyển cho mô hình nhỏ nhất, chỉ đọc. Ví dụ: `find class LoginForm in folder`, `zip src in folder`. Quản lý: `/sudd trigger list|add|rm`. Bảng đầy đủ: [README.md](README.md#word-trigger-file-and-web-dev-chores-that-cost-no-tokens)
### Từ kích hoạt mặc định, cảnh báo và giới hạn

`/sudd trigger list` hiện mọi từ kích hoạt. Mặc định: `in folder`, `ในโฟลเดอร์` và các từ git `commit เลย`, `push เลย`, `commit push เลย` (cả prompt: commit tệp đã stage / commit rồi push; không bao giờ tự stage).

- **Không bắt đầu bằng `/`.** Claude Code đọc `/...` là lệnh riêng của nó; `/push เลย` không chạy. Chỉ `/sudd ...` hợp lệ.
- Khoảng trắng trong từ git không quan trọng (`push เลย`, `pushเลย`); ký tự độ rộng bằng 0 bị bỏ qua.
- Cả prompt phải khớp: `push เลยนะ` không phải từ kích hoạt, sẽ đến mô hình và tốn token.
- Không thêm từ kích hoạt trùng với từ của tác vụ (`zip`, `unzip`, `mkdir`, `move`, `git status`): sudd xoá từ kích hoạt trước khi so khớp nên tác vụ đó hết khớp.
- Danh sách tự đặt thay thế hoàn toàn mặc định; thêm bằng `/sudd trigger add "<từ>"`.

Mới: `move demo to demo2 in folder` / `ย้าย demo ไป demo2 ในโฟลเดอร์` chỉ đổi tên trong thư mục hiện tại và không bao giờ ghi đè.

Không làm được với 0 token: xoá, ghi đè, commit với thông điệp riêng (`/sudd commit <msg>`), `git worktree`, tạo/xoá branch, `stash`, `reset`, `rebase` và mọi thứ không có trong bảng. Hãy gõ bình thường (tốn token) hoặc chạy trong terminal bằng `!<lệnh>`.

<!-- sudd-v1.17-sync -->
### Cách thêm hoặc tạo word trigger mới

**A. Thêm từ trigger (không cần code, 1 phút)**

1. Chọn một cụm ngắn không phải từ chore (không dùng `zip`, `unzip`, `mkdir`, `move`, `git status`). Ví dụ: `in project`
2. Chạy `/sudd trigger add "in project"` (trong Claude Code chạy với 0 token; `/sudd wordtrigger add ...` cũng được)
3. Kiểm tra: `/sudd trigger list` hiện mọi từ, các từ git và mọi chore
4. Dùng trong câu: `list todo in project`
5. Xóa bất cứ lúc nào: `/sudd trigger rm "in project"`

Có hiệu lực ngay ở prompt kế tiếp: không cần khởi động lại hay cài lại. Danh sách lưu trong `~/.sudd/config.json` và `/sudd update` giữ nguyên.

Từ trigger chỉ chuyển prompt sang đường chạy cục bộ. Việc làm được do các chore quyết định. Muốn dạy sudd việc mới, hãy tạo chore (B).

**B. Tạo chore mới (code, dành cho lập trình viên)**

1. Mở `skills/sudd/scripts/distill.py` và viết hàm `fn(m, text, cwd) -> str` (mẫu: `_mkdir` hoặc `_mv`)
2. Thêm một dòng `(regex, fn)` vào `CHORES`. Khớp đầu tiên thắng, nên đặt quy tắc cụ thể trước quy tắc chung. Đặt tên thứ cần tìm là `(?P<n>...)`
3. Giữ an toàn: chỉ trong `cwd` (`_is_within`), không xóa hay ghi đè, giới hạn đầu ra, trả về `None` khi không chắc
4. Thêm prompt và dòng mong đợi vào `test_web_dev_chores` trong `tests/test_plugin_hook.py`, rồi chạy `python3 -m unittest discover -s tests`
5. Chép script vào `~/.claude/skills/sudd/scripts/`. Hiệu lực ở prompt kế tiếp, không cần khởi động lại: hook chạy tiến trình mới cho mỗi prompt

```python
def _hello(m, text, cwd):
    return f"hello {m.group('n')}"

# in CHORES, before the general rules:
(r"(?:^|\s)hello\s+(?P<n>\w+)", _hello),
```

## Ứng dụng Desktop & Web (v1.17.0)

- **Git 0-token (chỉ hook Claude Code 100%):** `/sudd push` (hoặc `git push` chính xác) và `/sudd commit <msg>` (chỉ file đã stage, không auto-add). Không hỗ trợ trên `agy` hoặc ứng dụng desktop.
- **Ứng dụng Desktop (Local MCP — một phần):** Không có pre-submit hook — văn bản gốc đi thẳng vào model chính trước. MCP chỉ phục vụ UX/công cụ/thống kê.
- **Giảm token đầu vào thật sự (gói miễn phí):** **Hotkey macOS (`hotkey/`, `⌥⇧S`)** cho mọi app/web, hoặc **tiện ích trình duyệt (`extension/`: Chrome, Brave, Edge, Arc, Vivaldi, Opera, Firefox)** — bật Developer mode rồi *Load unpacked* thư mục `extension/` — chỉ hỗ trợ: `claude.ai`, `chatgpt.com`, `gemini.google.com`, `meta.ai`, `chat.qwen.ai`, `chat.deepseek.com`, `kimi.com`, `manus.im`. Firefox và tải xuống: [hướng dẫn (EN)](https://sufarwee.github.io/sudd-skill/web-guide.html#extension).
- **Web/Chat khác (Qwen, DeepSeek, v.v.):** Chỉ prompt qua `APP_PROMPT.md` (không script cục bộ, không thống kê `~/.sudd/`).

<p align="center">
  <a href="https://scanqr.public-a-cloud1p.ascendmoney.io/?code=00020101021129390016A00000067701011103151400008280904485802TH530376463042D9E"><img src="https://img.shields.io/badge/%E2%98%95-Buy%20me%20a%20coffee-ff9d2e?style=for-the-badge&labelColor=0b0b0c" height="34" alt="Buy me a coffee"></a><br><br>
  <img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/web-suddskill/assets/promptpay-qr.png" width="260" alt="PromptPay QR · Sufarwee Dunyamat"><br>
  <sub>Scan with PromptPay (Thai banking apps), or tap the button for TrueMoney · Sufarwee Dunyamat</sub>
</p>
