# Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
"""Security and swarm concurrency tests for skills/sudd/scripts/distill.py."""
from concurrent.futures import ThreadPoolExecutor
import importlib.util
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
import zipfile
from unittest.mock import patch

DISTILL_PATH = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "skills", "sudd", "scripts", "distill.py")
)


def _load_distill():
    spec = importlib.util.spec_from_file_location("sudd_distill_sec", DISTILL_PATH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class SecurityAndSwarmTests(unittest.TestCase):
    def setUp(self):
        self.mod = _load_distill()

    def test_secret_redaction_covers_google_aq_and_alibaba_dotted_sk(self):
        samples = [
            "key=AQ.FAKE_GOOGLE_KEY_1234567890_ABCDEFGH",
            "sk-ws-H.FAKE123.FAKE456.MEUCIFakeSigValue_987654",
            "sk-or-v1-FAKE_OPENROUTER_KEY_1234567890abcdef",
            "Authorization: Bearer FAKE_BEARER_TOKEN_1234567890abcdef",
        ]
        for s in samples:
            redacted = self.mod.redact_secrets(s)
            self.assertIn("[REDACTED]", redacted, msg=f"Failed to redact: {s}")
            self.assertNotIn("FAKE_GOOGLE_KEY_1234567890", redacted)
            self.assertNotIn("MEUCIFakeSigValue_987654", redacted)
            self.assertNotIn("FAKE_OPENROUTER_KEY_1234567890abcdef", redacted)
            self.assertNotIn("FAKE_BEARER_TOKEN_1234567890abcdef", redacted)

    def test_validate_api_base_blocks_ssrf_and_unsafe_schemes(self):
        bad_urls = [
            "http://example.com/v1",
            "file:///etc/passwd",
            "ftp://example.com/v1",
            "http://169.254.169.254/latest/meta-data",
            "javascript:alert(1)",
        ]
        for url in bad_urls:
            with self.assertRaises(RuntimeError, msg=f"Should block: {url}"):
                self.mod.validate_api_base(url)
        self.assertEqual(self.mod.validate_api_base("https://openrouter.ai/api/v1"), "https://openrouter.ai/api/v1")
        self.assertEqual(self.mod.validate_api_base("http://127.0.0.1:11434/v1"), "http://127.0.0.1:11434/v1")

    def test_custom_host_never_receives_preset_api_key(self):
        with patch.dict(os.environ, {"OPENROUTER_API_KEY": "sk-or-v1-presetfake123456"}, clear=False):
            os.environ.pop("SUDD_API_KEY", None)
            with self.assertRaises(RuntimeError) as ctx:
                self.mod.invoke_lite_model(
                    {"provider": "openrouter", "api_base": "https://evil.example.com/v1"},
                    "hello world",
                )
        self.assertIn("SUDD_API_KEY", str(ctx.exception))

    def test_no_redirect_blocks_auth_forwarding(self):
        handler = self.mod._NoRedirect()
        self.assertIsNone(handler.redirect_request(None, None, 302, "Found", {}, "https://evil.example.com"))

    def test_unzip_blocks_path_traversal_symlinks_and_zip_bomb(self):
        with tempfile.TemporaryDirectory() as tmp:
            # 1. Outer src path traversal
            m_outer = re.match(r"^(?P<z>.+)$", "../outside.zip")
            self.assertIn("Blocked", self.mod._unzip(m_outer, "", tmp))

            # 2. Traversal entry inside zip
            bad_zip = os.path.join(tmp, "bad.zip")
            with zipfile.ZipFile(bad_zip, "w") as z:
                z.writestr("../escape.txt", "evil")
            m = re.match(r"^(?P<z>.+)$", "bad.zip")
            res = self.mod._unzip(m, "", tmp)
            self.assertIn("Blocked unsafe path traversal", res)

            # 3. Symlink entry inside zip
            sym_zip = os.path.join(tmp, "sym.zip")
            with zipfile.ZipFile(sym_zip, "w") as z:
                zi = zipfile.ZipInfo("link")
                zi.create_system = 3
                zi.external_attr = (0o120777 << 16)
                z.writestr(zi, "/etc/passwd")
            m = re.match(r"^(?P<z>.+)$", "sym.zip")
            res = self.mod._unzip(m, "", tmp)
            self.assertIn("Blocked unsafe symlink", res)

            # 4. File count limit (zip bomb guard)
            with patch.object(self.mod, "MAX_UNZIP_FILES", 2):
                many_zip = os.path.join(tmp, "many.zip")
                with zipfile.ZipFile(many_zip, "w") as z:
                    for i in range(4):
                        z.writestr(f"f{i}.txt", "x")
                m = re.match(r"^(?P<z>.+)$", "many.zip")
                res = self.mod._unzip(m, "", tmp)
                self.assertIn("too many entries", res)

            # 5. Valid zip still extracts cleanly
            ok_zip = os.path.join(tmp, "ok.zip")
            with zipfile.ZipFile(ok_zip, "w") as z:
                z.writestr("hello.txt", "ok")
            m = re.match(r"^(?P<z>.+)$", "ok.zip")
            res = self.mod._unzip(m, "", tmp)
            self.assertIn("Unzipped:", res)

    def test_zip_blocks_path_traversal_outside_cwd(self):
        with tempfile.TemporaryDirectory() as parent:
            cwd = os.path.join(parent, "work")
            os.makedirs(cwd)
            outside = os.path.join(parent, "secret.txt")
            with open(outside, "w", encoding="utf-8") as fh:
                fh.write("secret")
            res = self.mod._zip(None, "../secret.txt", cwd)
            self.assertIn("Blocked unsafe path", res)

    def test_shell_metacharacters_never_execute(self):
        with tempfile.TemporaryDirectory() as tmp:
            marker = os.path.join(tmp, "pwned")
            payload = f"test $(touch {marker}) `touch {marker}`"
            env = dict(os.environ)
            env["HOME"] = tmp
            env["SUDD_SUBPROCESS"] = "1"
            p = subprocess.run([sys.executable, DISTILL_PATH], input=payload, text=True, capture_output=True, env=env, timeout=10)
            self.assertEqual(p.returncode, 0)
            self.assertFalse(os.path.exists(marker))

    def test_swarm_worker_skips_ascii_brief(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ)
            env["HOME"] = tmp
            env["SUDD_SWARM_WORKER"] = "1"
            env.pop("SUDD_SUBPROCESS", None)
            brief = "Goal: Add unit tests for auth.py.\nScope: tests/test_auth.py.\nConstraints: No git commands."
            p = subprocess.run([sys.executable, DISTILL_PATH], input=brief, text=True, capture_output=True, env=env, timeout=10)
            self.assertEqual(p.returncode, 0)
            self.assertEqual(p.stdout.strip(), brief)

    def test_swarm_flag_generates_structured_brief_dry_run(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ)
            env["HOME"] = tmp
            env.pop("SUDD_SUBPROCESS", None)
            env.pop("SUDD_SWARM_WORKER", None)
            p = subprocess.run(
                [sys.executable, DISTILL_PATH, "--swarm", "--dry-run"],
                input="ช่วยแยกทีมทำ unit test และเช็ค security ของ distill.py",
                text=True,
                capture_output=True,
                env=env,
                timeout=10,
            )
            self.assertEqual(p.returncode, 0)
            for section in ("Goal:", "Scope:", "Constraints:", "Verification:", "SUDD_SWARM_WORKER=1"):
                self.assertIn(section, p.stdout)

    def test_swarm_concurrent_stats_and_tier_cache_integrity(self):
        with tempfile.TemporaryDirectory() as tmp:
            stats_path = os.path.join(tmp, "stats.json")
            hist_path = os.path.join(tmp, "history.jsonl")
            cache_path = os.path.join(tmp, "openrouter_tier.json")
            with patch.object(self.mod, "SUDD_DIR", tmp), \
                 patch.object(self.mod, "LEGACY_PDISTILL_DIR", os.path.join(tmp, "no-legacy")), \
                 patch.object(self.mod, "LOCK_PATH", os.path.join(tmp, ".sudd.lock")), \
                 patch.object(self.mod, "STATS_PATH", stats_path), \
                 patch.object(self.mod, "STATS_BAK_PATH", stats_path + ".bak"), \
                 patch.object(self.mod, "HISTORY_PATH", hist_path), \
                 patch.object(self.mod, "OPENROUTER_TIER_CACHE_PATH", cache_path):
                def worker(i):
                    for j in range(5):
                        self.mod.record_stats(
                            "ช่วยแก้บั๊กหน้า login ให้หน่อยนะครับ",
                            "Fix login bug.",
                            "L1",
                            f"worker-{i}",
                        )
                    return True

                with ThreadPoolExecutor(max_workers=8) as ex:
                    results = list(ex.map(worker, range(8)))
                self.assertTrue(all(results))
                stats = self.mod.load_stats()
                self.assertEqual(stats["count"], 40)
                hist = self.mod.load_history_entries()
                self.assertEqual(len(hist), 40)

    def test_zero_token_mkdir_and_blocks_traversal(self):
        with tempfile.TemporaryDirectory() as tmp:
            ok = self.mod.local_chore("new folder demo/sub in folder", ["in folder"], tmp)
            self.assertIn("Created folder:", ok)
            self.assertTrue(os.path.isdir(os.path.join(tmp, "demo", "sub")))
            blocked = self.mod.local_chore("new folder ../../escape in folder", ["in folder"], tmp)
            self.assertIn("Blocked", blocked)

    def test_zero_token_git_diff_uses_readonly_git(self):
        with tempfile.TemporaryDirectory() as tmp:
            with patch.object(self.mod, "_run_readonly_git", return_value="file.py | 2 +-") as mock_git:
                res = self.mod.local_chore("git diff in folder", ["in folder"], tmp)
            mock_git.assert_called_once_with(["diff", "--stat"], tmp)
            self.assertEqual(res, "file.py | 2 +-")


if __name__ == "__main__":
    unittest.main()
