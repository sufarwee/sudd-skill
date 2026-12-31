#!/bin/sh
# Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
# Packs this folder for Chrome, Edge and Firefox into web-suddskill/assets/downloads/. Only the Firefox manifest differs.
set -e
cd "$(dirname "$0")"
OUT="$PWD/../web-suddskill/assets/downloads"
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
for b in chrome edge firefox; do
  d="$TMP/sudd-extension-$b"; mkdir "$d"
  cp -R manifest.json background.js content.js i18n.js popup.html popup.css popup.js icons fonts _locales "$d"/
  find "$d" -name .DS_Store -delete
  cp ../LICENSE "$d"/
  [ "$b" = firefox ] && python3 - "$d/manifest.json" <<'PY'
import json, sys
m = json.load(open(sys.argv[1], encoding="utf-8"))
m["background"] = {"scripts": ["i18n.js", "background.js"]}
# Firefox's default policy for extension pages upgrades http to https, which would break the local bridge
m["content_security_policy"] = {"extension_pages": "script-src 'self'; object-src 'self'"}
m["browser_specific_settings"] = {"gecko": {"id": "sudd@sufarwee.github.io", "strict_min_version": "142.0",
    "data_collection_permissions": {"required": ["websiteContent"]}}}  # the message goes to the small model set in sudd
json.dump(m, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, indent=2)
PY
  rm -f "$OUT/sudd-extension-$b.zip"
  # Firefox and the stores want manifest.json at the top of the zip
  (cd "$d" && zip -qrX "$OUT/sudd-extension-$b.zip" .)
done
echo "Built: $OUT/sudd-extension-{chrome,edge,firefox}.zip"
