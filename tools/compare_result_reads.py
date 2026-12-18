#!/usr/bin/env python3
"""Compare bounded ADC result and SCI status/receive reads with pinned MAME."""
import argparse
import hashlib
import json
from pathlib import Path
import re

from compare_init_writes import FIELDS, CONT_FIELDS, first_difference
from compare_timer_preroll import validate_native_profile

FIRST = 65_442_118
PER_GROUP = 8
BEGIN = f"RESULT_READ_BEGIN version=1 capacity_per_group={PER_GROUP} first_cycle={FIRST}"
READ = re.compile(r"RESULT_READ seq=(\d+) address=([0-9a-f]{6}) data=([0-9a-f]{4}) "
                  r"mask=([0-9a-f]{4}) pc=([0-9a-f]{6}) ccr=([0-9a-f]{2}) cycle=(\d+)$")
CONT = re.compile(r"RESULT_READ_CONT seq=(\d+) pc=([0-9a-f]{6}) opcode=([0-9a-f]{4}) "
                  r"ccr=([0-9a-f]{2}) cycle=(\d+)$")
END = re.compile(r"RESULT_READ_END count=(\d+) adc=(\d+) status=(\d+) receive=(\d+) pending=(\d+)$")
GROUPS = ("adc", "status", "receive")


def group(address):
    if address in range(0xffffe0, 0xffffe8, 2):
        return "adc"
    if address in (0xffffb2, 0xffffba):
        return "status"
    if address in (0xffffb4, 0xffffbc):
        return "receive"
    return None


def validate(events):
    if len(events) > 3 * PER_GROUP:
        raise ValueError("Too many result reads")
    counts, last = dict.fromkeys(GROUPS, 0), FIRST
    for event in events:
        if set(event) != set(FIELDS) | {"continuation"}:
            raise ValueError("Invalid result-read fields")
        address, data, mask, pc, ccr, cycle = (event[k] for k in ("address", "data", "mask", "pc", "ccr", "cycle"))
        g = group(address)
        if (g is None or mask not in (0xff00, 0x00ff, 0xffff) or not 0 <= data <= 0xffff or
                data & ~mask or not 0 <= pc <= 0xffffff or not 0 <= ccr <= 255 or cycle < last):
            raise ValueError("Invalid result-read address, lane, value, flags or time")
        counts[g] += 1
        if counts[g] > PER_GROUP:
            raise ValueError("Result-read group quota exceeded")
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
        if "YAMANIX RESULT_READ" not in line:
            continue
        body = line.split("YAMANIX ", 1)[1].strip()
        if ended:
            raise ValueError("Result-read records after footer")
        if body == BEGIN:
            if begun:
                raise ValueError("Repeated result-read header")
            begun = True
            continue
        if not begun:
            raise ValueError("Result-read header missing")
        if match := END.fullmatch(body):
            count, adc, status, receive, pending = map(int, match.groups())
            counts = validate(events)
            if (count, adc, status, receive, pending) != (len(events), counts["adc"], counts["status"], counts["receive"], 0):
                raise ValueError("Incomplete result-read capture")
            ended = True
        elif match := READ.fullmatch(body):
            seq, address, data, mask, pc, ccr, cycle = match.groups()
            if int(seq) != len(events) or len(events) >= 3 * PER_GROUP:
                raise ValueError("Invalid result-read sequence")
            events.append(dict(address=int(address, 16), data=int(data, 16), mask=int(mask, 16),
                               pc=int(pc, 16), ccr=int(ccr, 16), cycle=int(cycle), continuation=None))
        elif match := CONT.fullmatch(body):
            seq, pc, opcode, ccr, cycle = match.groups()
            if int(seq) >= len(events) or events[int(seq)]["continuation"] is not None:
                raise ValueError("Invalid result-read continuation")
            events[int(seq)]["continuation"] = dict(pc=int(pc, 16), opcode=int(opcode, 16),
                                                    ccr=int(ccr, 16), cycle=int(cycle))
        else:
            raise ValueError("Malformed result-read record")
    if not ended:
        raise ValueError("Result-read completion footer missing")
    return events


def native_events(report):
    validate_native_profile(report, fixed_two_cycle=True)
    capture = report.get("result_read_observations")
    if not capture or capture.get("capacity_per_group") != PER_GROUP or capture.get("first_cycle") != FIRST:
        raise ValueError("Native result-read observer contract missing")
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
                manifest.get("result_read_observation_enabled") is not True or
                manifest.get("dms_board") != "absent" or manifest.get("midi_input") is not None):
            raise ValueError("MAME manifest or matched input profile differs")
        reference = mame_events(raw.decode().splitlines())
        counts = validate(reference)
        if counts != dict.fromkeys(GROUPS, PER_GROUP):
            raise ValueError("Reference did not reach all bounded result-read groups")
        comparisons = []
        for path in args.native_report:
            actual = native_events(json.loads(path.read_text()))
            comparisons.append(dict(events=len(actual), first_difference=first_difference(reference, actual)))
        print(json.dumps(dict(first_cycle=FIRST, capacity_per_group=PER_GROUP, reference_counts=counts,
                              first_by_group={g: next(e for e in reference if group(e["address"]) == g) for g in GROUPS},
                              comparisons=comparisons, hardware_validated=False), indent=2))
        if any(c["first_difference"] is not None for c in comparisons):
            raise SystemExit(1)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(2, f"Invalid capture: {error}\n")


if __name__ == "__main__":
    main()
