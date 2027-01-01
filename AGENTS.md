---
description: sudd-skill platform capability truths, honest token-saving claims, and web/README layout conventions
---

# sudd-skill Project Rules

## 1. Platform Support & Token-Saving Truths (Never Overclaim)
- **"Supported" ≠ "cuts input tokens":** Never describe Desktop Apps (Local MCP) as "full support / full script & stats parity" (`ใช้งานเต็มรูปแบบ`) for token savings.
- **No pre-submit hook in chat/desktop apps:** Claude App (free chat), Antigravity App, DeepSeek Harness, Freebuff, Cursor, Windsurf, and CLIs without hooks receive raw non-English text in the main model *before* any tool/skill runs. Calling `sudd_distill` adds tokens on top; Local MCP is for UX (`/sudd` menu, tools, chores, stats), **not** input token reduction on its own.
- **CLIs with a blocking hook (Claude Code, agy 1.6+, Qwen CLI; Codex after the user trusts it in `/hooks`) = 0 tokens for chores** (measured 2026-12-25, `bench/live/RESULTS.md`):
  - Regular prompts inject English `additionalContext` alongside the raw prompt (the `⚡` bar is a size estimate; value comes from a clearer brief).
  - Read-only git chores (`git status`, `git diff`, `git log short`, `git branch` list) and exact-match `/sudd push` (or exact `git push` + trigger) / `/sudd commit <msg>` (staged only, no auto-stage, `shell=False`) block the main model for true 0-token execution.
  - agy uses `PreInvocation` in `~/.gemini/config/hooks.json`. OpenCode, JCode and desktop apps have no blocking pre-submit hook.
  - A hook never removes the original prompt: ordinary prompts cost more input (up to 1.3% measured 2027-01-01; under 200 characters only the reply rule is added), so never call the `⚡` percentage "saved".
  - Subagents: the `SubagentStart` hook (Claude Code, Codex, Qwen CLI) adds one fixed rule; agent reports (`<task-notification>`, `<agent-message>`...) are never distilled or blocked; orchestrator workers need `SUDD_SWARM_WORKER=1`. Tested live in Claude Code only (2026-12-27): do not claim more for the others.
  - Always report results per CLI (Claude Code, Codex, agy, Qwen), not only a combined total.
  - Claude App Code/Cowork mode gives CLI hook parity only on paid plans (Pro/Max/API).
- **Output-side savings** (`output_level`, English reply + lite translate) apply on any platform where instructions are in context.
- **True free input token savings = pre-send interception:**
  - `hotkey/` (macOS clipboard distiller, `⌥⇧S`): works in any app or web; raw non-English never hits the main model and stats save to `~/.sudd/`.
  - `extension/` (MV3 extension: Chrome, Edge, Brave, Arc, Vivaldi, Opera, and Firefox 142+; UI in EN/TH only; packed by `extension/build.sh`; five of the sites tried live in Chromium, signed out; text replacement code alone tried on all 8 in Brave, `bench/web/RESULTS.md`; not tested in Edge or Firefox): intercepts submit on **selected web sites only** (`claude.ai`, `chatgpt.com`, `gemini.google.com`, `meta.ai`, `chat.qwen.ai`, `chat.deepseek.com`, `kimi.com`, `manus.im`).
  - Other web/chat apps (anything not on that list, and mobile apps): prompt-only via `APP_PROMPT.md` (no local Python script, no separate lite model, no `~/.sudd/` stats).
- **Freebuff:** Registered at `~/.agents/mcp.json` for Local MCP, but untested live — always mark as untested.
- Always keep English (`web-suddskill/`) and Thai (`web-suddskill/th/`) claims aligned with these limits.

## 2. Web & README Layout Conventions
- **Screenshots:** CLI tools are primary in a **2×2 grid**; Desktop Apps sit in a collapsible `<details>` block as secondary. Avoid cluttered 3-column grids.
- **Text width (`web-suddskill/`):** Do not add narrow `max-width` caps (e.g. `56ch`, `60ch`, `760px`) on `p`, `details`, `.apps`, `.howto`, `.langs p`, or `.extbar p` — let copy align evenly across `.wrap`.
- **Status cards (`#status`):** Keep one card per distinct display mode (footer status line, inline reply line, `/sudd stats`); do not duplicate identical examples across tools.
- **Screenshot edits:** When updating old `pdistill` screenshots, replace only the text (`pdistill` → `sudd`, `/pd` → `/su`, `/pdis` → `/su`) and avoid screenshots leaking personal info or old repo folder names (`prompt-distill-skill`).
- **Nav & Icons:** Keep `Report` / `แจ้งปัญหา` after `About` / `เกี่ยวกับ`, lightweight flag icons (`th.webp` / `gb.webp`), and always preserve `.ghlink` GitHub icon on all pages including mobile.
