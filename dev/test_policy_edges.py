import unittest
from test_policy import script, good, A, B, C
import runpy

replay = runpy.run_path(str(script))["replay"]


def run(*events, **kwargs):
    return replay(dict(required=["reload"], artifact="r1", events=list(events), **kwargs))


class Edges(unittest.TestCase):
    def test_stranded_resume(self):
        with self.assertRaises(ValueError):
            run(["resume", 0, 0])

    def test_old_check_after_repair(self):
        self.assertEqual(run(good, ["attempt","repair","ok"])["gaps"], ["reload"])

    def test_failed_probe_revokes_target(self):
        result = run(good, ["target"], ["check","reload","r1","fail",1,"loss"], good, mode="push")
        self.assertEqual(result["action"], "continue")

    def test_fixed_reproduction_earns_search(self):
        result = run(A, B, ["attempt","A+B","ok"], C, ["resume",4,0])
        self.assertEqual((result["action"],result["attempts_left"]), ("continue",2))

    def test_qa_cannot_reset_on_resume(self):
        with self.assertRaises(ValueError):
            run(["qa"], ["resume",0,0])

    def test_no_second_pivot(self):
        with self.assertRaises(ValueError):
            run(A, B, C, ["pivot"], ["pivot"])

    def test_missing_regression(self):
        data = dict(required=["reload","undo"],artifact="r1",events=[good])
        self.assertEqual(replay(data)["gaps"], ["undo"])

    def test_wrong_output_does_not_earn_target(self):
        with self.assertRaises(ValueError):
            run(["sample",1], ["check","reload","r1","fail",1,"missing rows"], ["target"], mode="push")
