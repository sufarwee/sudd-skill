# sudd (`/sudd`)

[![Packaging & Installer Check](https://github.com/sufarwee/sudd-skill/actions/workflows/check.yml/badge.svg)](https://github.com/sufarwee/sudd-skill/actions/workflows/check.yml)
[![npm version](https://img.shields.io/npm/v/sudd-skill.svg)](https://www.npmjs.com/package/sudd-skill)
[![npm downloads](https://img.shields.io/npm/dm/sudd-skill.svg)](https://www.npmjs.com/package/sudd-skill)
[![PyPI version](https://img.shields.io/pypi/v/sudd-skill.svg)](https://pypi.org/project/sudd-skill/)
[![PyPI downloads](https://img.shields.io/pypi/dm/sudd-skill.svg)](https://pypi.org/project/sudd-skill/)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](https://github.com/sufarwee/sudd-skill/blob/main/LICENSE)

<sub>**语言:** [EN](https://github.com/sufarwee/sudd-skill/blob/main/README.md) | [ไทย](https://github.com/sufarwee/sudd-skill/blob/main/README.th.md) | **中文** | [日本語](https://github.com/sufarwee/sudd-skill/blob/main/README.ja.md) | [한국어](https://github.com/sufarwee/sudd-skill/blob/main/README.ko.md) | [العربية](https://github.com/sufarwee/sudd-skill/blob/main/README.ar.md) | [Melayu](https://github.com/sufarwee/sudd-skill/blob/main/README.ms.md) | [Indonesia](https://github.com/sufarwee/sudd-skill/blob/main/README.id.md) | [Tiếng Việt](https://github.com/sufarwee/sudd-skill/blob/main/README.vi.md) | [Русский](https://github.com/sufarwee/sudd-skill/blob/main/README.ru.md) | [Deutsch](https://github.com/sufarwee/sudd-skill/blob/main/README.de.md) | [Français](https://github.com/sufarwee/sudd-skill/blob/main/README.fr.md) | [Italiano](https://github.com/sufarwee/sudd-skill/blob/main/README.it.md) | [Español](https://github.com/sufarwee/sudd-skill/blob/main/README.es.md)</sub>

> **用你自己的语言写提示词，主模型收到的是简短的英文规范。**

`sudd` 在旁路使用一个小模型，把泰语、中文、日语、阿拉伯语、俄语或冗长的英语提示词转换为结构化的技术规范。

- **删减废话：** 去掉问候语、客套话和重复内容（`L1` 及以上级别）。需求、文件路径和错误细节保留。
- **控制 token：** 输入级别和回复级别分别设置。非常短的提示词可能反而变长。*在聊天自动模式下，主模型仍会收到你的原始消息并加载该 skill。*
- **不切换模型：** 从不执行 `/model`，因此提示缓存得以保留。
- **支持：** Claude Code、Antigravity (`agy`)、Gemini CLI、OpenCode、Codex、JCode、Qwen、DeepSeek Harness (Mac/Windows)、GLM、Kimi 和 Trae。

**作者:** Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com  
**仓库:** https://github.com/sufarwee/sudd-skill • **许可证:** Apache-2.0

---

## 快速安装

<p align="center"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/install-npx.gif" alt="Installing sudd with npx sudd-skill" width="720"><br>
<sub><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/install-npx.webm">Full video (WebM)</a></sub></p>

<img src="https://img.shields.io/badge/1-NPX%20(Node.js)-15803D?style=for-the-badge&labelColor=0F172A" height="32" alt="1. NPX (Node.js)" />

```bash
npx sudd-skill
```

*粘贴 → Enter → `y` → `1` → `1` → 完成*

<img src="https://img.shields.io/badge/2-CURL%20%2F%20PS1-0F766E?style=for-the-badge&labelColor=0F172A" height="32" alt="2. CURL / PowerShell" />

**macOS / Linux:**
```bash
curl -fsSL https://raw.githubusercontent.com/sufarwee/sudd-skill/main/install.sh | bash
```

**Windows (PowerShell):**
```powershell
irm https://raw.githubusercontent.com/sufarwee/sudd-skill/main/install.ps1 | iex
```

*粘贴 → Enter → `1` → `1` → 完成*

<img src="https://img.shields.io/badge/3-UVX%20(Python)-1D4ED8?style=for-the-badge&labelColor=0F172A" height="32" alt="3. UVX (Python)" />

```bash
uvx --from sudd-skill sudd-install
```

*粘贴 → Enter → `1` → `1` → 完成*

<img src="https://img.shields.io/badge/4-PIP%20(Python)-6D28D9?style=for-the-badge&labelColor=0F172A" height="32" alt="4. PIP (Python)" />

```bash
pip install sudd-skill && sudd-install
```

*粘贴 → Enter → `1` → `1` → 完成*

### 安装选项
```bash
npx sudd-skill --manual                                            # 仅在使用 /sudd 时运行
npx sudd-skill --output-translate                                  # Add-on：启用自定义输出翻译
npx sudd-skill --provider=agy                                      # Add-on: Gemini 4 Hydrogen (agy CLI)
npx sudd-skill --installed-only                                    # 仅为检测到的 CLI/应用安装
npx sudd-skill --doctor                                            # 检查安装、权限与冲突
npx sudd-skill --uninstall [--purge]                               # 干净移除技能与自动规则
npx sudd-skill --only=claude,agy,gemini,opencode,jcode,qwen,dsh,glm,kimi  # 指定 CLI
```

---

## 架构与工作流程

![sudd Workflow](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/sudd-workflow.svg)

![Claude Code opusplan & Alibaba Cloud Examples](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/sudd-claude-examples.svg)

## 截图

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

## 预览（Claude Code 与 Antigravity `agy` CLI）

### Claude Code (`/model opusplan` + `haiku` sub-process)
![Claude Code sudd Preview](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/claude-code-preview.webp)

### Antigravity (`agy` CLI + `gemini-helium-low` & `-s` stats)
![Antigravity agy CLI sudd Preview](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/agy-cli-preview.webp)

---

## 安装内容

- **配置：** `~/.sudd/config.json`，所有 CLI 共享。默认值：`level: "L1"`、`trigger_mode: "auto"`、`output_translate: false`, `output_level: "L1"`、`provider: "auto"`。
- **自动规则：** 一次性添加到 `CLAUDE.md`、`GEMINI.md`、`AGENTS.md` 和 `QWEN.md`。
- **统计：** `~/.sudd/stats.json` 和 `history.jsonl`。
- **技能**（`SKILL.md` + `distill.py`）：

| 工具 | 技能目录 |
| :--- | :--- |
| Claude Code | `~/.claude/skills/sudd` |
| Antigravity (`agy`) | `~/.gemini/config/skills/sudd`, `~/.agents/skills/sudd` |
| Gemini CLI | `~/.agents/skills/sudd` |
| OpenCode | `~/.config/opencode/skills/sudd` |
| Codex CLI | `~/.codex/skills/sudd` |
| JCode | `~/.jcode/skills/sudd` |
| Qwen CLI | `~/.qwen/skills/sudd` |
| DeepSeek Harness / `dsh` | `~/.dsh/skills/sudd`（以及应用的数据目录，如已安装） |
| GLM CLI | `~/.glm/skills/sudd` |
| Kimi CLI | `~/.kimi/skills/sudd` |
| Trae | `~/.trae/skills/sudd` |

---

## 工作原理

### 输入提炼

泰语和中日韩文本消耗的 token 可能是英语的 2–3×。`sudd` 在独立进程中用小模型对其进行翻译和压缩：

| 你使用的工具 | 小模型 |
| :--- | :--- |
| Claude Code | `haiku` (`claude -p --model haiku`) |
| Antigravity | `gemini-helium-low`，回退到 `gemini-helium-medium` |
| OpenCode, Codex, Qwen, DeepSeek Harness, Trae, Kimi, Gemini CLI, JCode, GLM | `auto-lite` 或你的云提供商 |

如需节省 Haiku 额度，可在首次安装时选择通过 `agy` CLI 使用 Gemini 4 Hydrogen，或使用 `--provider=agy`，或使用 `/sudd provider agy`。

每次运行都会显示节省量：

```text
⚡ sudd [L1] ████████░░ 76% shorter prompt (est. ~142→34 tokens) • haiku
```

图片引用和文件路径与其所属步骤保持在一起，复合请求会拆分为带编号的任务。

### 输出翻译（可选）

旗舰模型的输出 token 价格是输入 token 的 3–5×。用 `/sudd output on` 开启：主模型用英语回答，然后由小模型将完整回答翻译成你的语言，不做总结。

关闭时（默认），主模型用你的语言回复，`sudd` 不处理输出。

回复长度与输入级别分开设置：`/sudd output level L0|L1|L2|L3`。

**实测：** 同一条缺陷报告在 Claude Sonnet 5.5 上泰语为 98 个 token，英语 42 个（Gemini Flash 上为 33 和 30），2026 年 12 月。翻译回复能否省钱取决于模型和回复长度，翻译步骤本身也消耗 token。

**早期基准测试 (小样本)：** 英文回答比泰文回答少用 24%–50% 的主模型输出 token。只有当小模型便宜得多时，翻译回来才划算。在你自己测过之前请保持关闭。表格与局限： [`bench/thai-output/RESULTS.md`](bench/thai-output/RESULTS.md)

### 实验性：向主模型发送简短英文（本地代理，仅 Claude Code）

`python3 ~/.claude/skills/sudd/scripts/sudd_proxy.py run claude` 会在 127.0.0.1 启动本地代理，只把最新一条提示改写为简短英文再发给 API，之前的轮次按字节原样重放，使提示缓存保持有效。出错时发送原文。仅用 `claude -p` 测试过；不支持 agy 和 Codex。实测数字：一次 Claude Code 请求约 98k 输入 token（skills、工具、上下文），所以改写只能节省几十个 token。除您已在使用的 Anthropic API 外，不会向任何地方发送内容。

### 其他提供商

`distill.py` 不需要任何 Python 包。用 `/sudd provider <name>` 选择提供商：

| 提供商 | `provider` 配置值 | 默认轻量模型 | 认证 / 环境变量 |
| :--- | :--- | :--- | :--- |
| **Antigravity (`agy` CLI)** | `agy` | `gemini-helium-low` | `agy` CLI |
| **Google AI Studio** | `google` / `aistudio` | `gemini-3.5-flash-lite` | `GEMINI_API_KEY` 或 `GOOGLE_API_KEY` |
| **Google Cloud Vertex AI** | `vertex` / `vertexai` | `google/gemini-3.5-flash-lite` | `GOOGLE_CLOUD_PROJECT` + `gcloud auth` 或 `VERTEX_API_KEY` |
| **Cloudflare Workers AI** | `cloudflare` / `workers-ai` | `@cf/meta/llama-3.1-8b-instruct` | `CLOUDFLARE_API_TOKEN` + `CLOUDFLARE_ACCOUNT_ID`（+ 可选 `CLOUDFLARE_GATEWAY_ID`） |
| **Local LLM (Ollama / LM Studio)** | `local` / `ollama` / `lmstudio` | `qwen2.5:7b` | 无（`LOCAL_LLM_BASE` 可选） |
| **Alibaba Cloud (DashScope CN)** | `alibaba` / `dashscope` | `qwen3.8-flash` | `DASHSCOPE_API_KEY` |
| **Alibaba Cloud (DashScope Intl)** | `alibaba-intl` | `qwen3.8-flash` | `DASHSCOPE_API_KEY` |
| **DeepSeek** | `deepseek` | `deepseek-chat` | `DEEPSEEK_API_KEY` |
| **Zhipu AI (GLM / BigModel)** | `zhipu` / `glm` | `glm-4.7-flash` | `ZHIPU_API_KEY` |
| **Moonshot AI (Kimi)** | `moonshot` / `kimi` | `moonshot-v1-8k` | `MOONSHOT_API_KEY` |
| **Volcano Engine (Doubao / Ark)** | `volcengine` / `doubao` | `doubao-lite-4k` | `ARK_API_KEY` |
| **MiniMax** | `minimax` | `MiniMax-Text-01` | `MINIMAX_API_KEY` |
| **SiliconFlow** | `siliconflow` | `Qwen/Qwen2.5-7B-Instruct` | `SILICONFLOW_API_KEY` |
| **Custom OpenAI-Compatible** | `openai-compat` | `SUDD_MODEL` | `SUDD_API_KEY` (+ `SUDD_API_BASE`) |

Alibaba Cloud 示例：
```bash
export DASHSCOPE_API_KEY="sk-..."
python3 ~/.claude/skills/sudd/scripts/distill.py --provider alibaba "ช่วยแก้ bug login ให้หน่อย"
```

> **API 密钥：** 通过环境变量传入。`sudd` 不会将其写入配置，并会在历史记录中遮盖敏感信息。如果完全不想使用密钥，请用 `--provider=agy` 或 `--provider=local`。

---

## 子代理与编排器

启用 hook 后，Claude Code、Codex 和 Qwen CLI 的每个子代理都会收到一条简短规则：不要再次运行 sudd，并用简洁的英文汇报。代理的报告会原样送达主代理。目前仅在 Claude Code 中实际运行测试过。

如果编排器以独立进程启动 worker（`claude -p`、`codex exec` 等），请设置 `SUDD_SWARM_WORKER=1`。否则，包含 `in folder` 的任务可能被当作文件操作处理，worker 不会启动：

```bash
D=~/.claude/skills/sudd/scripts/distill.py
python3 $D --swarm < goal.txt > brief.txt
export SUDD_SWARM_WORKER=1
claude -p "$(cat brief.txt) You are worker A." < /dev/null
```

从旧版本更新后，请再次运行 `/sudd hook on` 并打开新会话。 [详细说明（英文）](https://github.com/sufarwee/sudd-skill/blob/main/README.md#subagents-and-orchestrators)

## 使用方法

### 压缩级别（默认 `L1`）
| 级别 | 模式 | 行为 |
| :--- | :--- | :--- |
| **`L0`** | **Full Detail** | 准确的技术英语翻译，不省略任何细节。 |
| **`L1`** | **Balanced *（默认）*** | 轻度压缩的简练英语；保留所有路径、错误和边界情况。 |
| **`L2`** | **Key Bullets** | 整理为 3–5 条简洁的英语要点，保留每一项需求。 |
| **`L3`** | **Ultra Short** | 提炼为 1–3 行极简内容（回复长度由 `output_level` 单独设置）。 |

### 聊天内与 CLI 命令
```text
/sudd <prompt>             # 立即运行（auto 和 manual 模式均可用）
/sudd L0|L2|L3 <prompt>    # 为单条提示词覆盖压缩级别
/sudd set L0|L1|L2|L3      # 在 ~/.sudd/config.json 中设置默认级别
/sudd target en|same       # en = 译为英语并压缩（默认） | same = 仅压缩
/sudd output on|off        # 开关输出翻译 add-on
/sudd show on|off          # 显示提示词的英文版本，用于检查或学习英语 (默认关闭)。Claude Code: 由 hook 显示小模型的结果，无额外成本。其他 CLI: 由主模型输出，会按该模型的输出单价额外消耗 OUTPUT token (因提供方和模型而异)
/sudd trigger list|add|rm  # 触发词: list | add <词> | rm <词> (零 token 的文件和 Web 任务，见 Word-trigger)
/sudd output level L0|L1|L2|L3  # 独立于输入级别设置回复详略
/sudd output lang <code>   # 设置输出翻译目标语言 (auto|th|zh|ja|ko|...)
/sudd provider <name>      # 设置后端提供商 (auto|claude|alibaba|deepseek|zhipu|...)
/sudd auto | manual        # 在后台自动模式与仅 /sudd 之间切换
/sudd log                  # 最近的历史
/sudd stats daily|weekly|monthly  # 按日 / 周 / 月的节省
/sudd status               # 设置: 提供方、轻量模型、状态栏、hook
/sudd usage                # 节省的 token 今天 / 昨天 / 本周 / 本月 / 最近 7 天
/sudd stats                # 活动: 连续天数、最活跃的一天
/sudd config               # 级别、语言、输出翻译
/sudd tools                # 按工具统计节省的 token (Claude Code, agy ...)
/sudd stats today|yesterday  # 今天 / 昨天节省的 token
/sudd stats 7|14|30         # 最近 N 天，每个 CLI 一行
/sudd                      # 简短菜单
/sudd help all             # 全部命令列表
/sudd reset 7|14|30       # 只保留最近 N 天 (→ ~/.sudd/backup/)
/sudd reset all           # 全部清除 (→ ~/.sudd/backup/)
/sudd statusline on|off   # 在 Claude Code, agy, Qwen CLI 中显示或隐藏状态栏
/sudd hook on|off         # 自动压缩并统计每条非英文提示 (Claude Code, Codex, Qwen CLI, agy；请新开会话)
raw: <prompt>                  # 单条消息跳过 sudd
```

终端统计、输出翻译 add-on 与历史记录（`distill.py`）：
```bash
python3 ~/.claude/skills/sudd/scripts/distill.py -s                    # 总体 + 每日 / 每周 / 每月明细
python3 ~/.claude/skills/sudd/scripts/distill.py -s daily              # 仅每日明细（另有：weekly、monthly、--json）
python3 ~/.claude/skills/sudd/scripts/distill.py -log                  # 最近历史（最后 10 条）
python3 ~/.claude/skills/sudd/scripts/distill.py --statusline          # 精简单行状态栏（含今日节省量）
python3 ~/.claude/skills/sudd/scripts/distill.py --output on           # 启用输出翻译 add-on
python3 ~/.claude/skills/sudd/scripts/distill.py --translate-out --lang th "Done. Updated config."
python3 ~/.claude/skills/sudd/scripts/distill.py --dry-run "<prompt>"  # 预览 meta prompt，不调用 LLM
python3 ~/.claude/skills/sudd/scripts/distill.py --update              # 自动更新技能（保留配置与统计）
python3 ~/.claude/skills/sudd/scripts/distill.py --update --check      # 检查是否有新版本
python3 ~/.claude/skills/sudd/scripts/distill.py -h                    # 帮助
```

| 统计显示位置 | CLI |
|---|---|
| 状态栏 (`--statusline on`) | Claude Code, Antigravity (agy), Qwen CLI |
| 每条回复的最后一行，或 `/sudd stats` | Codex CLI, Gemini CLI, OpenCode, JCode, 其他 (不支持自定义状态栏) |


### 桌面与网页应用

这些应用只执行指令文本，不运行 `distill.py`。 Gemini 和 ChatGPT 聊天中没有 `/sudd` 命令，请直接用普通语言提出。

- **ChatGPT：** 将 [`APP_PROMPT.md`](https://github.com/sufarwee/sudd-skill/blob/main/APP_PROMPT.md) 粘贴到 Settings → Personalization → Custom Instructions。
- **Gemini（网页和 Mac 应用）：** 在 [gemini.google.com](https://gemini.google.com/) 进入 Customize（或 More）→ Skills → Upload，选择 [`SKILL.md`](https://github.com/sufarwee/sudd-skill/blob/main/skills/sudd/SKILL.md)。或将 `APP_PROMPT.md` 粘贴到新的 Gem 中。
- **Claude 应用，Chat 标签页：** 在 [Settings → Capabilities → Skills](https://claude.ai/settings/capabilities) 上传 `SKILL.md`，或将 `APP_PROMPT.md` 粘贴到某个 Project。
- **Claude 应用，Code 标签页**（付费套餐）：自动识别已安装的技能。

### 更新与卸载

更新会保留你的配置和统计。

| 安装方式 | 更新 | 卸载 |
| :--- | :--- | :--- |
| `npx` | `npx --yes sudd-skill@latest` | `npx sudd-skill --uninstall --purge` |
| `uvx` | `uvx --refresh --from sudd-skill sudd-install` | `uvx --from sudd-skill sudd-install --uninstall --purge` |
| `pip` | `pip install -U sudd-skill && sudd-install` | `sudd-install --uninstall --purge && pip uninstall -y sudd-skill` |
| `curl` / `irm` | 重新运行安装命令 | `npx sudd-skill --uninstall --purge`（需要 Node.js） |

任何安装方式都可以用 `python3 ~/.claude/skills/sudd/scripts/distill.py --update` (Claude Code) 更新。

没有 Node.js 时，请手动删除文件，然后从 `CLAUDE.md`、`GEMINI.md`、`AGENTS.md` 或 `QWEN.md` 中移除 `SUDD_AUTO_RULE` 块。

清理技能文件（macOS / Linux） (+ `~/.sudd`)：
```bash
rm -rf ~/.sudd ~/.claude/skills/sudd ~/.gemini/config/skills/sudd ~/.agents/skills/sudd ~/.config/opencode/skills/sudd ~/.codex/skills/sudd ~/.jcode/skills/sudd ~/.qwen/skills/sudd ~/.dsh/skills/sudd ~/.glm/skills/sudd ~/.kimi/skills/sudd ~/.trae/skills/sudd "$HOME/Library/Application Support/DeepSeek Harness/skills/sudd"
```
清理技能文件（Windows PowerShell） (+ `~/.sudd`)：
```powershell
Remove-Item -Recurse -Force "$HOME\.sudd","$HOME\.claude\skills\sudd","$HOME\.gemini\config\skills\sudd","$HOME\.agents\skills\sudd","$HOME\.config\opencode\skills\sudd","$HOME\.codex\skills\sudd","$HOME\.jcode\skills\sudd","$HOME\.qwen\skills\sudd","$HOME\.dsh\skills\sudd","$HOME\.glm\skills\sudd","$HOME\.kimi\skills\sudd","$HOME\.trae\skills\sudd","$env:APPDATA\DeepSeek Harness\skills\sudd" -ErrorAction SilentlyContinue
```

---

**作者与维护者:** Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com

## Word-trigger: 零 token 任务

在提示词里加入触发词 (默认 `in folder` / `ในโฟลเดอร์`)，文件和 Web 任务由纯 Python 完成，不调用主模型 (0 token，提示缓存不受影响)。代码无法识别的交给最小模型，只读。示例: `find class LoginForm in folder`, `zip src in folder`。管理: `/sudd trigger list|add|rm`。完整表格: [README.md](README.md#word-trigger-file-and-web-dev-chores-that-cost-no-tokens)
### 默认触发词、注意事项与做不到的事

`/sudd trigger list` 显示所有触发词。默认：`in folder`、`ในโฟลเดอร์` 以及 git 词 `commit เลย`、`push เลย`、`commit push เลย`（整条提示词：提交已暂存文件 / 提交后推送，绝不替你暂存）。

- **不要以 `/` 开头。** Claude Code 把 `/...` 当作自己的斜杠命令，`/push เลย` 无效。只有 `/sudd ...` 可用。
- git 词中的空格无所谓（`push เลย`、`pushเลย`），零宽字符会被忽略。
- 必须整条提示词匹配：`push เลยนะ` 不是触发词，会交给模型并消耗 token。
- 不要添加与任务词相同的触发词（`zip`、`unzip`、`mkdir`、`move`、`git status`）：sudd 匹配前会先删掉触发词，该任务就无法匹配。
- 自己设置的列表会完全替换默认值；用 `/sudd trigger add "<词>"` 添加。

新增：`move demo to demo2 in folder` / `ย้าย demo ไป demo2 ในโฟลเดอร์` 只在当前文件夹内重命名/移动，绝不覆盖。

0 token 做不到：删除、覆盖、自定义消息提交（用 `/sudd commit <msg>`）、`git worktree`、创建/删除分支、`stash`、`reset`、`rebase`，以及表中没有的一切。请用普通句子提出（消耗 token），或在终端用 `!<命令>` 执行。

<!-- sudd-v1.17-sync -->
### 如何添加或创建新的 word trigger

**A. 添加触发词(无需代码,1 分钟)**

1. 选一个不是 chore 词的短语(不要用 `zip`、`unzip`、`mkdir`、`move`、`git status`)。例如:`in project`
2. 运行 `/sudd trigger add "in project"`(在 Claude Code 中 0 token;`/sudd wordtrigger add ...` 也可以)
3. 检查:`/sudd trigger list` 会列出所有词、git 词和所有 chore
4. 在句子中使用:`list todo in project`
5. 随时删除:`/sudd trigger rm "in project"`

下一条提示词起立即生效:无需重启或重装。列表保存在 `~/.sudd/config.json`,`/sudd update` 会保留它。

触发词只是把提示词切换到本地路径。能做什么由 chore 决定。要让 sudd 学会新任务,请创建 chore(B)。

**B. 创建新的 chore(代码,面向开发者)**

1. 打开 `skills/sudd/scripts/distill.py`,编写函数 `fn(m, text, cwd) -> str`(参考 `_mkdir` 或 `_mv`)
2. 在 `CHORES` 中添加一行 `(regex, fn)`。第一个匹配者优先,所以具体规则放在通用规则之前。把要查找的内容命名为 `(?P<n>...)`
3. 保持安全:只在 `cwd` 内(`_is_within`),绝不删除或覆盖,限制输出长度,拿不准就返回 `None`
4. 在 `tests/test_plugin_hook.py` 的 `test_web_dev_chores` 中加入提示词和期望输出,然后运行 `python3 -m unittest discover -s tests`
5. 把脚本复制到 `~/.claude/skills/sudd/scripts/`。无需重启,下一条提示词即生效:hook 每次提示词都会启动新进程

```python
def _hello(m, text, cwd):
    return f"hello {m.group('n')}"

# in CHORES, before the general rules:
(r"(?:^|\s)hello\s+(?P<n>\w+)", _hello),
```

## 桌面应用与 Web (v1.17.0)

- **0-token Git（仅 Claude Code hook 100%）：** `/sudd push`（或精确匹配 `git push`）和 `/sudd commit <msg>`（仅提交已 stage 的改动，不自动 add）。`agy` 与桌面应用不支持。
- **桌面应用（Local MCP — 部分支持）：** 无发送前 hook，原文会先进入主模型；MCP 仅用于 UX/工具/统计。
- **真正减少输入 token（免费版可用）：** 使用 **macOS Hotkey（`hotkey/`，`⌥⇧S`）**（通用任意应用/网页），或 **浏览器扩展（`extension/`：Chrome、Brave、Edge、Arc、Vivaldi、Opera、Firefox）**（开启 Developer mode 后 *Load unpacked* 加载 `extension/`）。仅支持：`claude.ai`、`chatgpt.com`、`gemini.google.com`、`meta.ai`、`chat.qwen.ai`、`chat.deepseek.com`、`kimi.com`、`manus.im`。 Firefox 与下载：[指南 (EN)](https://sufarwee.github.io/sudd-skill/web-guide.html#extension).
- **其他网页/聊天（Qwen、DeepSeek 等）：** 仅支持 `APP_PROMPT.md`（无本地脚本与 `~/.sudd/` 统计）。

<p align="center">
  <a href="https://scanqr.public-a-cloud1p.ascendmoney.io/?code=00020101021129390016A00000067701011103151400008280904485802TH530376463042D9E"><img src="https://img.shields.io/badge/%E2%98%95-Buy%20me%20a%20coffee-ff9d2e?style=for-the-badge&labelColor=0b0b0c" height="34" alt="Buy me a coffee"></a><br><br>
  <img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/web-suddskill/assets/promptpay-qr.png" width="260" alt="PromptPay QR · Sufarwee Dunyamat"><br>
  <sub>Scan with PromptPay (Thai banking apps), or tap the button for TrueMoney · Sufarwee Dunyamat</sub>
</p>
