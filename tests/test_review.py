from copy import deepcopy
import unittest

from tools.review_candidate import regressions


class CandidateTests(unittest.TestCase):
    def setUp(self):
        row = dict(id="daf", label={"en": "Daf", "he": "דף"}, references=["A 2a"], published=True)
        self.base = {"days": {f"2026-11-{d}": deepcopy(row) for d in (26, 27, 28)}}
        self.candidate = deepcopy(self.base)

    def test_same_and_rolling_windows(self):
        self.assertEqual(regressions(self.base, self.candidate), [])
        days = self.candidate["days"]
        days["2026-11-29"] = days.pop("2026-11-26")
        self.assertEqual(regressions(self.base, self.candidate), [])

    def test_blocks_loss_or_reference_change(self):
        days = self.candidate["days"]
        del days["2026-11-27"]
        days["2026-11-26"].update(references=["A 2b"], published=False)
        self.assertEqual(len(regressions(self.base, self.candidate)), 3)

    def test_blocks_empty_or_disjoint(self):
        self.assertTrue(regressions(self.base, {"days": {}}))
