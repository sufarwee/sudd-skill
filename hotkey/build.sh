#!/usr/bin/env bash
# Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
# Build the sudd menu-bar hotkey app (requires Xcode Command Line Tools: `swiftc`).
set -euo pipefail
cd "$(dirname "$0")"

SRC="sudd-hotkey/main.swift"
APP="build/SuddHotkey.app"
BIN="$APP/Contents/MacOS"
RES="$APP/Contents/Resources"

rm -rf "$APP"
mkdir -p "$BIN" "$RES"

swiftc -O "$SRC" -o "$BIN/sudd-hotkey"
# Ship the engine inside the bundle so the app works even before the skill is installed.
cp ../skills/sudd/scripts/sudd_clip.py "$RES/"
cp ../skills/sudd/scripts/distill.py "$RES/"

cat > "$APP/Contents/Info.plist" <<'EOF'
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>CFBundleName</key><string>sudd-hotkey</string>
  <key>CFBundleIdentifier</key><string>com.sufarwee.sudd-hotkey</string>
  <key>CFBundleExecutable</key><string>sudd-hotkey</string>
  <key>CFBundleVersion</key><string>1.0</string>
  <key>CFBundleShortVersionString</key><string>1.0.0</string>
  <key>LSMinimumSystemVersion</key><string>13.0</string>
  <key>LSUIElement</key><true/>
  <key>NSHighResolutionCapable</key><true/>
</dict>
</plist>
EOF

echo "Built: $APP"
echo "Run it: open $APP   (or move to /Applications and launch as a login item)"
echo "If macOS blocks it, allow in System Settings → Privacy & Security, or:"
echo "  xattr -dr com.apple.quarantine $APP"