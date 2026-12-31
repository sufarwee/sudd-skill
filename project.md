# project.md — sudd (`sudd-skill`, formerly `prompt-distill`)

Owner: Sufarwee Dunyamat (SufarweeDeDev) — https://github.com/sufarwee/sudd-skill

## Goal
Open-source CLI skill (`stdlib` Python, zero server/daemon) that reduces input and output token usage across AI coding CLIs (Claude Code + alternate endpoints such as Alibaba Cloud, Antigravity `agy`, OpenCode, Codex, Qwen CLI, DeepSeek Harness `dsh`, GLM, Kimi, Trae; Gemini CLI is discontinued/legacy) without switching the active session model or breaking Prompt Cache.

## Layers (vs. output-only tools like Caveman)
1. **Input Translation & Routing Layer:** Small isolated model (`haiku` / `ANTHROPIC_DEFAULT_HAIKU_MODEL` on alternate Claude endpoints, `agy/gemini-helium-low`, OpenRouter `auto` free/paid tier with HTTP 402 fallback, DeepSeek Harness `dsh --profile headless` with `DEEPSEEK_API_KEY` fallback, Qwen, GLM, Ollama, etc.) translates & compresses non-English prompts (and opt-in Latin-script prompts) before the main model sees them.
2. **Output Discipline Layer (EN + non-EN):** Anti-drift `OUTPUT_LEVEL_DIRECTIVES` (`L2`/`L3`) applied both to distilled prompts and (via constant `additionalContext` in `prompt_hook.py`) to ASCII/English prompts.
3. **Zero-Token Local Layer:** `word-trigger` hook handles read-only file, web, and allowlisted git status/log/branch queries directly in Python with `decision: block` (0 main-model tokens). Also whole-prompt Thai git words (`commit เลย`, `push เลย`, `commit push เลย`, via `distill.py`, never auto-stage) and a locked `move A to B in folder` chore (inside cwd, never overwrites). Not available at 0 tokens: delete, overwrite, custom-message commit, worktree, branch create/delete, stash, reset, rebase.
4. **Dev-Workflow Layer:** `--commit`, `--review`, and `--compress <file>` in `distill.py` keep `SKILL.md` lean while cutting tokens in common workflows.

## Documentation Map
| File | Audience | Purpose |
|---|---|---|
| `README.md` / `README.th.md` (+ 12 locales) | General users | Install, quickstart, commands, supported CLIs |
| `README.tech.md` | Owner / maintainers | Architecture, hook channels, security model, config keys, adding features |
| `readflows.md` | Developers (EN) | Walkthrough of Claude Code hook flows & channels |
| `claudealibaba-profile.md` | Owner / Claude Code users | 6 editable Alibaba Cloud Intl Claude Code profiles (`/model opusplan`) |
| `project.md` | Owner / agents | High-level project vision & doc map |
| `extension/README.md`, `web-suddskill/web-guide.html` (+ `th/`) | Users | Browser extension: install and use |
| `manual/MANUAL.th.md` (+ html, docx) | Thai users and admins | Full manual |
| `task.md` | Owner / agents | Active roadmap & completed work |
| `HANDOFF.md` | Owner / agents | Local session state & pending release notes (do not commit if keeping local-only) |

## Platform Support & Limitations (CLI · Desktop App · Web)
- **Auto-install on setup:** `npx sudd-skill`, `uvx` / `sudd-install`, and `curl | bash` auto-install skills and register Local MCP (`mcp_server.py`) for every supported CLI/app **already present** on the machine.
- **Installed an app later?** Re-run `npx sudd-skill --yes` (or `sudd-install --yes` / `curl | bash`), or `npx sudd-skill --install-mcp` for MCP-only apps. Safe and non-destructive (preserves `~/.sudd/config.json` & stats). Restart the app or open a new session (no OS reboot needed).

| Tier | Platforms | How it works | Limitation |
|---|---|---|---|
| **Coding CLIs** | Claude Code, agy, OpenCode, Codex, Qwen, DeepSeek Harness (`dsh`), Kimi CLI, GLM, Trae | Skills + `distill.py` | Claude Code, agy, Qwen CLI and Codex (after the user trusts it in `/hooks`) have a pre-submit hook. It adds the English version; the original is still sent. The others have no hook |
| **Local MCP (`stdio`) Desktop Apps** | Claude Desktop, Cursor, Windsurf, DeepSeek Harness, Freebuff | Auto-registered in app MCP JSON | No pre-submit hook: prompt hits the main model first before invoking `sudd_distill` |
| **Remote MCP (`HTTPS`) Apps/Web** | ChatGPT App/Web, Kimi App | Needs HTTPS MCP / tunnel, or `APP_PROMPT.md` | Cannot connect to local `stdio` `mcp_server.py`; `APP_PROMPT.md` does not log `~/.sudd/` stats |
| **Browser extension** | `claude.ai`, `chatgpt.com`, `gemini.google.com`, `meta.ai`, `chat.qwen.ai`, `chat.deepseek.com`, `kimi.com`, `manus.im` in Chrome, Edge, Brave, Arc, Vivaldi, Opera, Firefox 142+ | `extension/` + local bridge `sudd_bridge.py` replace the text before it is sent; popup in EN/TH | These 8 sites only; bridge must be running; Firefox unloads it on exit until Mozilla signs it; five sites tried live, signed out; text replacement tried on all 8 (`bench/web/RESULTS.md`) |
| **Closed Consumer Apps/Web** | Meta AI App, Dola/Cici App, Gemini App | `APP_PROMPT.md` Custom Instructions only | No user MCP support; no pre-submit token reduction or `~/.sudd/` stats |

## Website Rules
- Keep the auto-scrolling language-flag marquee on `web-suddskill/index.html` and `web-suddskill/th/index.html` (user-confirmed intentional design; suppressed via `.impeccable/config.json`).
