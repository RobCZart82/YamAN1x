import copy
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from compare_init_reads import (BEGIN, CONT_FIELDS, FIELDS, FIRST, device, first_difference,
                                mame_events, validate)


def fixture():
    return dict(address=0xffffe8, mask=0xff00, data=0x2300, pc=0x1b62,
                ccr=0x21, cycle=FIRST+10,
                continuation=dict(pc=0x1b66, opcode=0x47fa, ccr=0x25, cycle=FIRST+12))


def lines():
    return ["YAMANIX " + BEGIN,
            f"YAMANIX INIT_READ seq=0 address=ffffe8 data=2300 mask=ff00 pc=001b62 ccr=21 cycle={FIRST+10}",
            f"YAMANIX INIT_READ_CONT seq=0 pc=001b66 opcode=47fa ccr=25 cycle={FIRST+12}",
            "YAMANIX INIT_READ_END count=1 adc=1 sci=0 pending=0"]


class InitReadTests(unittest.TestCase):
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

    def test_address_lanes_and_device_quotas(self):
        self.assertEqual(device(0xffffe0), "adc")
        self.assertEqual(device(0xffffbc), "sci")
        self.assertIsNone(device(0xffffb6))
        self.assertIsNone(device(0xffffe9))
        self.assertEqual(validate([fixture()] * 16), {"adc": 16, "sci": 0})
        with self.assertRaises(ValueError):
            validate([fixture()] * 17)
        for field, value in (("address", 0xffffea), ("mask", 0), ("data", 0x2301),
                             ("ccr", 256), ("cycle", FIRST-1), ("continuation", None)):
            with self.subTest(field=field), self.assertRaises(ValueError):
                validate([dict(fixture(), **{field: value})])

    def test_incomplete_or_reordered_capture_rejected(self):
        original = lines()
        for bad in (original[1:], original[:-1], original[:2]+original[3:],
                    original+[original[1]], [original[0], original[1], original[1]]+original[2:],
                    original[:-1]+["YAMANIX INIT_READ_END count=1 adc=0 sci=1 pending=0"],
                    original[:-1]+["YAMANIX INIT_READ_END count=1 adc=1 sci=0 pending=1"]):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                mame_events(bad)


if __name__ == "__main__":
    unittest.main()
