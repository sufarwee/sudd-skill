# sudd reference (settings, providers, levels)

Open this only to change a setting that `SKILL.md` does not cover.
Author: SufarweeDeDev | Full Stack & AI Developer · SEO Specialist
Slash command: `/sudd`

`<skill_dir>` below means the folder that contains this `SKILL.md`; replace it with that real path before running a command.

## 1. Central Configuration (`~/.sudd/config.json`)
- `distill.py` reads `~/.sudd/config.json` itself and prints the reply language/length rule: do NOT open the file yourself before a normal prompt (it costs a tool call and a permission prompt in agy/JCode). Open it only to edit a setting. Keys:
  - `level`: `"L0"` | `"L1"` | `"L2"` | `"L3"` (default: `"L1"`)
  - `trigger_mode`: `"auto"` | `"manual"` (default: `"auto"`)
  - `source_lang`: `"auto"` | `"th"` | `"non-en"` (default: `"auto"`)
  - `target_lang`: `"en"` | `"same"` (default: `"en"`; `"same"` = compress in original language without translating to EN, always preserving core intent across all levels `L0`–`L3`)
  - `output_translate`: `false` | `true` (default: `false`; when `true`, primary model answers in EN and lite model translates literally back to user's language without summarizing)
  - `output_level`: `"L0"` | `"L1"` | `"L2"` | `"L3"` (default: `"L1"`; controls reply length/style independently from input `level` — e.g. `level: "L3"` short input with `output_level: "L0"` detailed output)
  - `output_lang`: `"auto"` | `"th"` | `"zh"` | `"ja"` | `"ko"` | `...` (default: `"auto"`, matches user's conversation language)
  - `provider`: `"auto"` | `"claude"` | `"agy"` | `"gemini-cli"` | `"google"` (`"aistudio"`) | `"vertex"` (`"vertexai"`) | `"cloudflare"` (`"workers-ai"`) | `"local"` (`"ollama"` / `"lmstudio"`) | `"qwen-cli"` | `"dsh-cli"` | `"alibaba"` (`"dashscope"`) | `"alibaba-intl"` | `"deepseek"` | `"zhipu"` | `"moonshot"` | `"volcengine"` | `"minimax"` | `"siliconflow"` | `"openai-compat"`
  - `api_base` / `api_key_env` / `translate_model`: optional overrides for OpenAI-compatible or Chinese cloud endpoints
  - Lite model keys: `claude_translate_model` (`"haiku"`), `agy_translate_model` (`"gemini-helium-low"`), `agy_fallback_model` (`"gemini-helium-medium"`), `openrouter_translate_model` (`"auto"` — checks `/auth/key`: `openrouter/free` on free tier, `openrouter_paid_model` [`"google/gemini-2.5-flash-lite"`] on paid tier, HTTP 402 fallback to `openrouter/free`), `opencode_translate_model` (`"auto-lite"`), `codex_translate_model` (`"auto-lite"`), `qwen_translate_model` (`"qwen3.8-flash"`), `dsh_translate_model` (`"deepseek-chat"`), `cloudflare_translate_model` (`"@cf/meta/llama-3.1-8b-instruct"`), `alibaba_translate_model` (`"qwen3.8-flash"`), `zhipu_translate_model` (`"glm-4.7-flash"`), `moonshot_translate_model` (`"moonshot-v1-8k"`), `volcengine_translate_model` (`"doubao-lite-4k"`), `minimax_translate_model` (`"MiniMax-Text-01"`), `siliconflow_translate_model` (`"Qwen/Qwen2.5-7B-Instruct"`)
- **Quick Config Commands:**
  - `/sudd help` (aliases: `/sudd command`, `/sudd commands`, or bare `/sudd` with no prompt) -> Run `python3 <skill_dir>/scripts/distill.py --commands` (short menu, Thai or English; `/sudd help all` = `--commands all`, every command) and paste its full output verbatim in a code block (tool results are collapsed in the UI). One tool call, no extra commentary.
  - `/sudd set L0|L1|L2|L3` -> Update `level` in `~/.sudd/config.json` and confirm in 1 line.
  - `/sudd auto` | `/sudd manual` -> Switch `trigger_mode` between automatic non-English trigger and `/sudd`-only mode.
  - `/sudd lang auto|th` -> Update `source_lang` in `~/.sudd/config.json` and confirm in 1 line.
  - `/sudd target en|same` -> Update `target_lang` in `~/.sudd/config.json` (`en` = translate to EN + compress [default]; `same` = compress in original language without translating to EN).
  - `/sudd show on|off` -> Run `python3 <skill_dir>/scripts/distill.py --show on|off`: `show_distilled` (default `false`). Off: the reply does not repeat the English version, only the status bar shows. On: show the English version of the prompt, to check the translation or learn English. In Claude Code the hook shows it (`systemMessage`, text from the small model) at no cost to the main model. In other CLIs the main model prints it above its answer, which costs extra OUTPUT tokens at that model's output price (it differs by provider and model, often several times the input price). When the user turns it on, tell them this in one line and that it is best kept off unless they use a large model or want to check.
  - `/sudd output on|off` -> Toggle `output_translate` in `~/.sudd/config.json` and confirm in 1 line.
  - `/sudd output level L0|L1|L2|L3` -> Set `output_level` independently from input `level` (`L0`=detailed, `L1`=concise, `L2`=bullets, `L3`=code-only).
  - `/sudd output lang <auto|th|zh|ja|ko>` -> Update `output_lang` in `~/.sudd/config.json` and confirm in 1 line.
  - `/sudd provider <name>` -> Update `provider` in `~/.sudd/config.json` (`auto`, `claude`, `agy`, `gemini-cli`, `alibaba`, `deepseek`, `zhipu`, `moonshot`, `volcengine`, `minimax`, `siliconflow`, `openai-compat`, `qwen-cli`).
  - Screens (each has its own command; no information is repeated between them). Run `python3 <skill_dir>/scripts/distill.py --status <screen>` and paste the output verbatim in a code block (tool results are collapsed in the UI), no summary, no extra text. Always use a screen name (never a bare `--status`: a pseudo-terminal opens an interactive screen and the command fails):
    - `/sudd status` -> `--status --plain`: settings & active levels (provider, lite models, levels, status bar, hook).
    - `/sudd stats [today|yesterday|week|month|all]` (aliases: `stat`, `usage`) -> `--status stats` (or `--status stats week|month`, `-s today|yesterday`): tokens saved, heatmap, streaks, daily/weekly/monthly breakdown.
    - `/sudd stats 7|14|30` (any number of days; `/sudd tools 7` is the same) -> `--status stats 7`: prompts, tokens before/after, fewer tokens and 0-token jobs of the last N days, one row per CLI.
    - `/sudd usage` -> `--status usage`: tokens saved today, yesterday, week, month, all time, last 7 days, by lite model.
    - `/sudd tools` (alias `sources`) -> `--status tools`: tokens saved per CLI.
    - `/sudd config` (alias `setting`) -> `--status config`: levels, language, output translate.
    - In a real Terminal, `distill.py --status` (no screen) opens all of them as tabs (`←/→` or `Tab`/`Shift+Tab` switch tabs, `a`/`w`/`m` or `Space` switch All / Week / Month on Stats, `q` quits).
  - `/sudd reset 7|14|30|all` -> Run `python3 <skill_dir>/scripts/distill.py --reset <choice>`. A number keeps the last N days (today is day 1); `all` clears everything. What is cleared moves to `~/.sudd/backup/<time>/`; config untouched. Bare `/sudd reset` clears nothing and lists the choices.
  - `/sudd statusline on|off` -> Run `python3 <skill_dir>/scripts/distill.py --statusline on|off` to add or remove the sudd status bar in Claude Code, agy and Qwen CLI settings (never touches another status line).
  - `/sudd trigger list|add <word>|rm <word>` -> Run `python3 <skill_dir>/scripts/distill.py --trigger ...`. A prompt containing a trigger word (default "in folder", "ในโฟลเดอร์") is answered by the hook without the main model: zero-token move (rename inside cwd, no overwrite), find file/class/word/css class/id/component/function/route/env/import/event/TODO, list/recent/largest/old files, zip, unzip; anything else goes to the smallest model, read-only. `raw:` skips it. Whole-prompt Thai git words `commit เลย` (commit staged), `push เลย` / `commit push เลย` (commit staged if any, then push) run the same way with zero tokens, never staging files; run them with `python3 <skill_dir>/scripts/distill.py --word-trigger` (prompt on stdin) when no hook is on. Needs the hook on. See the README.
  - `/sudd hook on|off` -> Run `python3 <skill_dir>/scripts/distill.py --hook on|off` to add or remove the prompt hook in Claude Code, Codex, Qwen CLI and agy (other hooks untouched; Codex asks you to trust it with `/hooks`). Open a new session to apply.
  - `/sudd line` -> Run `python3 <skill_dir>/scripts/distill.py --statusline` and show its one line. Use it in CLIs without a status bar (Codex, Gemini CLI, OpenCode...).
  - `/sudd log` (`-log`) -> Run `python3 <skill_dir>/scripts/distill.py -log` to show recent distill history.
  - `/sudd update` (`--update`) -> Run `python3 <skill_dir>/scripts/distill.py --update` to update skills while keeping `~/.sudd/config.json` & stats intact.
  - CLI debug/health flags: `distill.py --dry-run "<prompt>"` (preview meta prompt without calling LLM), `distill.py --level L0|L1|L2|L3 "<prompt>"`, `sudd-install --doctor` (verify installs & conflicts), `sudd-install --uninstall` (clean removal).
  - Dev-workflow flags (run via `distill.py`, zero prompt bloat): `--commit` (1-line conventional commit from staged diff/stdin), `--review` (1-line-per-finding review), `--compress <file>` (dry-run context compression; `--apply` writes with `.bak-sudd`), `--swarm` (distill goal once into a structured EN brief for parallel workers), `--min-chars <n>`, `--en-output on|off`, `--latin-detect on|off`.
  - **Orchestrators and workers:** run `distill.py --swarm` once at the coordinator (stdin: the goal; stdout: only the brief, savings line on stderr). Start each worker process with `SUDD_SWARM_WORKER=1`: an English brief passes untouched, a non-English one is distilled, and no brief is run as a file or git chore. `~/.sudd/` is file-locked, so workers can share it.
  - **Subagents inside one session:** nothing to run. The `SubagentStart` hook (Claude Code, Codex, Qwen CLI) tells each subagent not to run sudd and to report back in concise English; reports from agents are never distilled or blocked. In agy the hook ignores subagent conversations. Installs from before this need `/sudd hook on` once more.

## 2. Compression Levels (Phase 1: Input)
- **`L0` (Translate Only):** Accurate technical English translation without omitting any detail, requirement, or nuance.
- **`L1` (Light Compression - Default):** Translate to crisp technical English; remove filler words while preserving all edge cases, paths, error details, and multi-step instructions.
- **`L2` (Medium Compression):** Translate to English and structure into 3–5 concise bullet points (`Goal`, `Target/Context`, `Steps`, `Constraints`).
- **`L3` (Ultra Short):** Distill input into 1–3 ultra-compact imperative English lines for maximum input token efficiency (output verbosity follows `output_level` independently).

## 3. Language, Cloud Providers & Lite Sub-Process Rules (Cache-Safe)
- **Auto vs Manual:** When `trigger_mode` is `"auto"`, process Thai (`th`) or non-English prompts automatically (unless prefixed with `raw:`). When `trigger_mode` is `"manual"`, run only when `/sudd` is explicitly called.
- **English (`en`):** Skip translation; compress per `level` (`L1`–`L3`), or pass through unchanged on `L0`.
- **Claude Code Sub-Process Rule (Strictly Do NOT Switch Session Model):** NEVER run `/model` to change the active session model (e.g. if using `/model opusplan`, keep `opusplan` intact so the session Prompt Cache is preserved). Invoke `claude_translate_model` (`"haiku"`, or `ANTHROPIC_DEFAULT_HAIKU_MODEL` automatically when `ANTHROPIC_BASE_URL` points to an alternate endpoint such as Alibaba Cloud DashScope) strictly as an isolated sub-process (`python3 <skill_dir>/scripts/distill.py`, which runs `claude -p` with tools disabled; do not call `claude -p` directly), OR set `provider: "agy"` in `~/.sudd/config.json` to offload translation/compression to **`agy --model gemini-helium-low`** instead of Haiku.
- **Antigravity (`agy`) Sub-Task Rule:** Regardless of active session mode or model (Orchestrator, Neon, Carbon, Helium, etc.), always run `agy_translate_model` (`"gemini-helium-low"`) as an isolated sub-process without switching the active session model, keeping the Prompt Cache intact; escalate to `agy_fallback_model` (`"gemini-helium-medium"`) only when complex code context requires deeper reasoning.
- **DeepSeek Harness (`dsh` / `dsh-cli`):** Uses `dsh --profile headless "<prompt>"` (replaced the removed `dsh -p` / `dsh run` flags) and automatically falls back to `DEEPSEEK_API_KEY` (`https://api.deepseek.com/v1`) when `dsh` is missing or fails.
- **OpenCode, Codex CLI, JCode, Qwen CLI, GLM CLI, Kimi CLI & Trae:** Follow `~/.sudd/config.json` and use lightweight `auto-lite` or configured cloud provider (`openrouter`, `alibaba`/`dashscope`, `alibaba-intl`, `deepseek`, `zhipu`, `moonshot`, `volcengine`, `minimax`, `siliconflow`) before heavy implementation steps. *(Note: Gemini CLI is discontinued; Kimi CLI supports native custom `[status_line]` in `tui.toml`.)*
- **Subprocess Guard:** When `SUDD_SUBPROCESS=1` is set in the environment, `distill.py` returns the input untouched to prevent recursive re-distillation.
- **External API HTTP 429 / Quota Error:** If `distill.py` fails with `[QUOTA]` or `HTTP 429` (rate limit / quota exceeded), always warn the user at the top of your reply that the external API quota is full (e.g. `⚠️ sudd: ใช้ API เต็มโควต้าแล้ว (HTTP 429) — สลับโมเดลหรือใช้ /sudd provider auto`, matching the user's language), then still answer the user's request normally (fail-open).

- **Shell safety (Strict):** NEVER put prompt or response text inside shell arguments (backticks and `$()` would execute). Pass it on stdin with a quoted heredoc delimiter, using a delimiter that does not appear as a line in the text:
  ```bash
  python3 <skill_dir>/scripts/distill.py <<'SUDD_EOF'
  <text>
  SUDD_EOF
  ```
  Add `--level L2` or `--translate-out --lang th` before `<<` as needed.

## 4. Phase 2: Output Translation Rule (Toggleable, Literal, Unsummarized)
- Check `output_translate` in `~/.sudd/config.json` (default: `false`).
- **When `output_translate` is `true`:**
  1. The primary session model (Claude Code, OpenCode, Antigravity, etc.) MUST generate its response strictly in **English (`en`)** — never directly in Thai or the user's non-English language — to save expensive primary-model output tokens.
  2. Delegate the English response to the **smallest/lite model** (`haiku`, `gemini-helium-low`, `qwen3.8-flash`, `glm-4.7-flash`, `deepseek-chat`, `auto-lite`, or `python3 <skill_dir>/scripts/distill.py --translate-out --lang <code>`) to translate into `output_lang` (or the user's conversation language when `output_lang` is `"auto"`).
  3. **Strict Literal Translation (NO Summarization):** Translate ONLY; NEVER summarize, shorten, condense, or omit any detail, step, warning, code block, file path, or CLI command.
- **When `output_translate` is `false` (Default — Input-Only Mode):**
  - Distill/translate the user's input into crisp technical English, AND explicitly instruct the primary session model to **respond directly in the user's original input language** (e.g., if the user prompted in Thai, Claude Code / OpenCode replies directly in Thai). `sudd` does NOT intercept or post-process the output.

## 5. Image Anchor & Multi-Clause Integrity (Strict)
1. **Preserve Image Anchors:** Never drop, rename, or detach inline image references (`[Image #1]`, `@screenshot.png`, `/path/to/image.png`, or attached screenshots). Keep each image reference bound directly to the specific sub-task it belongs to.
2. **Split Comma & Period Clauses:** When a prompt contains multiple instructions separated by `,` or `.`, split them into numbered sub-steps (`1.`, `2.`, `3.`) so no secondary instruction is lost.
3. **Default Safety Footer:** `distill.py` adds only the reply language and length (`Constraints: ...`). It never adds a ban the user did not write.

## 6. Execution Output
- Show the `Distilled (EN)` block (2–6 lines) ONLY when `distill.py` printed `Reply note: print the English version above your answer.` (config `show_distilled`, default off). When it printed `Reply note: do not repeat the English version in your reply.`, do not print the block or the note. When shown, it is followed, only in a CLI without a sudd status bar, by a 1-line token-savings bar (the status bar already shows it, so do not repeat it there):
  `⚡ sudd [<level>] ███████░░░ <pct>% shorter prompt (est. ~<raw_tokens>→<distilled_tokens> tokens) • <lite_model>`
  (`<lite_model>` is the real model id: `claude_translate_model` or `agy_translate_model` from `~/.sudd/config.json`, e.g. `haiku` or `gemini-helium-low`; never a nickname like flash-lite.)
  *(Estimate Thai & CJK at ~0.6 tokens/char and English at ~0.25 tokens/char).*
- Footer fallback: in a CLI without a status bar, end the reply with the one line printed by `python3 <skill_dir>/scripts/distill.py --statusline`.
- Immediately execute the requested task with the primary session model without verbose preamble.
