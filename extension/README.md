<!-- Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com -->
# sudd browser extension

Turns the message you typed into short English **before** you send it, so the chat model never sees the longer original. Works on `claude.ai`, `chatgpt.com` and `gemini.google.com`. The popup is in English and Thai.

**User guide:** [English](https://sufarwee.github.io/sudd-skill/web-guide.html#extension) · [ภาษาไทย](https://sufarwee.github.io/sudd-skill/th/web-guide.html#extension)

## Install from this folder
1. Start the local bridge and leave it running: `python3 ~/.claude/skills/sudd/scripts/sudd_bridge.py`
2. **Chrome, Edge, Brave, Arc, Vivaldi, Opera:** open `chrome://extensions`, turn on Developer mode, click Load unpacked, choose this folder.
3. **Firefox 142+:** run `sh build.sh`, open `about:debugging#/runtime/this-firefox`, click Load Temporary Add-on, choose `web-suddskill/assets/downloads/sudd-extension-firefox.zip`. Firefox drops it on exit until Mozilla signs it.

The icon opens the popup; `Alt+Shift+S` (Mac: `Option+Shift+S`) works without it.

## Files
| File | Job |
|---|---|
| `popup.*` | The window: shorten, results, settings, coffee |
| `content.js` | Reads and writes the message box |
| `background.js` | Calls the bridge on `127.0.0.1:8765`, keyboard shortcut |
| `i18n.js` | All words, EN and TH, plus default settings |
| `build.sh` | Packs Chrome, Edge and Firefox zips (only the Firefox manifest differs) |

## Limits
- The message box is found by general selectors. If a site changes, the English text is still copied: paste it.
- Text with no non-English letters is left alone, so Indonesian or Malay without accents is skipped.
- Results are saved as `extension` in `~/.sudd/`, the same place as the CLIs (`/sudd tools`). Every browser shares that row.
- Tested in Chromium with a mock chat page. Not tested on the live sites, in Edge or in Firefox.

Fonts: Sarabun and Lexend, SIL Open Font License (`fonts/OFL-*.txt`).
