from copy import deepcopy
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from compare_selector_eight import check


class SelectorEight(unittest.TestCase):
    def test_return_and_store_operands(self):
        rows = [
            (0x3c734, 0x100, 816, 0, 8, 0x1b2),
            (0x3c768, 0xa808, 974, 0x23, 8, 0x19e),
            (0x3c76a, 0x5870, 976, 4, 8, 0x19e),
            (0x3c826, 0xdd0, 982, 4, 8, 0x19e),
            (0x3c82a, 0x6ec8, 986, 0, 0x55, 0x19e),
            (0x3c838, 0x68c8, 1002, 0, 7, 0x19e),
            (0x3c900, 0x5470, 1102, 0, 1, 0x1b2),
            (0x3d586, 0x100, 1112, 0, 1, 0x1b6),
        ]
        events = []
        for pc, op, cycle, flags, byte, sp in rows:
            regs = [0] * 16
            regs[0], regs[4], regs[7], regs[12], regs[13], regs[15] = byte, 0x98da, sp, 0x22, 0x3d5, 0x23
            events.append(dict(pc=pc, opcode=op, cycle=76520000 + cycle, ccr=flags, registers=regs))
        self.assertEqual(check(events, 184, 1), 0x3d5)
        for i, key in [(2, 'ccr'), (3, 'cycle'), (7, 'pc')]:
            bad = deepcopy(events)
            bad[i][key] ^= 1
            with self.assertRaises(ValueError):
                check(bad, 184, 1)
        for i, reg in [(4, 4), (5, 0), (7, 7)]:
            bad = deepcopy(events)
            bad[i]['registers'][reg] ^= 1
            with self.assertRaises(ValueError):
                check(bad, 184, 1)
        for delta, offset in [(182, 1), (184, 2)]:
            with self.assertRaises(ValueError):
                check(events, delta, offset)
