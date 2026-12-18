#!/usr/bin/env python3
"""Compare bounded ADC/SCI readbacks and their following dispatches."""
import argparse
import hashlib
import json
from pathlib import Path
import re

from compare_init_writes import FIELDS, CONT_FIELDS, first_difference
from compare_timer_preroll import validate_native_profile

FIRST = 65_442_118
PER_DEVICE = 16
BEGIN = f"INIT_READ_BEGIN version=1 capacity_per_device={PER_DEVICE} first_cycle={FIRST}"
READ = re.compile(r"INIT_READ seq=(\d+) address=([0-9a-f]{6}) data=([0-9a-f]{4}) "
                  r"mask=([0-9a-f]{4}) pc=([0-9a-f]{6}) ccr=([0-9a-f]{2}) cycle=(\d+)$")
CONT = re.compile(r"INIT_READ_CONT seq=(\d+) pc=([0-9a-f]{6}) opcode=([0-9a-f]{4}) "
                  r"ccr=([0-9a-f]{2}) cycle=(\d+)$")
END = re.compile(r"INIT_READ_END count=(\d+) adc=(\d+) sci=(\d+) pending=(\d+)$")


def device(address):
    if address in range(0xffffe0, 0xffffea, 2):
        return "adc"
    if address in (*range(0xffffb0, 0xffffb6, 2), *range(0xffffb8, 0xffffbe, 2)):
        return "sci"
    return None


def validate(events):
    if len(events) > 2 * PER_DEVICE:
        raise ValueError("Too many initialization reads")
    counts, last = {"adc": 0, "sci": 0}, FIRST
    for event in events:
        if set(event) != set(FIELDS) | {"continuation"}:
            raise ValueError("Invalid read fields")
        address, data, mask, pc, ccr, cycle = (event[k] for k in ("address", "data", "mask", "pc", "ccr", "cycle"))
        d = device(address)
        if (d is None or mask not in (0xff00, 0x00ff, 0xffff) or not 0 <= data <= 0xffff or
                data & ~mask or not 0 <= pc <= 0xffffff or not 0 <= ccr <= 255 or cycle < last):
            raise ValueError("Invalid read address, lane, value, flags or time")
        counts[d] += 1
        if counts[d] > PER_DEVICE:
            raise ValueError("Device read quota exceeded")
        cont = event["continuation"]
        if (not isinstance(cont, dict) or set(cont) != set(CONT_FIELDS) or
                not 0 <= cont["pc"] <= 0xffffff or not 0 <= cont["opcode"] <= 0xffff or
                not 0 <= cont["ccr"] <= 255 or cont["cycle"] < cycle):
            raise ValueError("Missing or invalid following dispatch")
        last = cycle
    return counts


def mame_events(lines):
    begun, ended, events = False, False, []
    for line in lines:
        if "YAMANIX INIT_READ" not in line:
            continue
        body = line.split("YAMANIX ", 1)[1].strip()
        if ended:
            raise ValueError("Read records after footer")
        if body == BEGIN:
            if begun:
                raise ValueError("Repeated read header")
            begun = True
            continue
        if not begun:
            raise ValueError("Read header missing")
        if match := END.fullmatch(body):
            count, adc, sci, pending = map(int, match.groups())
            counts = validate(events)
            if (count, adc, sci, pending) != (len(events), counts["adc"], counts["sci"], 0):
                raise ValueError("Incomplete read capture")
            ended = True
        elif match := READ.fullmatch(body):
            seq, address, data, mask, pc, ccr, cycle = match.groups()
            if int(seq) != len(events) or len(events) >= 2 * PER_DEVICE:
                raise ValueError("Invalid read sequence")
            events.append(dict(address=int(address, 16), data=int(data, 16), mask=int(mask, 16),
                               pc=int(pc, 16), ccr=int(ccr, 16), cycle=int(cycle), continuation=None))
        elif match := CONT.fullmatch(body):
            seq, pc, opcode, ccr, cycle = match.groups()
            if int(seq) >= len(events) or events[int(seq)]["continuation"] is not None:
                raise ValueError("Invalid read continuation")
            events[int(seq)]["continuation"] = dict(pc=int(pc, 16), opcode=int(opcode, 16),
                                                    ccr=int(ccr, 16), cycle=int(cycle))
        else:
            raise ValueError("Malformed read record")
    if not ended:
        raise ValueError("Read completion footer missing")
    return events


def native_events(report):
    validate_native_profile(report, fixed_two_cycle=True)
    capture = report.get("init_read_observations")
    if not capture or capture.get("capacity_per_device") != PER_DEVICE or capture.get("first_cycle") != FIRST:
        raise ValueError("Native read observer contract missing")
    validate(capture["events"])
    return capture["events"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mame-trace", type=Path, required=True)
    parser.add_argument("--mame-manifest", type=Path, required=True)
    parser.add_argument("--native-report", type=Path, action="append", required=True)
    args = parser.parse_args()
    try:
        raw = args.mame_trace.read_bytes()
        manifest = json.loads(args.mame_manifest.read_text())
        if (manifest.get("trace_sha256") != hashlib.sha256(raw).hexdigest() or
                manifest.get("returncode") != 0 or manifest.get("live_bridge_completed") is not True or
                manifest["rom_identity"].get("sha256") != "4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe" or
                not manifest["rom_identity"].get("matches_known_an1x_104") or
                manifest.get("panel_profile") != "idle-experiment" or
                manifest.get("dsp_profile") != "firmware-contract" or
                manifest.get("eg_readback") != "an1x-level-experiment" or
                manifest.get("dsp_sample_execution") is not False or
                manifest.get("init_read_observation_enabled") is not True or
                manifest.get("dms_board") != "absent" or manifest.get("midi_input") is not None):
            raise ValueError("MAME manifest or matched input profile differs")
        reference = mame_events(raw.decode().splitlines())
        counts = validate(reference)
        if counts != {"adc": PER_DEVICE, "sci": PER_DEVICE}:
            raise ValueError("Reference did not reach both bounded device windows")
        comparisons = []
        for path in args.native_report:
            actual = native_events(json.loads(path.read_text()))
            comparisons.append(dict(events=len(actual), first_difference=first_difference(reference, actual)))
        print(json.dumps(dict(first_cycle=FIRST, capacity_per_device=PER_DEVICE, reference_counts=counts,
                              first_adc=next(e for e in reference if device(e["address"]) == "adc"),
                              first_sci=next(e for e in reference if device(e["address"]) == "sci"),
                              comparisons=comparisons, hardware_validated=False), indent=2))
        if any(c["first_difference"] is not None for c in comparisons):
            raise SystemExit(1)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(2, f"Invalid capture: {error}\n")


if __name__ == "__main__":
    main()
