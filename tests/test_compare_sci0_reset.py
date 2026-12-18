import copy
import hashlib
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from compare_sci0_reset import FIRST, LAST, ROM_SHA256, compare, reference_events


def fixture():
    raw = ("YAMANIX INIT_WRITE_BEGIN version=1 capacity=32 first_cycle=300\n"
           "YAMANIX INIT_WRITE seq=0 address=ffffb2 data=0000 mask=ff00 pc=000ad4 ccr=c4 cycle=366\n"
           "YAMANIX INIT_WRITE_CONT seq=0 pc=000ad4 opcode=f80f ccr=c4 cycle=366\n"
           "YAMANIX INIT_WRITE_END count=1 pending=0 limit_reached=0\n").encode()
    manifest = dict(trace_sha256=hashlib.sha256(raw).hexdigest(), returncode=0,
                    live_bridge_completed=True, rom_identity=dict(sha256=ROM_SHA256, matches_known_an1x_104=True),
                    panel_profile="idle-experiment", dsp_profile="firmware-contract",
                    eg_readback="an1x-level-experiment", dsp_sample_execution=False,
                    init_write_observation_enabled=True, init_write_window=[FIRST, LAST],
                    dms_board="absent", midi_input=None, midi_control=None)
    return raw, manifest


def native(events):
    return dict(status="cycle_limit", cpu_failed=False, completed_slice_cycles=2000,
                cycles_requested=2000, lcd_profile="lcd-meg-vop3-idle-panel-experiment-16mhz",
                adc_scan_values=[0]*8, vop3_profile="native-registers-experimental-upload-and-level",
                vop3_sample_clock_hz=0, midi_byte_schedule=None, rom_view="swap16",
                bus_cost_profile="fixed-two-cycle-control", midi_input_events_consumed=0,
                init_write_observations=dict(capacity=32, first_cycle=FIRST, last_cycle=LAST,
                                             events=copy.deepcopy(events)))


class Sci0ResetTests(unittest.TestCase):
    def test_reference_identity_and_positive_control(self):
        raw, manifest = fixture()
        self.assertEqual(len(reference_events(raw, manifest)), 1)
        for key, value in (("trace_sha256", "bad"), ("init_write_window", [301, LAST]),
                           ("midi_control", "note-on-90-3c-64"), ("panel_profile", "unmapped"),
                           ("live_bridge_completed", False)):
            with self.subTest(key=key), self.assertRaises(ValueError):
                reference_events(raw, dict(manifest, **{key: value}))
        changed = raw.replace(b"data=0000", b"data=4000")
        with self.assertRaises(ValueError):
            reference_events(changed, dict(manifest, trace_sha256=hashlib.sha256(changed).hexdigest()))

    def test_independent_comparison_fields(self):
        raw, manifest = fixture()
        reference = reference_events(raw, manifest)
        self.assertIsNone(compare(reference, native(reference))["first_difference"])
        for field in ("address", "mask", "data", "pc", "ccr", "cycle"):
            report = native(reference)
            event = report["init_write_observations"]["events"][0]
            # Change valid values where possible. Invalid lanes/addresses must be rejected.
            if field == "address":
                event[field] = 0xffffb0
            elif field == "mask":
                event[field] = 0xffff
            elif field == "data":
                event[field] = 0x100
            else:
                event[field] += 1
                if field == "cycle":
                    event["continuation"]["cycle"] += 1
            self.assertEqual(compare(reference, report)["first_difference"]["field"], field)
        for field in ("pc", "opcode", "ccr", "cycle"):
            report = native(reference)
            report["init_write_observations"]["events"][0]["continuation"][field] += 1
            self.assertEqual(compare(reference, report)["first_difference"]["field"], "continuation." + field)

    def test_unmatched_inputs_and_incomplete_capture_rejected(self):
        raw, manifest = fixture()
        reference = reference_events(raw, manifest)
        for key, value in (("completed_slice_cycles", 550), ("midi_input_events_consumed", 1),
                           ("adc_scan_values", [1]*8), ("bus_cost_profile", "an1x-wait-profile")):
            with self.subTest(key=key), self.assertRaises(ValueError):
                compare(reference, dict(native(reference), **{key: value}))
        report = native(reference)
        report["init_write_observations"]["last_cycle"] = 551
        with self.assertRaises(ValueError):
            compare(reference, report)


if __name__ == "__main__":
    unittest.main()
