import copy
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from compare_init_writes import (BEGIN, CAPACITY, CONT_FIELDS, FIELDS, FIRST,
                                 first_difference, mame_events, selected, validate)


def fixture():
    return dict(address=0xffffe8, mask=0xff00, data=0x2300, pc=0x1b62,
                ccr=0x21, cycle=FIRST+10,
                continuation=dict(pc=0x1b62, opcode=0x7ee8, ccr=0x21, cycle=FIRST+12))


def lines():
    return ["YAMANIX " + BEGIN,
            f"YAMANIX INIT_WRITE seq=0 address=ffffe8 data=2300 mask=ff00 pc=001b62 ccr=21 cycle={FIRST+10}",
            f"YAMANIX INIT_WRITE_CONT seq=0 pc=001b62 opcode=7ee8 ccr=21 cycle={FIRST+12}",
            "YAMANIX INIT_WRITE_END count=1 pending=0 limit_reached=0"]


class InitWriteTests(unittest.TestCase):
    def test_reference_fields_and_independent_differences(self):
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

    def test_invalid_or_incomplete_capture_is_rejected(self):
        original = lines()
        for bad in (original[1:], original[:-1], original[:2]+original[3:],
                    original+[original[1]], [original[0], original[1], original[1]]+original[2:],
                    original[:-1]+["YAMANIX INIT_WRITE_END count=1 pending=1 limit_reached=0"]):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                mame_events(bad)
        for field, value in (("address", 0xffffe9), ("mask", 0x00ff), ("data", 0x2301),
                             ("ccr", 256), ("cycle", FIRST-1), ("continuation", None)):
            with self.subTest(field=field), self.assertRaises(ValueError):
                validate([dict(fixture(), **{field: value})])
        with self.assertRaises(ValueError):
            validate([fixture()] * (CAPACITY+1))

    def test_explicit_window_is_inclusive_and_required(self):
        early = fixture()
        early["cycle"] = 300
        early["continuation"]["cycle"] = 301
        self.assertEqual(validate([early], 300, 550), [early])
        late = copy.deepcopy(early)
        late["cycle"] = 550
        late["continuation"]["cycle"] = 551
        self.assertEqual(validate([late], 300, 550), [late])
        for cycle in (299, 551):
            changed = copy.deepcopy(early)
            changed["cycle"] = cycle
            changed["continuation"]["cycle"] = 600
            with self.subTest(cycle=cycle), self.assertRaises(ValueError):
                validate([changed], 300, 550)
        early_lines = [line.replace(str(FIRST), "300") for line in lines()]
        early_lines[1] = early_lines[1].replace(str(FIRST+10), "300")
        early_lines[2] = early_lines[2].replace(str(FIRST+12), "301")
        self.assertEqual(mame_events(early_lines, 300, 550), [early])
        with self.assertRaises(ValueError):
            mame_events(early_lines)
        with self.assertRaises(ValueError):
            mame_events(early_lines, 301, 550)

    def test_selection_preserves_lanes(self):
        self.assertTrue(selected(0xffffb0, 0x00ff))
        self.assertTrue(selected(0xffffba, 0xff00))
        self.assertTrue(selected(0xffffe8, 0xffff))
        self.assertFalse(selected(0xffffba, 0x00ff))
        self.assertFalse(selected(0xffffe8, 0x00ff))
        self.assertFalse(selected(0xffffbc, 0xff00))


if __name__ == "__main__":
    unittest.main()
