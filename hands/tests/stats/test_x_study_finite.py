"""An X study row with an unfinite number is unmeasured, not a crash."""

from __future__ import annotations

import math
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))
from teeny_hands.stats import x_study  # noqa: E402

AT = 1_789_369_200.0


def write(**over):
    return {"kind": "post", "producer": "studio", "format": "image", "result": 10,
            "views": 100, "at": AT, "text": "words", **over}


class XStudyFiniteTest(unittest.TestCase):
    def test_an_unfinite_views_or_result_is_left_out_of_the_average(self):
        got = {"windows": {7: [write(), write(views=math.inf, result=math.nan)],
                           14: [write(), write(views=math.inf, result=math.nan)]}}
        lines = x_study.summary_lines(got)
        self.assertIn("X by kind/producer, last 7d: post/studio n=2 avg views 100 eng 10", lines)

    def test_an_unfinite_at_or_huge_result_never_crashes_or_ranks(self):
        got = {"windows": {7: [], 14: [write(), write(result=10**400, at=math.inf)]}}
        lines = x_study.summary_lines(got)
        best = [line for line in lines if line.startswith("X best original")]
        self.assertEqual(len(best), 1)
        self.assertIn("10 eng, 100 views", best[0])


if __name__ == "__main__":
    unittest.main()
