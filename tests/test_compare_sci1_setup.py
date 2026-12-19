import copy
import hashlib
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from compare_sci1_setup import (CALLER_WINDOW, FIRST, LAST, NATIVE_WINDOW, compare, mame_dispatches,
                                reference_capture)
from compare_sci0_reset import ROM_SHA256


def fixture():
    raw = (f"YAMANIX BOOT_WINDOW seq=0 pc=00f7c6 opcode=38ba ccr=00 cpu_cycle=86732520 time_ns=1\n"
           f"YAMANIX BOOT_WINDOW seq=1 pc=00f7c8 opcode=5e00 ccr=00 cpu_cycle=86732524 time_ns=2\n"
           f"YAMANIX BOOT_WINDOW_END first={FIRST} last={LAST} count=2 dropped=0\n"
           f"YAMANIX INIT_WRITE_BEGIN version=1 capacity=32 first_cycle={FIRST}\n"
           f"YAMANIX INIT_WRITE seq=0 address=ffffba data=7000 mask=ff00 pc=00f7c8 ccr=00 cycle=86732524\n"
           f"YAMANIX INIT_WRITE_CONT seq=0 pc=00f7c8 opcode=5e00 ccr=00 cycle=86732524\n"
           "YAMANIX INIT_WRITE_END count=1 pending=0 limit_reached=0\n").encode()
    manifest = dict(trace_sha256=hashlib.sha256(raw).hexdigest(), returncode=0,
                    live_bridge_completed=True, rom_identity=dict(sha256=ROM_SHA256, matches_known_an1x_104=True),
                    panel_profile="idle-experiment", dsp_profile="firmware-contract",
                    eg_readback="an1x-level-experiment", dsp_sample_execution=False,
                    init_write_observation_enabled=True, init_write_window=[FIRST, LAST],
                    boot_cpu_window=[FIRST, LAST], dms_board="absent", midi_input=None, midi_control=None)
    return raw, manifest


def native(reference):
    dispatches, writes = reference
    return dict(status="cycle_limit", cpu_failed=False, cycles_requested=90_000_000,
                completed_slice_cycles=90_000_000, lcd_profile="lcd-meg-vop3-idle-panel-experiment-16mhz",
                adc_scan_values=[0]*8, vop3_profile="native-registers-experimental-upload-and-level",
                vop3_sample_clock_hz=0, midi_byte_schedule=None, midi_input_events_consumed=0,
                rom_view="swap16", bus_cost_profile="fixed-two-cycle-control",
                startup_prefix_window=dict(first_cycle=NATIVE_WINDOW[0], last_cycle=NATIVE_WINDOW[1],
                                           capacity=128, dropped=0),
                startup_prefix=[dict(pc=e["pc"], opcode=e["opcode"], raw_ccr=e["ccr"],
                                     cpu_cycle=e["cycle"], bus_cycle=e["cycle"]-2) for e in dispatches],
                init_write_observations=dict(capacity=32, first_cycle=FIRST, last_cycle=LAST,
                                             events=copy.deepcopy(writes)))


class Sci1SetupTests(unittest.TestCase):
    def test_caller_window_requires_observed_path(self):
        raw, manifest = fixture()
        first, last = CALLER_WINDOW
        chain = (0x061b12, 0x09ac54, 0x061b16, 0x00f124, 0x00f7b4)
        lines = raw.decode().splitlines()
        lines[0] = lines[0].replace('seq=0', 'seq=5')
        lines[1] = lines[1].replace('seq=1', 'seq=6')
        prefix = [f"YAMANIX BOOT_WINDOW seq={i} pc={pc:06x} opcode=0000 ccr=00 "
                  f"cpu_cycle={first+i} time_ns={i}" for i, pc in enumerate(chain)]
        lines[:0] = prefix
        raw = ("\n".join(lines).replace(f"first={FIRST} last={LAST}",
               f"first={first} last={last}").replace("count=2 dropped=0", "count=7 dropped=0")
               .replace(f"first_cycle={FIRST}", f"first_cycle={first}") + "\n").encode()
        manifest.update(trace_sha256=hashlib.sha256(raw).hexdigest(),
                        init_write_window=[first, last], boot_cpu_window=[first, last])
        reference = reference_capture(raw, manifest, first, last, True)
        report = native(reference)
        window = (first-60, last+60)
        report['startup_prefix_window'].update(first_cycle=window[0], last_cycle=window[1])
        report['init_write_observations'].update(first_cycle=first, last_cycle=last)
        self.assertEqual(compare(reference, report, first, last, window)['dispatches'], 7)
        report['startup_prefix'][1]['pc'] = 0
        self.assertEqual(compare(reference, report, first, last, window)['dispatch_difference']['field'], 'pc')
        bad = raw.replace(b'pc=09ac54', b'pc=000000')
        with self.assertRaisesRegex(ValueError, 'caller path'):
            reference_capture(bad, dict(manifest, trace_sha256=hashlib.sha256(bad).hexdigest()),
                              first, last, True)

    def test_cpu_clock_and_positive_control(self):
        raw, manifest = fixture()
        reference = reference_capture(raw, manifest)
        self.assertEqual(compare(reference, native(reference)), dict(
            dispatches=2, dispatch_difference=None, writes=1, write_difference=None))
        for field in ("pc", "opcode", "ccr", "cycle"):
            report = native(reference)
            event = report["startup_prefix"][0]
            key = "raw_ccr" if field == "ccr" else "cpu_cycle" if field == "cycle" else field
            event[key] += 1
            self.assertEqual(compare(reference, report)["dispatch_difference"]["field"], field)
        report = native(reference)
        report["init_write_observations"]["events"][0]["data"] = 0x3000
        self.assertEqual(compare(reference, report)["write_difference"]["field"], "data")

    def test_reference_requires_sci1_enable_and_resume(self):
        raw, manifest = fixture()
        for old, new in ((b"address=ffffba", b"address=ffffb2"),
                         (b"data=7000", b"data=5000"),
                         (b"mask=ff00", b"mask=00ff"),
                         (b"ccr=00 cycle=", b"ccr=04 cycle="),
                         (b" cycle=86732524", b" cycle=86732525"),
                         (b"CONT seq=0 pc=00f7c8", b"CONT seq=0 pc=00f7ca")):
            with self.subTest(field=old):
                changed = raw.replace(old, new, 1)
                self.assertNotEqual(raw, changed)
                digest = hashlib.sha256(changed).hexdigest()
                with self.assertRaises(ValueError):
                    reference_capture(changed, dict(manifest, trace_sha256=digest))

    def test_reject_incomplete_or_unmatched_profiles(self):
        raw, manifest = fixture()
        reference = reference_capture(raw, manifest)
        with self.assertRaises(ValueError):
            reference_capture(raw, dict(manifest, boot_cpu_window=[FIRST, LAST-1]))
        with self.assertRaises(ValueError):
            mame_dispatches(raw.decode().replace("dropped=0", "dropped=1").splitlines())
        for key, value in (("adc_scan_values", [1]*8), ("bus_cost_profile", "an1x-wait-profile"),
                           ("midi_input_events_consumed", 1)):
            with self.subTest(key=key), self.assertRaises(ValueError):
                compare(reference, dict(native(reference), **{key: value}))
        report = native(reference)
        report["startup_prefix_window"]["dropped"] = 1
        with self.assertRaises(ValueError):
            compare(reference, report)


if __name__ == "__main__":
    unittest.main()
