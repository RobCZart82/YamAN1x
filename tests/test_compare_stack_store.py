from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from compare_stack_store import check


class StackStore(unittest.TestCase):
    def test_negative_long_and_corruption(self):
        regs = [0] * 16
        regs[5], regs[13], regs[7], regs[15] = 0x4567, 0x8001, 0x19a, 0x23
        before = dict(registers=regs, pc=0x9a6c8, cycle=76547472, opcode=256, ccr=3)
        after = dict(before, pc=0x9a6ce, cycle=76547482, ccr=9)
        words = (0x100, 0x6ff5, 16)
        lanes = [[0x2301aa, 2, 76547480, 128, 65535, 0x9a6ce, 9],
                 [0x2301ab, 2, 76547480, 1, 65535, 0x9a6ce, 9],
                 [0x2301ac, 1, 76547482, 69, 65535, 0x9a6ce, 9],
                 [0x2301ad, 1, 76547482, 103, 65535, 0x9a6ce, 9]]
        self.assertEqual(check([before, after], lanes, words), 0x80014567)
        for field in range(7):
            changed = [row[:] for row in lanes]
            changed[3][field] ^= 1
            with self.assertRaises(ValueError):
                check([before, after], changed, words)
        for field in ('pc', 'cycle', 'ccr'):
            with self.assertRaises(ValueError):
                check([before, dict(after, **{field: 0})], lanes, words)
        with self.assertRaises(ValueError):
            check([before, after], lanes, (256, 0x6ff4, 16))
