import copy
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from compare_midi_boundary import (BEGIN, FIRST, FIELDS, CONT, expected_lines, first_difference,
                                   input_difference, mame_capture, validate)


def fixture():
    return dict(group=0, address=0xffffb2, mask=0xff00, data=0x1000, pc=0x123456,
                ccr=0x21, cycle=FIRST+10,
                continuation=dict(pc=0x123458, opcode=0x1234, ccr=0x25, cycle=FIRST+14))


def lines():
    result = ["YAMANIX MIDI_CONTROL_BEGIN profile=note-on-90-3c-64 count=30",
              "YAMANIX " + BEGIN]
    result += [f"YAMANIX MIDI_CONTROL_LINE seq={i} cycle={cycle} level={level} scr=00 ssr=84"
               for i, (cycle, level) in enumerate(expected_lines())]
    return result + ["YAMANIX MIDI_BOUNDARY seq=0 group=0 address=ffffb2 data=1000 mask=ff00 pc=123456 ccr=21 cycle=160000010",
                     "YAMANIX MIDI_BOUNDARY_CONT seq=0 pc=123458 opcode=1234 ccr=25 cycle=160000014",
                     "YAMANIX MIDI_CONTROL_END count=30",
                     "YAMANIX MIDI_BOUNDARY_END count=1 scr=1 status=0 receive=0 pending=0"]


class MidiBoundaryTests(unittest.TestCase):
    def test_schedule_and_capture(self):
        expected = expected_lines()
        self.assertEqual(len(expected), 30)
        self.assertEqual(expected[0], (160000256, 0))
        self.assertEqual(expected[9], (160004864, 1))
        self.assertEqual(expected[10], (160005376, 0))
        self.assertEqual(expected[-1], (160015104, 1))
        inputs, events = mame_capture(lines())
        self.assertEqual(events, [fixture()])
        self.assertEqual(len(inputs), 30)
        self.assertEqual(validate(events), [1, 0, 0])
        for bad in (lines()[:-1], lines()[1:], lines()+[lines()[-1]],
                    [line.replace("level=0 scr=00", "level=1 scr=00") for line in lines()]):
            with self.assertRaises(ValueError):
                mame_capture(bad)

    def test_independent_comparison_fields(self):
        base = [fixture()]
        for field in FIELDS:
            changed = copy.deepcopy(base)
            changed[0][field] += 1
            self.assertEqual(first_difference(base, changed)["field"], field)
        for field in CONT:
            changed = copy.deepcopy(base)
            changed[0]["continuation"][field] += 1
            self.assertEqual(first_difference(base, changed)["field"], "continuation."+field)
        self.assertEqual(first_difference(base, [])["field"], "length")
        inputs, _ = mame_capture(lines())
        for field in ("cycle", "level", "scr", "ssr"):
            changed = copy.deepcopy(inputs)
            changed[0][field] ^= 1
            self.assertEqual(input_difference(inputs, changed)["field"], field)

    def test_invalid_events_and_quotas(self):
        for field, value in (("address", 0xffffb4), ("mask", 0x00ff), ("data", 0x1001),
                             ("ccr", 256), ("cycle", FIRST-1), ("continuation", None)):
            with self.assertRaises(ValueError):
                validate([dict(fixture(), **{field: value})])
        with self.assertRaises(ValueError):
            validate([fixture()] * 9)


if __name__ == "__main__":
    unittest.main()
