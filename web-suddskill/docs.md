<!-- Sufarwee Dunyamat (SufarweeDeDev) — source of docs.html -->
## Install

Pick one. Each asks for a default level and a backend, then writes the skill into your tools.

### npx (Node.js)

```bash
npx sudd-skill
```

### curl (macOS, Linux)

```bash
curl -fsSL https://raw.githubusercontent.com/sufarwee/sudd-skill/main/install.sh | bash
```

### uvx

```bash
uvx --from sudd-skill sudd-install
```

### pip

```bash
pip install sudd-skill && sudd-install
```

Windows PowerShell:

```powershell
irm https://raw.githubusercontent.com/sufarwee/sudd-skill/main/install.ps1 | iex
```

Restart your CLI, then type `/sudd`.

## Install options

Add these after `npx sudd-skill` or `sudd-install`. With curl, write `| bash -s -- --manual`.

| Option | What it does |
|---|---|
| `--yes` or `-y` | Skip the questions and use the defaults |
| `--level=L0` … `--level=L3` | Set the default compression level |
| `--manual` | Run only when you type `/sudd` |
| `--auto` | Run on non-English prompts (default) |
| `--output-translate` / `--no-output-translate` | Turn reply translation on or off |
| `--provider=<name>` | Choose the backend, see [Providers](#providers) |
| `--installed-only` | Install only for tools found on this machine |
| `--only=claude,agy` | Install for the named tools. Keys: `claude, agy, gemini, opencode, codex, jcode, qwen, dsh, glm, kimi, trae` |
| `--doctor` | Check installs, permissions and conflicts |
| `--help` | Show usage |

## Update

Updating keeps your settings and stats.

| Installed with | Update command |
|---|---|
| npx | `npx --yes sudd-skill@latest` |
| uvx | `uvx --refresh --from sudd-skill sudd-install` |
| pip | `pip install -U sudd-skill && sudd-install` |
| curl or irm | Run the install command again |

From Claude Code, `/sudd update` also works. To only check for a new version:

```bash
python3 ~/.claude/skills/sudd/scripts/distill.py --update --check
```

## Uninstall

### Normal: remove the skill, keep your settings

```bash
npx sudd-skill --uninstall
```

Removes the skill files and the auto-rule block. `~/.sudd` (settings and stats) stays, so a reinstall picks up where you left off.

### Clean: remove everything

```bash
npx sudd-skill --uninstall --purge
```

Without Node.js:

```bash
curl -fsSL https://raw.githubusercontent.com/sufarwee/sudd-skill/main/install.sh | bash -s -- --uninstall --purge
```

If you installed with pip, remove the package too:

```bash
sudd-install --uninstall --purge && pip uninstall -y sudd-skill
```

### Advanced: one tool only

```bash
npx sudd-skill --uninstall --only=opencode
```

### Advanced: delete by hand

Use this only if the commands above cannot run. Afterwards remove the `SUDD_AUTO_RULE` block from `CLAUDE.md`, `GEMINI.md`, `AGENTS.md` or `QWEN.md`.

macOS and Linux:

```bash
rm -rf ~/.sudd ~/.claude/skills/sudd ~/.gemini/config/skills/sudd ~/.agents/skills/sudd ~/.config/opencode/skills/sudd ~/.codex/skills/sudd ~/.jcode/skills/sudd ~/.qwen/skills/sudd ~/.dsh/skills/sudd ~/.glm/skills/sudd ~/.kimi/skills/sudd ~/.trae/skills/sudd "$HOME/Library/Application Support/DeepSeek Harness/skills/sudd"
```

Windows PowerShell:

```powershell
Remove-Item -Recurse -Force "$HOME\.sudd","$HOME\.claude\skills\sudd","$HOME\.gemini\config\skills\sudd","$HOME\.agents\skills\sudd","$HOME\.config\opencode\skills\sudd","$HOME\.codex\skills\sudd","$HOME\.jcode\skills\sudd","$HOME\.qwen\skills\sudd","$HOME\.dsh\skills\sudd","$HOME\.glm\skills\sudd","$HOME\.kimi\skills\sudd","$HOME\.trae\skills\sudd","$env:APPDATA\DeepSeek Harness\skills\sudd" -ErrorAction SilentlyContinue
```

## All features at a glance

| Feature | How to use it | Where it works | What to expect |
|---|---|---|---|
| File and git jobs without the main model | `find file README in folder`, `/sudd commit <msg>`, `push เลย` | Claude Code, agy, Qwen CLI; Codex after you trust the hook in `/hooks` | 0 main-model tokens |
| Shorter replies | `/sudd output level L0`-`L3` | Every CLI with the hook | Reply length in one small test: agy −47%, Qwen −54%, Claude Code no real change; Codex not measured with the hook active |
| Short English version of your prompt | Automatic with the hook on | Claude Code, agy, Qwen CLI, Codex (after trust) | Added only to prompts of 200 characters or more; shorter ones get just the reply rule. The original is still sent, so input grows (up to 1.3% in our test); it is not an input saving |
| Subagents and orchestrators | Automatic, plus `--swarm` and `SUDD_SWARM_WORKER=1` | See "Subagents and orchestrators" | Subagents do not run sudd again, reports come back untouched |
| Pre-send tools | Browser extension, macOS hotkey `⌥⇧S` | `claude.ai`, `chatgpt.com`, `gemini.google.com`, `meta.ai`, `chat.qwen.ai`, `chat.deepseek.com`, `kimi.com`; the hotkey in any Mac app | The original never reaches the main model: prompt text 28-62% shorter on Claude, GPT and Gemini, before the reply-language line |
| Answer in English, translate back | `/sudd output on` | Any CLI with the skill | Off by default; the small model does the translation |
| Stats and status bar | `/sudd stats`, `/sudd tools`, `/sudd statusline on` | Stats everywhere; status bar in Claude Code, agy, Qwen CLI | No main-model tokens when the hook answers |
| Developer helpers | `distill.py --commit`, `--review`, `--compress <file>` | Any terminal | Run on the small model |
| Local MCP server | Added by the installer | Desktop apps | `/sudd` tools and stats; not an input saving |
| Local proxy (experimental) | `sudd_proxy.py run claude` | Claude Code only | Tens of tokens per request |

## Start here: how to type a command

sudd has no menu where you pick 1 or 2. Every screen and every chore is **a word you type**. Find the row that matches what you want:

| I want to | Type this | Tokens |
|---|---|---|
| See settings, usage or stats | `/sudd status`, `/sudd config`, `/sudd usage`, `/sudd tools`, `/sudd stats` | 0 (hook on) |
| Find or list files, search code, zip | a normal sentence that contains the **trigger word** `in folder`, e.g. `find function login in folder` | 0 |
| Commit or push | `commit เลย`, `push เลย`, `commit push เลย` | 0 |
| Run the same from a terminal | `python3 ~/.claude/skills/sudd/scripts/distill.py --status` | 0 |
| Anything else | just type it, in any language | normal |

The tabs on the status screen (`Status  Config  Usage  Tools  Stats`) are labels, not buttons. To open one, type its name after `/sudd`, for example `/sudd config`.

**What is a Word-trigger?** A word inside your sentence (default `in folder` or `ในโฟลเดอร์`) that tells sudd: do this chore on your machine, do not call the model. Full list of chores: [Word-trigger](#word-trigger-file-and-web-dev-chores-that-cost-no-tokens). Git words: [commit and push](#git-words). Slash commands: [Commands in chat](#commands-in-chat).

| Type | Result |
|---|---|
| `list todo in folder` | every `TODO` / `FIXME` line |
| `find function login in folder` | where `login` is defined |
| `zip src in folder` | a new `src.zip`, never overwrites |
| `files older than 30 days in folder` | a report only, sudd never deletes |

Add your own trigger word with `/sudd trigger add "<word>"`, see them with `/sudd trigger list`. A delete command such as `!rm <folder>` does not exist on purpose: sudd only reports, you delete files yourself.

## Commands in chat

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
/sudd log                  # Recent distill history
/sudd stats daily|weekly|monthly  # Savings by day / week / month
/sudd reset 7|14|30       # Keep only the last N days (old data goes to ~/.sudd/backup/)
/sudd reset all           # Clear all (old data goes to ~/.sudd/backup/)
/sudd statusline on|off   # Show or hide the status bar (Claude Code, agy, Qwen CLI)
/sudd hook on|off         # Auto-distill and count every non-English prompt (Claude Code, Codex, Qwen CLI, agy; open a new session)
raw: <prompt>                  # Bypass sudd for a single message
/sudd lang auto|th         # Set the source language
/sudd status               # Settings: provider, lite models, status bar, hook
/sudd usage                # Tokens saved today / yesterday / week / month / last 7 days
/sudd stats                # Activity: streaks, busiest day
/sudd config               # Levels, language, output translation
/sudd tools                # Tokens saved per tool (Claude Code, agy ...)
/sudd stats today|yesterday  # Tokens saved today / yesterday
/sudd stats 7|14|30         # Last N days, one row per CLI (Claude Code, Codex, Qwen CLI, agy)
/sudd                      # Short menu, with trigger examples
/sudd help all             # List every command
/sudd update               # Update the skill
```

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

![commit เลย](assets/shots/trigger-commit.webp)

![commit push เลย](assets/shots/trigger-commit-push.webp)

![push เลย](assets/shots/trigger-push.webp)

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

### Call Opus or Sonnet without switching model (Claude Code)

Your session keeps its model and its cache. The helper works in a separate session: it gets the brief and can open your files, but does not see the chat. It ends with a report, and only that report comes back.

**Opus session, Sonnet works.** Good for large jobs: many files, tests, repeated edits.

```text
/model opus
@agent-suddsummon-sonnet <your job>
```

**Sonnet session, Opus checks.** Good when Sonnet has finished and the result matters.

```text
/model sonnet
@agent-suddsummon-opus check the work you just finished
```

**Keep it on for the session.** `@` lasts for one message. To keep a helper on, type one of these sentences:

```text
From now on in this session, use suddsummon-sonnet for every coding job
From now on in this session, have suddsummon-opus check every finished job
```

To stop, type `Stop using suddsummon-sonnet` or `Stop using suddsummon-opus`. We tested the Thai sentences in short chats, one run per session type. They are chat instructions, not settings, so `/compact` may drop them. If that happens, type the sentence again.

**What it cost.** A chat of about 90k tokens, then one coding job, then one short question. API list prices in dollars:

| Session | Job | How | Run 1 | Run 2 | Average |
|---|---|---|---:|---:|---:|
| Opus | 23 modules | Opus alone | 0.92 | 0.93 | 0.92 |
| Opus | 23 modules | Call Sonnet | 0.81 | 0.77 | 0.79 |
| Opus | 23 modules | Switch and back | 0.92 | – | 0.92 |
| Opus | 8 modules | Opus alone | 0.27 | 0.25 | 0.26 |
| Opus | 8 modules | Call Sonnet | 0.35 | 0.32 | 0.34 |
| Opus | 8 modules | Switch and back | 0.50 | 0.51 | 0.51 |
| Sonnet | Check 8 modules | Call Opus | 0.33 | 0.29 | 0.31 |
| Sonnet | Check 8 modules | Switch and back | 0.95 | 0.86 | 0.90 |

- Large job: calling Sonnet cost about 15% less than Opus alone.
- Small job: it cost about 30% more. Let Opus do it.
- Opus check from a Sonnet session: about a third of the cost of switching, because Opus does not read the whole chat.
- All runs passed the same hidden checks, so quality did not differ here.
- Not measured: plan limits, short chats, larger projects and `opusplan` itself.

**Compared with the other ways**

| Method | Opus does | Opus sees | Session cache |
|---|---|---|---|
| `suddsummon-opus` | Checks and fixes | Brief and files | Kept |
| `/model opusplan` | Plans, then Sonnet works | Whole chat | Restarts on each switch |
| `/model opus` | Everything | Whole chat | Restarts on each switch |
| `/advisor opus` | Advises only | Whole chat | Kept |

`/advisor` closes on 5 January 2027 (UTC) for Claude subscriptions and Console accounts. Use `opusplan` when Opus needs the whole chat to plan.

**Updating from an older version?** Run `/sudd hook on` once more and open a new session, because the subagent hook is a new entry.

## Experimental: send the main model short English (local proxy)

A hook cannot replace your prompt, so a normal Thai prompt still reaches the main model as written. The proxy can: it sits between Claude Code and the API, turns your newest non-English message into short English with the small model, and forwards everything else untouched.

```bash
python3 ~/.claude/skills/sudd/scripts/sudd_proxy.py run claude     # starts the proxy, runs Claude Code through it, stops it on exit
```

- Tested with Claude Code only (subscription login works, streaming works). agy and Codex are not tested.
- Binds `127.0.0.1` only, forwards to `api.anthropic.com` only, logs lengths and token counts, never text or headers (`~/.sudd/proxy.log`). On any error the original message is sent.
- Earlier turns are replayed from `~/.sudd/proxy-cache.json`, so the conversation prefix stays identical and the API prompt cache keeps working.
- Costs about 5 to 9 seconds of small-model time on each new prompt. Prompts shorter than 12 characters, starting with `/` or `raw:` are left alone.
- Honest size of the saving: one Claude Code request on the author's machine was about 98,000 input tokens (260 KB), mostly skills, tools and context. A Thai prompt turned into English saves tens of tokens of that. Use it to test, not as a big saving.

## Terminal commands

```bash
python3 ~/.claude/skills/sudd/scripts/distill.py -h                      # Help
python3 ~/.claude/skills/sudd/scripts/distill.py -v                      # Version
python3 ~/.claude/skills/sudd/scripts/distill.py -s                      # Stats (also: -s daily|weekly|monthly, --json)
python3 ~/.claude/skills/sudd/scripts/distill.py -log                    # Recent history
python3 ~/.claude/skills/sudd/scripts/distill.py --statusline            # One-line status
python3 ~/.claude/skills/sudd/scripts/distill.py --dry-run "<prompt>"    # Preview without calling a model
python3 ~/.claude/skills/sudd/scripts/distill.py --level L2 "<prompt>"   # Distill once at a level
python3 ~/.claude/skills/sudd/scripts/distill.py --provider=local "<prompt>"   # Distill once with another backend
python3 ~/.claude/skills/sudd/scripts/distill.py --output on             # Reply translation on or off
python3 ~/.claude/skills/sudd/scripts/distill.py --output-level L1       # Reply length
python3 ~/.claude/skills/sudd/scripts/distill.py --output-lang th        # Reply language
python3 ~/.claude/skills/sudd/scripts/distill.py --translate-out --lang th "Done."
python3 ~/.claude/skills/sudd/scripts/distill.py --hook on               # Count and distill every non-English prompt in Claude Code (off to remove)
python3 ~/.claude/skills/sudd/scripts/distill.py --statusline off        # Hide the status bar in Claude Code, agy and Qwen CLI (on to show it again)
python3 ~/.claude/skills/sudd/scripts/distill.py --reset 14              # Keep the last 14 days, move older data to ~/.sudd/backup/ (or: --reset all)
python3 ~/.claude/skills/sudd/scripts/distill.py --update                # Update
```

## Where you see the stats

| Where you see the stats | CLI |
|---|---|
| Status bar (`--statusline on`) | Claude Code, Antigravity (agy), Qwen CLI |
| Last line of each reply, or `/sudd stats` | Codex CLI, OpenCode, JCode, others (no custom status line support) |

The status bar only reads `~/.sudd/stats.json`; it costs no tokens. The numbers grow when a prompt is distilled: automatically in Claude Code after `--hook on`, and when the model runs the skill in the other tools. Token counts are estimates from character counts.

## Benchmark: should replies be in English?

A small early test (5 Thai prompts, one run each) found English replies used 24% to 50% fewer output tokens of the main model than Thai replies, but translating the reply back only pays off when the small model is much cheaper than the main one. Keep output translation off unless you measure a gain. Tables, setup and limits: [bench/thai-output/RESULTS.md](https://github.com/sufarwee/sudd-skill/blob/main/bench/thai-output/RESULTS.md).

**When to turn `/sudd output on` (`output_translate` is `false` by default):**

| Setup / Billing | Main Model Tier | Translator (`lite`) | Recommended Setting | Estimated Impact |
|---|---|---|---|---|
| **Pay-per-API (same provider)** | **Top-tier / Flagship** (e.g. Opus, highest flagship ≥10× lite price) | In-house small model (e.g. Haiku) | Optional **ON** (`/sudd output on`) | ~15–38% lower output cost |
| **Pay-per-API (same provider)** | **Mid-tier** (e.g. Sonnet, standard Pro) | In-house small model | Keep **OFF** *(default)* | ~0–3% net change + extra latency |
| **Pay-per-API (same provider)** | **Small / Mini / Flash** (e.g. Haiku, Flash) | In-house small model | Keep **OFF** *(default)* | Costs more (+70%+) |
| **Subscription quota** (Pro/Max/CLI plan) | **Top-tier / Flagship** (heavy quota tier) | In-house lite model | Optional **ON** | Saves ~35–50% of top-tier quota (uses lite quota instead) |
| **Subscription quota** (Pro/Max/CLI plan) | **Mid-tier / Small** | In-house lite model | Keep **OFF** *(default)* | Extra round-trip rarely worth it |
| **External Lite Model (cheap or free)** | **Top-tier / Flagship & Mid-tier** | Cloudflare Workers AI (free), GLM Flash (free), Qwen Flash, DeepSeek, Ollama | Recommended **ON** (`/sudd output on`) | **~35–55% lower output cost** (~1.5×–2× quota stretch) |

## Levels

| Level | Mode | Behavior |
| :--- | :--- | :--- |
| **`L0`** | **Full Detail** | Accurate technical English translation without omitting any detail. |
| **`L1`** | **Balanced *(Default)*** | Crisp English with light compression; keeps all paths, errors, and edge cases. |
| **`L2`** | **Key Bullets** | Structured into 3–5 concise English bullet points preserving every requirement. |
| **`L3`** | **Ultra Short** | Distilled into 1–3 ultra-compact lines (reply length is set separately by `output_level`). |

## Settings file

All tools read `~/.sudd/config.json`.

| Key | Default | Values |
|---|---|---|
| `level` | `L1` | `L0` to `L3` |
| `trigger_mode` | `auto` | `auto`, `manual` |
| `source_lang` | `auto` | `auto`, `th`, `non-en` |
| `target_lang` | `en` | `en`, `same` (compress without translating) |
| `output_translate` | `false` | `true`, `false` |
| `output_level` | `L1` | `L0` to `L3` |
| `output_lang` | `auto` | `auto`, `th`, `zh`, `ja`, `ko` and others |
| `provider` | `auto` | see Providers |
| `translate_model` | empty | any model ID for the chosen provider |
| `api_base`, `api_key_env` | empty | for OpenAI-compatible endpoints |

## Providers

Set with `/sudd provider <name>`. API keys are read from environment variables. Need a step-by-step setup for Claude Code + Gemini, Claude Code + OpenRouter, or agy & OpenCode + OpenRouter? See the [External key guide →](external-keys.html).

| Provider | Config `provider` | Default Lite Model | Auth / Env Var |
| :--- | :--- | :--- | :--- |
| **Antigravity (`agy` CLI)** | `agy` | `gemini-helium-low` | `agy` CLI |
| **Google AI Studio** | `google` / `aistudio` | `gemini-3.5-flash-lite` | `GEMINI_API_KEY` or `GOOGLE_API_KEY` |
| **OpenRouter** | `openrouter` | `auto` (`openrouter/free` free tier / `google/gemini-2.5-flash-lite` paid tier, HTTP 402 fallback) | `OPENROUTER_API_KEY` |
| **Google Cloud Vertex AI** | `vertex` / `vertexai` | `google/gemini-3.5-flash-lite` | `GOOGLE_CLOUD_PROJECT` + `gcloud auth` or `VERTEX_API_KEY` |
| **Cloudflare Workers AI** | `cloudflare` / `workers-ai` | `@cf/meta/llama-3.1-8b-instruct` | `CLOUDFLARE_API_TOKEN` + `CLOUDFLARE_ACCOUNT_ID` (+ optional `CLOUDFLARE_GATEWAY_ID`) |
| **Local LLM (Ollama / LM Studio)** | `local` / `ollama` / `lmstudio` | `qwen2.5:7b` | None (`LOCAL_LLM_BASE` optional) |
| **Alibaba Cloud (DashScope CN)** | `alibaba` / `dashscope` | `qwen3.8-flash` | `DASHSCOPE_API_KEY` |
| **Alibaba Cloud (DashScope Intl)** | `alibaba-intl` | `qwen3.8-flash` | `DASHSCOPE_API_KEY` |
| **DeepSeek** | `deepseek` | `deepseek-chat` | `DEEPSEEK_API_KEY` |
| **Zhipu AI (GLM / BigModel)** | `zhipu` / `glm` | `glm-4.7-flash` | `ZHIPU_API_KEY` |
| **Moonshot AI (Kimi)** | `moonshot` / `kimi` | `moonshot-v1-8k` | `MOONSHOT_API_KEY` |
| **Volcano Engine (Doubao / Ark)** | `volcengine` / `doubao` | `doubao-lite-4k` | `ARK_API_KEY` |
| **MiniMax** | `minimax` | `MiniMax-Text-01` | `MINIMAX_API_KEY` |
| **SiliconFlow** | `siliconflow` | `Qwen/Qwen2.5-7B-Instruct` | `SILICONFLOW_API_KEY` |
| **Custom OpenAI-Compatible** | `openai-compat` | `SUDD_MODEL` | `SUDD_API_KEY` (+ `SUDD_API_BASE`) |

## Apps

`npx sudd-skill` installs CLI skills **and** automatically registers Local MCP for any supported Desktop Apps already present on macOS or Windows. Apps fall into 3 groups:

| Group | Examples | How to install | If you install the app later |
|---|---|---|---|
| **Coding CLIs & Agent Apps** | Claude Code, Antigravity (`agy`), OpenCode, Codex CLI/App, JCode, Qwen CLI, DeepSeek Harness (Mac/Win), GLM, Kimi CLI, Trae | Run `npx sudd-skill` once | Re-run `npx sudd-skill` (or `npx sudd-skill --only=<key>`) |
| **Desktop Apps (Local MCP — partial)** | Claude Desktop (Mac/Win), Antigravity (`agy`), Cursor, Windsurf, DeepSeek Harness (Mac/Win), Freebuff | Auto-registered by `npx sudd-skill` when the app folder exists (`stdio`, no URL needed). **Note:** MCP has no pre-submit hook — UX/tools/stats only, does not cut input tokens by itself (use `hotkey/` ⌥⇧S before pasting). | Run `npx sudd-skill --install-mcp` (adds `sudd` safely with a `.bak-sudd` backup; does not touch other MCP servers) |
| **Web (selected sites via extension) / Chat Apps** | Extension: `claude.ai`, `chatgpt.com`, `gemini.google.com`, `meta.ai`, `chat.qwen.ai`, `chat.deepseek.com`, `kimi.com` only. Others (mobile apps, other sites): prompt-only via [`APP_PROMPT.md`](https://github.com/sufarwee/sudd-skill/blob/main/APP_PROMPT.md) | Load unpacked `extension/` with `python3 ~/.claude/skills/sudd/scripts/sudd_bridge.py --autostart on` for pre-send interception on the supported sites; other apps use `APP_PROMPT.md` (no local script, no `~/.sudd/` stats). | [Extension guide](web-guide.html#extension) for Chrome, Edge and Firefox, or paste `APP_PROMPT.md` in app settings |

**Config paths (macOS / Windows):**
- **Claude Desktop:** `~/Library/Application Support/Claude/claude_desktop_config.json` (macOS) · `%APPDATA%\Claude\claude_desktop_config.json` (Windows)
- **Cursor / Windsurf:** `~/.cursor/mcp.json` · `~/.codeium/windsurf/mcp_config.json`
- **Antigravity (`agy`):** `~/.gemini/antigravity-cli/mcp_config.json`
- **DeepSeek Harness:** `~/Library/Application Support/DeepSeek Harness/mcp_config.json` (macOS) · `%APPDATA%\DeepSeek Harness\mcp_config.json` (Windows)

To remove Local MCP entries cleanly: `npx sudd-skill --uninstall-mcp`. To print the raw JSON snippet instead: `npx sudd-skill --mcp-config`.

### Pre-send tools (Browser Extension & macOS Hotkey)

Because desktop and web chat apps have no pre-submit hook, the only way to genuinely cut **input** tokens (including free plans) is to distill *before* sending:

**Browser extension (Chrome, Edge, Brave, Arc, Vivaldi, Opera, Firefox)** — supported sites: `claude.ai`, `chatgpt.com`, `gemini.google.com`, `meta.ai`, `chat.qwen.ai`, `chat.deepseek.com`, `kimi.com`. Downloads and steps for each browser: [Extension guide](web-guide.html#extension)
1. Turn on the local bridge once; it then starts at every login:
   ```bash
   python3 ~/.claude/skills/sudd/scripts/sudd_bridge.py --autostart on
   ```
2. Open `chrome://extensions` (or `brave://extensions`, `edge://extensions`) in your browser.
3. Turn on **Developer mode** (top-right toggle).
4. Click **Load unpacked** and select the repo's `extension/` folder.
5. Pin the `sudd` icon. Type your message, click the icon and press **Make it short English** (or press **Alt+Shift+S** (Windows, Linux) or **Option+Shift+S** on a Mac).

**macOS Menu-Bar Hotkey** — works in any desktop app or web page
```bash
cd hotkey && ./build.sh && open build/SuddHotkey.app
```
Copy text (`⌘C`) → press **`⌥⇧S`** → paste the distilled English spec (`⌘V`). No accessibility permission required.

### Keyboard Shortcuts (macOS & Windows)

| Action | macOS | Windows / Linux | Notes |
|---|---|---|---|
| **Browser extension** (distill composer) | `Option + Shift + S` (`⌥⇧S`) | `Alt + Shift + S` | Change shortcut at `chrome://extensions/shortcuts` (or `brave://extensions/shortcuts`) |
| **Menu-Bar Hotkey** (`SuddHotkey.app`) | `Option + Shift + S` (`⌥⇧S`) | Not built yet | macOS only; works in any desktop app or website |
| **Copy text** (before hotkey) | `⌘C` | `Ctrl + C` | — |
| **Paste distilled English** (or clipboard backup) | `⌘V` | `Ctrl + V` | Backup copy is always written by extension |

### Project Rules (`AGENTS.md`)

Want your AI coding agent (Claude Code, `agy`, Codex, OpenCode, Cursor) to follow the same honest platform truths and layout rules when working on `sudd-skill`? Download [`AGENTS.md`](assets/downloads/AGENTS.md) and drop it in your project root:

- Direct download: [`assets/downloads/AGENTS.md`](assets/downloads/AGENTS.md)
- Repo file: [`AGENTS.md`](https://github.com/sufarwee/sudd-skill/blob/main/AGENTS.md)

## Troubleshooting

| Problem | Try |
|---|---|
| `/sudd` does not appear | Restart the CLI, then run `npx sudd-skill --doctor` |
| The installer asked no questions | Run it in a normal terminal, or pass options such as `--level=L2` |
| A model is "no longer available" | Update, then check `translate_model` in the settings file |
| One message should skip sudd | Start it with `raw:` |
