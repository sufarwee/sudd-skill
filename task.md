# task.md — sudd Roadmap & Backlog

Last updated: 2026-12-30

## Completed (2026-12-19 — 5 Efficiency Upgrades)
- [x] **1. Anti-drift `OUTPUT_LEVEL_DIRECTIVES` (`L2`/`L3`)** in `skills/sudd/scripts/distill.py` — forbids greetings, sign-offs, hedging, and question recaps while keeping `L1` friendly and preserving security warnings, breaking changes, and edge cases.
- [x] **2. English / ASCII output directive in `prompt_hook.py`** — injects constant `additionalContext` (cache-safe) only when `output_level` is `L2`/`L3` and `en_output_directive` is enabled (default `true`).
- [x] **3. Dev-workflow sub-commands in `distill.py` (no `SKILL.md` bloat)** — `--commit` (1-line conventional commit), `--review` (1-line-per-finding), `--compress <file>` (dry-run by default with unified diff + safety check + `.bak-sudd` backup on `--apply`).
- [x] **4. Smart Skip / Cost-Guard + Opt-in Latin detection** — added `min_chars` (default `0`), `en_output_directive` (default `true`), `latin_detect` (default `false`), CLI toggles (`--min-chars`, `--en-output`, `--latin-detect`), and config screen display.
- [x] **5. Safe read-only Zero-Token `word-trigger` chores** — added allowlisted `_git_status`, `_git_log`, `_git_branch` using `shell=False` and specific trigger phrases to avoid false blocking.
- [x] Technical README created (`README.tech.md`), plus `project.md` and `HANDOFF.md` updated.

## Completed (2026-12-19 Evening — Full `sudd` Rename, External Keys, Quota Alerts & Website)
- [x] Full rename `prompt-distill` / `pdistill` → `sudd-skill` / `sudd` across directories (`skills/sudd/`, `src/sudd_skill/`), central dir (`~/.sudd/` with safe auto-migration from `~/.pdistill/`), rule markers (`<!-- SUDD_AUTO_RULE -->`), `stale_paths` cleanup, `pyproject.toml`, `package.json`, `install.sh`/`.ps1`, plugins, hooks, CI, bench, tests, website, and all 14 `README*.md`.
- [x] Zipped legacy `docs/` site to `legacy-website-docs-backup.zip` (`docs/` retained while `pages.yml` still copies `docs/assets/shots` & `install-npx.*`).
- [x] Fixed `--statusline on` and `--hook on` in `distill.py` to overwrite stale `skills/pdistill/...` paths in `settings.json`, and highlighted `sudd` in bold bright yellow (`\033[1;93m`, respects `NO_COLOR`).
- [x] Added first-class `openrouter` provider preset (`OPENROUTER_API_KEY`, `openrouter_translate_model`) in `distill.py` and `skills/sudd/config.json`.
- [x] Added `[QUOTA]` (HTTP 429 / `RESOURCE_EXHAUSTED`), `[AUTH]` (401/403), and `[MODEL]` (404) warnings in `distill.py`, surfaced as non-blocking `⚠️ sudd:` `systemMessage` in `prompt_hook.py`.
- [x] Upgraded `web-suddskill/`:
  - [x] 5-stage symmetric `sudd-workflow.svg` (`INPUT` → `sudd core L0–L3` → `primary LLM` → `output level L0–L3` → `FINAL REPLY`, `L1 [default]` yellow, symmetric `extra: external lite` / `extra: output_translate`).
  - [x] Updated `sudd-claude-examples.svg` (`INPUT`, `sudd (compresses)`, `OUTPUT` / `L0–L3 (default L1)`, generic smallest-model names) and `sudd-works-with.svg`.
  - [x] Hero `#scene` non-overlapping `INPUT`/`OUTPUT` badges, Thai `#distill` example (`Reply in Thai`), EN `#distill` reply-language line, 3-line Thai `#levels` example, full-width `.extbar` callout bar below workflow SVG.
  - [x] New EN & TH guide pages `external-keys.html` / `th/external-keys.html` (Claude Code + Gemini, Claude Code + OpenRouter, agy & OpenCode + OpenRouter) + updated `sitemap.xml` (fixed `impeccable` kicker finding).
- [x] Unit & integration tests verified: **53/53 passing** (`python3 -m unittest discover -s tests -v`).

## Completed (2026-12-20 — Audit Fixes, OpenRouter Auto-Tier, DeepSeek CLI & Alibaba Profiles)
- [x] Added/updated full author credit `Sufarwee Dunyamat (SufarweeDeDev)` across remaining code files (`__init__.py`, `install.py`, `distill.py`, `bin/install.js`, `install.sh`, `install.ps1`, `tests/*.py`).
- [x] Switched default `agy` lite model to `gemini-helium-low` / `gemini-helium-medium` in repo & local `~/.sudd/config.json`.
- [x] OpenRouter `"auto"` tier detection in `distill.py` (`GET /auth/key`, 10-min SHA-256-hashed cache in `~/.sudd/openrouter_tier.json`, `openrouter/free` on free tier, `openrouter_paid_model` on paid tier, automatic HTTP 402 fallback to `openrouter/free`) + 4 unit tests.
- [x] Fixed inline `Constraints:` stripping in `record_stats()` so single-line model outputs no longer report misleading `saved 0%`.
- [x] Added `ANTIGRAVITY_AGENT` detection to `detect_source()` (`agy`) and `resolve_backend()`.
- [x] Fixed Claude Code alternate-endpoint lite delegation: when `ANTHROPIC_BASE_URL` and `ANTHROPIC_DEFAULT_HAIKU_MODEL` are set and `model == "haiku"`, `distill.py` invokes `ANTHROPIC_DEFAULT_HAIKU_MODEL` (preserves `/model opusplan` & Prompt Cache).
- [x] Fixed DeepSeek Harness CLI (`dsh` / `dsh-cli`) support: replaced obsolete `dsh -p` with `dsh --profile headless <prompt>`, added `dsh` alias & `DSH_HOME`/`DSH_PROFILE` auto-detection, added `detect_source()` markers (`.dsh/`, `.kimi/`, `.glm/`, `.trae/`), and added automatic `DEEPSEEK_API_KEY` OpenAI-compat fallback + 4 unit tests.
- [x] Created 6 editable Alibaba Cloud Intl Claude Code profiles in `~/.claude-profiles/` (`claude-qwen`, `claude-qwen38`, `claude-qwen37`, `claude-kimi`, `claude-deepseek`, `claude-glm`) + documentation in `claudealibaba-profile.md`.
- [x] Live-verified external API keys (redacted in memory only): Google AI Studio (`gemini-3.5-flash-lite` ✅), OpenRouter `auto` (`is_free_tier: True` → `openrouter/free` ✅), Alibaba Cloud Intl (`qwen3.8-flash` ✅).
- [x] Unit & integration tests verified: **70/70 passing** (`python3 -m unittest discover -s tests`).

## Completed (2026-12-20 Afternoon — Unified Stats/Heatmap, `/sudd command` & Freebuff MCP)
- [x] Removed 14-day gate on `_heatmap(daily)` in `skills/sudd/scripts/distill.py` (heatmap now renders from day 1).
- [x] Unified `/sudd stats [today|yesterday|week|month|all]` with Weekly/Monthly sections, compact `Levels` line in `--status --plain`, and Terminal TUI period switching (`a`/`w`/`m` or `Space` for All / Week / Month).
- [x] Reorganized `--commands` with `Frequently used` at the top (added `trigger list|add <word>|rm <word>`, `set L0|L1|L2|L3`, `output on|off`, `output level L0-L3`) and added `/sudd command` alias + `week`/`month` routing in `skills/sudd/scripts/prompt_hook.py`.
- [x] Cleaned up duplicate `/sudd stats` definition in `skills/sudd/SKILL.md` and documented aliases + TUI keys.
- [x] Added **Freebuff** (`~/.agents/mcp.json`) to Local MCP targets in both `bin/install.js` and `src/sudd_skill/install.py`; synced all local CLI skills & MCP configs.
- [x] Documented installer behavior (`npx` / `uv` / `curl`), post-install app re-run rule, and CLI/Desktop App/Web limitations in `HANDOFF.md` and `project.md`.
- [x] Unit & integration tests verified: **83/83 passing** (`python3 -m unittest discover -s tests -v`).

## Completed (2026-12-20 Late Afternoon — Screenshots, Web Layout, Claude Code 0-Token Git & SVG)
- [x] Replaced 5 screenshots with fresh `/sudd` captures (`antigravity-cli`, `opencode-cli`, `antigravity-app` clean shot, `opencode-app`, `deepseek-harness`) and text-edited 3 legacy `pdistill` shots (`claude-code`, `codex-app`, `jcode`) in `web-suddskill/assets/shots/*.png` and `docs/assets/shots/*.webp` (1200×750). Dropped discontinued `gemini-cli` from README screenshots.
- [x] Redesigned screenshots to **CLI-first 2×2 grid** with **Desktop Apps tucked in collapsible `<details>`** in `README.md`, `web-suddskill/index.html`, and `web-suddskill/th/index.html`.
- [x] Fixed cramped half-width text globally across `web-suddskill/{,th/}{index,about,docs}.html` (removed `max-width: 56ch`/`60ch`/`74ch`/`760px`/`820px` caps) and deduped `#status` from 7 cards to 3 distinct patterns.
- [x] Added safe exact-match 0-token git commands in Claude Code hook (`skills/sudd/scripts/prompt_hook.py` & `distill.py`): `/sudd push` (or exact `git push` + trigger word) and `/sudd commit <msg>` (staged changes only, no auto-stage, `shell=False`). Verified **89/89 unit tests passing**.
- [x] Added single-line `#zero-token` heading (`Claude Code 100%`) and collapsible `<details>` Git comparison table (Claude Code hook vs `agy`/other CLIs) in EN & TH web pages.
- [x] Updated `web-suddskill/assets/sudd-works-with.svg` and `web-suddskill/docs.md` to accurately show Desktop Apps = partial (Local MCP, no pre-submit hook), Web = `extension/` (3 sites only), and `hotkey/` pre-send.
- [x] Syntax-checked `extension/` (`manifest.json`, `background.js`, `content.js`) and `hotkey/build.sh` (`OK`).
- [x] Pushed web & screenshot batch `de7e006` to `origin/main` (remaining local working tree files left uncommitted for owner review).

## Completed (2026-12-20 Evening — Release v1.17.1, AGENTS.md, Downloads, Extension Diagrams & Stats Polish)
- [x] Released **v1.17.1** (`package.json`, `pyproject.toml`, GitHub tag, npm published) with updated READMEs (14 languages + top logo/website badges) and edited `claude-code-preview` / `agy-cli-preview` images.
- [x] Created workspace rule `AGENTS.md` (and published downloadable copy in `web-suddskill/assets/downloads/AGENTS.md` linked from `docs.md`, `docs.html`, `th/docs.html`).
- [x] Added `extension/icons/icon-{16,48,128}.png`, wired into `extension/manifest.json`, and packaged `web-suddskill/assets/downloads/sudd-extension.zip` (12 KB) + `APP_PROMPT.md`.
- [x] Added EN & TH 4-step extension usage SVG diagrams (`sudd-extension-usage*.svg`), troubleshooting in `web-guide.html` / `th/web-guide.html`, and macOS/Windows keyboard shortcuts table in docs.
- [x] Polished `distill.py` status/stats/heatmap spacing (clean `────────` dividers, spaced `· ░ ▒ ▓ █` heatmap cells, sleek `▰`/`▱` slim bars that never collide vertically).
- [x] Rebuilt `hotkey/build/SuddHotkey.app` with latest `distill.py` & `sudd_clip.py`.
- [x] Updated `web-suddskill/sitemap.xml` with `web-guide.html` and `benchmark.html` (EN & TH) for GSC.

## Completed (2026-12-27 — Subagents, orchestrators, feature table)
- [x] `SubagentStart` hook for Claude Code, Codex and Qwen CLI (`HOOK_EVENTS` in `distill.py`, `hooks/hooks.json` for the plugin); agy hook ignores subagent conversations.
- [x] Fixed: reports from background subagents were distilled as if typed, and one containing "in folder" could be blocked.
- [x] Fixed: a non-English worker brief (`SUDD_SWARM_WORKER=1`) could still run as a file or git chore.
- [x] `--swarm` prints only the brief on stdout.
- [x] Docs: feature table and "Subagents and orchestrators" in README (14 languages, short version in 12), `docs.md`, both `docs.html`, manual, `readflows.md`, `reference.md`, `AGENTS.md`.

## Completed (2026-12-30 — Stats for 7/14/30 days, per CLI)
- [x] `/sudd stats 7|14|30` (any number of days; also `/sudd tools 7`, `7d`, `7 days`, `7วัน`): prompts, before, after, fewer tokens and 0-token jobs of the period, one row per CLI. No model call where the hook is on.
- [x] `/sudd tools` and `/sudd stats` compare 7, 14 and 30 days side by side. Claude Code, Codex, Qwen CLI and agy are always listed.
- [x] 0-token jobs are counted per day from 2026-12-30 (`chores_by_day` in `stats.json`); earlier ones have no date.
- [x] This Mac: stats before 2026-12-21 moved to `~/.sudd/backup/old-data-before-20261221/` (110 prompts, plus a full copy); 678 kept.
- [x] Installed copies updated for Claude Code, Codex, Qwen CLI, agy and `~/.agents`. README EN/TH, docs EN/TH and the manual updated. 103/103 tests pass.

## Completed (2026-12-31 — orchestvee)
- [x] `/orchestvee <task>` for Claude Code (`skills/orchestvee/`), with subagents `suddsummon-sonnet` (works) and `suddsummon-opus` (checks and fixes). They replace `sudd-reviewer`, which was never released.
- [x] Installers, plugin manifest, `/sudd` menu, README EN/TH, docs EN/TH, manual. Fixed: a brief with "in folder" was blocked by the word trigger.
- [x] Site section `#orchestvee` (EN/TH) with diagrams and a table of measured cost, tokens and time (one run each).

## Pending / Next
- [ ] orchestvee: add to the 12 translated READMEs, type the three `@suddsummon-...` names in a real screen, repeat the benchmark for a steadier number.
- [ ] `web-suddskill/build.py` stops: many TH strings no longer match `index.html`. Edit `index.html` and `th/index.html` by hand until it is fixed.
- [x] Committed the 2026-12-30 changes. Kept local, not committed: `web-suddskill/_preview-table.html`, `design/`, `start.sh`.
- [ ] Release a version after 1.19.0: the new stats command is not in 1.19.0 as committed.
- [ ] Codex: trust the sudd hook in `/hooks`, change `gpt-5.6-sol` (refused on 2026-12-25), then check that Codex rows appear in `/sudd tools`.
- [ ] Qwen CLI: choose a working model with `/model`, use it once, then check that its row appears.
- [ ] Replace the Gemini API key in the environment (HTTP 401 on 2026-12-25).
- [x] Added `/sudd stats 7|14|30` to the 12 translated READMEs (not reviewed by native speakers).
- [x] Rebuilt `hotkey/build/SuddHotkey.app` with the current `distill.py`.
- [ ] Test by hand: extension on the live claude.ai, chatgpt.com and gemini.google.com; the ⌥⇧S key press; Antigravity, ChatGPT and DeepSeek Harness apps.
- [ ] OpenCode and JCode copies of the skill were not updated on 2026-12-30.
- [x] Installed 1.19.0 on this Mac (2026-12-28).
- [ ] Publish 1.19.0 to npm and PyPI (owner login needed); this also updates the README shown there.
- [ ] Live test of subagents in Codex, Qwen CLI and agy.
- [x] Sync updated `distill.py` and `SKILL.md` locally via `src/sudd_skill/install.py --yes` (`sudd doctor`: healthy, 0 issues).
- [ ] Run `claude auth login` if official Anthropic Claude Code endpoint is needed (alternate `claude-qwen` / `claude-kimi` / `claude-deepseek` / `claude-glm` profiles already work).
- [ ] Rotate the 3 API keys previously shared in chat.
- [ ] Document "installed a new CLI/app later?" + CLI / Desktop App / Web limitations matrix in public `README.md`, `README.th.md`, and `web-suddskill/`.
- [ ] Optional: add Kimi CLI (`tui.toml` `[status_line]`) to `STATUSLINE_TARGETS` in `distill.py`, and mark Gemini CLI as discontinued in public READMEs/website.
- [ ] Optional: create OpenCode local TUI status bar plugin (`~/.config/opencode/plugins/sudd-status/index.ts`).
- [x] Create combined `benchmark.html` / `th/benchmark.html` (initial results from `bench/thai-output/RESULTS.md` + GitHub Issue / Email submission & bug report sections), linked in nav & footer (`Bench & Report` / `ผลเทส & แจ้งปัญหา`).
- [x] Create `web-guide.html` / `th/web-guide.html` (Chromium extension install for Chrome/Brave/Edge/Arc/Vivaldi/Opera, honest Web & Desktop App matrix, macOS hotkey) and Thai `sudd-works-with.th.svg`.
- [ ] Complete `--commit`, `--review`, `--compress` live smoke tests and L2/L3 + `opusplan` benchmarks in `bench/thai-output/`.
- [ ] Rollout: rename GitHub repo `prompt-distill` → `sudd-skill`, update git remote & push `main`, verify GitHub Pages, `npm publish` (`sudd-skill`) + deprecate `prompt-distill-skill`, update PyPI Trusted Publisher + release tag.
- [ ] Optional: move `docs/assets/shots` & `docs/assets/install-npx.*` into `web-suddskill/assets/` and update `.github/workflows/pages.yml` before removing `docs/`.
- [ ] Future monetization idea (if pursued): Open-Core — keep `sudd-skill` free/open-source; consider hosted hotkey menu-bar app / Chrome extension + lightweight 1-tool remote MCP for chat apps (100 free calls / first 1,000 founding users, then 100 THB / $5).
- [ ] Copy the updated `skills/sudd/scripts/*` over `~/.claude/skills/sudd/scripts/` (installed copy lacks the Thai git words and `move`), then test `push เลย` in Claude Code. Decide whether to add the git words to `prompt_hook.py` for true 0 tokens.
- [ ] Commit the 2026-12-21 doc batch (move chore, zero-width fix, "Default trigger words" section in docs, READMEs in 14 languages, config.json defaults, CONTRIBUTING, HANDOFF). Ask a native speaker to review the new section in the 12 translated READMEs.
- [ ] Decide on the Antigravity IDE row in the "What works where" table (currently "Not tested yet").
- [x] Partial reset with backup folder, browser extension popup, Chrome/Edge/Firefox zips, EN/TH guide (2026-12-30).
- [x] Owner picked extension design 1, black and yellow (2026-12-30).
- [ ] Try the extension by hand in Edge and Firefox on the live sites; sign the Firefox version at Mozilla for a permanent install.
- [x] Extension 1.2.0: slogan, any language, one-line command, helper starts at login (`sudd_bridge.py --autostart`, installer `--browser`). On for this Mac.
- [x] Extension 1.3.0: 8 sites (added Meta AI, Qwen, DeepSeek, Kimi, Manus), how-to page after the first install, text is now written so React sites really send the new text.
- [x] Popup shows the shortcut the browser really assigned and warns when there is none (in the owner's Brave, SEO Minion had Alt+Shift+S).
- [x] Web benchmark on the 8 real sites in Brave (`bench/web/`), table on the Report page EN/TH.
- [ ] Press the extension button by hand on the signed-in sites; send on Kimi (login) and Manus (credits).
- [ ] Test the login start on Windows and Linux.
- [ ] Release a new version: npm 1.19.0 does not have the new bridge (`/stats`, Firefox).
