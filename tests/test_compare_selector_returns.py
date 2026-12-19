from copy import deepcopy
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from compare_selector_returns import check, writes


class Returns(unittest.TestCase):
    def test_stack_and_branch(self):
        for sp, pc in [(0x232321, 0x3d586), (0x22fe3e, 0x3d7ba)]:
            regs = [0] * 16
            regs[0], regs[7], regs[15] = 0xff05, sp & 65535, sp >> 16
            group = [dict(pc=a, opcode=op, registers=regs[:], cycle=t, ccr=192)
                     for a, op, t in [(0x3c734, 256, 100), (0x3c748, 0x4754, 212),
                                      (0x3c74a, 0xa802, 216), (0x3c900, 0x5470, 362),
                                      (pc, 256, 372)]]
            group[4]['registers'][7] += 4
            self.assertEqual(check(group), 5)
            for i, key in [(1, 'ccr'), (2, 'pc'), (3, 'cycle'), (4, 'pc')]:
                bad = deepcopy(group)
                bad[i][key] ^= 4
                with self.assertRaises(ValueError):
                    check(bad)
            for i, reg in [(1, 0), (3, 15), (4, 7)]:
                bad = deepcopy(group)
                bad[i]['registers'][reg] ^= 1
                with self.assertRaises(ValueError):
                    check(bad)

    def test_sci(self):
        e = dict(op='W', time_ns=312500000, channel=0, reg=2, mask=255, data=16)
        self.assertEqual(writes([e, dict(e, channel=1, time_ns=5625000000)]),
                         [dict(address=0xffffb2, value=16, cycle=5000000)])
        with self.assertRaises(ValueError):
            writes([dict(e, time_ns=312500001)])
