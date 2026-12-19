from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from compare_sci1_er0 import check_load


class SelectorLoad(unittest.TestCase):
    def test_swap_lane_and_preservation(self):
        regs = [0] * 16
        regs[0], regs[2], regs[8], regs[10] = 0xab05, 0x7ef0, 0x1234, 12
        before = dict(pc=0x3d57e, opcode=0x6e28, cycle=76549136, registers=regs, ccr=0x23)
        for byte, flags in [(0x80, 0x29), (0, 0x25), (5, 0x21)]:
            image = {0xc7ef4: 0xff, 0xc7ef5: byte}
            after = dict(pc=0x3d582, opcode=0x5c00, cycle=76549142,
                         registers=[0xab00 + byte] + regs[1:], ccr=flags)
            self.assertEqual(check_load(before, after, 4, image), byte)
            for key in ('pc', 'opcode', 'ccr', 'cycle'):
                with self.assertRaises(ValueError):
                    check_load(before, dict(after, **{key: after[key] ^ 1}), 4, image)
            for i in (0, 2, 8, 10):
                broken = regs[:]
                broken[i] ^= 0x100
                with self.assertRaises(ValueError):
                    check_load(dict(before, registers=broken), after, 4, image)
            with self.assertRaises(ValueError):
                check_load(before, after, 4, {0xc7ef5: byte ^ 1})
