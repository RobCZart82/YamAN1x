from copy import deepcopy
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from compare_sci1_return import check


class ReturnPath(unittest.TestCase):
    def test_return_and_first_divergence(self):
        rows = [
            (0x9a6d4, 0x5470, 244, 0x21, 0x19a, 0xab03, 7, 0),
            (0x3c73e, 0x0c8d, 254, 0x21, 0x19e, 0xab03, 7, 0),
            (0x3c740, 0x0d8d, 256, 0x21, 0x19e, 0xab01, 7, 0),
            (0x3c742, 0x0f94, 258, 0x25, 0x19e, 0xab01, 7, 0),
            (0x3c744, 0x0cd8, 260, 0x29, 0x19e, 0xab01, 9, 0x8000),
            (0x3c746, 0xa801, 262, 0x21, 0x19e, 0xab01, 9, 0x8000),
            (0x3c748, 0x4754, 264, 4, 0x19e, 0xab01, 9, 0x8000),
            (0x3c79e, 0x0dd0, 268, 4, 0x19e, 0xab01, 9, 0x8000),
        ]
        events = []
        for pc, op, offset, ccr, sp, r5, r4, e4 in rows:
            regs = [0x7701, 9, 0, 0, r4, r5, 0, sp, 0, 0x8000, 0, 0, e4, 0, 0, 0x23]
            events.append(dict(pc=pc, opcode=op, cycle=76549000 + offset, ccr=ccr, registers=regs))
        def verify(path):
            check(path, dict(predecessor=path[6], target=path[7]))
        verify(events)
        for i in range(8):
            for field in ('pc', 'opcode', 'cycle', 'ccr'):
                changed = deepcopy(events)
                changed[i][field] ^= 1
                with self.assertRaises(ValueError):
                    verify(changed)
            changed = deepcopy(events)
            changed[i]['registers'][0] ^= 1
            with self.assertRaises(ValueError):
                verify(changed)
