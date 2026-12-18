#!/usr/bin/env python3
"""Compare bounded ADC/SCI configuration writes with the pinned MAME observer."""
import argparse
import hashlib
import json
from pathlib import Path
import re

from compare_timer_preroll import validate_native_profile

FIRST = 65_442_118
CAPACITY = 32
WRITE = re.compile(r"INIT_WRITE seq=(\d+) address=([0-9a-f]{6}) data=([0-9a-f]{4}) "
                   r"mask=([0-9a-f]{4}) pc=([0-9a-f]{6}) ccr=([0-9a-f]{2}) cycle=(\d+)$")
CONT = re.compile(r"INIT_WRITE_CONT seq=(\d+) pc=([0-9a-f]{6}) opcode=([0-9a-f]{4}) "
                  r"ccr=([0-9a-f]{2}) cycle=(\d+)$")
END = re.compile(r"INIT_WRITE_END count=(\d+) pending=(\d+) limit_reached=(\d+)$")
BEGIN = f"INIT_WRITE_BEGIN version=1 capacity={CAPACITY} first_cycle={FIRST}"
FIELDS = ("address", "mask", "data", "pc", "ccr", "cycle")
CONT_FIELDS = ("pc", "opcode", "ccr", "cycle")


def selected(address, mask):
    return bool(mask and (address in (0xffffb0, 0xffffb8) or
                (address in (0xffffb2, 0xffffba, 0xffffe8) and mask & 0xff00)))


def validate(events, first=FIRST, last_cycle=None):
    if not events or len(events) > CAPACITY:
        raise ValueError("Missing or excessive initialization writes")
    last = first
    for event in events:
        if set(event) != set(FIELDS) | {"continuation"}:
            raise ValueError("Invalid initialization write fields")
        address, data, mask, pc, ccr, cycle = (event[k] for k in ("address", "data", "mask", "pc", "ccr", "cycle"))
        if (address & 1 or not selected(address, mask) or mask not in (0xff00, 0x00ff, 0xffff)
                or data & ~mask or not 0 <= pc <= 0xffffff or not 0 <= ccr <= 255 or cycle < last
                or (last_cycle is not None and cycle > last_cycle)):
            raise ValueError("Invalid initialization write address, mask, data, flags or time")
        continuation = event["continuation"]
        if (not isinstance(continuation, dict) or set(continuation) != set(CONT_FIELDS)
                or not 0 <= continuation["pc"] <= 0xffffff or not 0 <= continuation["opcode"] <= 0xffff
                or not 0 <= continuation["ccr"] <= 255 or continuation["cycle"] < cycle):
            raise ValueError("Missing or invalid following dispatch")
        last = cycle
    return events


def mame_events(lines, first=FIRST, last=None):
    begun, ended, events = False, False, []
    for line in lines:
        if "YAMANIX INIT_WRITE" not in line:
            continue
        body = line.split("YAMANIX ", 1)[1].strip()
        if ended:
            raise ValueError("Initialization records after footer")
        if body == f"INIT_WRITE_BEGIN version=1 capacity={CAPACITY} first_cycle={first}":
            if begun:
                raise ValueError("Repeated initialization header")
            begun = True
            continue
        if not begun:
            raise ValueError("Initialization header missing")
        if match := END.fullmatch(body):
            count, pending, limit = map(int, match.groups())
            if count != len(events) or pending or limit != int(count == CAPACITY):
                raise ValueError("Incomplete initialization capture")
            ended = True
        elif match := WRITE.fullmatch(body):
            seq, address, data, mask, pc, ccr, cycle = match.groups()
            if int(seq) != len(events) or len(events) == CAPACITY:
                raise ValueError("Invalid initialization sequence")
            events.append(dict(address=int(address, 16), data=int(data, 16), mask=int(mask, 16),
                               pc=int(pc, 16), ccr=int(ccr, 16), cycle=int(cycle), continuation=None))
        elif match := CONT.fullmatch(body):
            seq, pc, opcode, ccr, cycle = match.groups()
            if int(seq) >= len(events) or events[int(seq)]["continuation"] is not None:
                raise ValueError("Invalid following-dispatch sequence")
            events[int(seq)]["continuation"] = dict(pc=int(pc, 16), opcode=int(opcode, 16),
                                                     ccr=int(ccr, 16), cycle=int(cycle))
        else:
            raise ValueError("Malformed initialization record")
    if not ended:
        raise ValueError("Initialization completion footer missing")
    return validate(events, first, last)


def native_events(report, first=FIRST, last=None):
    validate_native_profile(report, fixed_two_cycle=True)
    capture = report.get("init_write_observations")
    if not capture or capture.get("capacity") != CAPACITY or capture.get("first_cycle") != first:
        raise ValueError("Native initialization observer contract missing")
    if last is not None and capture.get("last_cycle") != last:
        raise ValueError("Native initialization window differs")
    if last is None and "last_cycle" in capture:
        raise ValueError("Unexpected native initialization window")
    return validate(capture["events"], first, last)


def first_difference(reference, actual):
    for index, (expected, observed) in enumerate(zip(reference, actual)):
        for field in FIELDS:
            if expected[field] != observed[field]:
                return dict(index=index, field=field, mame=expected[field], project=observed[field])
        for field in CONT_FIELDS:
            if expected["continuation"][field] != observed["continuation"][field]:
                return dict(index=index, field="continuation." + field,
                            mame=expected["continuation"][field], project=observed["continuation"][field])
    if len(reference) != len(actual):
        return dict(index=min(len(reference), len(actual)), field="length",
                    mame=len(reference), project=len(actual))
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mame-trace", type=Path, required=True)
    parser.add_argument("--mame-manifest", type=Path, required=True)
    parser.add_argument("--native-report", type=Path, action="append", required=True)
    args = parser.parse_args()
    try:
        raw = args.mame_trace.read_bytes()
        manifest = json.loads(args.mame_manifest.read_text())
        if (manifest.get("trace_sha256") != hashlib.sha256(raw).hexdigest()
                or manifest.get("returncode") != 0
                or manifest.get("live_bridge_completed") is not True
                or manifest["rom_identity"].get("sha256") != "4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe"
                or not manifest["rom_identity"]["matches_known_an1x_104"]
                or manifest.get("panel_profile") != "idle-experiment"
                or manifest.get("dsp_profile") != "firmware-contract"
                or manifest.get("eg_readback") != "an1x-level-experiment"
                or manifest.get("dsp_sample_execution") is not False
                or manifest.get("init_write_observation_enabled") is not True
                or manifest.get("dms_board") != "absent"
                or manifest.get("midi_input") is not None):
            raise ValueError("MAME manifest or matched input profile differs")
        reference = mame_events(raw.decode().splitlines())
        if (len(reference) != CAPACITY or not any(e["address"] == 0xffffe8 for e in reference)
                or not any(e["address"] != 0xffffe8 for e in reference)):
            raise ValueError("Reference did not reach the bounded ADC and SCI write window")
        reports = [json.loads(path.read_text()) for path in args.native_report]
        comparisons = []
        for report in reports:
            if report.get("adc_scan_values") != [0]*8:
                raise ValueError("Native ADC input differs from MAME zero control")
            actual = native_events(report)
            comparisons.append(dict(events=len(actual), first_difference=first_difference(reference, actual)))
        print(json.dumps(dict(first_cycle=FIRST, capacity=CAPACITY, reference_events=len(reference),
                              adc_writes=sum(e["address"] == 0xffffe8 for e in reference),
                              sci_writes=sum(e["address"] != 0xffffe8 for e in reference),
                              first_adc=next((e for e in reference if e["address"] == 0xffffe8), None),
                              first_sci=next((e for e in reference if e["address"] != 0xffffe8), None),
                              comparisons=comparisons, hardware_validated=False), indent=2))
        if any(c["first_difference"] is not None for c in comparisons):
            raise SystemExit(1)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(2, f"Invalid capture: {error}\n")


if __name__ == "__main__":
    main()
