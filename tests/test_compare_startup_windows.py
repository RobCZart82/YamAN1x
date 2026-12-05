import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

TOOL = Path(__file__).resolve().parents[1] / "tools" / "compare_startup_windows.py"


class StartupWindowComparisonTests(unittest.TestCase):
    def test_cli_compares_and_rejects_incomplete_capture(self):
        event = dict(pc=0x9ADE8, opcode=0x1234, raw_ccr=0x80, bus_cycle=101)
        probe = dict(status="cycle_limit", completed_slice_cycles=201,
                     startup_prefix_window=dict(first_cycle=100, last_cycle=200, dropped=0),
                     startup_prefix=[event])
        row = "YAMANIX BOOT_WINDOW seq=0 pc=09ade8 opcode=1234 ccr=80 cpu_cycle=101 time_ns=1\n"
        footer = "YAMANIX BOOT_WINDOW_END first=100 last=200 count=1 dropped=0\n"
        with tempfile.TemporaryDirectory() as temporary:
            native, mame = (Path(temporary) / name for name in ("native.json", "mame.log"))

            def run(trace):
                native.write_text(json.dumps(probe), encoding="utf-8")
                mame.write_text(trace, encoding="utf-8")
                return subprocess.run([sys.executable, str(TOOL), str(native), str(mame)],
                                      capture_output=True, text=True, timeout=30)

            result = run(row + footer)
            self.assertEqual(result.returncode, 0, result.stderr)
            report = json.loads(result.stdout)
            self.assertEqual(report["matching_prefix_count"], 1)
            self.assertIsNone(report["first_sample_difference"])
            result = run(row.replace("opcode=1234", "opcode=1235") + footer)
            self.assertEqual(result.returncode, 0, result.stderr)
            diff = json.loads(result.stdout)["first_sample_difference"]
            self.assertEqual((diff["index"], diff["native"]["opcode"], diff["mame"]["opcode"]),
                             (0, 0x1234, 0x1235))
            for broken in (row, row + footer.replace("dropped=0", "dropped=1"),
                           row + footer.replace("last=200", "last=201"),
                           row.replace("cpu_cycle=101", "cpu_cycle=99") + footer):
                with self.subTest(trace=broken):
                    result = run(broken)
                    self.assertEqual(result.returncode, 2, result.stderr)
                    self.assertEqual(result.stdout, "")
            probe["completed_slice_cycles"] = 200
            self.assertEqual(run(row + footer).returncode, 2)

    def test_series_preserves_gaps_and_finds_first_sampled_difference(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            pairs = []
            for first, last, opcode in ((100, 109, 0x1234), (120, 129, 0x1235), (130, 139, 0x1234)):
                native = f"native-{first}.json"
                mame = f"mame-{first}.log"
                pairs.append(dict(native_report=native, mame_trace=mame))
                event = dict(pc=0x9ADE8, opcode=0x1234, raw_ccr=0x80, bus_cycle=first)
                probe = dict(status="cycle_limit", completed_slice_cycles=last + 1,
                             startup_prefix_window=dict(first_cycle=first, last_cycle=last, dropped=0),
                             startup_prefix=[event])
                (root / native).write_text(json.dumps(probe), encoding="utf-8")
                (root / mame).write_text(
                    f"YAMANIX BOOT_WINDOW seq=0 pc=09ade8 opcode={opcode:04x} ccr=80 cpu_cycle={first} time_ns=1\n"
                    f"YAMANIX BOOT_WINDOW_END first={first} last={last} count=1 dropped=0\n",
                    encoding="utf-8")
            index = root / "series.json"
            command = [sys.executable, str(TOOL), "--series", str(index)]
            index.write_text(json.dumps(pairs), encoding="utf-8")
            result = subprocess.run(command, capture_output=True, text=True, timeout=30)
            self.assertEqual(result.returncode, 0, result.stderr)
            report = json.loads(result.stdout)
            self.assertEqual(report["unsampled_gaps"], [[110, 119]])
            self.assertEqual(report["first_differing_window"], [120, 129])
            self.assertEqual(report["preceding_matching_window"], [100, 109])
            index.write_text(json.dumps([pairs[0], pairs[0]]), encoding="utf-8")
            result = subprocess.run(command, capture_output=True, text=True, timeout=30)
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertIn("overlaps", result.stderr)
