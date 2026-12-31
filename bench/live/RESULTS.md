<!--
Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
-->
# Live token test, per CLI

Date: 2026-12-25. One Mac (macOS 27.2). Two runs per case, averaged. Input counts include cached tokens and come from each CLI's own usage output.

| CLI | Version | Model in the test |
|---|---|---|
| Claude Code | 2.1.358 | haiku |
| Codex CLI | 0.152.1 | gpt-5.6-luna |
| agy | 1.6.4 | Gemini Helium (Medium) |
| Qwen CLI | 0.30.9 | qwen3.8-flash (DashScope) |

## Input tokens

"No sudd" is the same prompt with `raw:` in front. "Before" is sudd as it was installed on 2026-12-25 before the fixes.

| CLI | Question: no sudd | Before | Now | File job: no sudd | Before | Now |
|---|---|---|---|---|---|---|
| Claude Code | 31,157 | 31,531 | **31,330** (+0.6%) | 78,686 | 0 | **0** |
| Codex | 18,570 | 104,741 | **18,569** (0%) | 47,270 | 86,106 | **37,389** (hook not trusted) |
| agy | 21,384 | 116,476 | **21,540** (+0.7%) | 42,928 | 102,731 | **0** |
| Qwen CLI | 28,189 (2 turns) | not measured | **14,078** (1 turn) | 35,306 | not measured | **0** |

- The Qwen question used one model turn fewer with sudd in both runs. That explains the drop; it is not a saving from translation.
- Codex skips a hook until its owner trusts it in `/hooks`. That was not done here, so the 0-token path in Codex is tested only by feeding the hook Codex's input format.

## Output tokens (question)

| CLI | No sudd | Before | Now | Now vs no sudd |
|---|---|---|---|---|
| Claude Code | 2,150 | 1,906 | 2,187 | +2% (no real change; includes thinking) |
| Codex | 696 | 1,494 | 785 | +13% (output rule inactive until the hook is trusted) |
| agy | 921 | 978 | 485 | **−47%** |
| Qwen CLI | 1,660 | not measured | 765 | **−54%** |

Output varies a lot between runs, and there are only two. Output level was L2.

## Does Thai to English shrink the prompt text?

Two requests in Thai and their English versions, sent 8 times over, minus the cost of an empty prompt. Qwen was counted through its API.

| Tokenizer | Thai | English | Reduction |
|---|---|---|---|
| Claude (haiku) | 328 | 124 | **62%** |
| Codex (gpt-5.6-luna) | 128 | 76 | **40%** |
| agy (Gemini Helium) | 111 | 80 | **28%** |
| Qwen (qwen3.8-flash) | 93 | 78 | **16%** |

This matters only where the original text is *not* sent: the browser extension, the macOS hotkey and the Claude Code proxy. In a CLI hook the original is sent as well.

On Qwen's tokenizer, eight prompts in six languages went from 300 to 267 tokens as English, but to **352 (+17%)** with the "(Reply in Thai, concisely.)" line. Pre-send translation is not worth it on Qwen.

## Apps and web

| What | Result |
|---|---|
| Extension on `claude.ai`, `chatgpt.com`, `gemini.google.com` | Text replaced on all three, in real Chromium with the real bridge, on **mock pages**. Not tested on the live sites (needs a login). |
| Extension 1.3.0 on the live sites (2026-12-30, Chromium, signed out, nothing sent, **mock lite-model reply**) | `gemini.google.com`, `www.meta.ai`, `chat.qwen.ai`, `www.kimi.com`, `manus.im`: the editor held the English text, and undo brought the original back. `claude.ai`, `chatgpt.com`, `chat.deepseek.com` block automated browsers: whole extension on mock pages only; the text replacement code alone worked on the three real sites, signed in, in Brave (one real question sent to Claude, answered in Thai). |
| Extension 1.1.0 popup (2026-12-30) | Shorten, undo, results and settings work in real Chromium with a **mock page and a mock lite-model reply**. Firefox package: `web-ext lint` 0 errors, not run in Firefox. Not run in Edge. |
| Bridge called by another web page | Refused. It answered any site before. |
| Hotkey app | Rebuilt: the old build held no program file. The clipboard engine works; the ⌥⇧S key press itself was not tested. |
| Local MCP server | 5 automated tests pass. Not opened inside a desktop app. |
| Antigravity app and IDE, ChatGPT app, DeepSeek Harness | Not tested. |

## Display

Checked in real terminal windows: Claude Code, agy and Qwen CLI show the job result and the sudd status bar. Codex has no custom status bar.

## Problems found and fixed

1. The rule file made Codex and agy load the skill on every prompt: about 5 times the input. The rule now says not to.
2. agy had no hook. It has one now, and file and git jobs stop before the model is called.
3. In agy the model repeated a finished job on the next prompt (a second `push` was possible). A note in the history stops that.
4. The status bar said "saved 46%" although the CLI still sends the original. It now says "shorter, est.".
5. Token estimates used one ratio for all models. They now use the measured ratio of each CLI.
6. `SKILL.md` went from 16.4 KB to 2.7 KB; details moved to `reference.md`.
7. `/sudd stats` and `/sudd tools` list each CLI on its own row.

## Run it again

```bash
python3 bench/live/run.py mylabel --cli claude,codex,agy --reps 2   # uses your quota
python3 bench/live/triggers.py                                      # no model
python3 bench/live/tokenizers.py                                    # uses your quota
COUNT_WITH=dashscope SUDD_PROVIDER=claude python3 bench/measure_tokens.py
```

Raw data: `before*.raw.json`, `after-*.raw.json`. In `before.raw.json` ignore the agy rows (cached tokens were missing); use `before-agy.raw.json`.
