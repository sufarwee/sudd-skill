<!-- Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com -->
# sudd browser extension

Turns the message you typed into short English **before** you send it, so the chat model never sees the longer original. Works on `claude.ai`, `chatgpt.com`, `gemini.google.com`, `meta.ai`, `chat.qwen.ai`, `chat.deepseek.com`, `kimi.com`, `manus.im`. To add a site: one line in `i18n.js` (`SUDD_SITES`) and one in `manifest.json`. The popup is in English and Thai.

**User guide:** [English](https://sufarwee.github.io/sudd-skill/web-guide.html#extension) · [ภาษาไทย](https://sufarwee.github.io/sudd-skill/th/web-guide.html#extension)

## Install from this folder
1. Turn on the local bridge once (it then starts at every login; `off` stops that): `python3 ~/.claude/skills/sudd/scripts/sudd_bridge.py --autostart on`
2. **Chrome, Edge, Brave, Arc, Vivaldi, Opera:** open `chrome://extensions`, turn on Developer mode, click Load unpacked, choose this folder.
3. **Firefox 142+:** run `sh build.sh`, open `about:debugging#/runtime/this-firefox`, click Load Temporary Add-on, choose `web-suddskill/assets/downloads/sudd-extension-firefox.zip`. Firefox drops it on exit until Mozilla signs it.

A short how-to page opens once after installing. The icon opens the popup; `Alt+Shift+S` (Mac: `Option+Shift+S`) works without it.

## Files
| File | Job |
|---|---|
| `popup.*` | The window: shorten, results, settings, coffee |
| `content.js` | Reads and writes the message box |
| `background.js` | Calls the bridge on `127.0.0.1:8765`, keyboard shortcut |
| `_locales/` | Name and description in the browser, EN and TH |
| `i18n.js` | All words, EN and TH, plus default settings |
| `build.sh` | Packs Chrome, Edge and Firefox zips (only the Firefox manifest differs) |

## Limits
- The message box is found by general selectors. If a site changes, the English text is still copied: paste it.
- Every language goes to the small model you chose in sudd, so quality depends on that model. Only Thai and Indonesian were tried here.
- Results are saved as `extension` in `~/.sudd/`, the same place as the CLIs (`/sudd tools`). Every browser shares that row.
- Tested in Chromium: Gemini, Meta AI, Qwen, Kimi and Manus on the live sites, signed out, without sending; Claude, ChatGPT and DeepSeek on mock pages. The text replacement code alone also worked on all 8 real sites in Brave (`bench/web/RESULTS.md`). Not tested in Edge or in Firefox.

Fonts: Sarabun and Lexend, SIL Open Font License (`fonts/OFL-*.txt`).
