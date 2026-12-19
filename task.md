# task.md — sudd Roadmap & Backlog

Last updated: 2026-12-20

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

## Pending / Next
- [x] Sync updated `distill.py` and `SKILL.md` locally via `src/sudd_skill/install.py --yes` (`sudd doctor`: healthy, 0 issues).
- [ ] Run `claude auth login` if official Anthropic Claude Code endpoint is needed (alternate `claude-qwen` / `claude-kimi` / `claude-deepseek` / `claude-glm` profiles already work).
- [ ] Rotate the 3 API keys previously shared in chat.
- [ ] Optional: add Kimi CLI (`tui.toml` `[status_line]`) to `STATUSLINE_TARGETS` in `distill.py`, and mark Gemini CLI as discontinued in public READMEs/website.
- [ ] Optional: create OpenCode local TUI status bar plugin (`~/.config/opencode/plugins/sudd-status/index.ts`).
- [ ] Create `benchmark.html` / `th/benchmark.html` (initial results from `bench/thai-output/RESULTS.md` + GitHub Issue / Email submission form).
- [ ] Create `report.html` / `th/report.html` (bug/issue reporting via GitHub Issue template + `mailto:sufarwee@gmail.com` fallback) and link in nav/footer + `sitemap.xml`.
- [ ] Complete `--commit`, `--review`, `--compress` live smoke tests and L2/L3 + `opusplan` benchmarks in `bench/thai-output/`.
- [ ] Rollout: rename GitHub repo `prompt-distill` → `sudd-skill`, update git remote & push `main`, verify GitHub Pages, `npm publish` (`sudd-skill`) + deprecate `prompt-distill-skill`, update PyPI Trusted Publisher + release tag.
- [ ] Optional: move `docs/assets/shots` & `docs/assets/install-npx.*` into `web-suddskill/assets/` and update `.github/workflows/pages.yml` before removing `docs/`.
- [ ] Future monetization idea (if pursued): Open-Core — keep `sudd-skill` free/open-source; consider hosted hotkey menu-bar app / Chrome extension + lightweight 1-tool remote MCP for chat apps (100 free calls / first 1,000 founding users, then 100 THB / $5).
