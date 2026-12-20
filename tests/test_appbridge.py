# Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
"""Unit tests for the pre-send scripts: skills/sudd/scripts/sudd_clip.py and sudd_bridge.py.

These tests never call the lite model — they cover the pure parsing/decision logic
(path selection, output splitting, savings summary).
"""
import importlib.util
import os
import unittest

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(REPO_ROOT, "skills", "sudd", "scripts", "sudd_clip.py")


def load_clip():
    spec = importlib.util.spec_from_file_location("sudd_clip_under_test", SCRIPTS)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class ClipTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.mod = load_clip()

    def test_split_output_keeps_body_drops_note_and_savings(self):
        raw = (
            "Fix the login bug.\n"
            "Constraints: No git commands; preserve existing UI; Respond strictly in Thai. Be concise.\n"
            "Reply note: do not repeat the English version in your reply.\n"
            "⚡ sudd [L1] ███████░░░ 76% saved this prompt (~142→34 tokens) • haiku (cache intact)"
        )
        body, savings = self.mod.split_output(raw)
        self.assertEqual(
            body,
            "Fix the login bug.\nConstraints: No git commands; preserve existing UI; Respond strictly in Thai. Be concise.",
        )
        self.assertTrue(savings.startswith("⚡ sudd"))
        self.assertIn("Reply note:", raw)  # parser drops it but the input really had it

    def test_split_output_multiline_body(self):
        raw = "1. Fix the login bug.\n2. Add a retry with backoff.\nReply note: do not repeat.\n⚡ sudd [L1] ███░ 50% saved"
        body, savings = self.mod.split_output(raw)
        self.assertEqual(body, "1. Fix the login bug.\n2. Add a retry with backoff.")
        self.assertTrue(savings.startswith("⚡"))

    def test_split_output_empty(self):
        self.assertEqual(self.mod.split_output(""), ("", ""))

    def test_summary_extracts_pct_and_tokens(self):
        self.assertEqual(
            self.mod._summary("⚡ sudd [L1] ████████░░ 76% saved this prompt (~142→34 tokens) • haiku"),
            "76% saved (~142→34 tokens)",
        )
        self.assertEqual(self.mod._summary("weird line"), "distilled")

    def test_empty_text_is_a_noop(self):
        self.assertEqual(self.mod.main(["--text", "   "]), 0)


if __name__ == "__main__":
    unittest.main()