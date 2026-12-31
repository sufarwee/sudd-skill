#!/usr/bin/env python3
"""
@author SufarweeDeDev | Growth Engineer • Full-Stack Dev • SEO & SEM Specialist
Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
"""
import json
import os
import re
import shutil
import site
import subprocess
import sys

START_MARKER = "<!-- SUDD_AUTO_RULE -->"
END_MARKER = "<!-- /SUDD_AUTO_RULE -->"
LEGACY_START_MARKER = "<!-- PDISTILL_AUTO_RULE -->"
LEGACY_END_MARKER = "<!-- /PDISTILL_AUTO_RULE -->"

RULE_BODY = f"""{START_MARKER}
## sudd Auto-Distill Rule
- Ordinary prompts: answer directly. Do not load the `sudd` skill or run `distill.py` for them: the prompt hook already did the work, and doing it here costs more tokens than it saves.
- Run sudd only when the user types `/sudd ...`; then follow the `sudd` skill.
- Reply in the user's language, concise: no greeting, recap or sign-off. Keep security warnings, exact errors and paths.
- Never switch the session model (`/model`) for sudd.
{END_MARKER}"""

LEGACY_RULE_RE = re.compile(
    r"<!-- PDISTILL_AUTO_RULE -->(?:\r?\n(?!## (?!pdistill)|<!-- )[^\r\n]*)*",
    re.MULTILINE,
)
LEGACY_BRACKETED_RULE_RE = re.compile(
    r"<!-- PDISTILL_AUTO_RULE -->[\s\S]*?<!-- /PDISTILL_AUTO_RULE -->",
    re.MULTILINE,
)
BRACKETED_RULE_RE = re.compile(
    r"<!-- SUDD_AUTO_RULE -->[\s\S]*?<!-- /SUDD_AUTO_RULE -->",
    re.MULTILINE,
)


def _expand_path(raw_path, home):
    p = raw_path.replace("%APPDATA%", os.environ.get("APPDATA", ""))
    if p.startswith("~/") or p.startswith("~\\"):
        p = os.path.join(home, p[2:])
    elif p == "~":
        p = home
    return os.path.normpath(p)


def load_targets(src_skill_dir, home):
    targets_file = os.path.join(src_skill_dir, "targets.json")
    with open(targets_file, "r", encoding="utf-8") as f:
        raw_targets = json.load(f)

    targets = {}
    for key, spec in raw_targets.items():
        skill_dirs = [_expand_path(p, home) for p in spec.get("skill_dirs", [])]
        rule_files = [_expand_path(p, home) for p in spec.get("rule_files", [])]
        app_dirs = []
        if sys.platform == "darwin":
            app_dirs = [_expand_path(p, home) for p in spec.get("app_dirs_darwin", [])]
        elif os.name == "nt" and os.environ.get("APPDATA"):
            app_dirs = [_expand_path(p, home) for p in spec.get("app_dirs_win32", [])]

        detected_app = False
        for app_dir in app_dirs:
            if os.path.isdir(app_dir):
                detected_app = True
                skill_dirs.append(os.path.join(app_dir, "skills", "sudd"))
                rule_files.append(os.path.join(app_dir, "AGENTS.md"))

        targets[key] = {
            "label": spec["label"],
            "cli": spec.get("cli", key),
            "skill_dirs": skill_dirs,
            "rule_files": rule_files,
            "opencode_cmds": [_expand_path(p, home) for p in spec.get("opencode_cmds", [])],
            "stale_paths": [_expand_path(p, home) for p in spec.get("stale_paths", [])],
            "detected_app": detected_app,
        }
    return targets


def is_target_detected(target):
    if target.get("detected_app"):
        return True
    if target.get("cli") and shutil.which(target["cli"]):
        return True
    for d in target.get("skill_dirs", []):
        tool_root = os.path.dirname(os.path.dirname(d))
        if os.path.isdir(tool_root):
            return True
    return False


def copy_dir(src, dest):
    os.makedirs(dest, exist_ok=True)
    for item in os.listdir(src):
        if item in ("config.json", "targets.json", ".DS_Store", "__pycache__") or item.endswith(".pyc"):
            continue
        s = os.path.join(src, item)
        d = os.path.join(dest, item)
        if os.path.isdir(s):
            copy_dir(s, d)
        else:
            tmp = f"{d}.tmp.{os.getpid()}"
            shutil.copy2(s, tmp)
            os.replace(tmp, d)


def upsert_rule(file_path, block):
    if not file_path:
        return
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    existing = ""
    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            existing = f.read()

    if START_MARKER in existing and END_MARKER in existing:
        updated = BRACKETED_RULE_RE.sub(lambda _: block.strip(), existing, count=1)
        if LEGACY_START_MARKER in updated:
            if LEGACY_END_MARKER in updated:
                updated = LEGACY_BRACKETED_RULE_RE.sub("", updated)
            else:
                updated = LEGACY_RULE_RE.sub("", updated)
            updated = re.sub(r"\n{3,}", "\n\n", updated).strip()
    elif LEGACY_START_MARKER in existing and LEGACY_END_MARKER in existing:
        updated = LEGACY_BRACKETED_RULE_RE.sub(lambda _: block.strip(), existing, count=1)
    elif LEGACY_START_MARKER in existing:
        updated = LEGACY_RULE_RE.sub(lambda _: block.strip(), existing, count=1)
    else:
        sep = "" if len(existing) == 0 else "\n\n"
        updated = existing.rstrip() + sep + block.strip() + "\n"

    if not updated.endswith("\n"):
        updated += "\n"
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(updated)


def remove_rule(file_path):
    if not file_path or not os.path.exists(file_path):
        return False
    with open(file_path, "r", encoding="utf-8") as f:
        existing = f.read()
    if START_MARKER not in existing and LEGACY_START_MARKER not in existing:
        return False
    cleaned = existing
    if START_MARKER in cleaned and END_MARKER in cleaned:
        cleaned = BRACKETED_RULE_RE.sub("", cleaned)
    if LEGACY_START_MARKER in cleaned:
        if LEGACY_END_MARKER in cleaned:
            cleaned = LEGACY_BRACKETED_RULE_RE.sub("", cleaned)
        else:
            cleaned = LEGACY_RULE_RE.sub("", cleaned)
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned).strip()
    with open(file_path, "w", encoding="utf-8") as f:
        f.write((cleaned + "\n") if cleaned else "")
    return True


def migrate_legacy_dir(home, central_dir, central_cfg):
    legacy_dir = os.path.join(home, ".pdistill")
    marker = os.path.join(central_dir, ".migrated_from_pdistill")
    if os.path.exists(marker) or not os.path.isdir(legacy_dir):
        return False
    os.makedirs(central_dir, mode=0o700, exist_ok=True)
    _restrict_owner_only(central_dir, 0o700)
    migrated = False
    for name in ("config.json", "stats.json", "stats.json.bak", "history.jsonl"):
        src = os.path.join(legacy_dir, name)
        dst = os.path.join(central_dir, name)
        if os.path.isfile(src) and not os.path.exists(dst):
            shutil.copy2(src, dst)
            _restrict_owner_only(dst, 0o600)
            migrated = True
    try:
        with open(marker, "w", encoding="utf-8") as mf:
            mf.write("1\n")
        _restrict_owner_only(marker, 0o600)
    except OSError:
        pass
    return migrated


def remove_path(target_path):
    if not os.path.exists(target_path):
        return False
    if os.path.isdir(target_path):
        shutil.rmtree(target_path)
    else:
        os.remove(target_path)
    return True


def bridge_autostart(skill_dirs, action):
    """Start the browser extension's helper at login ("on"), restart it after an update ("refresh") or remove it ("off-mine")."""
    scripts = [s for s in (os.path.join(d, "scripts", "sudd_bridge.py") for d in skill_dirs) if os.path.isfile(s)]
    for s in scripts[:1] if action == "on" else scripts:
        sys.stdout.flush()
        subprocess.run([sys.executable, s, "--autostart", action])


def orchestvee_files(src_skill_dir, target):
    """Claude Code only: the /orchestvee skill and its subagents, as (source, installed path) pairs."""
    skills = os.path.dirname(target["skill_dirs"][0])
    agents = os.path.join(src_skill_dir, "agents")
    pairs = [(os.path.join(os.path.dirname(src_skill_dir), "orchestvee", "SKILL.md"), os.path.join(skills, "orchestvee", "SKILL.md"))]
    return pairs + [(os.path.join(agents, f), os.path.join(os.path.dirname(skills), "agents", f))
                    for f in sorted(os.listdir(agents)) if f.endswith(".md")]


def run_uninstall(targets, selected, central_dir, src_skill_dir, purge=False):
    print("Uninstalling sudd-skill (sudd)...")
    in_use = set()
    for key, t in targets.items():
        if key not in selected and (t.get("detected_app") or shutil.which(t["cli"])):
            in_use.update(t["skill_dirs"] + t.get("rule_files", []))
    bridge_autostart([d for k in selected if k in targets for d in targets[k]["skill_dirs"] if d not in in_use], "off-mine")
    cleaned_rules = set(in_use)
    for key in selected:
        t = targets.get(key)
        if not t:
            continue
        removed_any = False
        for d in t["skill_dirs"] + t.get("opencode_cmds", []) + t.get("stale_paths", []):
            if d not in in_use and remove_path(d):
                removed_any = True
        if key == "claude":
            for _, dest in orchestvee_files(src_skill_dir, t):
                if remove_path(os.path.dirname(dest) if os.path.basename(dest) == "SKILL.md" else dest):
                    removed_any = True
        for rf in t.get("rule_files", []):
            if rf not in cleaned_rules:
                cleaned_rules.add(rf)
                if remove_rule(rf):
                    removed_any = True
        status = "removed" if removed_any else "not installed"
        print(f"[OK] {t['label']}: {status}")

    if purge and os.path.exists(central_dir):
        shutil.rmtree(central_dir)
        print(f"[OK] Purged central config/stats -> {central_dir}")
    elif os.path.exists(central_dir):
        print(f"[INFO] Kept {central_dir} (pass --purge to remove config & stats)")


def run_doctor(targets, central_dir, central_cfg):
    print("sudd doctor")
    print("=" * 40)
    issues = 0

    if not os.path.exists(central_cfg):
        print(f"[WARN] Missing central config: {central_cfg}")
        issues += 1
    else:
        try:
            with open(central_cfg, "r", encoding="utf-8") as f:
                cfg = json.load(f)
            if not isinstance(cfg, dict):
                raise ValueError("config.json is not a JSON object")
            print(
                f"[OK] Config: {central_cfg} "
                f"(level={cfg.get('level', 'L1')}, mode={cfg.get('trigger_mode', 'auto')}, provider={cfg.get('provider', 'auto')})"
            )
        except Exception as err:
            print(f"[FAIL] Invalid config {central_cfg}: {err}")
            issues += 1

    if os.name == "posix" and os.path.exists(central_dir):
        mode = os.stat(central_dir).st_mode & 0o777
        if mode != 0o700:
            print(f"[WARN] {central_dir} permissions are {oct(mode)} (expected 0o700)")
        else:
            print(f"[OK] Permissions: {central_dir} (0o700)")

    print("\nTargets:")
    for key, t in targets.items():
        cli_bin = shutil.which(t["cli"]) if t.get("cli") else None
        cli_tag = "CLI found" if cli_bin else ("App found" if t.get("detected_app") else "CLI not on PATH")
        skills_ok = all(os.path.isfile(os.path.join(d, "SKILL.md")) for d in t["skill_dirs"])
        stale_found = [p for p in t.get("stale_paths", []) if os.path.exists(p)]
        if stale_found:
            print(f"  [CONFLICT] {t['label']} ({key}): stale conflict path(s) exist: {', '.join(stale_found)}")
            issues += 1
        elif skills_ok:
            print(f"  [OK]   {t['label']} ({key}) — {cli_tag}, skill installed")
        elif cli_bin or t.get("detected_app"):
            print(f"  [WARN] {t['label']} ({key}) — {cli_tag}, skill missing (run sudd-install --only={key})")
            issues += 1
        else:
            print(f"  [INFO] {t['label']} ({key}) — {cli_tag}, skill not installed")

    print("\nSummary:", "healthy (0 issues)" if issues == 0 else f"{issues} issue(s) found")
    return 1 if issues > 0 else 0


def _restrict_owner_only(path, mode):
    if os.name == "posix" and os.path.exists(path):
        try:
            os.chmod(path, mode)
        except OSError:
            pass


def get_mcp_targets(home):
    appdata = os.environ.get("APPDATA", "")
    targets = [
        ("Cursor", os.path.join(home, ".cursor", "mcp.json")),
        ("Windsurf", os.path.join(home, ".codeium", "windsurf", "mcp_config.json")),
        ("Antigravity (agy)", os.path.join(home, ".gemini", "antigravity-cli", "mcp_config.json")),
        ("Freebuff", os.path.join(home, ".agents", "mcp.json")),
    ]
    if sys.platform == "darwin":
        targets.insert(0, ("Claude Desktop", os.path.join(home, "Library", "Application Support", "Claude", "claude_desktop_config.json")))
        targets.append(("DeepSeek Harness", os.path.join(home, "Library", "Application Support", "DeepSeek Harness", "mcp_config.json")))
    elif sys.platform == "win32":
        if appdata:
            targets.insert(0, ("Claude Desktop", os.path.join(appdata, "Claude", "claude_desktop_config.json")))
            targets.append(("DeepSeek Harness", os.path.join(appdata, "DeepSeek Harness", "mcp_config.json")))
    else:
        targets.insert(0, ("Claude Desktop", os.path.join(home, ".config", "Claude", "claude_desktop_config.json")))
    return targets


def _resolve_mcp_script(home, src_skill_dir):
    candidates = [
        os.path.join(home, ".claude", "skills", "sudd", "scripts", "mcp_server.py"),
        os.path.join(home, ".gemini", "config", "skills", "sudd", "scripts", "mcp_server.py"),
        os.path.join(home, ".agents", "skills", "sudd", "scripts", "mcp_server.py"),
        os.path.join(src_skill_dir, "scripts", "mcp_server.py"),
    ]
    return next((c for c in candidates if os.path.isfile(c)), os.path.join(src_skill_dir, "scripts", "mcp_server.py"))


def _write_json_atomic(path, data):
    tmp = f"{path}.tmp.{os.getpid()}"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
        f.write("\n")
    os.replace(tmp, path)


def install_mcp_configs(home, src_skill_dir, quiet=False):
    mcp_script = _resolve_mcp_script(home, src_skill_dir)
    cmd = "python" if sys.platform == "win32" else "python3"
    updated = 0
    for label, path in get_mcp_targets(home):
        if not os.path.isdir(os.path.dirname(path)):
            continue
        data = {}
        if os.path.isfile(path):
            try:
                with open(path, "r", encoding="utf-8") as f:
                    parsed = json.load(f)
                if not isinstance(parsed, dict):
                    raise ValueError("root is not a JSON object")
                data = parsed
            except (OSError, ValueError) as exc:
                print(f"[SKIP] {label} ({path}): invalid JSON ({exc})")
                continue
            shutil.copy2(path, f"{path}.bak-sudd")
        if not isinstance(data.get("mcpServers"), dict):
            data["mcpServers"] = {}
        data["mcpServers"]["sudd"] = {"command": cmd, "args": [mcp_script]}
        _write_json_atomic(path, data)
        print(f"[OK] Registered sudd Local MCP -> {label} ({path})")
        updated += 1
    if updated == 0 and not quiet:
        print("No supported Desktop App config folders detected. Paste this into your app's MCP settings:")
        print(json.dumps({"mcpServers": {"sudd": {"command": cmd, "args": [mcp_script]}}}, indent=2))


def uninstall_mcp_configs(home):
    removed = 0
    for label, path in get_mcp_targets(home):
        if not os.path.isfile(path):
            continue
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
        except (OSError, ValueError):
            continue
        if isinstance(data, dict) and isinstance(data.get("mcpServers"), dict) and "sudd" in data["mcpServers"]:
            shutil.copy2(path, f"{path}.bak-sudd")
            del data["mcpServers"]["sudd"]
            _write_json_atomic(path, data)
            print(f"[OK] Removed sudd Local MCP <- {label} ({path})")
            removed += 1
    if removed == 0:
        print("No sudd Local MCP entries found.")


def main():
    home = os.path.expanduser("~")
    here = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.abspath(os.path.join(here, "..", "..", "skills", "sudd")),
        os.path.join(sys.prefix, "share", "sudd-skill", "skills", "sudd"),
        os.path.join(sys.exec_prefix, "share", "sudd-skill", "skills", "sudd"),
        os.path.join(site.getuserbase(), "share", "sudd-skill", "skills", "sudd"),
    ]
    src_skill_dir = next((c for c in candidates if os.path.isdir(c)), None)
    if not src_skill_dir:
        print("[ERROR] Could not locate skills/sudd directory.")
        sys.exit(1)

    targets = load_targets(src_skill_dir, home)
    argv = sys.argv[1:]

    if "--help" in argv or "-h" in argv:
        print(
            f"Usage: sudd-install [--manual] [--output-translate] [--level=L0|L1|L2|L3] "
            f"[--provider=auto|agy|...] [--word-trigger|--no-word-trigger] [--installed-only] [--uninstall [--purge]] [--doctor] [--install-mcp] [--uninstall-mcp] [--browser] [--yes] "
            f"[--only={','.join(targets.keys())}]"
        )
        sys.exit(0)

    flags = {"--manual", "--auto", "--output-translate", "--no-output-translate", "--installed-only",
             "--uninstall", "--purge", "--doctor", "--install-mcp", "--uninstall-mcp", "--browser", "--yes", "-y", "--word-trigger", "--no-word-trigger"}
    bad = [a for a in argv if a not in flags and not a.startswith(("--only=", "--level=", "--provider="))]
    if bad:
        print(f"[ERROR] Unknown argument(s): {' '.join(bad)} (use --name=value; see --help)")
        sys.exit(2)

    if "--install-mcp" in argv:
        install_mcp_configs(home, src_skill_dir)
        return

    if "--uninstall-mcp" in argv:
        uninstall_mcp_configs(home)
        return

    central_dir = os.path.join(home, ".sudd")
    central_cfg = os.path.join(central_dir, "config.json")

    if "--doctor" in argv:
        sys.exit(run_doctor(targets, central_dir, central_cfg))

    only_arg = next((a for a in argv if a.startswith("--only=")), None)
    if only_arg:
        selected = [s.strip().lower() for s in only_arg.replace("--only=", "").split(",") if s.strip()]
    elif "--installed-only" in argv:
        selected = [k for k, t in targets.items() if is_target_detected(t)]
    else:
        selected = list(targets.keys())

    if "--uninstall" in argv:
        run_uninstall(targets, selected, central_dir, src_skill_dir, purge="--purge" in argv)
        return

    is_manual = "--manual" in argv
    is_auto = "--auto" in argv
    enable_out = "--output-translate" in argv
    disable_out = "--no-output-translate" in argv
    is_yes = "--yes" in argv or "-y" in argv
    browser = "--browser" in argv
    word_trigger = True if "--word-trigger" in argv else False if "--no-word-trigger" in argv else None
    level_arg = next((a for a in argv if a.startswith("--level=")), None)
    chosen_level = level_arg.replace("--level=", "").strip().upper() if level_arg else None
    provider_arg = next((a for a in argv if a.startswith("--provider=")), None)
    chosen_provider = provider_arg.replace("--provider=", "").strip().lower() if provider_arg else None

    os.makedirs(central_dir, mode=0o700, exist_ok=True)
    _restrict_owner_only(central_dir, 0o700)
    if migrate_legacy_dir(home, central_dir, central_cfg):
        print(f"[OK] Migrated config & stats from {os.path.join(home, '.pdistill')} -> {central_dir}")
    is_first_install = not os.path.exists(central_cfg)
    if is_first_install:
        shutil.copy2(os.path.join(src_skill_dir, "config.json"), central_cfg)
        _restrict_owner_only(central_cfg, 0o600)

    if (
        is_first_install
        and not is_yes
        and not os.environ.get("CI")
        and sys.stdin.isatty()
        and sys.stdout.isatty()
    ):
        if not chosen_level:
            print("\nChoose default compression level (changeable anytime via /sudd set L0|L1|L2|L3):")
            print("  1) L1 — Light [Default]  (Crisp EN, cuts filler, keeps all paths & edge cases)")
            print("  2) L0 — Translate Only   (Full detail EN translation, zero omission)")
            print("  3) L2 — Medium           (3-5 structured bullet points: Goal, Steps, Constraints)")
            print("  4) L3 — Ultra Short      (Shortest input; reply length is set by output_level)")
            try:
                lvl_ans = input("Select level [1-4] (default 1): ").strip()
                lvl_map = {"1": "L1", "2": "L0", "3": "L2", "4": "L3"}
                chosen_level = lvl_map.get(lvl_ans, "L1")
            except (EOFError, KeyboardInterrupt):
                chosen_level = "L1"
        if not chosen_provider:
            print("\nChoose your lite translation/compression backend (can be changed anytime in ~/.sudd/config.json):")
            print("  1) Own CLI's smallest model [Default: auto — e.g. haiku on Claude Code, qwen3.8-flash, etc.]")
            print("  2) Cross-provider Gemini 4 Hydrogen via agy CLI (saves Haiku/primary quota)")
            try:
                ans = input("Select backend [1/2] (default 1): ").strip()
                chosen_provider = "agy" if ans == "2" else "auto"
            except (EOFError, KeyboardInterrupt):
                chosen_provider = "auto"
        if word_trigger is None:
            print("\nWord-trigger: your own trigger words send simple file chores to the smallest model and skip your main model, so it costs no main-model tokens.")
            print('  Examples (default words "in folder", "ในโฟลเดอร์"; edit with /sudd trigger add|rm):')
            print('    "find css class btn in folder"   "หาคำว่า ส่งฟอร์ม ในโฟลเดอร์"   "zip src in folder"   "which image has a red hat in folder"')
            print("  Needs the hook (/sudd hook on). Find/search/zip/unzip cost zero tokens (plain code); other chores go to Haiku (Claude Code) or gpt-5.6-luna (Codex), read-only.")
            print("  1) On  [Default]")
            print("  2) Off (never used)")
            try:
                word_trigger = input("Select word-trigger [1/2] (default 1): ").strip() != "2"
            except (EOFError, KeyboardInterrupt):
                word_trigger = True
        if not browser:
            print("\nDo you use the sudd browser extension (Claude, ChatGPT, Gemini in the browser)? It needs a small helper on this computer (127.0.0.1 only).")
            try:
                browser = input("Start the helper now and at every login? [y/N]: ").strip().lower().startswith("y")
            except (EOFError, KeyboardInterrupt):
                pass

    if is_manual or is_auto or enable_out or disable_out or chosen_provider or chosen_level or word_trigger is False:
        try:
            with open(central_cfg, "r", encoding="utf-8") as f:
                cfg = json.load(f)
            if not isinstance(cfg, dict):
                raise ValueError("not a JSON object")
        except ValueError as err:
            print(f"[ERROR] Invalid {central_cfg}: {err}. Fix or delete it, then retry.")
            sys.exit(1)
        if is_manual or is_auto:
            cfg["trigger_mode"] = "manual" if is_manual else "auto"
        if enable_out or disable_out:
            cfg["output_translate"] = enable_out
        if chosen_provider:
            cfg["provider"] = chosen_provider
        if chosen_level in ("L0", "L1", "L2", "L3"):
            cfg["level"] = chosen_level
        if word_trigger is False:
            cfg["word_triggers"] = []
        elif word_trigger and not cfg.get("word_triggers"):
            cfg["word_triggers"] = ["ในโฟลเดอร์", "in folder"]
        with open(central_cfg, "w", encoding="utf-8") as f:
            json.dump(cfg, f, indent=2, ensure_ascii=False)
            f.write("\n")
        _restrict_owner_only(central_cfg, 0o600)

    print("Installing sudd-skill (sudd)...")
    updated_rules = set()
    for key in selected:
        t = targets.get(key)
        if not t:
            print(f"[SKIP] Unknown target: {key} (valid: {', '.join(targets.keys())})")
            continue
        for stale in t.get("stale_paths", []):
            if remove_path(stale):
                print(f"[CLEAN] Removed stale conflict path: {stale}")
        for d in t["skill_dirs"]:
            copy_dir(src_skill_dir, d)
        if key == "claude":
            for src, dest in orchestvee_files(src_skill_dir, t):
                os.makedirs(os.path.dirname(dest), exist_ok=True)
                shutil.copyfile(src, dest)
        for rf in t.get("rule_files", []):
            if rf not in updated_rules:
                updated_rules.add(rf)
                upsert_rule(rf, RULE_BODY)
        for oc_path in t.get("opencode_cmds", []):
            os.makedirs(os.path.dirname(oc_path), exist_ok=True)
            with open(oc_path, "w", encoding="utf-8") as f:
                f.write(
                    "---\n"
                    "description: Distill & translate non-English or verbose prompts into crisp technical EN (reads ~/.sudd/config.json)\n"
                    "---\n\n"
                    "Read `~/.sudd/config.json` and `~/.config/opencode/skills/sudd/SKILL.md`, "
                    "then distill the user's request (`$ARGUMENTS`) before executing.\n"
                )
        print(f"[OK] {t['label']} -> {', '.join(t['skill_dirs'])}")
    install_mcp_configs(home, src_skill_dir, quiet=True)
    bridge_autostart([d for k in selected if k in targets for d in targets[k]["skill_dirs"]], "on" if browser else "refresh")
    try:
        with open(central_cfg, "r", encoding="utf-8") as f:
            final = dict(json.load(f))
    except (ValueError, TypeError):
        final = {}
    active_mode = "manual (invoke via /sudd)" if final.get("trigger_mode") == "manual" else "auto (runs automatically)"
    print(f"[OK] Central config -> {central_cfg}")
    print(f"Done! Default level: {final.get('level', 'L1')} | Mode: {active_mode}.")
    print("Next: open a new session and type /sudd to see the menu.")


if __name__ == "__main__":
    main()
