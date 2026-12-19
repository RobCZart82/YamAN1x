from copy import deepcopy
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from compare_selector_irq import check


class InterruptedSelector(unittest.TestCase):
    def test_restore(self):
        def event(pc, op, cycle, flags, sp):
            regs = [0] * 16
            regs[0], regs[7], regs[15] = 0x8101, sp, 0x23
            return dict(pc=pc, opcode=op, cycle=cycle, ccr=flags, registers=regs)

        for call in (True, False):
            start = event(0x3d582, 0x5c00, 100, 0, 0x108) if call else event(0x3c748, 0x4754, 100, 4, 0x104)
            handler = event(0x15b8, 256, 124 if call else 118, 192 if call else 196, 256)
            resume = event(0x3c734, 256, 1010, 0, 260) if call else event(0x3c79e, 0xdd0, 1010, 4, 260)
            path = [start, handler, event(0x7e0, 0x5670, 1000, 192, 256), resume]
            words = (0x5c00, 0xf1ae) if call else (0x4754,)
            check(path, words, 1000)
            for i, key in [(1, 'cycle'), (1, 'ccr'), (2, 'pc'), (3, 'pc'), (3, 'cycle'), (3, 'ccr')]:
                bad = deepcopy(path)
                bad[i][key] ^= 4
                with self.assertRaises(ValueError):
                    check(bad, words, 1000)
            for i, reg in [(0, 0), (1, 7), (2, 15), (3, 5)]:
                bad = deepcopy(path)
                bad[i]['registers'][reg] ^= 1
                with self.assertRaises(ValueError):
                    check(bad, words, 1000)
            with self.assertRaises(ValueError):
                check(path[:2] + [resume] + path[2:], words, 1000)
