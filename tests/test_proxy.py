# Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
import importlib.util
import os
import tempfile
import unittest

PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "skills", "sudd", "scripts", "sudd_proxy.py")
TH = "ช่วยอธิบาย git rebase ให้หน่อยครับ"


class ProxyTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        spec = importlib.util.spec_from_file_location("sudd_proxy_under_test", PATH)
        self.m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.m)
        self.m.HOME = self.tmp.name
        self.m.CACHE_PATH = os.path.join(self.tmp.name, "c.json")
        self.m.LOG_PATH = os.path.join(self.tmp.name, "l.log")
        self.calls = []
        self.m.translate = lambda t: (self.calls.append(t) or "Explain git rebase. (Reply in Thai.)")

    def tearDown(self):
        self.tmp.cleanup()

    def test_needs_rewrite_skips_english_short_slash_and_raw(self):
        for t in ("explain git rebase please", "สั้น", "/sudd stats ทดสอบทดสอบ", "raw: " + TH, "<system-reminder>" + TH):
            self.assertFalse(self.m.needs_rewrite(t), t)
        self.assertTrue(self.m.needs_rewrite(TH))

    def test_only_newest_prompt_is_translated_and_replayed_from_cache(self):
        req = lambda: {"messages": [{"role": "user", "content": [{"type": "text", "text": TH}]},
                                    {"role": "assistant", "content": [{"type": "text", "text": "ok"}]},
                                    {"role": "user", "content": [{"type": "tool_result", "content": "x"}]}]}
        first = req()
        first["messages"].append({"role": "user", "content": "อธิบาย git merge ให้หน่อยครับ"})
        d, info = self.m.rewrite_body(first)
        self.assertEqual(info["changed"], 1)  # the older Thai turn is not in cache yet: left as is
        self.assertEqual(d["messages"][-1]["content"], "Explain git rebase. (Reply in Thai.)")
        again = req()
        again["messages"].append({"role": "user", "content": "อธิบาย git merge ให้หน่อยครับ"})
        self.m.rewrite_body(again)
        self.assertEqual(len(self.calls), 1)  # second request replays the cache, no new translation
        self.assertEqual(again["messages"][-1]["content"], "Explain git rebase. (Reply in Thai.)")

    def test_translate_failure_forwards_original(self):
        def boom(t):
            raise RuntimeError("x")
        self.m.translate = boom
        d, info = self.m.rewrite_body({"messages": [{"role": "user", "content": TH}]})
        self.assertEqual(d["messages"][0]["content"], TH)


if __name__ == "__main__":
    unittest.main()
