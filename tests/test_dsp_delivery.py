import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from tools.dsp_delivery import capture, check_pass, command, SEED


class DeliveryTest(unittest.TestCase):
    def test_schedule(self):
        args = command("probe", "local file", 4096, "rx1")
        self.assertEqual(args[1:4], ["local file", "95200000", "4096"])
        self.assertEqual(args[-4:], ["--midi-byte=95000000:144", "--midi-byte=95005120:60",
                                    "--midi-byte=95010240:100", "--midi-rxd1"])
        self.assertIn("--midi-byte=95010240:0", command("p", "r", 4096, "zero"))
        self.assertNotIn("--midi-rxd1", command("p", "r", 4096, "idle"))

    @patch.dict(os.environ, {SEED: "unexpected"})
    @patch("tools.dsp_delivery.subprocess.run")
    def test_profiles_and_no_overwrite(self, run):
        with tempfile.TemporaryDirectory() as root:
            dummy = Path(root) / "dummy"
            dummy.write_bytes(b"fixture")
            out = Path(root) / "new"
            capture(dummy, dummy, out)
            self.assertEqual([c.kwargs["env"].get(SEED) for c in run.call_args_list],
                             [None] * 6 + ["1"] * 6)
            self.assertEqual([c.args[0][3] for c in run.call_args_list], ["4096", "1000000"] * 6)
            with self.assertRaises(FileExistsError):
                capture(dummy, dummy, out)

    def test_delivery_boundaries(self):
        rows = """P 1 457 76 66 0 0 0 0 2 0 0 2 4 0 0
L 1 460 76 0
I 1 461 2 1 0 0
T 1 464 0
P 1 466 92 76 0 0 3 0 2 0 0 2 5 0 0
P 1 486 76 68 0 0 0 0 2 0 0 2 1 0 0
L 1 489 76 0
P 1 494 0 0 2 1 0 0 2 -1 0 0 0 32768 0
I 1 494 2 0 32768 0
T 1 497 0
P 1 498 76 0 2 1 0 0 2 -0.5 0 0 0 49152 0
P 1 499 94 76 0 0 3 0 2 0 0 3 3 0 0
L 1 501 76 0
P 1 502 77 92 0 0 3 0 2 0 0 2 1 0 0
P 1 504 79 94 0 0 3 0 2 0 0 2 1 0 0"""
        check_pass(rows.splitlines())
        for old, new in (("460", "459"), ("489 76", "489 75"), ("497 0", "497 1"),
                         ("494 2 0", "494 2 1"), ("76 68", "76 67"),
                         ("501", "500"), ("504 79", "505 79")):
            with self.subTest(old=old), self.assertRaises((ValueError, KeyError)):
                check_pass(rows.replace(old, new).splitlines())
