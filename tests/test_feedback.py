import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tools import feedback


class FeedbackTest(unittest.TestCase):
    def setUp(self):
        local = Path(__file__).resolve().parents[1] / ".local"
        local.mkdir(exist_ok=True)
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory(dir=local)))
        self.enterContext(patch.object(feedback, "ROOT", self.root))
        self.env = self.enterContext(patch.dict("os.environ", {}, clear=True))

    def read(self):
        return json.loads((self.root / "inbox" / "claims.json").read_text())

    def test_aggregate_independent_sessions(self):
        self.env["CODEX_THREAD_ID"] = "codex-a"
        feedback.record("claims", "Give the outcome.")
        feedback.record("claims", "Distinguish a result from an attempt.")
        self.assertFalse(self.read()["ready"])
        self.assertEqual(len(self.read()["examples"]), 1)
        del self.env["CODEX_THREAD_ID"]
        self.env["CLAUDE_CODE_SESSION_ID"] = "claude-b"
        feedback.record("claims", "Say whether the check passed.")
        self.assertTrue(self.read()["ready"])
        self.assertNotIn("claude-b", str(self.read()))

    def test_no_session_id_cannot_inflate_count(self):
        feedback.record("claims", "One observation")
        self.env["CODEX_THREAD_ID"] = "codex-a"
        feedback.record("claims", "Another observation")
        self.assertFalse(self.read()["ready"])
        feedback.record("claims", "Always report the result separately.", True)
        self.assertTrue(self.read()["ready"])

    def test_background_reviews_cannot_create_feedback(self):
        self.env["LEARN_SWEEP"] = "1"
        feedback.record("claims", "test", True)
        self.assertFalse((self.root / "inbox").exists())

    def test_bad_input(self):
        for key, text in [("../bad", "x"), ("ok", "https://private"), ("ok", "")]:
            with self.assertRaises(ValueError):
                feedback.record(key, text)
