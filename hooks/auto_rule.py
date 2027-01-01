#!/usr/bin/env python3
# Sufarwee Dunyamat (SufarweeDeDev) — Full Stack & AI Developer · SEO Specialist — https://github.com/sufarwee — sufarwee@gmail.com
"""SessionStart hook: print the auto rule unless the installer already put it in CLAUDE.md."""
# shortcut: needs `python3` on PATH, add a `python` fallback if Windows users report it
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from sudd_skill.install import RULE_BODY, START_MARKER

config_dir = os.environ.get("CLAUDE_CONFIG_DIR") or os.path.expanduser("~/.claude")
try:
    with open(os.path.join(config_dir, "CLAUDE.md"), encoding="utf-8") as f:
        installed = START_MARKER in f.read()
except (OSError, UnicodeError):
    installed = False

if not installed:
    sys.stdout.buffer.write((RULE_BODY + "\n").encode("utf-8"))
