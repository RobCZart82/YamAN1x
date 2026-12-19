from copy import deepcopy
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from compare_selector_calls import verify


class Calls(unittest.TestCase):
    def test_compare_and_edges(self):
        words = {0x3d582: (0x5c00, 0xf1ae, 0)}
        for value, flags, pc, op in [(1, 4, 0x3c79e, 0xdd0), (8, 0, 0x3c74a, 0xa802)]:
            group = [dict(pc=address, opcode=opcode, cycle=cycle, registers=[value] + [0]*15, ccr=ccr)
                     for address, opcode, cycle, ccr in [
                         (0x3d582, 0x5c00, 100, 0), (0x3c734, 0x100, 110, 0),
                         (0x3c748, 0x4754, 222, flags), (pc, op, 226, flags)]]
            self.assertEqual(verify(group, words), ('0x3d582', value, hex(pc)))
            for index, key in [(1, 'pc'), (2, 'cycle'), (2, 'ccr'), (3, 'pc'), (3, 'opcode')]:
                bad = deepcopy(group)
                bad[index][key] ^= 4
                with self.assertRaises(ValueError):
                    verify(bad, words)
            bad = deepcopy(group)
            bad[1]['registers'][0] ^= 1
            with self.assertRaises(ValueError):
                verify(bad, words)
            if value == 1:
                group[0].update(pc=0x7e0, opcode=0x5670)
                group[3].update(pc=0x15b8, opcode=0x100, ccr=196, cycle=240)
                self.assertEqual(verify(group, {0x7e0: (0x5670, 0, 0)}), ('RTE', 1, '0x15b8'))
