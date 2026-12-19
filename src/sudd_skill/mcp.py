#!/usr/bin/env python3
# Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
"""Entry point for the `sudd-mcp` console script."""
import importlib.util
import os
import site
import sys


def _find_mcp_server():
    home = os.path.expanduser("~")
    here = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.abspath(os.path.join(here, "..", "..", "skills", "sudd", "scripts", "mcp_server.py")),
        os.path.join(sys.prefix, "share", "sudd-skill", "skills", "sudd", "scripts", "mcp_server.py"),
        os.path.join(sys.exec_prefix, "share", "sudd-skill", "skills", "sudd", "scripts", "mcp_server.py"),
        os.path.join(site.getuserbase(), "share", "sudd-skill", "skills", "sudd", "scripts", "mcp_server.py"),
        os.path.join(home, ".claude", "skills", "sudd", "scripts", "mcp_server.py"),
        os.path.join(home, ".gemini", "config", "skills", "sudd", "scripts", "mcp_server.py"),
        os.path.join(home, ".agents", "skills", "sudd", "scripts", "mcp_server.py"),
    ]
    return next((c for c in candidates if os.path.isfile(c)), None)


def main():
    script = _find_mcp_server()
    if not script:
        sys.stderr.write("[ERROR] Could not locate skills/sudd/scripts/mcp_server.py.\n")
        sys.exit(1)

    spec = importlib.util.spec_from_file_location("sudd_mcp_server", script)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.main()


if __name__ == "__main__":
    main()
