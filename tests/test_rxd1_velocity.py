"""ROM-free checks for the two observed velocity paths."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from check_rxd1_velocity import check_branch


class VelocityBranch(unittest.TestCase):
    def test_paths(self):
        for name, target, op, flags in (("zero", 366686, 24070, 37),
                                        ("note", 366678, 26728, 33)):
            rows = [dict(cpu_cycle=95025412, pc=366676, opcode=18184, raw_ccr=flags),
                    dict(cpu_cycle=95025416, pc=target, opcode=op, raw_ccr=flags)]
            check_branch(name, rows)
            for row in rows:
                for key in row:
                    with self.subTest(profile=name, field=key):
                        row[key] ^= 1
                        with self.assertRaises(ValueError):
                            check_branch(name, rows)
                        row[key] ^= 1
            with self.assertRaises(ValueError):
                check_branch("idle", rows)


if __name__ == "__main__":
    unittest.main()
