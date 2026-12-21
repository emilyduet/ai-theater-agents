import os, unittest
from theater.brain import get_brain, MockBrain
from agents.receipt_notes import agent as rn
from agents.hotline_triage import agent as ht
from agents.subscription_audit import agent as sa
from agents.speech_drafter import agent as sd

B = MockBrain()


class T(unittest.TestCase):
    def test_default_brain_is_mock(self):
        os.environ.pop("AI_BRAIN", None)
        self.assertEqual(get_brain().name, "mock")

    def test_missing_key_errors(self):
        os.environ.pop("ANTHROPIC_API_KEY", None)
        with self.assertRaises(RuntimeError):
            get_brain("claude")

    def test_receipt_flags_human_task(self):
        res = rn.run(B)
        self.assertEqual(res[2]["for_human"], ["人的事"])
        self.assertIn("燙衣", rn.classify("幫我燙一下")[0])

    def test_hotline_silence_goes_to_human(self):
        calls = ht.run(B)["calls"]
        self.assertTrue(calls[-1]["to_human"])
        self.assertEqual(calls[0]["route"], "電力搶修")

    def test_subscription_needs_explicit_answer(self):
        items = sa.run(B, answers={"影音串流": "取消"})
        self.assertEqual(len(items), 3)  # 五金行只出現一次，不算
        acts = {i["merchant"]: i["action"] for i in items}
        self.assertEqual(acts["影音串流"], "取消")
        self.assertTrue(acts["女兒的手機門號"].startswith("沒有回答"))

    def test_speech_learns_rules(self):
        out = sd.run(B)
        self.assertEqual(len(out["versions"]), 5)
        self.assertEqual(out["versions"][-1]["feedback"], "可以")
        self.assertEqual(len(out["rules_learned"]), 4)

    def test_web_api(self):
        import json, threading, urllib.request
        from http.server import ThreadingHTTPServer
        import web
        srv = ThreadingHTTPServer(("127.0.0.1", 0), web.H)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        u = f"http://127.0.0.1:{srv.server_port}"
        d = json.load(urllib.request.urlopen(u + "/api/run/hotline_triage"))
        self.assertTrue(d["result"]["calls"][-1]["to_human"])
        self.assertIn("AI 劇場", urllib.request.urlopen(u + "/").read().decode("utf-8"))
        srv.shutdown()


if __name__ == "__main__":
    unittest.main()
