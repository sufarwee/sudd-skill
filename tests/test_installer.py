# Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
"""Integration tests for both Python (install.py) and Node (bin/install.js) installers."""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY_INSTALLER = os.path.join(REPO_ROOT, "src", "sudd_skill", "install.py")
JS_INSTALLER = os.path.join(REPO_ROOT, "bin", "install.js")
NODE_BIN = shutil.which("node") or "node"


class InstallerTests(unittest.TestCase):
    def setUp(self):
        self.tmp_home = tempfile.TemporaryDirectory()
        self.home = self.tmp_home.name

    def tearDown(self):
        self.tmp_home.cleanup()

    def _run(self, runner_cmd, args):
        env = dict(os.environ, HOME=self.home, USERPROFILE=self.home, PATH="/usr/bin:/bin")
        return subprocess.run(
            [*runner_cmd, *args],
            capture_output=True,
            text=True,
            env=env,
            stdin=subprocess.DEVNULL,
        )

    def _runners(self):
        return (
            ("py", [sys.executable, PY_INSTALLER]),
            ("js", [NODE_BIN, JS_INSTALLER]),
        )

    def test_repo_json_files_are_valid(self):
        import json

        for rel in ("package.json", os.path.join("skills", "sudd", "config.json"), os.path.join("skills", "sudd", "targets.json")):
            full = os.path.join(REPO_ROOT, rel)
            with open(full, "r", encoding="utf-8") as f:
                data = json.load(f)
            self.assertIsInstance(data, dict, msg=f"{rel} must be a JSON object")

    def test_install_skips_aider_warp_and_internal_files_and_cleans_gemini_conflicts(self):
        for name, cmd in self._runners():
            with tempfile.TemporaryDirectory() as h:
                self.home = h
                stale_skill = os.path.join(h, ".gemini", "skills", "pdistill")
                stale_cmd = os.path.join(h, ".gemini", "commands", "pdistill.toml")
                os.makedirs(stale_skill, exist_ok=True)
                os.makedirs(os.path.dirname(stale_cmd), exist_ok=True)
                open(os.path.join(stale_skill, "SKILL.md"), "w").close()
                open(stale_cmd, "w").close()

                res = self._run(cmd, ["--yes"])
                self.assertEqual(res.returncode, 0, msg=f"{name}: {res.stderr}")
                self.assertFalse(os.path.exists(os.path.join(h, ".aider")))
                self.assertFalse(os.path.exists(os.path.join(h, ".warp")))
                self.assertFalse(os.path.exists(stale_skill))
                self.assertFalse(os.path.exists(stale_cmd))
                self.assertTrue(os.path.isfile(os.path.join(h, ".agents", "skills", "sudd", "SKILL.md")))
                self.assertFalse(os.path.exists(os.path.join(h, ".claude", "skills", "sudd", "targets.json")))
                self.assertFalse(os.path.exists(os.path.join(h, ".claude", "skills", "sudd", "config.json")))

                doc = self._run(cmd, ["--doctor"])
                self.assertEqual(doc.returncode, 0, msg=f"{name} doctor:\n{doc.stdout}\n{doc.stderr}")

    def test_rule_upsert_upgrades_legacy_block_preserving_user_notes(self):
        for name, cmd in self._runners():
            with tempfile.TemporaryDirectory() as h:
                self.home = h
                claude_md = os.path.join(h, ".claude", "CLAUDE.md")
                os.makedirs(os.path.dirname(claude_md), exist_ok=True)
                with open(claude_md, "w", encoding="utf-8") as f:
                    f.write(
                        "# My Custom Top Note\n\n"
                        "<!-- PDISTILL_AUTO_RULE -->\n"
                        "## pdistill Auto-Compression & Translation Rule\n"
                        "- Old stale line\n"
                        "- Constraints: Do not run git commands.\n\n"
                        "## My Custom Bottom Section\nKeep this intact.\n"
                    )
                res = self._run(cmd, ["--yes", "--only=claude"])
                self.assertEqual(res.returncode, 0, msg=f"{name}: {res.stderr}")
                with open(claude_md, "r", encoding="utf-8") as f:
                    content = f.read()
                self.assertNotIn("Old stale line", content)
                self.assertIn("<!-- /SUDD_AUTO_RULE -->", content)
                self.assertNotIn("PDISTILL_AUTO_RULE", content)
                self.assertIn("# My Custom Top Note", content)
                self.assertIn("## My Custom Bottom Section", content)
                self.assertEqual(content.count("<!-- SUDD_AUTO_RULE -->"), 1)

    def test_uninstall_removes_skills_and_rules_preserving_user_content_and_config(self):
        for name, cmd in self._runners():
            with tempfile.TemporaryDirectory() as h:
                self.home = h
                claude_md = os.path.join(h, ".claude", "CLAUDE.md")
                os.makedirs(os.path.dirname(claude_md), exist_ok=True)
                with open(claude_md, "w", encoding="utf-8") as f:
                    f.write("# User Rules\nStay safe.\n")

                self.assertEqual(self._run(cmd, ["--yes", "--only=claude,opencode"]).returncode, 0)
                added = [os.path.join(h, ".claude", *p) for p in (("agents", "suddsummon-haiku.md"), ("agents", "suddsummon-opus.md"), ("agents", "suddsummon-sonnet.md"), ("skills", "orchestvee", "SKILL.md"))]
                own_agent = os.path.join(h, ".claude", "agents", "mine.md")
                self.assertTrue(all(os.path.isfile(p) for p in added), msg=name)
                with open(own_agent, "w", encoding="utf-8") as f:
                    f.write("mine")
                self.assertEqual(self._run(cmd, ["--uninstall", "--only=claude,opencode"]).returncode, 0)
                self.assertFalse(any(os.path.exists(p) for p in added) or os.path.exists(os.path.dirname(added[-1])), msg=name)
                self.assertTrue(os.path.isfile(own_agent), msg=name)

                self.assertFalse(os.path.exists(os.path.join(h, ".claude", "skills", "sudd")))
                self.assertFalse(os.path.exists(os.path.join(h, ".config", "opencode", "commands", "sudd.md")))
                with open(claude_md, "r", encoding="utf-8") as f:
                    remaining = f.read()
                self.assertIn("# User Rules", remaining)
                self.assertNotIn("SUDD_AUTO_RULE", remaining)
                self.assertNotIn("PDISTILL_AUTO_RULE", remaining)
                # Keeps ~/.sudd without --purge
                self.assertTrue(os.path.exists(os.path.join(h, ".sudd", "config.json")))

                self.assertEqual(self._run(cmd, ["--uninstall", "--purge", "--only=claude"]).returncode, 0)
                self.assertFalse(os.path.exists(os.path.join(h, ".sudd")))

    def test_doctor_flags_stale_gemini_conflict(self):
        for name, cmd in self._runners():
            with tempfile.TemporaryDirectory() as h:
                self.home = h
                self.assertEqual(self._run(cmd, ["--yes", "--only=gemini"]).returncode, 0)
                os.makedirs(os.path.join(h, ".gemini", "skills", "pdistill"), exist_ok=True)
                doc = self._run(cmd, ["--doctor"])
                self.assertNotEqual(doc.returncode, 0, msg=f"{name} should detect conflict")
                self.assertIn("[CONFLICT]", doc.stdout)

    def test_installed_only_avoids_creating_uninstalled_tool_dirs(self):
        for name, cmd in self._runners():
            with tempfile.TemporaryDirectory() as h:
                self.home = h
                os.makedirs(os.path.join(h, ".claude"), exist_ok=True)
                res = self._run(cmd, ["--yes", "--installed-only"])
                self.assertEqual(res.returncode, 0, msg=f"{name}: {res.stderr}")
                self.assertTrue(os.path.exists(os.path.join(h, ".claude", "skills", "sudd", "SKILL.md")))
                self.assertFalse(os.path.exists(os.path.join(h, ".trae")))
                self.assertFalse(os.path.exists(os.path.join(h, ".glm")))


if __name__ == "__main__":
    unittest.main()
