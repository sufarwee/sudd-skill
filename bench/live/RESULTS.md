<!--
Sufarwee Dunyamat (SufarweeDeDev) — Full Stack & AI Developer · SEO Specialist — https://github.com/sufarwee — sufarwee@gmail.com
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

## English copy or reply rule only (2027-01-01)

The hook can add an English copy of the prompt plus the reply rule, or the reply rule alone. Averages of 3 runs (Codex 2). Short = 117 characters, long = 409. Output level L2. Codex hook trusted.

| CLI, prompt | Input: no sudd / copy / rule | Output: no sudd / copy / rule | Seconds: no sudd / copy / rule |
|---|---|---|---|
| Claude Code (haiku), short | 33,330 / 33,319 / 33,240 | 2,049 / 2,073 / 2,327 | 16 / 25 / 19 |
| Claude Code (haiku), long | 33,561 / 33,658 / 33,472 | 6,182 / 4,763 / 4,494 | 35 / 38 / 28 |
| Codex (gpt-5.6-luna), short | 13,475 / 13,572 / 13,517 | 598 / 212 / 300 | 15 / 15 / 10 |
| Codex (gpt-5.6-luna), long | 13,586 / 13,764 / 13,628 | 1,627 / 532 / 583 | 34 / 20 / 15 |
| agy, short | 22,168 / 22,319 / 22,263 | 908 / 615 / 507 | 13 / 13 / 7 |
| agy, long | 22,255 / 22,500 / 22,350 | 2,099 / 1,745 / 1,061 | 16 / 21 / 10 |

- The rule alone used less input than the copy in all six rows and finished sooner. Output was lower in three rows and higher in three. Small samples; answer quality was not scored. The small model that writes the copy is an extra cost not counted here.
- Since this test the hook adds the copy only from 200 characters up (`min_chars`; `0` = always).
- With the Codex hook trusted, the file job used 0 tokens in both runs.

Raw data: `copy-vs-rule.raw.json`, `trusted.raw.json`.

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

## Calling a helper, switching model, or doing it alone (Claude Code, 2027-01-01)

`summon.py`, raw rows in `summon.raw.json`. A chat of about 90k tokens, one coding job, one short question. Dollars at API list prices for the job plus the question after it. Sonnet rows cover the Opus check, not the work before it.

| Session | Job | How | Run 1 | Run 2 |
|---|---|---|---:|---:|
| Opus | 23 modules | Opus alone | 0.92 | 0.93 |
| Opus | 23 modules | suddsummon-sonnet | 0.81 | 0.77 |
| Opus | 23 modules | /model sonnet and back | 0.92 | not run |
| Opus | 8 modules | Opus alone | 0.27 | 0.25 |
| Opus | 8 modules | suddsummon-sonnet | 0.35 | 0.32 |
| Opus | 8 modules | /model sonnet and back | 0.50 | 0.51 |
| Sonnet | check 8 modules | suddsummon-opus | 0.33 | 0.29 |
| Sonnet | check 8 modules | /model opus and back | 0.95 | 0.86 |

Every run passed all hidden checks (20 of 20, and 8 of 8 on the large job). A first attempt at run 2 of the small jobs hit the 5-hour limit and was repeated in full. Time is not reported: the CLI's duration does not cover the whole helper run. Plan limits and `opusplan` itself were not measured.
