<!-- Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com -->
# How sudd works: the flows behind a prompt that costs fewer tokens

*A developer's tour of the hooks, the message channels and the sandbox surprises. Updated 2026-12-30, after version 1.19.0.*

sudd (`/sudd`) cuts the tokens you spend on an AI coding CLI in two ways:

1. **Translate and compress your prompt** with the smallest model you have (Haiku, `gemini-helium-low`...), so the expensive main model reads a short English spec instead of a long Thai paragraph.
2. **Skip the main model altogether** for chores that plain code can answer ("where is the class `LoginForm`?", "zip this folder", "show my usage").

Everything is stdlib Python. No server, no daemon; the only network traffic is whatever the small model you chose uses (a local CLI such as `claude -p`, or a cloud API if you configure one). This document explains the moving parts, so you can follow the code (`skills/sudd/scripts/`) or build the same thing for another CLI.

Where a claim was tested against a real CLI it says **verified**. Where it was not, it says **not verified**.

---

## 1. The map

```
                       ┌──────────────────────────────────────────────┐
  you type a prompt ──▶│ Claude Code: UserPromptSubmit hook            │
                       │   prompt_hook.py  (reads JSON on stdin)       │
                       └───────────────┬──────────────────────────────┘
                                       │
        ┌──────────────┬───────────────┼─────────────────┬─────────────────┐
        ▼              ▼               ▼                 ▼                 ▼
   raw: / empty    /sudd        word-trigger     ASCII-only        non-English
   subprocess      status|usage…    ("in folder")    prompt            prompt
        │              │               │                 │                 │
     exit 0       distill.py        distill.py          exit 0         distill.py
   (untouched)    --status …        --word-trigger   (untouched)      (lite model)
                       │               │                                   │
                       ▼               ▼                                   ▼
              {"decision":"block"}  {"decision":"block"}      {"hookSpecificOutput":
              main model never      main model never           {"additionalContext": EN text},
              called                called                     "systemMessage": EN (if show on)}
```

Four files carry the whole design:

| File | Role |
|---|---|
| `skills/sudd/scripts/prompt_hook.py` | The router. Decides which of the five paths a prompt takes. |
| `skills/sudd/scripts/distill.py` | The engine: distill, chores, stats, status screens, provider calls, `--hook on|off`. |
| `skills/sudd/SKILL.md` | The same features for CLIs that have **no** hook: the model runs `distill.py` as a tool. |
| `~/.sudd/{config.json,stats.json,history.jsonl}` | Shared state for every CLI, the browser extension and the hotkey. `/sudd reset 7\|14\|30\|all` moves old data to `~/.sudd/backup/`. |

## 2. The hook system (Claude Code)

Claude Code runs a command at defined moments and passes event data as JSON on **stdin**. sudd uses four attachment points:

| Name | Event / setting | What sudd hangs on it |
|---|---|---|
| `UserPromptSubmit` | Runs when you press Enter, before the model sees the prompt | `prompt_hook.py`, the router (written into `~/.claude/settings.json` by `distill.py --hook on`; timeout 120 s) |
| `SubagentStart` | Runs when the main agent starts a subagent (also in Codex and Qwen CLI) | `prompt_hook.py` again: one fixed rule, no model call. It cannot block a subagent |
| `SessionStart` | Runs when a session opens | `hooks/auto_rule.py` (plugin install only): prints the sudd rule if `CLAUDE.md` does not have it yet |
| `statusLine` | A command whose one line of output becomes the status bar | `distill.py --statusline`, e.g. `sudd prompts 40% shorter, est. (16844->10030 tokens) | 96 prompt today | 181 total` |

`--hook on|off` edits `settings.json` in place, adds only its own entry (it finds it by the text `prompt_hook.py`), leaves every other hook alone and writes a `.bak-sudd` backup first.

`UserPromptSubmit` also runs when a background subagent reports back: the "prompt" is then the report, starting with `<task-notification>` or `<agent-message>`. `prompt_hook.py` lets such text through unread. Before that check, sudd distilled reports, and a report containing "in folder" could be blocked. A worker started by an orchestrator is a normal prompt to the hook, so it needs `SUDD_SWARM_WORKER=1`.

### The four ways a hook can talk back

This is the part most tutorials skip. A `UserPromptSubmit` hook can answer in different channels, and each one lands somewhere else:

| Channel | Who sees it | What it does | Status |
|---|---|---|---|
| plain stdout | the **model** | appended to the turn as context (the old way) | works, replaced by the JSON form below |
| `hookSpecificOutput.additionalContext` | the **model** | the same, explicit | **verified**: a hook put a secret code in `additionalContext`, the model answered with it |
| `systemMessage` | the **user** only | shown in the transcript as `UserPromptSubmit says: …`; not sent to the model | **verified** with `claude -p --output-format stream-json --include-hook-events` |
| `{"decision":"block","reason":…}` | the **user** only | stops the prompt: no model call, shown as `UserPromptSubmit operation blocked by hook: <reason>` plus `Original prompt: …` | **verified**: result `total_cost_usd: 0`, no assistant turn at all |

sudd uses all four ideas: `block` to answer things itself for free, `additionalContext` to hand the model the short English spec, `systemMessage` to show you the translation without asking the model to print it.

### Why this does not break the prompt cache

Prompt caching works on a stable prefix. sudd never edits anything earlier in the conversation:

- the lite model runs in a **separate process** (`claude -p --model haiku --tools ""`), with its own cache;
- a blocked prompt never enters the conversation;
- the distilled text is **appended** to the current turn, after the cached prefix.

That is the design reasoning, not a measurement: the 5-minute and 1-hour cache behavior was not benchmarked separately.

## 3. The five paths in `prompt_hook.py`

The router runs top to bottom and stops at the first path that matches.

**Path 0: step aside.** Exit silently (so Claude Code continues as if no hook existed) when `SUDD_SUBPROCESS=1` (we are inside our own lite call), the prompt is empty, or it starts with `raw:` (the user's escape hatch).

**Path 1: screens and reset.** `/sudd status | usage | stats | tools | config | help | commands | log`. The hook runs `distill.py` with the matching flag and returns `decision: block`. The numbers cost zero model tokens. Each screen has one job and repeats nothing from the others:

```
/sudd status    settings: provider, lite models, status bar, hook
/sudd usage     tokens saved: today, yesterday, week, month, last 7 days
/sudd stats     activity: streaks, busiest day; 7, 14 or 30 = that period, one row per CLI
/sudd tools     prompt size per CLI, 7, 14 and 30 days side by side
/sudd reset     7, 14, 30 or all: moves old data to ~/.sudd/backup/; no choice = only lists the choices
/sudd config    levels, language, output translation
```

**Path 2: word-trigger.** If the prompt contains a trigger word (default `in folder`, `ในโฟลเดอร์`; edit with `/sudd trigger add|rm`), the hook runs `distill.py --word-trigger` in the session's working directory and blocks the prompt with the result. Inside, a two-level design (section 4). Default trigger words: `in folder`, `ในโฟลเดอร์`, `commit เลย`, `push เลย`, `commit push เลย` (the last three are whole-prompt git words handled first in `local_chore`, spaces optional, never auto-stage). Do not start a prompt with `/` (Claude Code reads it as its own command) and do not add a trigger word equal to a chore word such as `zip` (trigger words are removed before matching).

**Path 3: ASCII-only prompts** exit untouched: English needs no translation. (`str.isascii()` is a deliberate shortcut: Latin-script text without accents passes through undistilled, whatever the language.)

**Path 4: distill.** Any non-ASCII prompt goes to `distill.py` with `SUDD_HOOK=1` in the environment. The engine builds a meta-prompt (the level rule L0–L3 plus a `Constraints:` line), calls the lite model, records stats, and prints the English text, a one-line `Reply note`, and the savings line. The hook wraps that into `additionalContext`. If `show_distilled` is on, it also sets `systemMessage` with the same English text.

**Failure policy: fail open.** Every `except` and every non-zero exit ends in "print nothing, exit 0". A broken hook must never eat the user's prompt.

## 4. Word-trigger: zero tokens first, a small model second

```
prompt with trigger word
        │
        ▼
 local_chore()  ── CHORES: ordered (regex, function) table, first match wins
        │  match ─▶ plain Python answers (grep, glob, zipfile)  ── 0 model tokens
        │
        └ no match ─▶ lite model, read-only
                      Claude Code: claude -p --model haiku
                                   --allowedTools "Glob Grep Read Bash(zip:*) Bash(ls:*) Bash(du:*)"
                      Codex:       codex exec -s read-only -m gpt-5.6-luna
                      agy:         agy --mode plan           (headless denies shell commands, see section 7)
```

The `CHORES` table is the part contributors extend. One row is a regex plus a function `fn(match, text, cwd) -> str`:

| Group | Phrases (with the trigger word) |
|---|---|
| search | `find file X`, `find class X`, `find function X`, `find component X`, `หาคำว่า … ` / `"quoted text"` |
| web dev | `find css class X` (defined + used), `find div class X`, `find id X`, `find api /path`, `find env X`, `who imports X`, `find event X`, `img without alt`, `find meta X`, `find package X`, `list todo` |
| files | `list files`, `recent files`, `largest files`, `how many files`, `files older than N days` (report only), `all .css` |
| archive | `zip src`, `unzip a.zip` (new file or folder, never overwrites) |

Rules every chore follows: read-only (except creating a new zip), output capped at 50 lines, skip `.git` / `node_modules`, files over 2 MB are skipped, and if the phrasing is unclear return `None` so the prompt falls to the small model. The weakness is honest: line-by-line regex misses tags split across lines and class names built in code.

Safety boundary: the lite model is given an allow-list of tools. For Claude Code that list has no write tool and `Bash` is limited to `zip`, `ls`, `du`, so deleting or moving files is not possible, by construction rather than by prompt.

## 5. Phase 1 and Phase 2: two different outputs

People mix these up, so, precisely:

| | Phase 1 (input) | Phase 2 (output) |
|---|---|---|
| What | your prompt, Thai → English, compressed | the agent's answer, English → your language |
| Who does it | the smallest model, before the main model runs | the smallest model, after the main model ran |
| Switch | always on for non-English prompts (`level` L0–L3) | `/sudd output on|off`, off by default |
| Saves | main-model **input** tokens | main-model **output** tokens (the main model answers in English, which is shorter) |

On top of Phase 1 sits one display option, `/sudd show on|off` (default off): show the English version to the user so they can check the translation or learn English.

- **Claude Code:** the hook shows it through `systemMessage`. Text comes from the small model. The main model prints nothing, so it costs the main model nothing.
- **Other CLIs (no such hook):** the main model must print it, which costs extra **output** tokens at that model's output price. Prices differ per provider and model, usually several times the input price, so keep it off unless you use a large model or want to verify.

## 6. Numbers that add up

The stats live in two files: `stats.json` (running totals) and `history.jsonl` (one JSON line per prompt, trimmed at 5 MB). Early versions showed 44% on one screen and 40% on another. The cause: one screen summed only the prompts that got shorter and clamped growth to zero; the other used `raw − distilled`.

Now every screen uses the same definition:

```
saved   = Σ raw_tokens − Σ distilled_tokens      (a prompt that grew counts against you)
percent = saved / Σ raw_tokens
```

The fixed `Constraints:` line that every distilled prompt carries is logged separately as `footer_tokens` and excluded, so short prompts are not unfairly penalised. Token counts are estimates (about 0.6 tokens per Thai/CJK character, 0.25 per English character), not tokenizer output.

## 7. Other CLIs, and what was learned the hard way

**One config, many CLIs.** The installer copies the skill into each CLI's skills folder (`~/.claude/skills`, `~/.gemini/config/skills`, `~/.codex/skills`, …) and writes a rule block into its instructions file. Without a hook those CLIs follow `SKILL.md`: the model itself runs `distill.py` as a tool.

**agy (Antigravity CLI) runs commands inside a macOS sandbox.** The profile (`~/.gemini/sandbox/profiles/exebox-*.sb`) denies reading your whole home directory, including `~/.sudd`. The script saw no config and no stats and cheerfully printed zeros. Reproduced with `sandbox-exec -f <profile> python3 distill.py --status`. Fix: `distill.py` detects the `PermissionError` on `~/.sudd`, prints one clear line instead of fake zeros, and the status-bar command (which agy runs outside the sandbox) keeps showing real numbers.

**A pseudo-terminal opens a curses UI.** `--status` shows interactive tabs when stdin and stdout are terminals. An agent's tool call can allocate a pty, so the screen "failed". Fix: skills always call `--status --plain` (a screen name), never a bare `--status`.

**Stale model nicknames.** `flash-lite` was retired for `gemini-helium-low`, but old configs and installed rule blocks still said `flash-lite`, and the agent echoed it in its footer. Fix: aliases in code, the config migrated in place, and the footer rule says "the real model id".

**agy hooks: tested, did not fire.** The agy binary accepts `UserPromptSubmit` in an Agent Plugins 1.1.0 plugin. The rules the validator enforced: `hooks.json` must sit at the plugin root (a `hooks/` subfolder is "never loaded", and a `hooks` field in `plugin.json` is ignored), and a handler must be flat (`{"type":"command","command":"./hook.py"}`, an executable inside the plugin). A test plugin passed `agy plugin validate` with `hooks 1`, was installed, and its hook printed a `systemMessage` and an `additionalContext`. Result in agy 1.x on macOS: **the hook never ran**, neither in `agy -p` (headless) nor in a pty-driven interactive session (no marker file written, the reply did not follow the injected context, and the agy log showed `loaded 1 named hooks from 1 hooks.json file(s)`, which is the user-level `impeccable` file, not the plugin). The plugin was uninstalled afterwards and the user's `hooks.json` was untouched. So: agy `UserPromptSubmit` from a plugin is **not working for sudd**, and whether agy has a user-only `systemMessage` is **unknown**. sudd therefore uses the skill route in agy, and the `show on` cost warning applies there. The interactive test was automated through a pseudo-terminal, so a manual check by a human in a real session is still worth doing.

**Codex CLI** runs the lite model as `codex exec -s read-only -m gpt-5.6-luna`. The `luna` model is what a free ChatGPT account can use; other accounts may need `word_trigger_model` in the config.

## 8. Try it, break it

```bash
npx sudd-skill                    # or: pip install sudd-skill
/sudd hook on                 # Claude Code only; open a new session
/sudd usage                   # your savings, answered by the hook for free
find class LoginForm in folder    # zero-token chore, main model never called
/sudd show on                 # see the English version of your prompts
```

Add a chore in two steps: write `def _my_chore(m, text, cwd) -> str` in `distill.py`, add one `(regex, fn)` row to `CHORES`, and add a case to `tests/test_plugin_hook.py`. See `CONTRIBUTING.md`.

---

### สรุปภาษาไทย (สำหรับเจ้าของโปรเจกต์)

- **หัวใจ** คือ hook `UserPromptSubmit` ของ Claude Code ที่ `prompt_hook.py` ทำหน้าที่เป็นตัวจัดเส้นทาง 5 ทาง: ข้ามเอง (`raw:`), หน้าจอ `/sudd usage|status|...` (block, ไม่เรียกโมเดล), word-trigger (งานไฟล์/เว็บด้วยโค้ดล้วน แล้วค่อยให้โมเดลเล็กสุด), พรอมต์อังกฤษล้วน (ปล่อยผ่าน), พรอมต์ภาษาอื่น (กลั่นด้วยโมเดลเล็กแล้วส่งเป็น `additionalContext`)
- **ช่องทางตอบกลับของ hook** มี 4 แบบ: stdout/`additionalContext` ไปถึงโมเดล, `systemMessage` ไปถึงผู้ใช้อย่างเดียว, `decision: block` หยุดพรอมต์ ทั้งหมดทดสอบกับ Claude Code จริงแล้ว (ค่าใช้จ่ายโมเดลหลักของ block = 0)
- **`show on`** ใน Claude Code แสดงผ่าน `systemMessage` ไม่เสียโทเค็นโมเดลหลัก ส่วน CLI อื่นโมเดลหลักต้องพิมพ์เอง จึงเสีย output token ตามราคาของแต่ละโมเดล
- **agy** รันคำสั่งใน sandbox ที่อ่าน `~/.sudd` ไม่ได้ จึงเคยเห็นเลข 0 ตอนนี้แจ้งข้อความที่ถูกต้องแทน และ agy มี hook `UserPromptSubmit` ผ่านปลั๊กอินสเปก 1.1.0 แต่ **ยังไม่ได้ทดสอบสด** และยังไม่รู้ว่ารองรับ `systemMessage` หรือไม่
- **ตัวเลขสถิติ** ทุกหน้าใช้สูตรเดียว: ประหยัด = ก่อนกลั่น − หลังกลั่น
