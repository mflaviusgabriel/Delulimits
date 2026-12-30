"""Frozen synthetic observations. No model or network."""
import runpy
import unittest
from pathlib import Path

script = Path("plugins/delulimits/skills/break-the-loop/scripts/replay.py")
A = ["attempt", "A", "save"]
B = ["attempt", "B", "load"]
C = ["attempt", "C", "parse"]
batch = [["sample", 10]] * 8
good = ["check", "reload", "r1", "pass", 1, "probe 2"]
qa = ["qa"]
resume = ["resume", 2, 0]
fixed = [["attempt", str(i), "ok"] for i in range(6)]


class Policy(unittest.TestCase):
    def run_log(self, events, **options):
        self.assertTrue(script.is_file(), "missing replay capability")
        return runpy.run_path(str(script))["replay"](
            dict(required=["reload"], artifact="r1", events=events, **options))

    def test_decisions(self):
        for events, action in [
            ([], "continue"), (batch, "continue"), ([A, B], "continue"),
            ([A, A], "diagnose"), ([A, A, B], "pivot"),
            ([A, B, A], "pivot"), ([A, B, C], "pivot"),
            ([A, B, C, ["pivot"], A, B, C], "integrate"),
            ([A, B, resume] + fixed[:4], "integrate"),
            (fixed[:5], "continue"), (fixed, "integrate"),
            ([["elapsed", 79]], "continue"), ([["elapsed", 80]], "integrate"),
            ([["elapsed", 100]], "deadline"), ([qa, qa], "close-review"),
            ([good, ["stop"]], "cancelled"), ([A, A, ["stop"]], "cancelled"),
            ([good], "ship"), ([qa, good], "ship"),
        ]:
            with self.subTest(events=events):
                self.assertEqual(self.run_log(events)["action"], action)

    def test_push(self):
        self.assertEqual(self.run_log([good], mode="push")["action"], "continue")
        self.assertEqual(self.run_log([good, ["target"]], mode="push")["action"], "ship")
        self.assertEqual(self.run_log([A, B], limit=2)["action"], "integrate")

    def test_evidence(self):
        for events in [[], fixed, [good, ["build", "r2"]],
                       [good, ["build", "r1"]], [batch[0], ["check","reload","r1","fail",1,"wrong rows"]],
                       [good, ["check","reload","r1","skipped",1,"offline"]],
                       [["check","reload","r1","pass",0,"exit 0"]],
                       [["check","reload","r0","pass",1,"old"]]]:
            with self.subTest(events=events):
                self.assertEqual(self.run_log(events)["gaps"], ["reload"])
                self.assertNotEqual(self.run_log(events)["action"], "ship")
        self.assertEqual(self.run_log([good])["gaps"], [])

    def test_reject(self):
        for events in [[A,A,A], [A,B,A,C], [resume], [["resume"]], [qa]*3,
                       fixed+[A], [["stop"], A], [["progress"]], [["elapsed",80],A],
                       [["check","reload","r1","pass",1," "]]]:
            with self.subTest(events=events), self.assertRaises(ValueError):
                self.run_log(events)


if __name__ == "__main__":
    unittest.main()
