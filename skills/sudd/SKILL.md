---
name: sudd
description: "Cut tokens: turns Thai and other non-English prompts into short English. /sudd status · stats [today|7|14|30|all] · set L0-L3 · output on|off · auto|manual · help"
user-invocable: true
argument-hint: "[status · stats today|yesterday|7|14|30|all · set L0-L3 · output on|off · tools · setting · auto|manual · help]"
---

# sudd (`/sudd`)
Author: Sufarwee Dunyamat (SufarweeDeDev)

`D` below = `python3 <folder of this SKILL.md>/scripts/distill.py`. Run one command, paste its output verbatim in a code block, add no commentary.

| User types | Run |
|---|---|
| `/sudd`, `help`, `command` | `D --commands`; `help all` = `D --commands all` |
| `status` | `D --status --plain` |
| `stats [today\|yesterday\|7\|14\|30]` | `D --stats today` (or `yesterday`, `7`, `14`, `30`) |
| `stats [week\|month\|all]`, `usage`, `tools`, `config` | `D --status stats week`, `D --status usage`, `D --status tools`, `D --status config` (always name the screen) |
| `line`, `log`, `update` | `D --statusline`, `D --log`, `D --update` |
| `reset 7\|14\|30`, `reset all` | `D --reset 14` (keeps the last N days), `D --reset all`; bare `reset` = `D --reset`, never pick for the user |
| `hook on\|off`, `statusline on\|off`, `show on\|off` | `D --hook on`, `D --statusline on`, `D --show on` |
| `trigger list\|add <word>\|rm <word>` | `D --trigger list` ... |
| `output on\|off`, `output level L0-L3`, `output lang <code>` | `D --output on`, `D --output-level L2`, `D --output-lang th` |
| `set L0-L3`, `auto\|manual`, `provider <name>`, `target en\|same`, `lang auto\|th` | edit `level`, `trigger_mode`, `provider`, `target_lang`, `source_lang` in `~/.sudd/config.json`; confirm in 1 line |
| `commit เลย`, `push เลย`, `commit push เลย` (no hook) | `D --word-trigger`, prompt on stdin; never stage files |
| `<prompt>` or `L0-L3 <prompt>` | distill it (below), then do the task |

## Distill one prompt
Text goes on stdin, never in shell arguments (backticks and `$()` would execute). Pick a delimiter that is not a line of the text:
```bash
python3 <folder of this SKILL.md>/scripts/distill.py --level L1 <<'SUDD_EOF'
<text>
SUDD_EOF
```
- Follow the English version it prints. Show it only when it says `Reply note: print the English version`.
- Keep every image reference (`[Image #1]`, paths) with its own step.
- Skip sudd when the prompt starts with `raw:`, `SUDD_SUBPROCESS=1` is set, or you are a subagent or worker (your brief is ready to use).
- `[QUOTA]`, `[AUTH]` or `[MODEL]` error: say so in one line, then answer the original prompt normally.
- `output_translate` on: write the answer in English, then pipe it to `D --translate-out --lang <code>`; the translation is literal, never a summary.
- Never switch the session model; the small model runs in its own process, so the prompt cache stays intact.

Settings keys, providers, lite models, swarm and dev flags (`--commit`, `--review`, `--compress`): read `reference.md` in this folder.
