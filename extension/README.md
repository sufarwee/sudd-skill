<!-- Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com -->
# sudd browser extension (extension/)

The pre-send distiller for web chat apps: it rewrites the composer text into crisp English
**before** it is sent, so the main model never sees the original Thai/non-English prompt and
input tokens are genuinely reduced.

Supported: `claude.ai`, `chatgpt.com`, `gemini.google.com`.

## How it works

1. A local bridge (`skills/sudd/scripts/sudd_bridge.py`) listens on `127.0.0.1:8765`.
2. The extension's content script reads the composer, POSTs it to the bridge, and writes the
   distilled English back (plus copies it to the clipboard as a fallback).
3. The bridge calls `distill.py` with `SUDD_SOURCE=extension`, so saves show under
   "extension" in `/sudd tools`.

## Install (load unpacked)

1. Start the bridge (it must stay running):
   ```bash
   python3 ~/.claude/skills/sudd/scripts/sudd_bridge.py
   ```
2. In any Chromium browser — **Chrome, Brave, Edge, Arc, Vivaldi, Opera** — open `chrome://extensions` (or `brave://extensions`, `edge://extensions`).
3. Enable **Developer mode** → **Load unpacked** → select this `extension/` folder.
4. Pin the icon. Click it (or press **Alt+Shift+S**) while the composer has Thai text.

Rebindable: `chrome://extensions/shortcuts`.

## Limits

- The composer is detected by generic selectors (ProseMirror / `contenteditable` /
  `textarea`). Site markup changes may break detection; if the text is not replaced, the
  distilled version is still copied to the clipboard — paste it.
- English-only text is left untouched (same rule as the CLI).
- The bridge binds to `127.0.0.1` only, so it is never reachable from outside your machine.
  Run it only while you are using the extension.