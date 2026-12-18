#!/usr/bin/env python3
"""Compare the bounded SCI0 reset writes with the pinned MAME capture."""
import argparse
import hashlib
import json
from pathlib import Path

from compare_init_writes import CAPACITY, first_difference, mame_events, native_events

FIRST, LAST = 300, 550
ROM_SHA256 = "4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe"


def reference_events(raw, manifest):
    if (manifest.get("trace_sha256") != hashlib.sha256(raw).hexdigest()
            or manifest.get("returncode") != 0 or manifest.get("live_bridge_completed") is not True
            or manifest["rom_identity"].get("sha256") != ROM_SHA256
            or manifest["rom_identity"].get("matches_known_an1x_104") is not True
            or manifest.get("panel_profile") != "idle-experiment"
            or manifest.get("dsp_profile") != "firmware-contract"
            or manifest.get("eg_readback") != "an1x-level-experiment"
            or manifest.get("dsp_sample_execution") is not False
            or manifest.get("init_write_observation_enabled") is not True
            or manifest.get("init_write_window") != [FIRST, LAST]
            or manifest.get("dms_board") != "absent" or manifest.get("midi_input") is not None
            or manifest.get("midi_control") is not None):
        raise ValueError("MAME manifest or matched inputs differ")
    events = mame_events(raw.decode().splitlines(), FIRST, LAST)
    if len(events) == CAPACITY:
        raise ValueError("The reference reached its capture limit")
    control = [e for e in events if e["address"] == 0xffffb2]
    if len(control) != 1 or control[0] != dict(
            address=0xffffb2, mask=0xff00, data=0, pc=0x000ad4, ccr=0xc4, cycle=366,
            continuation=dict(pc=0x000ad4, opcode=0xf80f, ccr=0xc4, cycle=366)):
        raise ValueError("Reference lacks the expected SCI0 reset write and dispatch context")
    return events


def compare(reference, report):
    if (report.get("completed_slice_cycles", 0) <= LAST or
            report.get("midi_input_events_consumed") != 0):
        raise ValueError("Native capture did not complete the matched window")
    actual = native_events(report, FIRST, LAST)
    return dict(events=len(actual), first_difference=first_difference(reference, actual))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mame-trace", type=Path, required=True)
    parser.add_argument("--mame-manifest", type=Path, required=True)
    parser.add_argument("--native-report", type=Path, action="append", required=True)
    args = parser.parse_args()
    try:
        raw = args.mame_trace.read_bytes()
        manifest = json.loads(args.mame_manifest.read_text())
        reference = reference_events(raw, manifest)
        results = [compare(reference, json.loads(path.read_text())) for path in args.native_report]
        print(json.dumps(dict(window=[FIRST, LAST], reference_events=len(reference),
                              sci0_reset=next(e for e in reference if e["address"] == 0xffffb2),
                              comparisons=results, hardware_validated=False), indent=2))
        if any(result["first_difference"] is not None for result in results):
            raise SystemExit(1)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(2, f"Invalid capture: {error}\n")


if __name__ == "__main__":
    main()
