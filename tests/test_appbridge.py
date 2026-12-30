# Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
"""Unit tests for the pre-send scripts: skills/sudd/scripts/sudd_clip.py and sudd_bridge.py.

These tests never call the lite model — they cover the pure parsing/decision logic
(path selection, output splitting, savings summary).
"""
import importlib.util
import os
import sys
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
            "⚡ sudd [L1] ███████░░░ 76% shorter prompt (est. ~142→34 tokens) • haiku"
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
            self.mod._summary("⚡ sudd [L1] ████████░░ 76% shorter prompt (est. ~142→34 tokens) • haiku"),
            "76% shorter (est. ~142→34 tokens)",
        )
        self.assertEqual(self.mod._summary("weird line"), "distilled")

    def test_empty_text_is_a_noop(self):
        self.assertEqual(self.mod.main(["--text", "   "]), 0)


class BridgeOriginTest(unittest.TestCase):
    def test_only_the_extension_or_a_local_tool_may_call_the_bridge(self):
        import http.client
        import threading
        from unittest.mock import patch
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "skills", "sudd", "scripts"))
        import sudd_bridge
        srv = sudd_bridge.ThreadingHTTPServer(("127.0.0.1", 0), sudd_bridge.Handler)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        self.addCleanup(srv.server_close)
        self.addCleanup(srv.shutdown)

        def post(path="/distill", **headers):
            c = http.client.HTTPConnection("127.0.0.1", srv.server_address[1], timeout=5)
            c.request("POST", path, body=b'{"text": "x"}', headers=headers)
            r = c.getresponse()
            r.read()
            return r.status, r.getheader("Access-Control-Allow-Origin")

        with patch.object(sudd_bridge, "distill", return_value=("Fix.", "")) as d:
            self.assertEqual(post(Origin="https://evil.example"), (403, None))
            self.assertEqual(post(Host="evil.example"), (403, None))
            d.assert_not_called()
            self.assertEqual(post(), (200, None))
            self.assertEqual(post(Origin="chrome-extension://abc"), (200, "chrome-extension://abc"))
            self.assertEqual(post(Origin="moz-extension://abc"), (200, "moz-extension://abc"))
        with patch.object(sudd_bridge, "stats", return_value={"level": "L1", "days": {}}) as st:
            self.assertEqual(post("/stats", Origin="https://evil.example"), (403, None))
            st.assert_not_called()
            self.assertEqual(post("/stats", Origin="moz-extension://abc")[0], 200)


if __name__ == "__main__":
    unittest.main()
