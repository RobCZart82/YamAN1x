import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from compare_timer_preroll import (
    TSTR_FIELDS, compare_window, cycles_at_16mhz, first_difference, mame_events,
    mame_window, native_events, validate_native_profile,
)


class TimerComparisonTests(unittest.TestCase):
    def test_address_value_flags_and_timing_are_independent(self):
        reference = dict(address=0xffff60, width=1, value=255, pc=0x100, ccr=0x21, cycle=40)
        self.assertIsNone(first_difference(reference, reference, TSTR_FIELDS))
        for field in TSTR_FIELDS:
            with self.subTest(field=field):
                actual = dict(reference, **{field: reference[field] + 1})
                self.assertEqual(first_difference(reference, actual, TSTR_FIELDS)["field"], field)

    def test_mame_hex_vector_and_nanosecond_conversion(self):
        lines = [
            "YAMANIX PANEL_PROFILE profile=idle-experiment hardware_validated=0",
            "YAMANIX BOOT_IRQ seq=0 kind=tstr value=ff pc=000100 ccr=21 mask=ff00 time_ns=250",
            "YAMANIX BOOT_IRQ seq=1 kind=request value=28 pc=000102 ccr=21 mask=0000 time_ns=500",
            "YAMANIX BOOT_IRQ seq=2 kind=accepted value=28 pc=000200 ccr=e1 mask=0000 time_ns=625",
            "YAMANIX BOOT_IRQ_END count=3 dropped=0 pending=0",
        ]
        events = mame_events(lines)
        self.assertEqual(events["tstr"], dict(address=0xffff60, width=1, value=255,
                                              pc=0x100, ccr=0x21, cycle=4))
        self.assertEqual(events["request"], dict(vector=40, cycle=8))
        self.assertEqual(events["accepted"], dict(vector=40, handler_pc=0x200, ccr=0xe1, cycle=10))
        self.assertEqual(cycles_at_16mhz(63), 1)
        with self.assertRaises(ValueError):
            mame_events([lines[0], lines[1].replace("ff00", "00ff"), *lines[2:]])
        with self.assertRaises(ValueError):
            mame_events(lines[:-1])

    def test_dispatch_continuation_and_relative_timing(self):
        reference = mame_window([
            "YAMANIX BOOT_WINDOW seq=0 pc=000100 opcode=1234 ccr=21 cpu_cycle=10",
            "YAMANIX BOOT_WINDOW seq=1 pc=000102 opcode=5678 ccr=29 cpu_cycle=12",
        ])
        actual = [dict(pc=0x100, opcode=0x1234, raw_ccr=0x21, cycle=30),
                  dict(pc=0x102, opcode=0x5678, raw_ccr=0x29, cycle=32)]
        self.assertIsNone(compare_window(reference, actual, 0x100))
        for field, key in (("pc", "pc"), ("opcode", "opcode"), ("ccr", "raw_ccr"),
                           ("relative_cycle", "cycle")):
            with self.subTest(field=field):
                changed = [dict(e) for e in actual]
                changed[1][key] += 1
                self.assertEqual(compare_window(reference, changed, 0x100)["field"], field)
        with self.assertRaises(ValueError):
            compare_window(reference, actual, 0x200)

    def test_irq_cpu_time_and_first_dispatch_are_separate(self):
        lines = [
            "YAMANIX PANEL_PROFILE profile=idle-experiment hardware_validated=0",
            "YAMANIX BOOT_IRQ seq=0 kind=tstr value=ff pc=000100 ccr=21 mask=ff00 time_ns=250",
            "YAMANIX BOOT_IRQ seq=1 kind=request value=28 pc=000102 ccr=21 mask=0000 time_ns=500",
            "YAMANIX BOOT_IRQ seq=2 kind=accepted value=28 pc=000200 ccr=e1 mask=0000 time_ns=625",
            "YAMANIX BOOT_IRQ seq=3 kind=dispatch value=1234 pc=000200 ccr=e1 mask=0000 time_ns=750",
            "YAMANIX BOOT_IRQ_END count=4 dropped=0 pending=0",
        ]
        expected = mame_events(lines, True)
        self.assertEqual(expected["accepted"]["cycle"], 10)
        self.assertEqual(expected["dispatch"], dict(pc=0x200, opcode=0x1234, ccr=0xe1, cycle=12))
        with self.assertRaises(ValueError):
            mame_events(lines[:4] + lines[5:], True)
        report = dict(status="cycle_limit", cpu_failed=False, completed_slice_cycles=64,
                      cycles_requested=64, lcd_profile="lcd-meg-vop3-idle-panel-experiment-16mhz",
                      adc_scan_values=[0]*8, vop3_profile="native-registers-experimental-upload-and-level",
                      vop3_sample_clock_hz=0, midi_byte_schedule=None, rom_view="swap16",
                      tstr_observations=dict(dropped=0, writes=[dict(address=0xffff60, width=1,
                          value=255, before=dict(pc=0x100), raw_ccr=0x21, cycle=4)]),
                      irq_observations=dict(dropped=0, events=[
                          dict(kind="request", vector=40, bus_cycle=8),
                          dict(kind="accepted", vector=40, handler_pc=0x200, raw_ccr=0xe1,
                               bus_cycle=8, cpu_cycle=10)]),
                      startup_prefix_window=dict(first_cycle=8, last_cycle=20, dropped=0), startup_prefix=[
                          dict(pc=0x200, opcode=0x1234, raw_ccr=0xe1, cpu_cycle=12)])
        self.assertEqual(native_events(report)["accepted"]["cycle"], 8)
        actual = native_events(report, cpu_acceptance_cycle=True)
        self.assertEqual(actual, expected)
        for field in ("pc", "opcode", "ccr", "cycle"):
            changed = dict(actual["dispatch"], **{field: actual["dispatch"][field] + 1})
            self.assertEqual(first_difference(expected["dispatch"], changed,
                ("pc", "opcode", "ccr", "cycle"))["field"], field)
        report["startup_prefix_window"]["first_cycle"] = 9
        with self.assertRaises(ValueError):
            native_events(report, cpu_acceptance_cycle=True)
        report["startup_prefix_window"]["first_cycle"] = 8
        report["irq_observations"]["events"][1]["cpu_cycle"] = 7
        with self.assertRaises(ValueError):
            native_events(report, cpu_acceptance_cycle=True)
        del report["irq_observations"]["events"][1]["cpu_cycle"]
        with self.assertRaises(ValueError):
            native_events(report, cpu_acceptance_cycle=True)

    def test_native_incomplete_capture_is_rejected(self):
        with self.assertRaises(ValueError):
            native_events(dict(status="fault", cpu_failed=True))

    def test_bus_cost_requires_explicit_matching_control(self):
        report = dict(status="cycle_limit", cpu_failed=False, completed_slice_cycles=64,
                      cycles_requested=64, lcd_profile="lcd-meg-vop3-idle-panel-experiment-16mhz",
                      adc_scan_values=[0]*8, vop3_profile="native-registers-experimental-upload-and-level",
                      vop3_sample_clock_hz=0, midi_byte_schedule=None, rom_view="swap16")
        validate_native_profile(report)
        with self.assertRaises(ValueError):
            validate_native_profile(report, True)
        report["bus_cost_profile"] = "fixed-two-cycle-control"
        with self.assertRaises(ValueError):
            validate_native_profile(report)
        validate_native_profile(report, True)
        report["bus_cost_profile"] = "unknown"
        with self.assertRaises(ValueError):
            validate_native_profile(report, True)


if __name__ == "__main__":
    unittest.main()
