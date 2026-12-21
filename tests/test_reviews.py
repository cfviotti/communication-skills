import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tools.review import reviewer, weekly
from tools.review.__main__ import run
from tools.review.exchanges import collect, excerpt
from tools.review.reports import inspect_pattern, stats
from tools.review.weekly import WEEK, ZONE, first_cutoff, lock

END = dt.datetime(2026, 12, 19, 19, 45, tzinfo=ZONE)
START = END - WEEK


def codex(role, text, phase=None):
    return {
        "type": "response_item",
        "payload": {
            "type": "message",
            "role": role,
            "phase": phase,
            "content": [
                {
                    "type": "input_text" if role == "user" else "output_text",
                    "text": text,
                }
            ],
        },
    }


def claude(role, text, stop=None):
    return {"type": role, "message": {"content": text, "stop_reason": stop}}


class ReviewTest(unittest.TestCase):
    def setUp(self):
        local = Path(__file__).resolve().parents[1] / ".local"
        local.mkdir(exist_ok=True)
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory(dir=local)))
        self.codex = self.root / ".codex/sessions/2026/12/12/rollout-1.jsonl"
        self.claude = self.root / ".claude/projects/example/one.jsonl"
        self.state = self.root / "reports"
        self.state.mkdir()
        for f in (self.codex, self.claude):
            f.parent.mkdir(parents=True)

    def seed(self, path, rows):
        with path.open("w") as f:
            for i, row in enumerate(rows):
                when = START + dt.timedelta(seconds=i - 3)
                print(json.dumps({"timestamp": when.isoformat(), **row}), file=f)
        # Old fixtures must work when the machine clock predates the baseline.
        import os

        os.utime(path, (END.timestamp(), END.timestamp()))

    def test_sources_redaction_and_boundary(self):
        self.seed(
            self.codex,
            [
                codex("user", "Does it work? https://private.local/key"),
                codex("assistant", "Hidden", "commentary"),
                codex(
                    "assistant",
                    "We ran it. token details api_key=SECRET",
                    "final_answer",
                ),
                codex("user", "But did it pass?"),
                codex("assistant", "No.", "final_answer"),
            ],
        )
        self.codex.with_name("rollout-fork.jsonl").write_bytes(self.codex.read_bytes())
        self.seed(
            self.claude,
            [
                claude("user", "How does this work?"),
                claude("assistant", "Hidden", "tool_use"),
                claude(
                    "assistant",
                    [{"type": "text", "text": "Call me at test@example.com."}],
                    "end_turn",
                ),
                claude("user", [{"type": "tool_result", "content": "Hidden"}]),
                claude("user", "<system-reminder>Hidden</system-reminder>What about it?"),
            ],
        )
        cases = list(collect(START, END, self.root))
        self.assertEqual({r["app"] for r in cases}, {"Claude", "Codex"})
        self.assertEqual(len(cases), 2)
        for private in ("Hidden", "SECRET", "test@example.com", "private.local", "No."):
            self.assertNotIn(private, str(cases))
        self.assertFalse(list(collect(START - WEEK, START, self.root)))

    def test_background_jobs_and_subagents_do_not_feed_back(self):
        self.seed(
            self.codex,
            [
                {"type": "session_meta", "payload": {"source": {"subagent": "review"}}},
                codex("user", "hi"),
                codex("assistant", "ok", "final_answer"),
                codex("user", "why?"),
            ],
        )
        self.seed(
            self.claude,
            [
                claude("user", "LEARN-SWEEP. Automated review"),
                claude("user", "fake"),
                claude("assistant", "ok", "end_turn"),
                claude("user", "why?"),
            ],
        )
        self.assertFalse(list(collect(START, END, self.root)))

    def test_layout_and_credentials(self):
        text = excerpt("Header\n\n- Body\n  - Child\nAuthorization: Bearer fake-secret", 200)
        self.assertIn("Header\n\n- Body\n  - Child", text)
        self.assertNotIn("fake-secret", text)

    def test_reject_copied_recommendation(self):
        text = "a private name must never be published"
        sample = {"key": "case", "question": "why?", "answer": text, "followup": "ok"}
        week = {
            "end": END.isoformat(),
            "usage": [],
            "rows": [{"session": "s", "label": "scope", "key": "case", "repeat": False}],
        }
        with (
            patch("tools.review.reports.collect", return_value=[sample]),
            patch("tools.review.reports.infer", return_value=({"experiment": text}, {})) as model,
        ):
            inspect_pattern(week, self.state)
            inspect_pattern(week, self.state)
            model.assert_called_once()
            self.assertIsNone(week["finding"])
            self.assertNotIn(text, next(self.state.glob("week*.json")).read_text())

    def test_denominator(self):
        rows = [
            {"session": "s", "label": k, "repeat": k == "result"}
            for k in ["uncertain", "skip", "new", "challenge", "praise", "result"]
        ]
        s = stats(rows)
        self.assertEqual((s["judged"], s["misses"], s["rate"], s["repeats"]), (4, 1, "25.0%", 1))
        self.assertEqual(stats([])["rate"], "n/a")

    def test_non_overlapping_runs(self):
        with lock(self.state), self.assertRaises(BlockingIOError), lock(self.state):
            self.fail("A second review acquired the lock")

    def test_retry_and_no_stored_chat_text(self):
        cases = [
            {
                "session": "s",
                "app": "Codex",
                "when": END.isoformat(),
                "key": str(i),
                "question": "sensitive business",
                "context": "",
                "answer": "yes",
                "followup": "thanks",
            }
            for i in range(49)
        ]

        def respond(count):
            return {
                "items": [{"n": i + 1, "label": "other"} for i in range(count)],
                "repeats": [],
            }, {"input_tokens": 33}

        with (
            patch.object(weekly, "collect", return_value=cases),
            patch.object(weekly, "roots", return_value=[self.root]),
            patch.object(reviewer, "infer", side_effect=[respond(48), respond(0), respond(1)]) as model,
        ):
            with self.assertRaises(ValueError):
                run(END, self.state)
            self.assertTrue(run(END, self.state))
            self.assertFalse(run(END, self.state))
            self.assertEqual(model.call_count, 3)
            self.assertEqual(len(weekly.review_week(END, self.state)["rows"]), 49)
            for path in self.state.iterdir():
                self.assertNotIn("sensitive business", path.read_text())

    def test_new_review_starts_at_latest_completed_cutoff(self):
        before = END - dt.timedelta(minutes=1)
        self.assertEqual(first_cutoff(before, self.state), END - WEEK)
        self.assertEqual(first_cutoff(END + WEEK, self.state), END - WEEK)

    def test_existing_report_anchors_schedule(self):
        (self.state / f"week-{END.date()}.json").write_text(json.dumps({"end": END.isoformat()}))
        self.assertEqual(first_cutoff(END + 9 * WEEK, self.state), END)

    def test_monthly_uses_four_new_weeks_only(self):
        first_cutoff(END, self.state)
        def week(end, state):
            return {
                "rows": [
                    {
                        "session": "a",
                        "label": "new",
                        "app": "Claude",
                        "repeat": False,
                        "key": "a",
                    }
                ],
                "usage": [],
                "end": end.isoformat(),
            }

        notes = {
            "verdict": "Verdict",
            "test": "Test",
            "before": "Before",
            "after": "After",
        }
        with (
            patch("tools.review.__main__.review_week", side_effect=week),
            patch("tools.review.reports.comparison", return_value=(notes, {})) as compare,
        ):
            run(END + 3 * WEEK, self.state)
            compare.assert_not_called()
            run(END + 4 * WEEK, self.state)
            run(END + 4 * WEEK, self.state)
            self.assertEqual(compare.call_count, 1)
            self.assertEqual(list(map(len, compare.call_args.args)), [4, 0, 1])
            run(END + 8 * WEEK, self.state)
            self.assertEqual(list(map(len, compare.call_args.args)), [4, 4, 1])
            self.assertTrue((self.state / "monthly.md").exists())
