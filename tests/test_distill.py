# Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
"""Unit and concurrency tests for skills/sudd/scripts/distill.py."""
from concurrent.futures import ProcessPoolExecutor
import importlib.util
import datetime
import io
import json
import os
import urllib.error
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DISTILL_PATH = os.path.join(REPO_ROOT, "skills", "sudd", "scripts", "distill.py")


def load_distill(home_dir):
    os.environ["HOME"] = home_dir
    spec = importlib.util.spec_from_file_location("distill_under_test", DISTILL_PATH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _concurrent_worker(args):
    home_dir, idx = args
    mod = load_distill(home_dir)
    mod.record_stats("ทดสอบ " * 15, "test " * 5, "L1", "fake")
    return idx


class DistillTests(unittest.TestCase):
    def setUp(self):
        self._orig_home = os.environ.get("HOME")
        self.tmp_home = tempfile.TemporaryDirectory()
        self.mod = load_distill(self.tmp_home.name)

    def tearDown(self):
        if self._orig_home is None:
            os.environ.pop("HOME", None)
        else:
            os.environ["HOME"] = self._orig_home
        self.tmp_home.cleanup()

    def test_hook_toggle_covers_codex_and_qwen_only_when_installed(self):
        home = self.tmp_home.name
        self.mod.toggle_hook(True)
        self.assertFalse(os.path.exists(os.path.join(home, ".codex", "hooks.json")))  # no Codex skill: untouched
        for cli, hooks_file in ((".codex", "hooks.json"), (".qwen", "settings.json")):
            os.makedirs(os.path.join(home, cli, "skills", "sudd", "scripts"))
            open(os.path.join(home, cli, "skills", "sudd", "scripts", "prompt_hook.py"), "w").close()
        self.mod.toggle_hook(True)
        self.mod.toggle_hook(True)  # idempotent
        for cli, hooks_file in ((".codex", "hooks.json"), (".qwen", "settings.json")):
            with open(os.path.join(home, cli, hooks_file), encoding="utf-8") as f:
                hooks = json.load(f)["hooks"]
            for event in ("UserPromptSubmit", "SubagentStart"):
                self.assertEqual(len(hooks[event]), 1)
                self.assertIn(cli, hooks[event][0]["hooks"][0]["command"])
        self.mod.toggle_hook(False)
        with open(os.path.join(home, ".codex", "hooks.json"), encoding="utf-8") as f:
            self.assertEqual(json.load(f)["hooks"], {})

    def test_status_screen_is_one_screen_and_needs_no_stats(self):
        r = self._run_cli(["--status"], cfg={"level": "L2", "provider": "agy"})
        self.assertEqual(r.returncode, 0)
        for word in ("Provider", "Status bar", "/sudd usage"):
            self.assertIn(word, r.stdout)
        for word in ("Yesterday", "All time", "Active days"):  # each screen has one job: no usage or stats rows here
            self.assertNotIn(word, r.stdout)
        self.assertLessEqual(len(r.stdout.splitlines()), 15)
        usage = self._run_cli(["--status", "usage"]).stdout
        for word in ("Yesterday", "All time", "Last 7 days"):
            self.assertIn(word, usage)
        self.assertNotIn("Provider", usage)
        self.assertIn("Input level:      L2", self._run_cli(["--status", "config"]).stdout)

    def test_show_english_switch_is_saved_and_off_by_default(self):
        self.assertIn("off", self._run_cli(["--status", "config"]).stdout.split("Show English:")[1].splitlines()[0])
        self.assertIn("ON", self._run_cli(["--show", "on"]).stdout)
        self.assertIn("extra output tokens", self._run_cli(["--status", "config"]).stdout)
        self.assertIn("OFF", self._run_cli(["--show", "off"]).stdout)

    def test_commands_list_shows_daily_commands_first(self):
        menu = self._run_cli(["--commands"]).stdout
        self.assertIn("/sudd trigger add", menu)
        self.assertIn("in folder", menu)
        self.assertIn("/sudd help all", menu)
        self.assertLess(len(menu.splitlines()), 20)
        self.assertIn("sudd menu", menu)
        self.mod.record_stats("ช่วยแก้บั๊ก login ให้หน่อย", "Fix login bug.", "L1", "haiku")
        self.assertIn("เมนู sudd", self._run_cli(["--commands"]).stdout)
        out = self._run_cli(["--commands", "all"]).stdout
        self.assertLess(out.index("status"), out.index("provider"))
        self.assertIn("Frequently used", out)
        self.assertIn("trigger", out)
        self.assertIn("output level", out)
        self.assertIn("set L0|L1|L2|L3", out)
        self.assertIn("help", out)

    def test_stats_heatmap_always_on_and_period_filters(self):
        self.mod.record_stats("ช่วยแก้บั๊ก login ให้หน่อยครับ มันค้างมาก", "Fix login bug.", "L1", "haiku")
        all_out = self._run_cli(["--status", "stats"]).stdout
        self.assertIn("Less · ░ ▒ ▓ █ More", all_out)
        self.assertIn("Active days", all_out)
        week_out = self._run_cli(["--status", "stats", "week"]).stdout
        self.assertIn("Period: Weekly", week_out)
        self.assertIn("Less · ░ ▒ ▓ █ More", week_out)
        month_out = self._run_cli(["--status", "stats", "month"]).stdout
        self.assertIn("Period: Monthly", month_out)
        self.assertIn("Less · ░ ▒ ▓ █ More", month_out)
        self.assertIn("Weekly", self._run_cli(["-s", "week"]).stdout)
        self.assertIn("Monthly", self._run_cli(["-s", "month"]).stdout)

    def test_stats_today_names_tokens(self):
        out = self._run_cli(["-s", "today"]).stdout
        self.assertIn("sudd today", out)

    def test_history_entries_are_tagged_with_the_cli(self):
        self.mod.record_stats("ช่วยแก้บั๊ก login ให้หน่อยครับ มันค้างมาก", "Fix login bug.", "L1", "haiku")
        with open(self.mod.HISTORY_PATH, encoding="utf-8") as f:
            self.assertIn("src", json.loads(f.readline()))
        self.assertIn("0-token jobs", self._run_cli(["--status", "tools"]).stdout)

    def _run_cli(self, args, cfg=None, env_extra=None):
        pdir = os.path.join(self.tmp_home.name, ".sudd")
        os.makedirs(pdir, exist_ok=True)
        if cfg is not None:
            with open(os.path.join(pdir, "config.json"), "w", encoding="utf-8") as f:
                f.write(cfg if isinstance(cfg, str) else json.dumps(cfg))
        env = dict(os.environ, HOME=self.tmp_home.name, PATH="/usr/bin:/bin")
        if env_extra:
            env.update(env_extra)
        return subprocess.run(
            [sys.executable, DISTILL_PATH, *args],
            capture_output=True,
            text=True,
            env=env,
            stdin=subprocess.DEVNULL,
        )

    def test_fixed_constraints_line_is_not_counted_as_distilled_prompt(self):
        spec = "Fix login: spinner hangs after click, no dashboard redirect."
        footer = "Constraints: No git commands; preserve existing UI/colors/styles (unless the input explicitly asks)."
        _, with_footer, _, _ = self.mod.record_stats("ช่วยแก้ bug login ให้หน่อยครับ " * 6, spec + "\n" + footer, "L1", "fake")
        _, inline_footer, _, _ = self.mod.record_stats("ช่วยแก้ bug login ให้หน่อยครับ " * 6, spec + " " + footer, "L1", "fake")
        _, body_only, _, _ = self.mod.record_stats("ช่วยแก้ bug login ให้หน่อยครับ " * 6, spec, "L1", "fake")
        self.assertEqual(with_footer, body_only)
        self.assertEqual(inline_footer, body_only)

    def test_claude_alternate_endpoint_uses_default_haiku_model(self):
        captured = {}

        def fake_run(cmd, input=None, **kwargs):
            captured["cmd"] = cmd
            return subprocess.CompletedProcess(cmd, 0, stdout="Fix login bug.\n", stderr="")

        with patch.dict(
            os.environ,
            {
                "ANTHROPIC_BASE_URL": "https://dashscope-intl.aliyuncs.com/apps/anthropic",
                "ANTHROPIC_DEFAULT_HAIKU_MODEL": "qwen3.8-flash",
            },
            clear=False,
        ):
            with patch.object(self.mod.subprocess, "run", side_effect=fake_run):
                out, model = self.mod.invoke_lite_model(
                    {"provider": "claude", "claude_translate_model": "haiku"},
                    "ช่วยแก้บั๊กหน้า login",
                )
        self.assertEqual(out, "Fix login bug.")
        self.assertEqual(model, "qwen3.8-flash")
        self.assertIn("qwen3.8-flash", captured["cmd"])

    def test_detect_source_antigravity_agent(self):
        with patch.dict(os.environ, {"ANTIGRAVITY_AGENT": "1"}, clear=False):
            os.environ.pop("CLAUDECODE", None)
            self.assertEqual(self.mod.detect_source(), "agy")

    def test_detect_source_dsh(self):
        with patch.dict(os.environ, {"DSH_HOME": "/tmp/dsh"}, clear=False):
            os.environ.pop("CLAUDECODE", None)
            os.environ.pop("ANTIGRAVITY_AGENT", None)
            self.assertEqual(self.mod.detect_source(), "DeepSeek Harness")

    def test_detect_source_sudd_source_env(self):
        # hotkey / extension set SUDD_SOURCE so their saves show under their own name in `/sudd tools`
        with patch.dict(os.environ, {"SUDD_SOURCE": "hotkey"}, clear=False):
            self.assertEqual(self.mod.detect_source(), "hotkey")
        with patch.dict(os.environ, {"SUDD_SOURCE": "extension"}, clear=False):
            self.assertEqual(self.mod.detect_source(), "extension")

    def test_dsh_alias_and_autodetect(self):
        self.assertEqual(self.mod.resolve_backend({}, "dsh"), "dsh-cli")
        with patch.dict(os.environ, {"DSH_HOME": "/tmp/dsh"}, clear=False):
            for k in ("CLAUDECODE", "ANTIGRAVITY_AGENT", "SUDD_PROVIDER", "SUDD_API_BASE", "SUDD_API_KEY"):
                os.environ.pop(k, None)
            with patch.object(self.mod.shutil, "which", side_effect=lambda name: "/usr/local/bin/dsh" if name == "dsh" else None):
                self.assertEqual(self.mod.resolve_backend({"provider": "auto"}, None), "dsh-cli")

    def test_dsh_cli_uses_headless_profile(self):
        captured = {}

        def fake_run(cmd, input=None, **kwargs):
            captured["cmd"] = cmd
            captured["input"] = input
            return subprocess.CompletedProcess(cmd, 0, stdout="Fix login bug.\n", stderr="")

        with patch.object(self.mod.shutil, "which", return_value="/usr/local/bin/dsh"):
            with patch.object(self.mod.subprocess, "run", side_effect=fake_run):
                out, model = self.mod.invoke_lite_model({"provider": "dsh-cli"}, "ช่วยแก้บั๊กหน้า login")
        self.assertEqual(out, "Fix login bug.")
        self.assertEqual(model, "dsh/deepseek-chat")
        self.assertEqual(captured["cmd"], ["/usr/local/bin/dsh", "--profile", "headless", "ช่วยแก้บั๊กหน้า login"])
        self.assertIsNone(captured["input"])

    def test_dsh_cli_falls_back_to_deepseek_api_key(self):
        captured = {}

        class _FakeResp:
            def __enter__(self):
                return self

            def __exit__(self, *args):
                return False

            def read(self):
                return json.dumps({"choices": [{"message": {"content": "Fix bug."}}]}).encode("utf-8")

        class _FakeOpener:
            def open(self, req, timeout=60):
                captured["url"] = req.full_url
                captured["body"] = json.loads(req.data.decode("utf-8"))
                return _FakeResp()

        with patch.dict(os.environ, {"DEEPSEEK_API_KEY": "sk-fake-deepseek-key"}, clear=False):
            with patch.object(self.mod.shutil, "which", return_value="dsh"):
                with patch.object(self.mod.subprocess, "run", side_effect=FileNotFoundError("dsh")):
                    with patch("urllib.request.build_opener", return_value=_FakeOpener()):
                        out, model = self.mod.invoke_lite_model({"provider": "dsh-cli"}, "ช่วยแก้บั๊ก")
        self.assertEqual(out, "Fix bug.")
        self.assertEqual(model, "deepseek/deepseek-chat")
        self.assertEqual(captured["url"], "https://api.deepseek.com/v1/chat/completions")
        self.assertEqual(captured["body"]["model"], "deepseek-chat")

    def test_reset_clears_stats_keeps_config_and_a_backup(self):
        self.mod.record_stats("ทดสอบระบบ " * 5, "test system", "L1", "fake")
        cfg = os.path.join(self.mod.SUDD_DIR, "config.json")
        with open(cfg, "w", encoding="utf-8") as f:
            f.write("{}")
        self.mod.reset_stats()
        left = os.listdir(self.mod.SUDD_DIR)
        self.assertNotIn("stats.json", left)
        self.assertNotIn("history.jsonl", left)
        self.assertIn("config.json", left)
        self.assertEqual(len(os.listdir(os.path.join(self.mod.SUDD_DIR, "backup"))), 1)

    def test_reset_keeps_the_last_n_days_and_moves_the_rest(self):
        from datetime import datetime, timedelta
        day = lambda n: (datetime.now() - timedelta(days=n)).strftime("%Y-%m-%d")
        self.mod.ensure_sudd_dir()
        row = lambda d, raw: json.dumps({"ts": d + " 10:00", "type": "input", "src": "agy", "raw_tokens": raw, "distilled_tokens": 10, "saved_tokens": raw - 10}) + "\n"
        with open(self.mod.HISTORY_PATH, "w", encoding="utf-8") as f:
            f.write(row(day(7), 100) + row(day(6), 50) + row(day(0), 30) + "not json\n")
        with open(self.mod.STATS_PATH, "w", encoding="utf-8") as f:
            json.dump({"count": 3, "total_raw_tokens": 180, "total_distilled_tokens": 30, "chore_count": 9, "chores_by_src": {"agy": 5},
                       "chores_by_day": {day(7): {"agy": 2}, day(0): {"agy": 1}}}, f)
        self.mod.reset_stats(30)  # nothing that old: no change, no backup
        self.assertFalse(os.path.exists(os.path.join(self.mod.SUDD_DIR, "backup")))
        self.mod.reset_stats(7)
        with open(self.mod.HISTORY_PATH, encoding="utf-8") as f:
            self.assertEqual(f.read(), row(day(6), 50) + row(day(0), 30) + "not json\n")
        s = self.mod.load_stats()
        self.assertEqual((s["count"], s["total_raw_tokens"], s["chore_count"], s["chores_by_src"]), (2, 80, 7, {"agy": 3}))
        root = os.path.join(self.mod.SUDD_DIR, "backup")
        with open(os.path.join(root, os.listdir(root)[0], "history.jsonl"), encoding="utf-8") as f:
            self.assertEqual(f.read(), row(day(7), 100))

    def test_statusline_off_removes_only_our_entry(self):
        path = os.path.expanduser("~/.claude/settings.json")
        self.mod.toggle_statusline(True)
        with open(path, encoding="utf-8") as f:
            self.assertIn("statusLine", json.load(f))
        self.mod.toggle_statusline(False)
        with open(path, encoding="utf-8") as f:
            self.assertNotIn("statusLine", json.load(f))
        with open(path, "w", encoding="utf-8") as f:
            json.dump({"statusLine": {"type": "command", "command": "echo mine"}}, f)
        with self.assertRaises(SystemExit):
            self.mod.toggle_statusline(False)
        with open(path, encoding="utf-8") as f:
            self.assertIn("statusLine", json.load(f))

    def test_statusline_covers_agy_and_qwen_only_when_installed(self):
        agy = os.path.expanduser("~/.gemini/antigravity-cli/settings.json")
        qwen = os.path.expanduser("~/.qwen/settings.json")
        self.mod.toggle_statusline(True)
        self.assertFalse(os.path.exists(agy) or os.path.exists(qwen))
        os.makedirs(os.path.dirname(agy))
        os.makedirs(os.path.dirname(qwen))
        with open(qwen, "w", encoding="utf-8") as f:
            json.dump({"ui": {"theme": "x"}}, f)
        self.mod.toggle_statusline(True)
        with open(agy, encoding="utf-8") as f:
            self.assertIn("distill.py --statusline", json.load(f)["statusLine"]["command"])
        with open(qwen, encoding="utf-8") as f:
            ui = json.load(f)["ui"]
        self.assertEqual(ui["theme"], "x")
        self.assertIn("distill.py --statusline", ui["statusLine"]["command"])
        self.mod.toggle_statusline(False)
        with open(qwen, encoding="utf-8") as f:
            self.assertEqual(json.load(f), {"ui": {"theme": "x"}})

    def test_hook_on_off_keeps_other_hooks(self):
        path = os.path.expanduser("~/.claude/settings.json")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        mine = {"hooks": [{"type": "command", "command": "echo mine"}]}
        stale_hook = {"hooks": [{"type": "command", "command": "python3 /old/.claude/skills/pdistill/scripts/prompt_hook.py", "timeout": 120}]}
        with open(path, "w", encoding="utf-8") as f:
            json.dump({
                "statusLine": {"type": "command", "command": "python3 /old/.claude/skills/pdistill/scripts/distill.py --statusline"},
                "hooks": {"UserPromptSubmit": [mine, stale_hook]},
            }, f)
        self.mod.toggle_statusline(True)
        with open(path, encoding="utf-8") as f:
            sl_cmd = json.load(f)["statusLine"]["command"]
        self.assertIn("skills/sudd/scripts/distill.py --statusline", sl_cmd)
        self.assertNotIn("pdistill", sl_cmd)
        self.mod.toggle_hook(True)
        self.mod.toggle_hook(True)  # second call must not add a duplicate
        with open(path, encoding="utf-8") as f:
            groups = json.load(f)["hooks"]["UserPromptSubmit"]
        self.assertEqual(len(groups), 2)  # an install from before SubagentStart is upgraded, not doubled
        self.assertIn("skills/sudd/scripts/prompt_hook.py", groups[1]["hooks"][0]["command"])
        self.assertNotIn("pdistill", groups[1]["hooks"][0]["command"])
        self.mod.toggle_hook(False)
        with open(path, encoding="utf-8") as f:
            self.assertEqual(json.load(f)["hooks"]["UserPromptSubmit"], [mine])

    def test_concurrent_record_stats_keeps_every_update(self):
        n = 30
        with ProcessPoolExecutor(max_workers=6) as ex:
            list(ex.map(_concurrent_worker, [(self.tmp_home.name, i) for i in range(n)]))
        with open(self.mod.STATS_PATH, encoding="utf-8") as f:
            stats = json.load(f)
        with open(self.mod.HISTORY_PATH, encoding="utf-8") as f:
            lines = [ln for ln in f.read().splitlines() if ln.strip()]
        self.assertEqual(stats["count"], n)
        self.assertEqual(len(lines), n)

    def test_corrupt_stats_recovers_from_backup_or_history(self):
        for _ in range(3):
            self.mod.record_stats("ทดสอบระบบ " * 5, "test system", "L1", "fake")
        # Corrupt both primary and backup to force history recovery
        with open(self.mod.STATS_PATH, "w", encoding="utf-8") as f:
            f.write("{corrupt")
        if os.path.exists(self.mod.STATS_BAK_PATH):
            with open(self.mod.STATS_BAK_PATH, "w", encoding="utf-8") as f:
                f.write("{corrupt")
        self.mod.record_stats("ทดสอบระบบ " * 5, "test system", "L1", "fake")
        with open(self.mod.STATS_PATH, encoding="utf-8") as f:
            stats = json.load(f)
        self.assertEqual(stats["count"], 4)

    def test_legacy_partial_stats_does_not_crash(self):
        self.mod.ensure_sudd_dir()
        with open(self.mod.STATS_PATH, "w", encoding="utf-8") as f:
            json.dump({"count": 3}, f)
        self.mod.record_stats("ทดสอบ " * 5, "test", "L1", "fake")
        buf = io.StringIO()
        with patch("sys.stdout", buf):
            self.mod.show_statusline()
            self.mod.show_stats()
        self.assertIn("Prompts: 4", buf.getvalue())

    def test_output_compression_stats_and_statusline(self):
        # Zero stats should still print the normal format with zeros (not "sudd ready")
        buf_empty = io.StringIO()
        with patch("sys.stdout", buf_empty):
            self.mod.show_statusline()
        self.assertIn("prompts 0% shorter, est. (0->0 tokens) | 0 prompt today | 0 total", buf_empty.getvalue())

        # Output-only stats should not print misleading 0->0 saved line
        self.mod.record_stats("short en reply", "คำตอบภาษาไทยที่ยาวกว่าข้อความภาษาอังกฤษพอสมควร", "OUT:th", "fake", entry_type="output")
        buf_out_only = io.StringIO()
        with patch("sys.stdout", buf_out_only):
            self.mod.show_statusline()
            self.mod.show_status("usage")
        out_only = buf_out_only.getvalue()
        self.assertIn("output saved ~", out_only)
        self.assertIn("1 total", out_only)
        self.assertNotIn("0->0 tokens", out_only)
        # In usage I/O table, output row should show positive saved tokens and no negative percentage
        output_line = next((ln for ln in out_only.splitlines() if ln.strip().startswith("Output")), "")
        self.assertTrue(output_line, msg=out_only)
        self.assertNotIn("-~", output_line)
        self.assertNotIn("~-", output_line)
        self.assertNotIn("-%", output_line)

        # Adding 1 input prompt today should count only 1 prompt today (not 2) on statusline
        self.mod.record_stats("ช่วยแก้ไขบั๊กนี้ให้หน่อยนะครับ", "Fix this bug", "L1", "fake", entry_type="input")
        buf_mixed = io.StringIO()
        with patch("sys.stdout", buf_mixed):
            self.mod.show_statusline()
        self.assertIn("1 prompt today | 1 total", buf_mixed.getvalue())

    def test_stats_last_n_days_per_cli(self):
        self.mod.ensure_sudd_dir()
        today = datetime.date.today()
        rows = [(0, "Claude Code", 100, 40), (6, "agy", 100, 70), (7, "Codex", 200, 100), (13, "Codex", 200, 100), (29, "Qwen CLI", 50, 40), (30, "Qwen CLI", 999, 1)]
        with open(self.mod.HISTORY_PATH, "w", encoding="utf-8") as f:
            for ago, src, raw, out in rows:
                f.write(json.dumps({"ts": f"{today - datetime.timedelta(days=ago)} 10:00", "type": "input", "src": src, "raw_tokens": raw, "distilled_tokens": out}) + "\n")
        with patch.dict(os.environ, {"SUDD_SOURCE": "agy"}):
            self.mod.record_chore()
        entries, stats = self.mod.load_history_entries(), self.mod.load_stats()
        week, two, month = (self.mod._by_cli(entries, stats, d) for d in (7, 14, 30))
        self.assertEqual(week, {"Claude Code": [1, 100, 40, 0], "Codex": [0, 0, 0, 0], "Qwen CLI": [0, 0, 0, 0], "agy": [1, 100, 70, 1]})
        self.assertEqual(two["Codex"], [2, 400, 200, 0])
        self.assertEqual(month["Qwen CLI"], [1, 50, 40, 0])
        for args in (["--status", "stats", "14"], ["--stats", "14"]):
            out = self._run_cli(args).stdout
            self.assertIn("Last 14 days", out)
            self.assertRegex(out, r"Codex +2 +~400 +~200 +~200 +50%")
        self.assertIn("30 days", self._run_cli(["--status", "tools"]).stdout)

    def test_stats_show_each_cli_apart(self):
        for src, times in (("agy", 1), ("Codex", 2)):
            with patch.dict(os.environ, {"SUDD_SOURCE": src}):
                for _ in range(times):
                    self.mod.record_stats("ช่วยแก้ไขบั๊กนี้ให้หน่อยนะครับ", "Fix this bug", "L1", "fake")
        with patch.dict(os.environ, {"SUDD_SOURCE": "Qwen CLI"}):
            self.mod.record_chore()  # no prompt distilled, still listed
        for tab in ("stats", "tools"):
            buf = io.StringIO()
            with patch("sys.stdout", buf):
                self.mod.show_status(tab)
            rows = {ln.split("  ")[1]: ln.split() for ln in buf.getvalue().splitlines() if ln.startswith(("  agy", "  Codex", "  Qwen CLI"))}
            self.assertEqual(rows["agy"][1], "1")
            self.assertEqual(rows["Codex"][1], "2")
            self.assertEqual(rows["Qwen CLI"][-1], "1")

    def test_malformed_config_falls_back_cleanly(self):
        for bad_cfg in ({"level": None, "provider": "local"}, [1, 2], "{bad json"):
            res = self._run_cli(["--dry-run", "ทดสอบแก้บั๊กในไฟล์นี้"], cfg=bad_cfg)
            self.assertEqual(res.returncode, 0, msg=res.stderr)
            self.assertIn("Input:\nทดสอบแก้บั๊กในไฟล์นี้", res.stdout)

    def test_level_word_not_eaten_from_multiword_prompt(self):
        res = self._run_cli(["--dry-run", "L1", "cache", "miss", "แก้"])
        self.assertEqual(res.returncode, 0, msg=res.stderr)
        self.assertIn("Input:\nL1 cache miss แก้", res.stdout)

    def test_explicit_and_two_arg_level_selection(self):
        res_two = self._run_cli(["--dry-run", "L2", "ช่วยแก้บั๊ก auth"])
        self.assertEqual(res_two.returncode, 0, msg=res_two.stderr)
        self.assertIn("3-5 concise technical English bullet points", res_two.stdout)
        self.assertIn("Input:\nช่วยแก้บั๊ก auth", res_two.stdout)

        res_flag = self._run_cli(["--dry-run", "--level", "L0", "ช่วยแก้บั๊ก auth"])
        self.assertEqual(res_flag.returncode, 0, msg=res_flag.stderr)
        self.assertIn("Translate accurately into technical English ONLY", res_flag.stdout)

    def test_missing_flag_values_fail_explicitly(self):
        for flag in ("--provider", "--lang", "--level"):
            res = self._run_cli(["hello", flag])
            self.assertNotEqual(res.returncode, 0)
            self.assertIn(flag, res.stderr)

    def test_parse_ver_semver_and_prerelease(self):
        v = self.mod._parse_ver
        self.assertGreater(v("1.14.0-beta.1"), v("1.13.1"))
        self.assertGreater(v("1.14.0"), v("1.14.0-beta.1"))

    def test_secret_redaction_and_file_permissions(self):
        samples = [
            "sk-ant-abcdefghijklmnop",
            "AIzaSyDummyKey1234567890abcd",
            "ghp_1234567890abcdefghijklmn",
            "github_pat_11ABCDEFG0123456789_abcdefghijk",
            "AKIAIOSFODNN7EXAMPLE",
            "xoxb-1234567890-abcdefghij",
            "abcd1234abcd1234abcd1234abcd1234.AbCdEfGhIjKlMnOp",
            "Bearer abcdef1234567890xyz",
        ]
        for s in samples:
            self.assertEqual(self.mod.redact_secrets(s), "[REDACTED]", msg=f"missed {s}")

        self.mod.record_stats("ทดสอบ " * 5, "test", "L1", "fake")
        if os.name == "posix":
            self.assertEqual(os.stat(self.mod.SUDD_DIR).st_mode & 0o777, 0o700)
            self.assertEqual(os.stat(self.mod.STATS_PATH).st_mode & 0o777, 0o600)
            self.assertEqual(os.stat(self.mod.HISTORY_PATH).st_mode & 0o777, 0o600)

    def test_validate_api_base_and_custom_host_key_guard(self):
        self.assertEqual(self.mod.validate_api_base("https://api.deepseek.com/v1"), "https://api.deepseek.com/v1")
        self.assertEqual(self.mod.validate_api_base("http://localhost:11434/v1"), "http://localhost:11434/v1")
        for bad in ("http://evil.com/v1", "http://localhost.evil.com/v1", "file:///etc/passwd"):
            with self.assertRaises(RuntimeError):
                self.mod.validate_api_base(bad)

        with patch.dict(os.environ, {"DEEPSEEK_API_KEY": "sk-secret-key"}, clear=False):
            os.environ.pop("SUDD_API_KEY", None)
            with self.assertRaises(RuntimeError) as ctx:
                self.mod.invoke_lite_model(
                    {"provider": "deepseek", "api_base": "https://evil.example/v1"},
                    "hello",
                )
            self.assertIn("SUDD_API_KEY", str(ctx.exception))

    def test_subprocess_recursion_guard(self):
        res = self._run_cli(
            ["ทดสอบข้อความภาษาไทย"],
            env_extra={"SUDD_SUBPROCESS": "1"},
        )
        self.assertEqual(res.returncode, 0, msg=res.stderr)
        self.assertEqual(res.stdout.strip(), "ทดสอบข้อความภาษาไทย")

        res_out = self._run_cli(
            ["--translate-out", "Already translated check"],
            env_extra={"SUDD_SUBPROCESS": "1"},
        )
        self.assertEqual(res_out.returncode, 0, msg=res_out.stderr)
        self.assertEqual(res_out.stdout.strip(), "Already translated check")

    def test_retired_gemini_model_in_old_config_is_replaced(self):
        got = self.mod._str_cfg({"google_translate_model": "gemini-2.5-flash-lite"}, "google_translate_model", "")
        self.assertEqual(got, "gemini-3.5-flash-lite")

    def test_google_aistudio_model_selection_and_quota_429_warning(self):
        import urllib.error
        captured = {}

        class _FakeResp:
            def __enter__(self):
                return self

            def __exit__(self, *args):
                return False

            def read(self):
                return json.dumps({"choices": [{"message": {"content": "Fix login bug."}}]}).encode("utf-8")

        class _FakeOpener:
            def open(self, req, timeout=60):
                captured["url"] = req.full_url
                captured["auth"] = req.get_header("Authorization")
                captured["body"] = json.loads(req.data.decode("utf-8"))
                return _FakeResp()

        with patch.dict(os.environ, {"GEMINI_API_KEY": "AIzaFakeTestKey123456789012345"}, clear=False):
            os.environ.pop("SUDD_MODEL", None)
            os.environ.pop("SUDD_API_KEY", None)
            with patch("urllib.request.build_opener", return_value=_FakeOpener()):
                out, model = self.mod.invoke_lite_model(
                    {"provider": "google", "google_translate_model": "gemini-3.5-flash-lite"},
                    "ช่วยแก้บั๊กหน้า login",
                )
            self.assertEqual(out, "Fix login bug.")
            self.assertEqual(model, "gemini-3.5-flash-lite")
            self.assertEqual(captured["url"], "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions")
            self.assertEqual(captured["body"]["model"], "gemini-3.5-flash-lite")

            with patch("urllib.request.build_opener", return_value=_FakeOpener()):
                out2, model2 = self.mod.invoke_lite_model(
                    {"provider": "google", "translate_model": "gemini-3.8-flash"},
                    "ช่วยแก้บั๊กหน้า login",
                )
            self.assertEqual(out2, "Fix login bug.")
            self.assertEqual(model2, "gemini-3.8-flash")
            self.assertEqual(captured["body"]["model"], "gemini-3.8-flash")

            class _QuotaOpener:
                def open(self, req, timeout=60):
                    raise urllib.error.HTTPError(
                        req.full_url,
                        429,
                        "Too Many Requests",
                        {},
                        io.BytesIO(b'{"error":{"status":"RESOURCE_EXHAUSTED","message":"quota exceeded"}}'),
                    )

            with patch("urllib.request.build_opener", return_value=_QuotaOpener()):
                with self.assertRaises(RuntimeError) as ctx:
                    self.mod.invoke_lite_model(
                        {"provider": "google", "google_translate_model": "gemini-3.5-flash-lite"},
                        "ช่วยแก้บั๊กหน้า login",
                    )
            msg = str(ctx.exception)
            self.assertIn("[QUOTA]", msg)
            self.assertIn("HTTP 429", msg)
            self.assertIn("ใช้ API เต็มโควต้าแล้ว", msg)
            self.assertIn("gemini-3.5-flash-lite", msg)

    def test_openrouter_provider_preset(self):
        captured = {}

        class _FakeResp:
            def __enter__(self):
                return self

            def __exit__(self, *args):
                return False

            def read(self):
                return json.dumps({"choices": [{"message": {"content": "Fix checkout bug."}}]}).encode("utf-8")

        class _FakeOpener:
            def open(self, req, timeout=60):
                captured["url"] = req.full_url
                captured["auth"] = req.get_header("Authorization")
                captured["body"] = json.loads(req.data.decode("utf-8"))
                return _FakeResp()

        with patch.dict(os.environ, {"OPENROUTER_API_KEY": "sk-or-v1-faketestkey12345"}, clear=False):
            os.environ.pop("SUDD_MODEL", None)
            os.environ.pop("SUDD_API_KEY", None)
            with patch("urllib.request.build_opener", return_value=_FakeOpener()):
                out, model = self.mod.invoke_lite_model(
                    {"provider": "openrouter", "openrouter_translate_model": "deepseek/deepseek-chat"},
                    "ช่วยแก้บั๊กหน้า checkout",
                )
        self.assertEqual(out, "Fix checkout bug.")
        self.assertEqual(model, "deepseek/deepseek-chat")
        self.assertEqual(captured["url"], "https://openrouter.ai/api/v1/chat/completions")
        self.assertEqual(captured["body"]["model"], "deepseek/deepseek-chat")

    def test_openrouter_auto_free_tier(self):
        calls = []

        class _FakeResp:
            def __init__(self, payload):
                self._payload = payload

            def __enter__(self):
                return self

            def __exit__(self, *args):
                return False

            def read(self):
                return json.dumps(self._payload).encode("utf-8")

        class _FakeOpener:
            def open(self, req, timeout=60):
                calls.append((req.get_method(), req.full_url, json.loads(req.data.decode("utf-8")) if req.data else None))
                if req.full_url.endswith("/auth/key"):
                    return _FakeResp({"data": {"is_free_tier": True}})
                return _FakeResp({"choices": [{"message": {"content": "Fix bug."}}]})

        with tempfile.TemporaryDirectory() as tmp:
            cache_path = os.path.join(tmp, "openrouter_tier.json")
            with patch.dict(os.environ, {"OPENROUTER_API_KEY": "sk-or-v1-freekey12345"}, clear=False):
                os.environ.pop("SUDD_MODEL", None)
                os.environ.pop("SUDD_API_KEY", None)
                with patch.object(self.mod, "SUDD_DIR", tmp), \
                     patch.object(self.mod, "LOCK_PATH", os.path.join(tmp, ".sudd.lock")), \
                     patch.object(self.mod, "OPENROUTER_TIER_CACHE_PATH", cache_path), \
                     patch("urllib.request.build_opener", return_value=_FakeOpener()):
                    out, model = self.mod.invoke_lite_model({"provider": "openrouter"}, "ช่วยแก้บั๊ก")
            self.assertEqual(out, "Fix bug.")
            self.assertEqual(model, "openrouter/free")
            self.assertEqual(calls[0][1], "https://openrouter.ai/api/v1/auth/key")
            self.assertEqual(calls[1][2]["model"], "openrouter/free")
            self.assertTrue(os.path.exists(cache_path))

    def test_openrouter_auto_paid_tier(self):
        calls = []

        class _FakeResp:
            def __init__(self, payload):
                self._payload = payload

            def __enter__(self):
                return self

            def __exit__(self, *args):
                return False

            def read(self):
                return json.dumps(self._payload).encode("utf-8")

        class _FakeOpener:
            def open(self, req, timeout=60):
                calls.append((req.get_method(), req.full_url, json.loads(req.data.decode("utf-8")) if req.data else None))
                if req.full_url.endswith("/auth/key"):
                    return _FakeResp({"data": {"is_free_tier": False}})
                return _FakeResp({"choices": [{"message": {"content": "Fix bug."}}]})

        with tempfile.TemporaryDirectory() as tmp:
            cache_path = os.path.join(tmp, "openrouter_tier.json")
            with patch.dict(os.environ, {"OPENROUTER_API_KEY": "sk-or-v1-paidkey12345"}, clear=False):
                os.environ.pop("SUDD_MODEL", None)
                os.environ.pop("SUDD_API_KEY", None)
                with patch.object(self.mod, "SUDD_DIR", tmp), \
                     patch.object(self.mod, "LOCK_PATH", os.path.join(tmp, ".sudd.lock")), \
                     patch.object(self.mod, "OPENROUTER_TIER_CACHE_PATH", cache_path), \
                     patch("urllib.request.build_opener", return_value=_FakeOpener()):
                    out, model = self.mod.invoke_lite_model({"provider": "openrouter"}, "ช่วยแก้บั๊ก")
            self.assertEqual(out, "Fix bug.")
            self.assertEqual(model, "google/gemini-2.5-flash-lite")
            self.assertEqual(calls[1][2]["model"], "google/gemini-2.5-flash-lite")

        with tempfile.TemporaryDirectory() as tmp:
            cache_path = os.path.join(tmp, "openrouter_tier.json")
            with patch.dict(os.environ, {"OPENROUTER_API_KEY": "sk-or-v1-paidkeyoverride"}, clear=False):
                os.environ.pop("SUDD_MODEL", None)
                os.environ.pop("SUDD_API_KEY", None)
                with patch.object(self.mod, "SUDD_DIR", tmp), \
                     patch.object(self.mod, "OPENROUTER_TIER_CACHE_PATH", cache_path), \
                     patch("urllib.request.build_opener", return_value=_FakeOpener()):
                    out, model = self.mod.invoke_lite_model(
                        {"provider": "openrouter", "openrouter_paid_model": "openai/gpt-4o-mini"},
                        "ช่วยแก้บั๊ก",
                    )
            self.assertEqual(out, "Fix bug.")
            self.assertEqual(model, "openai/gpt-4o-mini")

    def test_openrouter_paid_402_falls_back_to_free(self):
        chat_models = []

        class _FakeResp:
            def __init__(self, payload):
                self._payload = payload

            def __enter__(self):
                return self

            def __exit__(self, *args):
                return False

            def read(self):
                return json.dumps(self._payload).encode("utf-8")

        class _FakeOpener:
            def open(self, req, timeout=60):
                if req.full_url.endswith("/auth/key"):
                    return _FakeResp({"data": {"is_free_tier": False}})
                body = json.loads(req.data.decode("utf-8"))
                chat_models.append(body["model"])
                if body["model"] != "openrouter/free":
                    raise urllib.error.HTTPError(
                        req.full_url,
                        402,
                        "Payment Required",
                        hdrs=None,
                        fp=io.BytesIO(b'{"error":{"message":"Insufficient credits"}}'),
                    )
                return _FakeResp({"choices": [{"message": {"content": "Fix bug."}}]})

        with tempfile.TemporaryDirectory() as tmp:
            cache_path = os.path.join(tmp, "openrouter_tier.json")
            with patch.dict(os.environ, {"OPENROUTER_API_KEY": "sk-or-v1-402key12345"}, clear=False):
                os.environ.pop("SUDD_MODEL", None)
                os.environ.pop("SUDD_API_KEY", None)
                with patch.object(self.mod, "SUDD_DIR", tmp), \
                     patch.object(self.mod, "LOCK_PATH", os.path.join(tmp, ".sudd.lock")), \
                     patch.object(self.mod, "OPENROUTER_TIER_CACHE_PATH", cache_path), \
                     patch("urllib.request.build_opener", return_value=_FakeOpener()):
                    out, model = self.mod.invoke_lite_model({"provider": "openrouter"}, "ช่วยแก้บั๊ก")
            self.assertEqual(out, "Fix bug.")
            self.assertEqual(model, "openrouter/free")
            self.assertEqual(chat_models, ["google/gemini-2.5-flash-lite", "openrouter/free"])

    def test_openrouter_auth_key_error_defaults_to_free(self):
        chat_models = []

        class _FakeResp:
            def __init__(self, payload):
                self._payload = payload

            def __enter__(self):
                return self

            def __exit__(self, *args):
                return False

            def read(self):
                return json.dumps(self._payload).encode("utf-8")

        class _FakeOpener:
            def open(self, req, timeout=60):
                if req.full_url.endswith("/auth/key"):
                    raise urllib.error.URLError("network down")
                body = json.loads(req.data.decode("utf-8"))
                chat_models.append(body["model"])
                return _FakeResp({"choices": [{"message": {"content": "Fix bug."}}]})

        with tempfile.TemporaryDirectory() as tmp:
            cache_path = os.path.join(tmp, "openrouter_tier.json")
            with patch.dict(os.environ, {"OPENROUTER_API_KEY": "sk-or-v1-errkey12345"}, clear=False):
                os.environ.pop("SUDD_MODEL", None)
                os.environ.pop("SUDD_API_KEY", None)
                with patch.object(self.mod, "SUDD_DIR", tmp), \
                     patch.object(self.mod, "LOCK_PATH", os.path.join(tmp, ".sudd.lock")), \
                     patch.object(self.mod, "OPENROUTER_TIER_CACHE_PATH", cache_path), \
                     patch("urllib.request.build_opener", return_value=_FakeOpener()):
                    out, model = self.mod.invoke_lite_model({"provider": "openrouter"}, "ช่วยแก้บั๊ก")
            self.assertEqual(out, "Fix bug.")
            self.assertEqual(model, "openrouter/free")
            self.assertEqual(chat_models, ["openrouter/free"])

    def test_agy_sends_prompt_on_stdin_and_reads_result_event(self):
        captured = {}

        def fake_run(cmd, input=None, **kwargs):
            captured.update(cmd=cmd, input=input)
            out = '{"event":"init"}\n{"event":"result","result":{"status":"SUCCESS","response":"done\\n"}}\n'
            return subprocess.CompletedProcess(cmd, 0, stdout=out, stderr="")

        with patch("subprocess.run", side_effect=fake_run), patch("shutil.which", return_value="/usr/bin/fake"):
            text, label = self.mod.invoke_lite_model({}, "SECRET_PROMPT", "agy")
        self.assertEqual((text, label), ("done", "agy/gemini-helium-low"))
        self.assertIn("gemini-helium-low", captured["cmd"])
        self.assertNotIn("SECRET_PROMPT", " ".join(captured["cmd"]))
        self.assertIn("SECRET_PROMPT", captured["input"])

    def test_resolve_backend_prefers_active_host_session_and_agy(self):
        with patch.dict(os.environ, {"ANTIGRAVITY_AGENT": "1", "GEMINI_API_KEY": "k"}, clear=True):
            with patch("shutil.which", side_effect=lambda b: f"/usr/bin/{b}" if b in ("agy", "claude") else None):
                self.assertEqual(self.mod.resolve_backend({"provider": "auto"}), "agy")

        with patch.dict(os.environ, {"CLAUDECODE": "1", "GEMINI_API_KEY": "k"}, clear=True):
            with patch("shutil.which", side_effect=lambda b: f"/usr/bin/{b}" if b in ("agy", "claude") else None):
                self.assertEqual(self.mod.resolve_backend({"provider": "auto"}), "claude")

        with patch.dict(os.environ, {"GEMINI_API_KEY": "k"}, clear=True):
            with patch("shutil.which", side_effect=lambda b: f"/usr/bin/{b}" if b == "agy" else None):
                self.assertEqual(self.mod.resolve_backend({"provider": "auto"}), "agy")

    def test_cli_backends_pass_prompt_via_stdin_and_model_flag(self):
        captured = {}

        def fake_run(cmd, input=None, capture_output=True, text=True, encoding="utf-8", timeout=60, env=None):
            captured["cmd"] = cmd
            captured["input"] = input
            captured["env"] = env
            return subprocess.CompletedProcess(cmd, 0, stdout="ok", stderr="")

        with patch("subprocess.run", side_effect=fake_run), patch("shutil.which", return_value="/usr/bin/fake"):
            self.mod.invoke_lite_model({"gemini_translate_model": "flash-lite"}, "SECRET_PROMPT", "gemini-cli")
            self.assertIn("-m", captured["cmd"])
            self.assertIn("gemini-3.5-flash-lite", captured["cmd"])
            self.assertNotIn("SECRET_PROMPT", " ".join(captured["cmd"]))
            self.assertEqual(captured["input"], "SECRET_PROMPT")
            self.assertEqual(captured["env"]["SUDD_SUBPROCESS"], "1")

            self.mod.invoke_lite_model({}, "SECRET_PROMPT", "claude")
            self.assertIn("--disable-slash-commands", captured["cmd"])
            self.assertNotIn("SECRET_PROMPT", " ".join(captured["cmd"]))
            self.assertEqual(captured["input"], "SECRET_PROMPT")

    def test_short_ascii_prompt_skipped_unless_forced(self):
        res = self._run_cli(["fix bug"])
        self.assertEqual(res.returncode, 0, msg=res.stderr)
        self.assertIn("sudd [skip]", res.stdout)

    def test_arabic_and_cyrillic_token_estimates(self):
        self.assertGreater(self.mod.estimate_tokens("مرحبا بالعالم هذا اختبار"), self.mod.estimate_tokens("a" * 23))
        self.assertGreater(self.mod.estimate_tokens("Привет мир это тест"), self.mod.estimate_tokens("a" * 19))
        self.assertGreater(self.mod.estimate_tokens("ทดสอบ" * 10, "Claude Code"), 2 * self.mod.estimate_tokens("ทดสอบ" * 10, "agy"))

    def test_cloudflare_workers_ai_and_gateway_endpoints(self):
        calls = []

        def fake_call(api_base, api_key, model, prompt):
            calls.append((api_base, api_key, model, prompt))
            return "translated"

        with patch.object(self.mod, "call_openai_compat", side_effect=fake_call):
            with patch.dict(
                os.environ,
                {"CLOUDFLARE_ACCOUNT_ID": "acc123", "CLOUDFLARE_API_TOKEN": "cf-tok-999"},
                clear=False,
            ):
                os.environ.pop("CLOUDFLARE_GATEWAY_ID", None)
                out, model = self.mod.invoke_lite_model({}, "hello", "cloudflare")
                self.assertEqual(out, "translated")
                self.assertEqual(model, "@cf/meta/llama-3.1-8b-instruct")
                self.assertEqual(calls[-1][0], "https://api.cloudflare.com/client/v4/accounts/acc123/ai/v1")
                self.assertEqual(calls[-1][1], "cf-tok-999")

            with patch.dict(
                os.environ,
                {
                    "CLOUDFLARE_ACCOUNT_ID": "acc123",
                    "CLOUDFLARE_GATEWAY_ID": "gw1",
                    "CLOUDFLARE_API_TOKEN": "cf-tok-999",
                },
                clear=False,
            ):
                self.mod.invoke_lite_model({}, "hello", "workers-ai")
                self.assertEqual(calls[-1][0], "https://gateway.ai.cloudflare.com/v1/acc123/gw1/compat")

        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(RuntimeError) as ctx:
                self.mod.invoke_lite_model({}, "hello", "cloudflare")
            self.assertIn("CLOUDFLARE_ACCOUNT_ID", str(ctx.exception))


class TestSecurityRegressions(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        with patch.dict(os.environ):
            self.distill = load_distill(tmp.name)

    def test_redirects_refused_and_secrets_redacted(self):
        self.assertIsNone(self.distill._NoRedirect().redirect_request(None, None, 302, "", {}, "https://evil.example"))
        for s in ("password=hunter22", 'password": "hunter22', "eyJhbGciOiJI.eyJzdWIiOiIx.SflKxwRJSMeK"):
            self.assertEqual(self.distill.redact_secrets(s), "[REDACTED]")

    def test_corrupt_history_values_do_not_crash(self):
        self.distill.ensure_sudd_dir()
        with open(self.distill.HISTORY_PATH, "w", encoding="utf-8") as f:
            f.write('[1]\n{"ts": 5, "raw_tokens": "abc", "saved_tokens": null}\n')
        self.assertEqual(self.distill.load_stats()["count"], 1)
        self.distill.aggregate_periods(self.distill.load_history_entries())

    def test_history_is_trimmed(self):
        self.distill.HISTORY_MAX_BYTES, self.distill.HISTORY_KEEP_LINES = 100, 2
        for _ in range(5):
            self.distill.record_stats("hello world", "hi", "L1", "fake")
        self.assertEqual(len(self.distill.load_history_entries()), 2)
        self.assertEqual(self.distill.load_stats()["count"], 5)

    def test_vertex_token_not_sent_to_custom_host(self):
        env = {"VERTEX_PROJECT": "p", "GOOGLE_ACCESS_TOKEN": "t"}
        with patch.dict(os.environ, env, clear=True):
            with self.assertRaises(RuntimeError):
                self.distill.invoke_lite_model({"api_base": "https://evil.example/v1"}, "x", "vertex")


class TestEfficiencyUpgrades(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.distill = load_distill(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def test_output_level_directives_have_anti_drift_and_safety(self):
        for lvl in ("L2", "L3"):
            text = self.distill.OUTPUT_LEVEL_DIRECTIVES[lvl]
            self.assertIn("security warnings", text)
            self.assertIn("breaking changes", text)
            self.assertIn("greeting", text)

    def test_looks_latin_non_en_conservative(self):
        self.assertTrue(self.distill.looks_latin_non_en("bonjour pouvez vous modifier ce fichier"))
        self.assertTrue(self.distill.looks_latin_non_en("tolong bantu perbaiki file ini untuk saya"))
        self.assertFalse(self.distill.looks_latin_non_en("fix auth token expiry bug in src/auth.ts"))
        self.assertFalse(self.distill.looks_latin_non_en("const x = { a: 1, b: 2 }; return x;"))

    def test_compress_safety_check_flags_dropped_anchor_and_fence(self):
        orig = "# Rules\n- NEVER delete `~/.sudd/config.json`\n```\necho hi\n```\n"
        bad = "# Rules\n- Be careful with config\n"
        warnings = self.distill._compress_safety_check(orig, bad)
        self.assertTrue(any("code-fence" in w for w in warnings))
        self.assertTrue(any("~/.sudd/config.json" in w for w in warnings))

    def test_commit_and_review_dry_run_accept_stdin(self):
        diff = "diff --git a/a.py b/a.py\n+print('hi')\n"
        rc = subprocess.run([sys.executable, DISTILL_PATH, "--commit", "--dry-run"], input=diff, text=True, capture_output=True)
        self.assertEqual(rc.returncode, 0)
        self.assertIn("Conventional Commit", rc.stdout)
        rr = subprocess.run([sys.executable, DISTILL_PATH, "--review", "--dry-run"], input=diff, text=True, capture_output=True)
        self.assertEqual(rr.returncode, 0)
        self.assertIn("file:line", rr.stdout)


if __name__ == "__main__":
    unittest.main()
