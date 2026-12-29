import unittest

from tools.dsp_pass_summary import summarize


class PassTest(unittest.TestCase):
    def test_interleaved_chips_and_boundary(self):
        rows = ["W 0 0 0 33275 0", "W 1 0 0 509 0", "O 0 1 15 -1",
                "W 0 1 11 430 33275", "W 1 1 11 4 509", "W 0 1 10 5 33276",
                "O 1 2 0 0.125", "W 0 2 11 0 33277"]
        self.assertEqual(summarize(iter(rows), passes=2, writes=[4, 2], after=1),
                         ([(0, 1, 507, 430), (0, 2, 509, 0)], [1, 1]))

    def test_reject_invalid_or_incomplete_capture(self):
        for row in ["O 0 1 0 nan", "O 0 1 0 0", "O 1 1 16 1", "O 0 3 0 1",
                    "O 0 0 0 1", "O 2 1 0 1", "X 0 2", "O 0 1 0 1"]:
            with self.subTest(row=row), self.assertRaises(ValueError):
                summarize(["O 0 1 0 1", row], passes=2, writes=[0, 0], after=1)
        for rows in [[], ["W 0 0 11 1 507"], ["W 0 0 128 1 0"],
                     ["W 0 1 0 1 0", "O 1 1 0 1"]]:
            with self.assertRaises(ValueError):
                summarize(rows, passes=2, writes=[1, 0], after=0)
