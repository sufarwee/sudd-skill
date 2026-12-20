<!-- Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com -->
# sudd menu-bar hotkey (hotkey/)

The pre-send distiller for desktop apps: copy Thai/non-English text, press **⌥⇧S**
(Option+Shift+S), and your clipboard is replaced by the crisp English spec — before it is
ever pasted into Claude / Gemini / ChatGPT / DeepSeek Harness / Antigravity, so the main
model never sees the original and input tokens are genuinely reduced.

## Build (macOS, needs Xcode Command Line Tools)

```bash
./build.sh                 # → build/SuddHotkey.app
open build/SuddHotkey.app
```

Move `SuddHotkey.app` to `/Applications` and add it to Login Items to keep it running.
No accessibility permission is needed (the Carbon hotkey is permission-free); macOS may ask
you to confirm an unsigned app the first time — allow it in System Settings → Privacy
& Security, or `xattr -dr com.apple.quarantine /Applications/SuddHotkey.app`.

## Flow

1. Write/select Thai text anywhere and press ⌘C to copy it.
2. Press ⌥⇧S. The menu-bar icon runs `sudd_clip.py`, which distills the clipboard and writes
   the English back (and shows a notification with the savings).
3. Press ⌘V to paste the English spec.

The distill runs with `SUDD_SOURCE=hotkey`, so saves show under "hotkey" in `/sudd tools`.

## Alternatives (no Swift build needed)

`sudd_clip.py` is a plain script, so any global-hotkey launcher can drive it:

- **Shortcuts.app:** new Shortcut → Run Shell Script → `python3 ~/.claude/skills/sudd/scripts/sudd_clip.py` → assign a keyboard shortcut.
- **Hammerspoon / skhd / Raycast / BetterTouchTool:** bind the same command to a key.
- **Automator:** a Quick Action that runs the script.