import copy
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from compare_result_reads import (BEGIN, CONT_FIELDS, FIELDS, FIRST, first_difference,
                                  group, mame_events, validate)


def fixture():
    return dict(address=0xffffe6, mask=0xffff, data=0, pc=0x1b6c, ccr=0x21,
                cycle=FIRST+10, continuation=dict(pc=0x1b6c, opcode=0x1110, ccr=0x25, cycle=FIRST+10))


def lines():
    return ["YAMANIX " + BEGIN,
            f"YAMANIX RESULT_READ seq=0 address=ffffe6 data=0000 mask=ffff pc=001b6c ccr=21 cycle={FIRST+10}",
            f"YAMANIX RESULT_READ_CONT seq=0 pc=001b6c opcode=1110 ccr=25 cycle={FIRST+10}",
            "YAMANIX RESULT_READ_END count=1 adc=1 status=0 receive=0 pending=0"]


class ResultReadTests(unittest.TestCase):
    def test_independent_fields_and_continuation(self):
        ref = mame_events(lines())
        self.assertEqual(ref, [fixture()])
        self.assertIsNone(first_difference(ref, ref))
        for field in FIELDS:
            with self.subTest(field=field):
                changed = copy.deepcopy(ref)
                changed[0][field] += 1
                self.assertEqual(first_difference(ref, changed)["field"], field)
        for field in CONT_FIELDS:
            with self.subTest(continuation=field):
                changed = copy.deepcopy(ref)
                changed[0]["continuation"][field] += 1
                self.assertEqual(first_difference(ref, changed)["field"], "continuation." + field)
        self.assertEqual(first_difference(ref, [])["field"], "length")

    def test_groups_lanes_and_quotas(self):
        self.assertEqual(group(0xffffe6), "adc")
        self.assertEqual(group(0xffffba), "status")
        self.assertEqual(group(0xffffbc), "receive")
        self.assertIsNone(group(0xffffe8))
        self.assertEqual(validate([fixture()] * 8), dict(adc=8, status=0, receive=0))
        with self.assertRaises(ValueError):
            validate([fixture()] * 9)
        for field, value in (("address", 0xffffe8), ("mask", 0), ("data", 0x10000),
                             ("ccr", 256), ("cycle", FIRST-1), ("continuation", None)):
            with self.subTest(field=field), self.assertRaises(ValueError):
                validate([dict(fixture(), **{field: value})])

    def test_incomplete_capture_rejected(self):
        original = lines()
        for bad in (original[1:], original[:-1], original[:2]+original[3:],
                    original+[original[1]], [original[0], original[1], original[1]]+original[2:],
                    original[:-1]+["YAMANIX RESULT_READ_END count=1 adc=0 status=1 receive=0 pending=0"],
                    original[:-1]+["YAMANIX RESULT_READ_END count=1 adc=1 status=0 receive=0 pending=1"]):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                mame_events(bad)


if __name__ == "__main__":
    unittest.main()
