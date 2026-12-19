#!/usr/bin/env bash
# Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
set -e

REPO_URL="https://github.com/sufarwee/sudd-skill.git"
TMP_DIR="$(mktemp -d)"

cleanup() {
  rm -rf "$TMP_DIR"
}
trap cleanup EXIT

if ! command -v git >/dev/null 2>&1; then
  echo "[ERROR] Requires git to clone sudd-skill."
  exit 1
fi
git clone --depth 1 "$REPO_URL" "$TMP_DIR/sudd-skill" >/dev/null 2>&1 || {
  echo "[ERROR] Failed to clone $REPO_URL (check your internet connection)."
  exit 1
}

# `curl | bash` leaves stdin on the pipe, so hand the installer the terminal or it skips the setup questions
run() {
  if (: </dev/tty) 2>/dev/null; then "$@" </dev/tty; else "$@"; fi
}

if command -v node >/dev/null 2>&1; then
  run node "$TMP_DIR/sudd-skill/bin/install.js" "$@"
elif command -v python3 >/dev/null 2>&1; then
  run python3 "$TMP_DIR/sudd-skill/src/sudd_skill/install.py" "$@"
else
  echo "[ERROR] Requires Node.js or Python 3."
  exit 1
fi
