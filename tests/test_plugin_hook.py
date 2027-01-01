# Sufarwee Dunyamat (SufarweeDeDev) — Full Stack & AI Developer · SEO Specialist — https://github.com/sufarwee — sufarwee@gmail.com
import json
import os
import subprocess
import sys
import tempfile
import unittest

HOOK = os.path.join(os.path.dirname(__file__), "..", "hooks", "auto_rule.py")


def run(config_dir):
    env = dict(os.environ, CLAUDE_CONFIG_DIR=config_dir)
    return subprocess.run([sys.executable, HOOK], env=env, capture_output=True, check=True).stdout.decode("utf-8")


class PluginHookTest(unittest.TestCase):
    def test_prints_rule_only_when_not_already_installed(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertIn("sudd Auto-Distill Rule", run(d))
            with open(os.path.join(d, "CLAUDE.md"), "w", encoding="utf-8") as f:
                f.write("<!-- SUDD_AUTO_RULE -->\n")
            self.assertEqual(run(d), "")


PROMPT_HOOK = os.path.join(os.path.dirname(__file__), "..", "skills", "sudd", "scripts", "prompt_hook.py")


class PromptHookTest(unittest.TestCase):
    def test_skips_english_raw_and_recursion_without_calling_the_model(self):
        for payload, env in (
            ('{"prompt": "raw: สวัสดี"}', {}),
            ('{"prompt": "สวัสดี"}', {"SUDD_SUBPROCESS": "1"}),
            ("not json", {}),
        ):
            r = subprocess.run([sys.executable, PROMPT_HOOK], input=payload.encode(), env=dict(os.environ, **env), capture_output=True)
            self.assertEqual((r.returncode, r.stdout), (0, b""), payload)
        with tempfile.TemporaryDirectory() as home:  # not the developer's own ~/.sudd/config.json
            env = dict(os.environ, HOME=home)
            env.pop("SUDD_SUBPROCESS", None)
            for text in ("fix the bug", "fix the \u201clogin\u201d bug \U0001f41b"):  # curly quotes and emoji are still English
                r_en = subprocess.run([sys.executable, PROMPT_HOOK], input=json.dumps({"prompt": text}).encode(), env=env, capture_output=True)
                self.assertEqual(r_en.returncode, 0)
                self.assertIn(b"sudd output rule (L1)", r_en.stdout)


def always_copy(home):
    """Add the English copy to every prompt: these tests use prompts shorter than the default limit."""
    os.makedirs(os.path.join(home, ".sudd"), exist_ok=True)
    with open(os.path.join(home, ".sudd", "config.json"), "w") as f:
        json.dump({"min_chars": 0}, f)


class ShortPromptTest(unittest.TestCase):
    """The CLI sends the original anyway, so a short prompt gets the reply rule only: no English copy, no small-model call."""

    def test_english_copy_only_for_long_prompts(self):
        with tempfile.TemporaryDirectory() as home:
            os.makedirs(os.path.join(home, "bin"))
            with open(os.path.join(home, "bin", "claude"), "w") as f:
                f.write("#!/bin/sh\ntouch \"$HOME/called\"\necho Fix the login bug.\n")
            os.chmod(os.path.join(home, "bin", "claude"), 0o755)
            env = dict(os.environ, HOME=home, SUDD_PROVIDER="claude", PATH=os.path.join(home, "bin") + os.pathsep + os.environ["PATH"])
            for k in ("SUDD_SUBPROCESS", "SUDD_SWARM_WORKER", "SUDD_PROXY"):
                env.pop(k, None)
            for text, long in (("ช่วยแก้บั๊ก login", False), ("ช่วยแก้บั๊ก login " * 20, True)):
                r = subprocess.run([sys.executable, PROMPT_HOOK], input=json.dumps({"prompt": text}).encode(), env=env, capture_output=True)
                ctx = json.loads(r.stdout)["hookSpecificOutput"]["additionalContext"]
                self.assertEqual("Fix the login bug." in ctx, long)
                self.assertEqual(os.path.exists(os.path.join(home, "called")), long)
                self.assertNotIn("git", ctx)  # never add a ban the user did not write
                self.assertIn("No greeting", ctx)


class OrchestratorTest(unittest.TestCase):
    """Subagents, reports coming back from them, and workers started by an orchestrator."""

    def hook(self, payload, env=None, fake="echo Fix the login bug."):
        with tempfile.TemporaryDirectory() as home:
            os.makedirs(os.path.join(home, "bin"))
            always_copy(home)
            with open(os.path.join(home, "bin", "claude"), "w") as f:
                f.write("#!/bin/sh\n" + fake + "\n")
            os.chmod(os.path.join(home, "bin", "claude"), 0o755)
            e = dict(os.environ, HOME=home, SUDD_PROVIDER="claude", PATH=os.path.join(home, "bin") + os.pathsep + os.environ["PATH"])
            for k in ("SUDD_SUBPROCESS", "SUDD_SWARM_WORKER"):
                e.pop(k, None)
            e.update(env or {})
            r = subprocess.run([sys.executable, PROMPT_HOOK], input=json.dumps(dict({"cwd": home}, **payload)).encode(), env=e, capture_output=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            return json.loads(r.stdout) if r.stdout.strip() else None

    def test_subagent_start_gets_the_short_rule_without_a_model_call(self):
        start = {"hook_event_name": "SubagentStart", "agent_id": "a1", "agent_type": "Explore"}
        out = self.hook(start, fake="exit 1")["hookSpecificOutput"]
        self.assertEqual(out["hookEventName"], "SubagentStart")
        self.assertIn("Do not run sudd", out["additionalContext"])
        self.assertIsNone(self.hook(start, {"SUDD_SUBPROCESS": "1"}))

    def test_reports_from_agents_are_never_distilled_or_blocked(self):
        for tag in ("agent-message from=\"a1\"", "task-notification", "teammate-message teammate_id=\"x\"", "cross-session-message from=\"y\""):
            self.assertIsNone(self.hook({"prompt": f"<{tag}>\nแก้แล้ว 3 ไฟล์ in folder src"}), tag)

    def test_orchestvee_brief_is_never_run_as_a_chore(self):
        for text in ("/orchestvee แก้บั๊ก login ในโฟลเดอร์ src", "@suddsummon-opus ตรวจ login ในโฟลเดอร์ src", "@agent-suddsummon-sonnet แก้ login ในโฟลเดอร์ src"):
            self.assertNotIn("decision", self.hook({"prompt": text}) or {}, text)

    def test_worker_brief_is_never_run_as_a_chore(self):
        worker = {"SUDD_SWARM_WORKER": "1"}
        self.assertIsNone(self.hook({"prompt": "Fix the bug in folder src"}, worker))
        for text in ("แก้บั๊ก login ในโฟลเดอร์ src", "push เลย", "/sudd commit แก้บั๊ก"):
            out = self.hook({"prompt": text}, worker)
            self.assertNotIn("decision", out, text)
            self.assertIn("Fix the login bug.", out["hookSpecificOutput"]["additionalContext"])


class AgyHookTest(unittest.TestCase):
    """agy PreInvocation: strict schema, and only the call right after a typed prompt may act."""

    def run_agy(self, prompt, invocation=0, last="USER_INPUT", fake="exit 1", root="c1"):
        with tempfile.TemporaryDirectory() as home:
            os.makedirs(os.path.join(home, "bin"))
            always_copy(home)
            with open(os.path.join(home, "bin", "claude"), "w") as f:
                f.write("#!/bin/sh\n" + fake + "\n")
            os.chmod(os.path.join(home, "bin", "claude"), 0o755)
            open(os.path.join(home, "README.txt"), "w").close()
            log = os.path.join(home, "t.jsonl")
            with open(log, "w") as f:
                f.write(json.dumps({"type": last}) + "\n")
            env = dict(os.environ, HOME=home, SUDD_PROVIDER="claude", PATH=os.path.join(home, "bin") + os.pathsep + os.environ["PATH"])
            env.pop("SUDD_SUBPROCESS", None)
            data = {"hookEventName": "PreInvocation", "invocationNum": invocation, "lastUserInput": prompt, "cwd": home, "transcriptPath": log,
                    "conversationId": "c1", "rootConversationId": root}
            r = subprocess.run([sys.executable, PROMPT_HOOK], input=json.dumps(data).encode(), env=env, capture_output=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            return json.loads(r.stdout)

    def test_chore_stops_before_the_model_and_is_hidden_from_it(self):
        out = self.run_agy("หาไฟล์ README ในโฟลเดอร์")
        self.assertEqual(out["terminationBehavior"], "terminate")
        self.assertEqual(list(out["injectSteps"][0]), ["errorMessage"])  # shown to the user, never sent to the model
        self.assertIn("README.txt", out["injectSteps"][0]["errorMessage"]["userMessage"])
        self.assertIn("already done", out["injectSteps"][1]["systemMessage"]["systemMessage"])  # or the next turn repeats it

    def test_subagent_brief_is_left_alone(self):
        self.assertEqual(self.run_agy("หาไฟล์ README ในโฟลเดอร์", root="parent"), {})

    def test_follow_up_calls_and_wakeups_do_nothing(self):
        self.assertEqual(self.run_agy("หาไฟล์ README ในโฟลเดอร์", invocation=1), {})
        self.assertEqual(self.run_agy("หาไฟล์ README ในโฟลเดอร์", last="PLANNER_RESPONSE"), {})
        self.assertEqual(self.run_agy("raw: สวัสดี"), {})

    def test_normal_prompt_injects_context_with_only_known_keys(self):
        out = self.run_agy("ช่วยแก้บั๊กหน้า login ให้หน่อยครับ", fake="echo Fix the login bug.")
        self.assertEqual(set(out), {"injectSteps", "terminationBehavior"})
        self.assertEqual(out["terminationBehavior"], "")
        text = out["injectSteps"][0]["systemMessage"]["systemMessage"]
        self.assertIn("Fix the login bug.", text)
        self.assertEqual(text.count("Constraints:"), 1)
        self.assertNotIn("⚡", text)  # numbers go to the user, not to the model


class WordTriggerTest(unittest.TestCase):
    def hook(self, prompt, fake_claude_body):
        with tempfile.TemporaryDirectory() as home:
            os.makedirs(os.path.join(home, "bin"))
            fake = os.path.join(home, "bin", "claude")
            with open(fake, "w") as f:
                f.write("#!/bin/sh\n" + fake_claude_body + "\n")
            os.chmod(fake, 0o755)
            env = dict(os.environ, HOME=home, PATH=os.path.join(home, "bin") + os.pathsep + os.environ["PATH"])
            env.pop("SUDD_SUBPROCESS", None)
            env.pop("SUDD_PROVIDER", None)
            env.pop("ANTIGRAVITY_AGENT", None)
            payload = '{"prompt": %s, "cwd": "%s"}' % (__import__("json").dumps(prompt), home)
            return subprocess.run([sys.executable, PROMPT_HOOK], input=payload.encode(), env=env, capture_output=True)

    def test_pasted_or_long_text_is_never_run_as_a_chore(self):
        # 2027-01-01: a pasted install guide with "ในโฟลเดอร์" and "zip" zipped the project and blocked the prompt
        for prompt in ("เพิ่มในเว็บ\n<pasted_content id=\"1\">\nโหลด zip แล้วเก็บไว้ในโฟลเดอร์ถาวร\n</pasted_content>", "zip in folder " + "x" * 200):
            r = self.hook(prompt, "echo lite")
            self.assertNotIn(b'"block"', r.stdout, prompt)
        self.assertIn(b"Zipped", self.hook("zip in folder", "echo lite").stdout)

    def test_jobs_that_change_files_go_to_the_main_model(self):
        for prompt in ("จัดไฟล์ในโฟลเดอร์ย่อย set1 แยกตามนามสกุล", "แก้บั๊ก login ในโฟลเดอร์ src", "sort the images in folder shots"):
            r = self.hook(prompt, "echo I can only look")
            self.assertNotIn(b"I can only look", r.stdout, prompt)
            self.assertNotIn(b'"block"', r.stdout, prompt)

    def test_trigger_blocks_and_shows_lite_reply(self):
        for prompt in ("ในโฟลเดอร์นี้มีไฟล์ README ไหม", "Is README in folder here?"):
            r = self.hook(prompt, "echo found")
            out = __import__("json").loads(r.stdout)
            self.assertEqual(out["decision"], "block", prompt)
            self.assertIn("found", out["reason"])

    def test_raw_prefix_and_lite_failure_do_not_block(self):
        import json
        self.assertEqual(self.hook("raw: in folder", "echo found").stdout, b"")
        r = self.hook("is it in folder here?", "exit 1")
        if r.stdout:
            self.assertNotEqual(json.loads(r.stdout).get("decision"), "block")


class ShowDistilledTest(unittest.TestCase):
    def hook(self, show):
        import json
        with tempfile.TemporaryDirectory() as home:
            os.makedirs(os.path.join(home, "bin"))
            os.makedirs(os.path.join(home, ".sudd"))
            with open(os.path.join(home, "bin", "claude"), "w") as f:
                f.write("#!/bin/sh\necho 'Fix the login bug.'\n")
            os.chmod(os.path.join(home, "bin", "claude"), 0o755)
            with open(os.path.join(home, ".sudd", "config.json"), "w") as f:
                json.dump({"show_distilled": show, "min_chars": 0}, f)
            env = dict(os.environ, HOME=home, PATH=os.path.join(home, "bin") + os.pathsep + os.environ["PATH"])
            env.pop("SUDD_SUBPROCESS", None)
            env.pop("SUDD_PROVIDER", None)
            env.pop("ANTIGRAVITY_AGENT", None)
            r = subprocess.run([sys.executable, PROMPT_HOOK], input=json.dumps({"prompt": "ช่วยแก้บั๊ก login หน่อย"}).encode(), env=env, capture_output=True)
            return json.loads(r.stdout)

    def test_system_message_only_when_show_is_on_and_main_model_never_asked_to_print(self):
        for show in (False, True):
            out = self.hook(show)
            ctx = out["hookSpecificOutput"]["additionalContext"]
            self.assertIn("Fix the login bug.", ctx)
            self.assertIn("do not repeat it", ctx)  # the hook shows it, never the main model
            self.assertEqual("Distilled (EN): Fix the login bug." in out["systemMessage"], show)
            self.assertIn("⚡ sudd", out["systemMessage"])  # no status line in this HOME: the user sees the numbers here
            self.assertNotIn("⚡", ctx)


class LocalChoreTest(unittest.TestCase):
    def test_zero_token_chores(self):
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "skills", "sudd", "scripts"))
        import distill
        words = ["in folder", "ในโฟลเดอร์"]
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "a.py"), "w", encoding="utf-8") as f:
                f.write("class LoginForm:\n    pass  # ส่งฟอร์ม\n")
            self.assertIn("a.py:1", distill.local_chore("find class LoginForm in folder", words, d))
            self.assertIn("a.py:2", distill.local_chore("หาคำว่า ส่งฟอร์ม ในโฟลเดอร์นี้อยู่ไฟล์ไหน", words, d))
            self.assertIn("a.py", distill.local_chore("find file a.py in folder", words, d))
            self.assertIn("Zipped 1 files", distill.local_chore("zip in folder", words, d))
            self.assertIn("Unzipped", distill.local_chore("unzip %s.zip in folder" % os.path.basename(d), words, os.path.dirname(d)))
            self.assertIsNone(distill.local_chore("in folder which image shows a red hat", words, d))

    def test_web_dev_chores(self):
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "skills", "sudd", "scripts"))
        import distill
        words = ["in folder"]
        files = {
            "App.jsx": "import { Navbar } from './Navbar';\nconst go = async () => { await fetch('/api/users'); };\n<Navbar onClick={go} />;\n",
            "Navbar.jsx": "export function Navbar() {\n  // TODO: menu\n  return <div className=\"card btn\" id=\"top\"><img src=\"a.png\"></div>;\n}\n",
            "main.css": ".btn { color: red; }\n#top { margin: 0; }\n",
            "package.json": '{"dependencies":{"axios":"1"}}\n',
        }
        with tempfile.TemporaryDirectory() as d:
            for name, body in files.items():
                with open(os.path.join(d, name), "w", encoding="utf-8") as f:
                    f.write(body)
            cases = {
                "find css class btn in folder": ("main.css:1", "Navbar.jsx:3"),
                "find div class card in folder": ("Navbar.jsx:3",),
                "find id top in folder": ("main.css:2", "Navbar.jsx:3"),
                "find component Navbar in folder": ("Navbar.jsx:1", "App.jsx:3"),
                "find function go in folder": ("App.jsx:2",),
                "find api /api/users in folder": ("App.jsx:2",),
                "who imports Navbar in folder": ("App.jsx:1",),
                "find event Click in folder": ("App.jsx:3",),
                "img without alt in folder": ("Navbar.jsx:3",),
                "find package axios in folder": ("package.json:1",),
                "list todo in folder": ("Navbar.jsx:2",),
                "all .css in folder": ("main.css",),
                "how many files in folder": ("4 files",),
                "list files in folder": ("App.jsx",),
                "files older than 1 days in folder": ("nothing deleted",),
            }
            for prompt, expected in cases.items():
                out = distill.local_chore(prompt, words, d)
                for e in expected:
                    self.assertIn(e, out, prompt)


class SuddScreenTest(unittest.TestCase):
    def test_status_help_and_stats_are_blocked_without_the_model(self):
        import json
        with tempfile.TemporaryDirectory() as home:
            env = dict(os.environ, HOME=home)
            env.pop("SUDD_SUBPROCESS", None)
            for prompt in ("/sudd", "/sudd help all", "/sudd help trigger", "/sudd help", "/sudd command", "/sudd commands", "/sudd stats", "/sudd stats week", "/sudd stats month", "/sudd stats 7", "/sudd stats 14 days", "/sudd tools 30วัน", "/sudd status", "/sudd usage", "/sudd stat", "/sudd status usage", "/sudd tools", "/sudd config"):
                r = subprocess.run([sys.executable, PROMPT_HOOK], input=json.dumps({"prompt": prompt}).encode(), env=env, capture_output=True)
                self.assertEqual(json.loads(r.stdout)["decision"], "block", prompt)
            help_r = subprocess.run([sys.executable, PROMPT_HOOK], input=json.dumps({"prompt": "/sudd help"}).encode(), env=env, capture_output=True)
            cmd_r = subprocess.run([sys.executable, PROMPT_HOOK], input=json.dumps({"prompt": "/sudd command"}).encode(), env=env, capture_output=True)
            self.assertIn("sudd menu", json.loads(help_r.stdout)["reason"])
            self.assertEqual(json.loads(help_r.stdout)["reason"], json.loads(cmd_r.stdout)["reason"])
            for prompt, shown in (("/sudd reset", "/sudd reset all"), ("/sudd reset 14", "Nothing older than 14 days"), ("/sudd reset 7วัน", "Nothing older than 7 days")):
                r = subprocess.run([sys.executable, PROMPT_HOOK], input=json.dumps({"prompt": prompt}).encode(), env=env, capture_output=True)
                out = json.loads(r.stdout)
                self.assertEqual(out["decision"], "block")
                self.assertIn(shown, out["reason"])
            week_r = subprocess.run([sys.executable, PROMPT_HOOK], input=json.dumps({"prompt": "/sudd stats week"}).encode(), env=env, capture_output=True)
            month_r = subprocess.run([sys.executable, PROMPT_HOOK], input=json.dumps({"prompt": "/sudd stats month"}).encode(), env=env, capture_output=True)
            self.assertIn("Period: Weekly", json.loads(week_r.stdout)["reason"])
            self.assertIn("Period: Monthly", json.loads(month_r.stdout)["reason"])
            r = subprocess.run([sys.executable, PROMPT_HOOK], input=b'{"prompt": "/sudd set L2"}', env=env, capture_output=True)
            self.assertEqual(r.stdout, b"")


class EnglishOutputDirectiveTest(unittest.TestCase):
    def test_injects_constant_directive_for_l2_l3_and_respects_toggle(self):
        import json
        from pathlib import Path
        with tempfile.TemporaryDirectory() as home:
            pdir = Path(home) / ".sudd"
            pdir.mkdir()
            env = dict(os.environ, HOME=home)
            env.pop("SUDD_SUBPROCESS", None)
            (pdir / "config.json").write_text(json.dumps({"output_level": "L3", "en_output_directive": True}), encoding="utf-8")
            r = subprocess.run([sys.executable, PROMPT_HOOK], input=json.dumps({"prompt": "Fix the auth bug"}).encode(), env=env, capture_output=True)
            data = json.loads(r.stdout)
            ctx = data["hookSpecificOutput"]["additionalContext"]
            self.assertIn("L3", ctx)
            self.assertIn("security warnings", ctx)

            (pdir / "config.json").write_text(json.dumps({"output_level": "L3", "en_output_directive": False}), encoding="utf-8")
            r2 = subprocess.run([sys.executable, PROMPT_HOOK], input=json.dumps({"prompt": "Fix the auth bug"}).encode(), env=env, capture_output=True)
            self.assertEqual(r2.stdout, b"")

            (pdir / "config.json").write_text(json.dumps({"output_level": "L1", "en_output_directive": True}), encoding="utf-8")
            r3 = subprocess.run([sys.executable, PROMPT_HOOK], input=json.dumps({"prompt": "Fix the auth bug"}).encode(), env=env, capture_output=True)
            data3 = json.loads(r3.stdout)
            ctx3 = data3["hookSpecificOutput"]["additionalContext"]
            self.assertIn("L1", ctx3)
            self.assertIn("security warnings", ctx3)

            (pdir / "config.json").write_text(json.dumps({"output_level": "L0", "en_output_directive": True}), encoding="utf-8")
            r4 = subprocess.run([sys.executable, PROMPT_HOOK], input=json.dumps({"prompt": "Fix the auth bug"}).encode(), env=env, capture_output=True)
            self.assertEqual(r4.stdout, b"")


class QuotaWarningHookTest(unittest.TestCase):
    def test_quota_error_surfaces_system_message_without_blocking(self):
        import json
        import shutil
        from pathlib import Path
        with tempfile.TemporaryDirectory() as tmp:
            fake_dir = Path(tmp) / "skill" / "scripts"
            fake_dir.mkdir(parents=True)
            shutil.copy2(PROMPT_HOOK, fake_dir / "prompt_hook.py")
            (fake_dir / "distill.py").write_text(
                "import sys\nsys.stderr.write(\"[QUOTA] Rate limit / free-tier quota exceeded (HTTP 429) for model 'gemini-3.5-flash-lite'\\n\")\nsys.exit(1)\n",
                encoding="utf-8",
            )
            env = dict(os.environ, HOME=tmp)
            env.pop("SUDD_SUBPROCESS", None)
            r = subprocess.run(
                [sys.executable, str(fake_dir / "prompt_hook.py")],
                input=json.dumps({"prompt": "ช่วยแก้บั๊ก" * 20}).encode(),
                env=env,
                capture_output=True,
            )
            self.assertEqual(r.returncode, 0)
            data = json.loads(r.stdout.decode("utf-8"))
            self.assertNotIn("decision", data)
            self.assertIn("⚠️ sudd:", data["systemMessage"])
            self.assertIn("[QUOTA]", data["systemMessage"])

            # Untagged HTTP 429 on stderr still surfaces a quota warning in Thai
            (fake_dir / "distill.py").write_text(
                "import sys\nsys.stderr.write(\"Upstream HTTP 429 Too Many Requests\\n\")\nsys.exit(1)\n",
                encoding="utf-8",
            )
            r2 = subprocess.run(
                [sys.executable, str(fake_dir / "prompt_hook.py")],
                input=json.dumps({"prompt": "ช่วยแก้บั๊ก" * 20}).encode(),
                env=env,
                capture_output=True,
            )
            self.assertEqual(r2.returncode, 0)
            data2 = json.loads(r2.stdout.decode("utf-8"))
            self.assertNotIn("decision", data2)
            self.assertIn("⚠️ sudd:", data2["systemMessage"])
            self.assertIn("ใช้ API เต็มโควต้าแล้ว", data2["systemMessage"])


if __name__ == "__main__":
    unittest.main()
