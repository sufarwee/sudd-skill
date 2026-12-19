# project.md — sudd (`sudd-skill`, formerly sudd-skill)

Owner: Sufarwee Dunyamat (SufarweeDeDev) — https://github.com/sufarwee/sudd-skill

## Goal
Open-source CLI skill (`stdlib` Python, zero server/daemon) that reduces input and output token usage across AI coding CLIs (Claude Code + alternate endpoints such as Alibaba Cloud, Antigravity `agy`, OpenCode, Codex, Qwen CLI, DeepSeek Harness `dsh`, GLM, Kimi, Trae; Gemini CLI is discontinued/legacy) without switching the active session model or breaking Prompt Cache.

## Layers (vs. output-only tools like Caveman)
1. **Input Translation & Routing Layer:** Small isolated model (`haiku` / `ANTHROPIC_DEFAULT_HAIKU_MODEL` on alternate Claude endpoints, `agy/gemini-helium-low`, OpenRouter `auto` free/paid tier with HTTP 402 fallback, DeepSeek Harness `dsh --profile headless` with `DEEPSEEK_API_KEY` fallback, Qwen, GLM, Ollama, etc.) translates & compresses non-English prompts (and opt-in Latin-script prompts) before the main model sees them.
2. **Output Discipline Layer (EN + non-EN):** Anti-drift `OUTPUT_LEVEL_DIRECTIVES` (`L2`/`L3`) applied both to distilled prompts and (via constant `additionalContext` in `prompt_hook.py`) to ASCII/English prompts.
3. **Zero-Token Local Layer:** `word-trigger` hook handles read-only file, web, and allowlisted git status/log/branch queries directly in Python with `decision: block` (0 main-model tokens).
4. **Dev-Workflow Layer:** `--commit`, `--review`, and `--compress <file>` in `distill.py` keep `SKILL.md` lean while cutting tokens in common workflows.

## Documentation Map
| File | Audience | Purpose |
|---|---|---|
| `README.md` / `README.th.md` (+ 12 locales) | General users | Install, quickstart, commands, supported CLIs |
| `README.tech.md` | Owner / maintainers | Architecture, hook channels, security model, config keys, adding features |
| `readflows.md` | Developers (EN) | Walkthrough of Claude Code hook flows & channels |
| `claudealibaba-profile.md` | Owner / Claude Code users | 6 editable Alibaba Cloud Intl Claude Code profiles (`/model opusplan`) |
| `project.md` | Owner / agents | High-level project vision & doc map |
| `task.md` | Owner / agents | Active roadmap & completed work |
| `HANDOFF.md` | Owner / agents | Local session state & pending release notes (do not commit if keeping local-only) |
