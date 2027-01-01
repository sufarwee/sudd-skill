<p align="center">
  <a href="https://sufarwee.github.io/sudd-skill/">
    <img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/web-suddskill/assets/logo/mark-stack.svg" width="96" height="96" alt="sudd logo">
  </a>
</p>
<h1 align="center">sudd (<code>/sudd</code>)</h1>
<p align="center">
  <a href="https://sufarwee.github.io/sudd-skill/"><img src="https://img.shields.io/badge/Website-sufarwee.github.io%2Fsudd--skill-ffc61a?style=for-the-badge&labelColor=0b0b0c" height="30" alt="Website"></a>
  <a href="https://sufarwee.github.io/sudd-skill/th/"><img src="https://img.shields.io/badge/ภาษาไทย-Website%20TH-232328?style=for-the-badge&labelColor=0b0b0c" height="30" alt="Website Thai"></a>
  <a href="https://scanqr.public-a-cloud1p.ascendmoney.io/?code=00020101021129390016A00000067701011103151400008280904485802TH530376463042D9E"><img src="https://img.shields.io/badge/%E2%98%95-Buy%20me%20a%20coffee-ff9d2e?style=for-the-badge&labelColor=0b0b0c" height="34" alt="Buy me a coffee"></a>
</p>

[![Packaging & Installer Check](https://github.com/sufarwee/sudd-skill/actions/workflows/check.yml/badge.svg)](https://github.com/sufarwee/sudd-skill/actions/workflows/check.yml)
[![npm version](https://img.shields.io/npm/v/sudd-skill.svg)](https://www.npmjs.com/package/sudd-skill)
[![npm downloads](https://img.shields.io/npm/dm/sudd-skill.svg)](https://www.npmjs.com/package/sudd-skill)
[![PyPI version](https://img.shields.io/pypi/v/sudd-skill.svg)](https://pypi.org/project/sudd-skill/)
[![PyPI downloads](https://img.shields.io/pypi/dm/sudd-skill.svg)](https://pypi.org/project/sudd-skill/)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](https://github.com/sufarwee/sudd-skill/blob/main/LICENSE)

<sub>**Languages:** **EN** | [ไทย](https://github.com/sufarwee/sudd-skill/blob/main/README.th.md) | [中文](https://github.com/sufarwee/sudd-skill/blob/main/README.zh-CN.md) | [日本語](https://github.com/sufarwee/sudd-skill/blob/main/README.ja.md) | [한국어](https://github.com/sufarwee/sudd-skill/blob/main/README.ko.md) | [العربية](https://github.com/sufarwee/sudd-skill/blob/main/README.ar.md) | [Melayu](https://github.com/sufarwee/sudd-skill/blob/main/README.ms.md) | [Indonesia](https://github.com/sufarwee/sudd-skill/blob/main/README.id.md) | [Tiếng Việt](https://github.com/sufarwee/sudd-skill/blob/main/README.vi.md) | [Русский](https://github.com/sufarwee/sudd-skill/blob/main/README.ru.md) | [Deutsch](https://github.com/sufarwee/sudd-skill/blob/main/README.de.md) | [Français](https://github.com/sufarwee/sudd-skill/blob/main/README.fr.md) | [Italiano](https://github.com/sufarwee/sudd-skill/blob/main/README.it.md) | [Español](https://github.com/sufarwee/sudd-skill/blob/main/README.es.md)</sub>

> **Prompt in your own language. Your main model gets a short English spec.**

`sudd` turns a prompt in Thai, Chinese, Japanese, Arabic, Russian, or long-winded English into a structured technical spec, using a small model on the side.

- **Cuts filler words:** greetings, politeness, and repetition are dropped (level `L1` and up). Requirements, file paths, and error details stay.
- **Token control:** set the input level and the reply level separately. Very short prompts can come out longer. *In chat auto mode the main model still receives your original message and loads the skill.*
- **No model switching:** it never runs `/model`, so your prompt cache survives.
- **Works with:** Claude Code, Antigravity (`agy`), Gemini CLI, OpenCode, Codex, JCode, Qwen, DeepSeek Harness (Mac/Windows), GLM, Kimi, and Trae.
- **Chat apps and web too:** `sudd` includes two free pre-send tools — a macOS menu-bar hotkey and a browser extension — that distill text *before* it enters Claude, Gemini or ChatGPT (app or web), so input tokens are genuinely reduced there too (see [Desktop and web apps](#desktop-and-web-apps)).

**Author:** Sufarwee Dunyamat (SufarweeDeDev) — Full Stack & AI Developer · SEO Specialist — https://github.com/sufarwee — sufarwee@gmail.com  
**Repo:** https://github.com/sufarwee/sudd-skill • **License:** Apache-2.0

---

## Quick Install

<p align="center"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/install-npx.gif" alt="Installing sudd with npx sudd-skill" width="720"><br>
<sub><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/install-npx.webm">Full video (WebM)</a></sub></p>

<img src="https://img.shields.io/badge/1-NPX%20(Node.js)-15803D?style=for-the-badge&labelColor=0F172A" height="32" alt="1. NPX (Node.js)" />

```bash
npx sudd-skill
```

*Paste → Enter → `y` → `1` → `1` → Done*

<img src="https://img.shields.io/badge/2-CURL%20%2F%20PS1-0F766E?style=for-the-badge&labelColor=0F172A" height="32" alt="2. CURL / PowerShell" />

**macOS / Linux:**
```bash
curl -fsSL https://raw.githubusercontent.com/sufarwee/sudd-skill/main/install.sh | bash
```

**Windows (PowerShell):**
```powershell
irm https://raw.githubusercontent.com/sufarwee/sudd-skill/main/install.ps1 | iex
```

*Paste → Enter → `1` → `1` → Done*

<img src="https://img.shields.io/badge/3-UVX%20(Python)-1D4ED8?style=for-the-badge&labelColor=0F172A" height="32" alt="3. UVX (Python)" />

```bash
uvx --from sudd-skill sudd-install
```

*Paste → Enter → `1` → `1` → Done*

<img src="https://img.shields.io/badge/4-PIP%20(Python)-6D28D9?style=for-the-badge&labelColor=0F172A" height="32" alt="4. PIP (Python)" />

```bash
pip install sudd-skill && sudd-install
```

*Paste → Enter → `1` → `1` → Done*

### Install Options
```bash
npx sudd-skill --manual                                            # Run only on /sudd
npx sudd-skill --output-translate                                  # Add-on: enable custom output translation
npx sudd-skill --provider=agy                                      # Add-on: Gemini 4 Hydrogen (agy CLI)
npx sudd-skill --installed-only                                    # Only install for detected CLIs/Apps
npx sudd-skill --doctor                                            # Verify installs, permissions & conflicts
npx sudd-skill --uninstall [--purge]                               # Remove skills & auto-rules cleanly
npx sudd-skill --only=claude,agy,gemini,opencode,jcode,qwen,dsh,glm,kimi  # Specific CLIs
```

---

## All features at a glance

| Feature | How to use it | Where it works | What to expect |
|---|---|---|---|
| File and git jobs without the main model | `find file README in folder`, `/sudd commit <msg>`, `push เลย` | Claude Code, agy, Qwen CLI; Codex after you trust the hook in `/hooks` | 0 main-model tokens |
| Shorter replies | `/sudd output level L0`-`L3` | Every CLI with the hook | Reply length in one small test: agy −47%, Qwen −54%, Claude Code no real change; Codex not measured with the hook active |
| Short English version of your prompt | Automatic with the hook on | Claude Code, agy, Qwen CLI, Codex (after trust) | Added only to prompts of 200 characters or more; shorter ones get just the reply rule. The original is still sent, so input grows (up to 1.3% in our test); it is not an input saving |
| Subagents and orchestrators | Automatic, plus `--swarm` and `SUDD_SWARM_WORKER=1` | See "Subagents and orchestrators" | Subagents do not run sudd again, reports come back untouched |
| Pre-send tools | Browser extension, macOS hotkey `⌥⇧S` | `claude.ai`, `chatgpt.com`, `gemini.google.com`, `meta.ai`, `chat.qwen.ai`, `chat.deepseek.com`, `kimi.com`, `manus.im`; the hotkey in any Mac app | The original never reaches the main model: prompt text 28-62% shorter on Claude, GPT and Gemini, before the reply-language line |
| Answer in English, translate back | `/sudd output on` | Any CLI with the skill | Off by default; the small model does the translation |
| Stats and status bar | `/sudd stats`, `/sudd tools`, `/sudd statusline on` | Stats everywhere; status bar in Claude Code, agy, Qwen CLI | No main-model tokens when the hook answers |
| Developer helpers | `distill.py --commit`, `--review`, `--compress <file>` | Any terminal | Run on the small model |
| Local MCP server | Added by the installer | Desktop apps | `/sudd` tools and stats; not an input saving |
| Local proxy (experimental) | `sudd_proxy.py run claude` | Claude Code only | Tens of tokens per request |

## Tested status and help wanted

Real token counts per CLI (2026-12-25): [`bench/live/RESULTS.md`](bench/live/RESULTS.md) · Illustrated manual (Thai): [`manual/MANUAL.th.md`](manual/MANUAL.th.md)

I (the author) only have some of these tools. Please test the rest and send the results back so sudd can improve.

| Status | Tools |
|---|---|
| Verified with the 1.14 commands (`/sudd status`, stats, tools) | Claude Code, OpenCode, Antigravity (`agy`), Codex CLI (`codex exec`) |
| Worked in earlier versions (screenshots above), new commands not re-tested | Gemini CLI *(discontinued/legacy)*, Codex app, JCode, DeepSeek Harness |
| Never tested (no binary or account here) | Qwen CLI, `dsh`, GLM CLI, Kimi CLI, Trae |

**How to help:** install, open a new session, then run `/sudd status`, `/sudd help`, and send one non-English prompt. Open an issue at https://github.com/sufarwee/sudd-skill/issues with: tool and version, OS, terminal (iTerm2, Ghostty, WezTerm, Terminal.app, Windows Terminal), what you typed, what you saw (paste or screenshot), and what you expected. Known gaps to watch for: the status table not appearing, a permission prompt, or the "tools" tab naming the wrong CLI.

## Architecture & Workflow

![sudd Workflow](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/sudd-workflow.svg)

![Claude Code opusplan & Alibaba Cloud Examples](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/sudd-claude-examples.svg)

## Screenshots

<table>
<tr>
<td width="50%" align="center" valign="top"><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/claude-code.webp"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/claude-code.webp" alt="/sudd in Claude Code" width="100%"></a><br><sub>Claude Code CLI</sub></td>
<td width="50%" align="center" valign="top"><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/antigravity-cli.webp"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/antigravity-cli.webp" alt="/sudd in Antigravity CLI" width="100%"></a><br><sub>Antigravity CLI</sub></td>
</tr>
<tr>
<td width="50%" align="center" valign="top"><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/opencode-cli.webp"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/opencode-cli.webp" alt="/sudd in OpenCode CLI" width="100%"></a><br><sub>OpenCode CLI</sub></td>
<td width="50%" align="center" valign="top"><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/jcode.webp"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/jcode.webp" alt="/sudd in JCode" width="100%"></a><br><sub>JCode CLI</sub></td>
</tr>
</table>

<details>
<summary>Desktop app screenshots (4)</summary>
<br>
<table>
<tr>
<td width="50%" align="center" valign="top"><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/codex-app.webp"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/codex-app.webp" alt="/sudd in Codex (ChatGPT app)" width="100%"></a><br><sub>Codex (ChatGPT app)</sub></td>
<td width="50%" align="center" valign="top"><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/antigravity-app.webp"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/antigravity-app.webp" alt="/sudd in Antigravity app" width="100%"></a><br><sub>Antigravity app</sub></td>
</tr>
<tr>
<td width="50%" align="center" valign="top"><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/opencode-app.webp"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/opencode-app.webp" alt="/sudd in OpenCode app" width="100%"></a><br><sub>OpenCode app</sub></td>
<td width="50%" align="center" valign="top"><a href="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/deepseek-harness.webp"><img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/shots/deepseek-harness.webp" alt="/sudd in DeepSeek Harness" width="100%"></a><br><sub>DeepSeek Harness</sub></td>
</tr>
</table>
</details>

## Preview (Claude Code & Antigravity `agy` CLI)

### Claude Code (`/model opusplan` + `haiku` sub-process)
![Claude Code sudd Preview](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/claude-code-preview.webp)

### Antigravity (`agy` CLI + `gemini-helium-low` & `-s` stats)
![Antigravity agy CLI sudd Preview](https://raw.githubusercontent.com/sufarwee/sudd-skill/main/docs/assets/agy-cli-preview.webp)

---

## What Gets Installed

- **Config:** `~/.sudd/config.json`, shared by all CLIs. Defaults: `level: "L1"`, `trigger_mode: "auto"`, `output_translate: false`, `output_level: "L1"`, `provider: "auto"`.
- **Auto rule:** added once to `CLAUDE.md`, `GEMINI.md`, `AGENTS.md`, and `QWEN.md`.
- **Stats:** `~/.sudd/stats.json` and `history.jsonl`.
- **Skill** (`SKILL.md` + `distill.py`):
- **Pre-send tools** (macOS hotkey app source + browser extension): `hotkey/` and `extension/` in the repo; the engine scripts (`sudd_clip.py`, `sudd_bridge.py`) live in the skill's `scripts/` folder and are copied to every install.

| Tool | Skill folder |
| :--- | :--- |
| Claude Code | `~/.claude/skills/sudd` |
| Antigravity (`agy`) | `~/.gemini/config/skills/sudd`, `~/.agents/skills/sudd` |
| Gemini CLI | `~/.agents/skills/sudd` |
| OpenCode | `~/.config/opencode/skills/sudd` |
| Codex CLI | `~/.codex/skills/sudd` |
| JCode | `~/.jcode/skills/sudd` |
| Qwen CLI | `~/.qwen/skills/sudd` |
| DeepSeek Harness / `dsh` | `~/.dsh/skills/sudd` (and the app's data folder, if installed) |
| GLM CLI | `~/.glm/skills/sudd` |
| Kimi CLI | `~/.kimi/skills/sudd` |
| Trae | `~/.trae/skills/sudd` |

---

## How It Works

### Input distillation

Thai and CJK text can take 2–3× more tokens than English. `sudd` translates and compresses it with a small model in a separate process:

| You use | Small model |
| :--- | :--- |
| Claude Code | `haiku` (`claude -p --model haiku`; uses `ANTHROPIC_DEFAULT_HAIKU_MODEL` automatically when `ANTHROPIC_BASE_URL` points to an alternate endpoint such as Alibaba Cloud) |
| Antigravity | `gemini-helium-low`, falling back to `gemini-helium-medium` |
| DeepSeek Harness (`dsh`) | `dsh --profile headless "<prompt>"` (falls back to `DEEPSEEK_API_KEY` if missing or failing) |
| OpenCode, Codex, Qwen, Trae, Kimi, Gemini CLI *(legacy)*, JCode, GLM | `auto-lite` or your cloud provider |

To save your Haiku quota, choose Gemini 4 Hydrogen through the `agy` CLI at first install, with `--provider=agy`, or with `/sudd provider agy`.

Each run shows what it saved:

```text
⚡ sudd [L1] ████████░░ 76% shorter prompt (est. ~142→34 tokens) • haiku
```

Image references and file paths stay with their step, and compound requests are split into numbered tasks.

### Output translation (optional)

Output tokens on flagship models cost 3–5× more than input tokens. Turn this on with `/sudd output on`: the main model answers in English, then the small model translates the whole answer, without summarizing, into your language.

When it is off (the default), the main model replies in your language and `sudd` leaves the output alone.

Reply length is set separately from the input level: `/sudd output level L0|L1|L2|L3`.

**Measured:** one identical bug report was 98 tokens in Thai and 42 in English on Claude Sonnet 5.5 (33 and 30 on Gemini Flash), December 2026. Whether translating replies saves money depends on your model and reply length; the translation step costs tokens too.

Keep it off unless you measure a gain on your own usage. Early benchmark below.

**When to turn `/sudd output on` (`output_translate` is `false` by default):**

| Setup / Billing | Main Model Tier | Translator (`lite`) | Recommended Setting | Estimated Impact |
|---|---|---|---|---|
| **Pay-per-API (same provider)** | **Top-tier / Flagship** (e.g. Opus, highest flagship ≥10× lite price) | In-house small model (e.g. Haiku) | Optional **ON** (`/sudd output on`) | ~15–38% lower output cost |
| **Pay-per-API (same provider)** | **Mid-tier** (e.g. Sonnet, standard Pro) | In-house small model | Keep **OFF** *(default)* | ~0–3% net change + extra latency |
| **Pay-per-API (same provider)** | **Small / Mini / Flash** (e.g. Haiku, Flash) | In-house small model | Keep **OFF** *(default)* | Costs more (+70%+) |
| **Subscription quota** (Pro/Max/CLI plan) | **Top-tier / Flagship** (heavy quota tier) | In-house lite model | Optional **ON** | Saves ~35–50% of top-tier quota (uses lite quota instead) |
| **Subscription quota** (Pro/Max/CLI plan) | **Mid-tier / Small** | In-house lite model | Keep **OFF** *(default)* | Extra round-trip rarely worth it |
| **External Lite Model (cheap or free)** | **Top-tier / Flagship & Mid-tier** | Cloudflare Workers AI (free), GLM Flash (free), Qwen Flash, DeepSeek, Ollama | Recommended **ON** (`/sudd output on`) | **~35–55% lower output cost** (~1.5×–2× quota stretch) |

### Benchmark: does answering in English save tokens? (early, small)

Thai prompts, 5 identical questions (2 for the two newest rows), one run each, December 2026. Compared the same distilled prompt answered in Thai (the default) against answered in English. Output tokens of the main model:

| Main model (CLI) | Thai answer | English answer | English saves | Translate step (small model output) |
|---|---|---|---|---|
| Opus (Claude Code) | 6,215 | 4,151 | 33% | 20,083 (haiku) |
| haiku (Claude Code) | 10,565 | 5,705 | 46% | 20,083 (haiku) |
| Gemini 4 Carbon Medium (agy) | 5,514 | 4,217 | 24% | 4,351 (Hydrogen Low) |
| Gemini 4 Carbon High (agy), 2 prompts | 4,185 | 2,080 | 50% | 856 (Hydrogen Low) |
| Fable (Claude Code), 2 prompts | 1,572 | 1,108 | 30% | 3,833 (haiku) |

What it means:
- An English answer always used fewer main-model output tokens. Thai text costs more tokens than the same English text.
- Translating the answer back adds a second model call. It pays off only when the small model is much cheaper than the main one. With a cheap main model (haiku) it cost about 140% more overall; with Opus the net saving was about 8% (may be noise); with Fable the translate step cost almost nothing, but the dollar figures are unreliable (prompt-cache writes distort them).
- Prompt-side savings are small (about 20 to 60 estimated tokens per message). The status bar numbers are estimates from character counts, not a real tokenizer.

Limits: tiny sample, single runs, thinking tokens vary a lot, short chat questions only (not long agent sessions). Alibaba Cloud (Qwen) is not measured yet. Full tables, setup and raw data: [`bench/thai-output/RESULTS.md`](bench/thai-output/RESULTS.md).

### Experimental: send the main model short English (local proxy, Claude Code only)

`python3 ~/.claude/skills/sudd/scripts/sudd_proxy.py run claude` starts a local proxy on 127.0.0.1, rewrites only the newest prompt to short English before it reaches the API, and replays older turns byte-identical so the prompt cache stays valid. It fails open (any error sends the original). Tested with `claude -p` only; agy and Codex are not supported. Honest numbers: one Claude Code request is about 98k input tokens (skills, tools, context), so the prompt rewrite saves tens of tokens, which is negligible. Nothing is sent anywhere except the Anthropic API you already use.

### Other providers

`distill.py` needs no Python packages. Pick a provider with `/sudd provider <name>`:

| Provider | Config `provider` | Default Lite Model | Auth / Env Var |
| :--- | :--- | :--- | :--- |
| **Antigravity (`agy` CLI)** | `agy` | `gemini-helium-low` | `agy` CLI |
| **Google AI Studio** | `google` / `aistudio` | `gemini-3.5-flash-lite` | `GEMINI_API_KEY` or `GOOGLE_API_KEY` |
| **Google Cloud Vertex AI** | `vertex` / `vertexai` | `google/gemini-3.5-flash-lite` | `GOOGLE_CLOUD_PROJECT` + `gcloud auth` or `VERTEX_API_KEY` |
| **Cloudflare Workers AI** | `cloudflare` / `workers-ai` | `@cf/meta/llama-3.1-8b-instruct` | `CLOUDFLARE_API_TOKEN` + `CLOUDFLARE_ACCOUNT_ID` (+ optional `CLOUDFLARE_GATEWAY_ID`) |
| **Local LLM (Ollama / LM Studio)** | `local` / `ollama` / `lmstudio` | `qwen2.5:7b` | None (`LOCAL_LLM_BASE` optional) |
| **Alibaba Cloud (DashScope CN)** | `alibaba` / `dashscope` | `qwen3.8-flash` | `DASHSCOPE_API_KEY` |
| **Alibaba Cloud (DashScope Intl)** | `alibaba-intl` | `qwen3.8-flash` | `DASHSCOPE_API_KEY` |
| **OpenRouter** | `openrouter` | `auto` (`openrouter/free` on free tier, `google/gemini-2.5-flash-lite` on paid tier, HTTP 402 fallback) | `OPENROUTER_API_KEY` |
| **DeepSeek** | `deepseek` | `deepseek-chat` | `DEEPSEEK_API_KEY` |
| **Zhipu AI (GLM / BigModel)** | `zhipu` / `glm` | `glm-4.7-flash` | `ZHIPU_API_KEY` |
| **Moonshot AI (Kimi)** | `moonshot` / `kimi` | `moonshot-v1-8k` | `MOONSHOT_API_KEY` |
| **Volcano Engine (Doubao / Ark)** | `volcengine` / `doubao` | `doubao-lite-4k` | `ARK_API_KEY` |
| **MiniMax** | `minimax` | `MiniMax-Text-01` | `MINIMAX_API_KEY` |
| **SiliconFlow** | `siliconflow` | `Qwen/Qwen2.5-7B-Instruct` | `SILICONFLOW_API_KEY` |
| **Custom OpenAI-Compatible** | `openai-compat` | `SUDD_MODEL` | `SUDD_API_KEY` (+ `SUDD_API_BASE`) |

Example on Alibaba Cloud:
```bash
export DASHSCOPE_API_KEY="sk-..."
python3 ~/.claude/skills/sudd/scripts/distill.py --provider alibaba "ช่วยแก้ bug login ให้หน่อย"
```

> **API keys:** pass them as environment variables. `sudd` does not write them to its config, and it redacts secrets in its history. For no key at all, use `--provider=agy` or `--provider=local`.

---

## Word-trigger: file and web-dev chores that cost no tokens

Put a trigger word (default `in folder` or `ในโฟลเดอร์`) in a prompt and the hook answers it **without calling your main model**: no main-model tokens, and your 5-minute and 1-hour prompt cache stays untouched. It needs the hook (`/sudd hook on`). Start a prompt with `raw:` to skip it. Manage the words with `/sudd trigger list|add <word>|rm <word>`; the installer asks whether to turn it on.

**Zero tokens (plain Python, any provider, read-only except zip/unzip):**

| You type | It does |
|---|---|
| `find file notes in folder` | files whose name contains `notes` |
| `find class LoginForm in folder` | `class`/`interface`/`struct` definitions |
| `หาคำว่า ส่งฟอร์ม ในโฟลเดอร์นี้อยู่ไฟล์ไหน` or `"ส่งฟอร์ม" in folder` | every line with that text, path and line number |
| `find css class btn-primary in folder` | where `.btn-primary` is defined (css/scss/less) and where it is used |
| `find div class card in folder` | `<div class="card">` (any tag: span, a, button, li, h1...) |
| `find id top in folder` | `id="top"` and `#top {` |
| `find component Navbar in folder` | definition and `<Navbar` uses |
| `find function submitForm in folder` | `function` / `def` / arrow-function definitions |
| `find api /api/users in folder` | where that route or URL string appears |
| `find env DATABASE_URL in folder` | `.env` and code that reads it |
| `who imports Navbar in folder` | `import` / `require` / `from` lines |
| `find event click in folder` | `onClick=`, `addEventListener('click'`, `@click` |
| `img without alt in folder` | `<img>` tags with no `alt` |
| `find meta description in folder` | `<meta name="description">` |
| `find package axios in folder` | `package.json`, `pyproject.toml`, `requirements.txt` ... |
| `list todo in folder` | `TODO` / `FIXME` lines |
| `list files in folder` | tree, 3 levels deep |
| `recent files in folder` / `largest files in folder` | 20 newest / biggest files |
| `how many files in folder` | total and top 10 extensions |
| `files older than 30 days in folder` | report only; **you** decide what to delete |
| `all .css in folder` | every file with that extension |
| `zip src in folder` / `unzip src.zip in folder` | new `.zip` / new folder, never overwrites; skips `.git`, `node_modules` |
| `/sudd status`, `stats`, `help`, `commands`, `log` | the screen, from the hook |
| `/sudd push` or exact `git push in folder` | 0-token `git push` (**hook on: Claude Code, agy, Qwen, Codex**; exact match only, never matches prose) |
| `commit เลย` / `push เลย` / `commit push เลย` (whole prompt) | 0-token commit of staged files, then push; auto message from file names, never stages (see [Git words](#git-words-commit-เลย-push-เลย-commit-push-เลย)) |
| `/sudd commit <msg>` | 0-token `git commit` (**hook on: Claude Code, agy, Qwen, Codex**; commits staged changes only, no auto-stage) |

Anything else with a trigger word (for example "which image shows a red hat in folder") goes to the smallest model, read-only: Haiku on Claude Code, `gpt-5.6-luna` on Codex (the free-plan model; set `word_trigger_model` to change). `agy` is not working yet: headless mode refuses its shell commands. If the lite model fails, the prompt goes to your main model as normal, so nothing is lost.

Limits: regex on one line at a time, so tags split over several lines and class names built in code (`"btn-" + type`) are missed. Results are capped at 50 lines; files over 2 MB and non-text files are skipped. It never deletes or moves anything.

**Adding a chore** (see `CONTRIBUTING.md`):

1. Write `fn(m, text, cwd) -> str` in `skills/sudd/scripts/distill.py`
2. Add one `(regex, fn)` row to `CHORES`

### Git words: `commit เลย`, `push เลย`, `commit push เลย`

Type one of these as the whole prompt to commit or push with zero tokens, through the skill (`distill.py`). The main model never sees it.

| Type | What it does |
|---|---|
| `commit เลย` | commits the staged files only |
| `push เลย` | commits the staged files (if any), then pushes |
| `commit push เลย` | commits the staged files, then pushes |

**How to use it in the terminal**

1. Open Claude Code in the project folder (`claude`)
2. Stage the files you want yourself, for example `git add index.html style.css`
3. Type `commit เลย`, `push เลย` or `commit push เลย` and press Enter

![commit เลย](web-suddskill/assets/shots/trigger-commit.webp)

![commit push เลย](web-suddskill/assets/shots/trigger-commit-push.webp)

![push เลย](web-suddskill/assets/shots/trigger-push.webp)

**Good to know**
- It never stages files. With nothing staged, `commit เลย` says so and stops
- The commit message is built from the staged file names, for example `chore: update 2 files (index.html, style.css)`, because no model runs here. For your own message use `/sudd commit <msg>`
- The whole prompt must match. `push เลยนะ` does not trigger and goes to the model as usual (costs tokens)
- If you edited your trigger list, add the words with `/sudd trigger add "push เลย"` (new installs get them by default)
- Other tools can call the skill directly: `printf '%s' 'push เลย' | python3 <skill_dir>/scripts/distill.py --word-trigger`

### Default trigger words, warnings, and what cannot be done

Run `/sudd trigger list` to see every trigger word now in use. A new install starts with these five:

| Default word | Used for |
|---|---|
| `in folder` | file and web chores in your sentence (English) |
| `ในโฟลเดอร์` | the same, in Thai |
| `commit เลย` | commit staged files (whole prompt) |
| `push เลย` | commit staged files if any, then push (whole prompt) |
| `commit push เลย` | commit, then push (whole prompt) |

> **Warning**
> - **Do not start with `/`.** Claude Code reads `/...` as its own slash command, so `/push เลย` does not work. Only sudd's own commands use it: `/sudd push`, `/sudd commit <msg>`, `/sudd trigger ...`
> - **Spaces do not matter in the git words.** `push เลย`, `pushเลย` and `commitpushเลย` all work. Zero-width spaces some keyboards insert are ignored too
> - **The whole prompt must match.** `push เลยนะ` or `please push เลย` is not a trigger: it goes to the model and costs tokens
> - **Do not add a trigger word that is also a chore word** such as `zip`, `unzip`, `mkdir`, `move` or `git status`. sudd removes trigger words from your prompt before matching, so that chore stops matching and falls to the model
> - **A list you set yourself replaces the defaults.** After that, new default words are not added for you: use `/sudd trigger add "<word>"`

**More chores, same trigger word**

| You type | It does |
|---|---|
| `move demo to demo2 in folder` or `ย้าย demo ไป demo2 ในโฟลเดอร์` | renames or moves inside the current folder only; stops if the target exists (never overwrites) |

**What cannot be done at 0 tokens**

Each 0-token task is fixed Python in `CHORES`. sudd never builds a shell command from your sentence (that would allow command injection), so a task works only if it is in the tables above. These are not available:

- delete files or folders (sudd only reports, for example `files older than 30 days in folder`)
- overwrite an existing file or folder, or move anything outside the current folder
- commit with your own message through a word (use `/sudd commit <msg>`)
- `git worktree`, create or delete a branch, `git stash`, `git reset`, `git rebase`
- any command that is not in a table

For those, type the request as normal text (the main model runs it, costs tokens, and asks your permission) or run it in the terminal with `!<command>`.

### How to add or create a new word trigger

**A. Add a trigger word (no code, 1 minute)**

1. Pick a short phrase that is not a chore word (not `zip`, `unzip`, `mkdir`, `move`, `git status`). Example: `in project`
2. Run `/sudd trigger add "in project"` (in Claude Code this runs at 0 tokens; `/sudd wordtrigger add ...` works too)
3. Check it: `/sudd trigger list` shows every word, the git words and all chores
4. Use it in a sentence: `list todo in project`
5. Remove it any time: `/sudd trigger rm "in project"`

It works on the very next prompt: no restart, no reinstall. The list is saved in `~/.sudd/config.json`, and `/sudd update` keeps it.

A trigger word only switches a prompt to the local path. What it can do is decided by the chores. To teach sudd a new task, create a chore (B).

**B. Create a new chore (code, for developers)**

1. Open `skills/sudd/scripts/distill.py` and write a function `fn(m, text, cwd) -> str` (model it on `_mkdir` or `_mv`)
2. Add one `(regex, fn)` row to `CHORES`. The first match wins, so put specific rules before general ones. Name the thing you look up `(?P<n>...)`
3. Keep it safe: stay inside `cwd` (`_is_within`), never delete or overwrite, cap the output, return `None` when unsure
4. Add the prompt and expected line to `test_web_dev_chores` in `tests/test_plugin_hook.py`, then run `python3 -m unittest discover -s tests`
5. Copy the scripts to `~/.claude/skills/sudd/scripts/`. It works on the very next prompt, no restart: the hook starts a fresh process for every prompt

```python
def _hello(m, text, cwd):
    return f"hello {m.group('n')}"

# in CHORES, before the general rules:
(r"(?:^|\s)hello\s+(?P<n>\w+)", _hello),
```

**When do I need to restart?** Only when you turn the hook on for the first time (`/sudd hook on`): Claude Code reads hook settings at session start, so open a new session once. Adding a word and editing a chore need no restart. **Warning:** `/sudd update` or a reinstall replaces the scripts, so a chore you wrote only in `~/.claude/skills/sudd/scripts/` is lost. Keep it in the repo (send a pull request) and install from there.

Then `hello world in folder` answers `hello world` with no model call. Also working: `/sudd commit push เลย` and `/sudd wordtrigger list` (the `/sudd` prefix is accepted).

## Subagents and orchestrators

With the hook on (`/sudd hook on`), sudd tells a prompt you typed from text that agents send each other.

| CLI | Subagent started by the main agent | Tested |
|---|---|---|
| Claude Code | Gets one short rule at the start (`SubagentStart` hook): do not run sudd again, report back in concise English. Its report reaches the main agent untouched | Live, 2.1.358 |
| Codex, Qwen CLI | Same rule, same hook. Codex asks you to trust the new hook in `/hooks` | Hook format only, not live |
| agy | The hook stays out of subagent conversations | Hook format only, not live |
| OpenCode, JCode and others | No sudd hook. The installed rule file tells the model not to run sudd on ordinary prompts | Not tested |

**Workers started as separate processes.** An orchestrator that runs `claude -p`, `codex exec`, `qwen -p` or `agy -p` looks like a person typing, so mark its workers with `SUDD_SWARM_WORKER=1`:

```bash
D=~/.claude/skills/sudd/scripts/distill.py
python3 $D --swarm < goal.txt > brief.txt          # one goal -> one English brief, split by worker
export SUDD_SWARM_WORKER=1                         # every CLI started from here is a worker
claude -p "$(cat brief.txt) You are worker A." < /dev/null
codex exec "$(cat brief.txt) You are worker B." < /dev/null
```

- **English brief:** passes through untouched, with no small-model call. **Non-English brief:** gets a short English version, as usual.
- **No brief is ever run as a file or git job.** Without the flag, a brief such as "Read note.txt in folder live" is answered by the word trigger and the worker never starts. The flag prevents that.
- Any orchestrator works if it passes its environment on to the CLIs it starts. No specific product was tested.
- Set the flag only where workers start. In a session with the flag, `push เลย` and `in folder` jobs do not run either.
- Workers can share `~/.sudd/`: stats writes are locked.

**orchestvee: Sonnet works, Opus checks (Claude Code).** The installer adds one command, `/orchestvee <task>`, and three subagents. Your session never switches model and keeps its cache.

| You type | What happens |
|---|---|
| `/orchestvee <task>` in a Sonnet session | Sonnet does the work, then `suddsummon-opus` checks and fixes it |
| `/orchestvee <task>` in an Opus session | Opus writes the brief, `suddsummon-sonnet` does the work, then `suddsummon-opus` checks and fixes it |
| `@suddsummon-opus` | Only the check. Add "do not fix" to get a report |
| `@suddsummon-sonnet` | Only the work |
| `@suddsummon-haiku` | Only simple, repetitive work: sort or rename files, pull data into a table |

It still uses tokens. In our six small test jobs (one run each) the Opus session cost 55% more than the Sonnet session, with equal results except the poster. Full table: [orchestvee](https://sufarwee.github.io/sudd-skill/#orchestvee). Skip it for wording or one small style edit.

**Updating from an older version?** Run `/sudd hook on` once more and open a new session, because the subagent hook is a new entry.

## How to Use

### Compression Levels (`L1` Default)
| Level | Mode | Behavior |
| :--- | :--- | :--- |
| **`L0`** | **Full Detail** | Accurate technical English translation without omitting any detail. |
| **`L1`** | **Balanced *(Default)*** | Crisp English with light compression; keeps all paths, errors, and edge cases. |
| **`L2`** | **Key Bullets** | Structured into 3–5 concise English bullet points preserving every requirement. |
| **`L3`** | **Ultra Short** | Distilled into 1–3 ultra-compact lines (reply length is set separately by `output_level`). |

### In-Chat & CLI Commands
```text
/sudd <prompt>             # Run immediately (works in both auto & manual modes)
/sudd L0|L2|L3 <prompt>    # Override compression level for one prompt
/sudd set L0|L1|L2|L3      # Set default level in ~/.sudd/config.json
/sudd target en|same       # en = translate to EN + compress (default) | same = compress only
/sudd output on|off        # Toggle output translation add-on
/sudd show on|off          # Show the English version of your prompt, to check it or learn English (off by default). Claude Code: shown by the hook from the small model, no extra cost. Other CLIs: the main model prints it, which costs extra OUTPUT tokens at its output price (differs by provider and model)
/sudd trigger list|add|rm  # Word-trigger words: list | add <word> | rm <word> (zero-token file and web chores, see Word-trigger)
/sudd output level L0|L1|L2|L3  # Set reply verbosity independently from input level
/sudd output lang <code>   # Set output translation target language (auto|th|zh|ja|ko|...)
/sudd provider <name>      # Set backend provider (auto|claude|alibaba|deepseek|zhipu|...)
/sudd auto | manual        # Switch between auto background mode and /sudd-only
/sudd status               # Settings: provider, lite models, status bar, hook
/sudd usage                # Tokens saved today / yesterday / week / month / last 7 days
/sudd stats                # Activity: streaks, busiest day
/sudd config               # Levels, language, output translation
/sudd tools                # Tokens saved per tool (Claude Code, agy ...)
/sudd stats today|yesterday  # Tokens saved today / yesterday
/sudd stats 7|14|30         # Last N days, one row per CLI (Claude Code, Codex, Qwen CLI, agy)
/sudd                      # Short menu, with trigger examples
/sudd help all             # List every command, most-used first
/sudd line                 # One-line savings for CLIs without a status bar
/sudd update               # Update skills, keep config and stats
/sudd log                  # Recent distill history
/sudd stats daily|weekly|monthly  # Savings by day / week / month
/sudd reset 7|14|30       # Keep only the last N days (old data goes to ~/.sudd/backup/)
/sudd reset all           # Clear all (old data goes to ~/.sudd/backup/)
/sudd statusline on|off   # Show or hide the status bar (Claude Code, agy, Qwen CLI)
/sudd hook on|off         # Auto-distill and count every non-English prompt (Claude Code, Codex, Qwen CLI, agy; open a new session)
raw: <prompt>                  # Bypass sudd for a single message
```

How it works, for developers: [readflows.md](readflows.md) (hooks, message channels, sandbox lessons).

Terminal stats, output translation add-on & history (`distill.py`):
```bash
python3 ~/.claude/skills/sudd/scripts/distill.py -s                    # Overall + Daily / Weekly / Monthly breakdown
python3 ~/.claude/skills/sudd/scripts/distill.py -s daily              # Daily breakdown only (also: weekly, monthly, --json)
python3 ~/.claude/skills/sudd/scripts/distill.py -log                  # Recent history (last 10)
python3 ~/.claude/skills/sudd/scripts/distill.py --statusline          # Compact 1-line status bar (with today's savings)
python3 ~/.claude/skills/sudd/scripts/distill.py --output on           # Enable output translation add-on
python3 ~/.claude/skills/sudd/scripts/distill.py --translate-out --lang th "Done. Updated config."
python3 ~/.claude/skills/sudd/scripts/distill.py --dry-run "<prompt>"  # Preview meta prompt without calling LLM
python3 ~/.claude/skills/sudd/scripts/distill.py --update              # Auto-update skills (keeps config & stats)
python3 ~/.claude/skills/sudd/scripts/distill.py --update --check      # Check for newer version
python3 ~/.claude/skills/sudd/scripts/distill.py -h                    # Help
```

| Where you see the stats | CLI |
|---|---|
| Status bar (`--statusline on`) | Claude Code, Antigravity (agy), Qwen CLI |
| Last line of each reply, or `/sudd stats` | Codex CLI, Gemini CLI, OpenCode, JCode, others (no custom status line support) |


### Desktop and web apps

These run instructions only, not `distill.py`. Gemini and ChatGPT chat have no `/sudd` command: ask in plain words.

- **ChatGPT:** paste [`APP_PROMPT.md`](https://github.com/sufarwee/sudd-skill/blob/main/APP_PROMPT.md) into Settings → Personalization → Custom Instructions.
- **Gemini (web and Mac app):** at [gemini.google.com](https://gemini.google.com/), go to Customize (or More) → Skills → Upload, and choose [`SKILL.md`](https://github.com/sufarwee/sudd-skill/blob/main/skills/sudd/SKILL.md). Or paste `APP_PROMPT.md` into a new Gem.
- **Claude app, Chat tab:** upload `SKILL.md` under [Settings → Capabilities → Skills](https://claude.ai/settings/capabilities), or paste `APP_PROMPT.md` into a Project.
- **Claude app, Code tab** (paid plans): picks up the installed skill automatically.

**How much do chat apps actually save?** On any chat app the raw prompt reaches the main model *before* `sudd` can act, so the instructions/MCP route does **not** reduce input tokens (that turn costs slightly more). What still works everywhere:

- **Output discipline** (`/sudd output level L0–L3`): the distilled English carries a "reply briefly / in the right language" constraint, so the main model answers concisely — fewer output tokens.
- **Chores** ("list files in folder", …) save tokens anywhere the model can run them locally.

**Pre-send tools (real input savings, no paid plan).** To cut the input too, `sudd` ships two tools that distill *before* the text enters any app, so the main model never sees the original:

| Tool | Where it works | How it is used |
|---|---|---|
| **Menu-bar hotkey** ([`hotkey/`](hotkey/README.md)) | Any desktop app: Claude, Gemini, ChatGPT, DeepSeek Harness, Antigravity… | copy text → press **⌥⇧S** → clipboard becomes the English spec → **⌘V** |
| **Browser extension** ([`extension/`](extension/README.md)) | Chrome, Edge, Brave, Arc, Vivaldi, Opera and Firefox on `claude.ai`, `chatgpt.com`, `gemini.google.com`, `meta.ai`, `chat.qwen.ai`, `chat.deepseek.com`, `kimi.com`, `manus.im` | open the sudd icon and press the button, or **Alt+Shift+S** (Mac: **⌥⇧S**), to rewrite the composer before send. [Downloads and guide](https://sufarwee.github.io/sudd-skill/web-guide.html#extension); Firefox needs sudd 1.20.0 or newer |

Both call the same `distill.py` with a source tag — `hotkey` / `extension` — that shows in `/sudd tools`, and reuse your configured lite provider, so the small model is cheap or free (OpenRouter `openrouter/free`, Google AI Studio, Ollama…). Start the extension's local bridge with `python3 ~/.claude/skills/sudd/scripts/sudd_bridge.py --autostart on`; build the hotkey with `hotkey/build.sh`. Everything stays on your machine.

### Update and uninstall

Updating keeps your config and stats.

| Installed with | Update | Uninstall |
| :--- | :--- | :--- |
| `npx` | `npx --yes sudd-skill@latest` | `npx sudd-skill --uninstall --purge` |
| `uvx` | `uvx --refresh --from sudd-skill sudd-install` | `uvx --from sudd-skill sudd-install --uninstall --purge` |
| `pip` | `pip install -U sudd-skill && sudd-install` | `sudd-install --uninstall --purge && pip uninstall -y sudd-skill` |
| `curl` / `irm` | run the install command again | `npx sudd-skill --uninstall --purge` (needs Node.js) |

With the Claude Code skill installed, you can also update with `python3 ~/.claude/skills/sudd/scripts/distill.py --update`.

Without Node.js, delete the files by hand, then remove the `SUDD_AUTO_RULE` block from your `CLAUDE.md`, `GEMINI.md`, `AGENTS.md`, or `QWEN.md`.

Cleanup skill files (macOS / Linux) (+ `~/.sudd`):
```bash
rm -rf ~/.sudd ~/.claude/skills/sudd ~/.gemini/config/skills/sudd ~/.agents/skills/sudd ~/.config/opencode/skills/sudd ~/.codex/skills/sudd ~/.jcode/skills/sudd ~/.qwen/skills/sudd ~/.dsh/skills/sudd ~/.glm/skills/sudd ~/.kimi/skills/sudd ~/.trae/skills/sudd "$HOME/Library/Application Support/DeepSeek Harness/skills/sudd"
```
Cleanup skill files (Windows PowerShell) (+ `~/.sudd`):
```powershell
Remove-Item -Recurse -Force "$HOME\.sudd","$HOME\.claude\skills\sudd","$HOME\.gemini\config\skills\sudd","$HOME\.agents\skills\sudd","$HOME\.config\opencode\skills\sudd","$HOME\.codex\skills\sudd","$HOME\.jcode\skills\sudd","$HOME\.qwen\skills\sudd","$HOME\.dsh\skills\sudd","$HOME\.glm\skills\sudd","$HOME\.kimi\skills\sudd","$HOME\.trae\skills\sudd","$env:APPDATA\DeepSeek Harness\skills\sudd" -ErrorAction SilentlyContinue
```

---

## ภาษาไทย (สรุป)

พิมพ์ภาษาไทยได้ตามปกติ `sudd` ใช้โมเดลเล็กแปลและย่อเป็นสเปกภาษาอังกฤษสั้นๆ ให้โมเดลหลัก โดยไม่สลับโมเดลที่คุณใช้อยู่ เลือกระดับการย่อได้ `L0–L3` ตั้งแต่ `L1` ขึ้นไปจะตัดคำสร้อยและคำฟุ่มเฟือยออก โดยเก็บความต้องการ พาธไฟล์ และรายละเอียด error ไว้

**ติดตั้งด่วน** (เลือกอย่างใดอย่างหนึ่ง)

```bash
npx sudd-skill
```

```bash
uvx --from sudd-skill sudd-install
```

```bash
pip install sudd-skill && sudd-install
```

**แอปแชท + เว็บ (ประหยัด input จริง):** ในแอปแชท พรอมต์ดิบต้องเข้าโมเดลหลักก่อน คำสั่ง/instructions ในแอปไม่ลด input token (รอบนั้นแพงขึ้นเล็กน้อย) — วิธีลดจริงคือ**ดักก่อนส่ง**: ก๊อปข้อความไทย → กด **⌥⇧S** (hotkey macOS ใน `hotkey/`) → คลิปบอร์ดกลายเป็นอังกฤษ → แล้ว **⌘V** วางในแอปไหนก็ได้ หรือใช้ extension (`extension/`) rewrite ช่องพิมพ์บน Claude, ChatGPT, Gemini, Meta AI, Qwen, DeepSeek, Kimi และ Manus ก่อนส่ง ทั้งสองเรียก `distill.py` ตัวเดียวกับ CLI บันทึกสถิติแยกเป็น `hotkey` / `extension` ใน `/sudd tools` ใช้ได้กับแผนฟรี ไม่ต้องเปิดคอมทิ้ง

อ่านฉบับเต็ม: [README.th.md](https://github.com/sufarwee/sudd-skill/blob/main/README.th.md)

<p align="center">
  <a href="https://scanqr.public-a-cloud1p.ascendmoney.io/?code=00020101021129390016A00000067701011103151400008280904485802TH530376463042D9E"><img src="https://img.shields.io/badge/%E2%98%95-Buy%20me%20a%20coffee-ff9d2e?style=for-the-badge&labelColor=0b0b0c" height="34" alt="Buy me a coffee"></a><br><br>
  <img src="https://raw.githubusercontent.com/sufarwee/sudd-skill/main/web-suddskill/assets/promptpay-qr.png" width="260" alt="PromptPay QR · Sufarwee Dunyamat"><br>
  <sub>Scan with PromptPay (Thai banking apps), or tap the button for TrueMoney · Sufarwee Dunyamat</sub>
</p>

---

**Author & Maintainer:** Sufarwee Dunyamat (SufarweeDeDev) — Full Stack & AI Developer · SEO Specialist — https://github.com/sufarwee — sufarwee@gmail.com
