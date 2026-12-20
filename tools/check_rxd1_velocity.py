"""Verify the bounded 2026-12-20 velocity replay using local probe outputs."""
import argparse
import hashlib
import json
from pathlib import Path

# SHA-256 of ordered, masked reference lines including final LF.
REFERENCE = {
    "idle": "d7ae0781735c7e6d3e4fcc5be933dfd4c43aa0b859ead8f2ac9b022ea5896dda",
    "zero": "adef3500a7e32c5236030304525ba93a3c21daa171a83a3d5d8bdc083d48b672",
    "note": "34a893a758233de2659b67e359f1382e05c8476488e57651d65268b179224597",
}


def check_branch(profile, events):
    rows = [(e["cpu_cycle"], e["pc"], e["opcode"], e["raw_ccr"])
            for e in events if 95025412 <= e["cpu_cycle"] <= 95025416]
    if profile == "idle":
        if any(e["pc"] == 0x59854 for e in events):
            raise ValueError("Unexpected velocity branch")
        return
    flags, target, opcode = {"zero": (0x25, 0x5985e, 0x5e06),
                             "note": (0x21, 0x59856, 0x6868)}[profile]
    if rows != [(95025412, 0x59854, 0x4708, flags), (95025416, target, opcode, flags)]:
        raise ValueError("Velocity branch or continuation differs")


def check(profile, report, trace):
    window = report["startup_prefix_window"]
    if (report["status"] != "cycle_limit" or report["completed_slice_cycles"] != 95060000
            or window["dropped"] or window["first_cycle"] != 95025260
            or window["last_cycle"] != 95025560
            or len(report["startup_prefix"]) != {"idle": 56, "zero": 46, "note": 50}[profile]):
        raise ValueError("Incomplete velocity window")
    schedule = None if profile == "idle" else [
        dict(cycle=95000000, byte=144), dict(cycle=95005120, byte=60),
        dict(cycle=95010240, byte=100 if profile == "note" else 0)]
    if (report["midi_byte_schedule"] != schedule
            or report["midi_rx_channel"] != (1 if schedule else None)
            or report["midi_input_events_consumed"] != (30 if schedule else 0)):
        raise ValueError("Unexpected input")
    check_branch(profile, report["startup_prefix"])
    if hashlib.sha256(trace).hexdigest() != REFERENCE[profile]:
        raise ValueError("Buffer or VOP3 accesses differ")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", choices=REFERENCE)
    parser.add_argument("report", type=Path)
    parser.add_argument("trace", type=Path)
    args = parser.parse_args()
    check(args.profile, json.loads(args.report.read_text()), args.trace.read_bytes())
