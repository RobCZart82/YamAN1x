#!/usr/bin/env python3
"""Compare a bounded SCI0 boundary using an explicitly matched synthetic MIDI input."""
import argparse
import hashlib
import json
from pathlib import Path
import re

FIRST, LAST, QUOTA = 160000000, 176000000, 8
BYTES = (0x90, 0x3c, 0x64)
SCHEDULE = [dict(cycle=160000256 + 5120 * i, byte=b) for i, b in enumerate(BYTES)]
FIELDS = ("group", "address", "mask", "data", "pc", "ccr", "cycle")
CONT = ("pc", "opcode", "ccr", "cycle")
LINE = re.compile(r"MIDI_CONTROL_LINE seq=(\d+) cycle=(\d+) level=([01]) scr=([0-9a-f]{2}) ssr=([0-9a-f]{2})$")
EVENT = re.compile(r"MIDI_BOUNDARY seq=(\d+) group=(\d+) address=([0-9a-f]{6}) "
                   r"data=([0-9a-f]{4}) mask=([0-9a-f]{4}) pc=([0-9a-f]{6}) "
                   r"ccr=([0-9a-f]{2}) cycle=(\d+)$")
CONT_LINE = re.compile(r"MIDI_BOUNDARY_CONT seq=(\d+) pc=([0-9a-f]{6}) "
                       r"opcode=([0-9a-f]{4}) ccr=([0-9a-f]{2}) cycle=(\d+)$")
END = re.compile(r"MIDI_BOUNDARY_END count=(\d+) scr=(\d+) status=(\d+) receive=(\d+) pending=(\d+)$")
BEGIN = f"MIDI_BOUNDARY_BEGIN version=1 first={FIRST} last={LAST} per_group={QUOTA}"


def expected_lines():
    return [(e["cycle"] + 512 * bit, 0 if bit == 0 else 1 if bit == 9
             else (e["byte"] >> (bit - 1)) & 1)
            for e in SCHEDULE for bit in range(10)]


def validate(events):
    counts, previous = [0, 0, 0], FIRST
    for e in events:
        if set(e) != set(FIELDS) | {"continuation"}:
            raise ValueError("Invalid boundary event fields")
        group, address, mask, data, pc, ccr, cycle = (e[k] for k in FIELDS)
        if (group not in range(3) or address != (0xffffb2 if group == 0 else 0xffffb4)
                or mask != (0x00ff if group == 2 else 0xff00)
                or not 0 <= data <= 0xffff or data & ~mask or not 0 <= pc <= 0xffffff
                or not 0 <= ccr <= 255 or not previous <= cycle <= LAST):
            raise ValueError("Invalid boundary address, lane, value, flags or time")
        counts[group] += 1
        if counts[group] > QUOTA:
            raise ValueError("Boundary group quota exceeded")
        c = e["continuation"]
        if (not isinstance(c, dict) or set(c) != set(CONT) or not 0 <= c["pc"] <= 0xffffff
                or not 0 <= c["opcode"] <= 0xffff or not 0 <= c["ccr"] <= 255
                or c["cycle"] < cycle):
            raise ValueError("Missing or invalid following dispatch")
        previous = cycle
    return counts


def mame_capture(lines):
    control, events = [], []
    control_begin = control_end = begin = end = False
    for line in lines:
        if "YAMANIX MIDI_CONTROL" in line:
            body = line.split("YAMANIX ", 1)[1].strip()
            if body == "MIDI_CONTROL_BEGIN profile=note-on-90-3c-64 count=30" and not control_begin:
                control_begin = True
            elif (m := LINE.fullmatch(body)) and control_begin and not control_end:
                seq, cycle, level = map(int, m.groups()[:3])
                scr, ssr = (int(x, 16) for x in m.groups()[3:])
                if seq != len(control):
                    raise ValueError("Invalid MIDI control sequence")
                control.append(dict(cycle=cycle, level=level, scr=scr, ssr=ssr))
            elif body == "MIDI_CONTROL_END count=30" and control_begin and not control_end:
                control_end = True
            else:
                raise ValueError("Malformed MIDI control capture")
        elif "YAMANIX MIDI_BOUNDARY" in line:
            body = line.split("YAMANIX ", 1)[1].strip()
            if body == BEGIN and not begin:
                begin = True
            elif not begin or end:
                raise ValueError("Invalid boundary framing")
            elif m := EVENT.fullmatch(body):
                seq, group, address, data, mask, pc, ccr, cycle = m.groups()
                if int(seq) != len(events):
                    raise ValueError("Invalid boundary sequence")
                events.append(dict(group=int(group), address=int(address, 16), data=int(data, 16),
                                   mask=int(mask, 16), pc=int(pc, 16), ccr=int(ccr, 16),
                                   cycle=int(cycle), continuation=None))
            elif m := CONT_LINE.fullmatch(body):
                seq, pc, opcode, ccr, cycle = m.groups()
                if int(seq) >= len(events) or events[int(seq)]["continuation"] is not None:
                    raise ValueError("Invalid boundary continuation")
                events[int(seq)]["continuation"] = dict(pc=int(pc, 16), opcode=int(opcode, 16),
                                                       ccr=int(ccr, 16), cycle=int(cycle))
            elif m := END.fullmatch(body):
                count, *groups, pending = map(int, m.groups())
                if count != len(events) or groups != validate(events) or pending:
                    raise ValueError("Incomplete boundary capture")
                end = True
            else:
                raise ValueError("Malformed boundary record")
    if (not (control_begin and control_end and begin and end) or
            [(e["cycle"], e["level"]) for e in control] != expected_lines()):
        raise ValueError("MAME control timing, levels or completion differs")
    return control, events


def native_capture(report):
    if (report.get("status") != "cycle_limit" or report.get("cpu_failed")
            or report.get("completed_slice_cycles") != report.get("cycles_requested")
            or report.get("cycles_requested", 0) <= LAST
            or report.get("lcd_profile") != "lcd-meg-vop3-idle-panel-experiment-16mhz"
            or report.get("adc_scan_values") != [0] * 8 or report.get("rom_view") != "swap16"
            or report.get("vop3_profile") != "native-registers-experimental-upload-and-level"
            or report.get("vop3_sample_clock_hz") != 0
            or report.get("bus_cost_profile") != "fixed-two-cycle-control"
            or report.get("midi_byte_schedule") != SCHEDULE
            or report.get("midi_input_events_consumed") != 30):
        raise ValueError("Native input or execution profile differs")
    capture = report.get("midi_boundary_observations")
    if not capture or (capture.get("first"), capture.get("last"), capture.get("per_group")) != (FIRST, LAST, QUOTA):
        raise ValueError("Missing native boundary contract")
    validate(capture["events"])
    snapshots = report.get("midi_input_snapshots")
    if (not isinstance(snapshots, list) or len(snapshots) != 30 or
            [(e.get("cycle"), e.get("level")) for e in snapshots] != expected_lines() or
            any(set(e) != {"cycle", "level", "scr", "ssr"} or
                not 0 <= e["scr"] <= 255 or not 0 <= e["ssr"] <= 255 for e in snapshots)):
        raise ValueError("Native MIDI input snapshots are incomplete")
    return snapshots, capture["events"]


def first_difference(reference, actual):
    for i, (a, b) in enumerate(zip(reference, actual)):
        for field in FIELDS:
            if a[field] != b[field]:
                return dict(index=i, field=field, mame=a[field], project=b[field])
        for field in CONT:
            if a["continuation"][field] != b["continuation"][field]:
                return dict(index=i, field="continuation." + field,
                            mame=a["continuation"][field], project=b["continuation"][field])
    if len(reference) != len(actual):
        return dict(index=min(len(reference), len(actual)), field="length",
                    mame=len(reference), project=len(actual))
    return None


def input_difference(reference, actual):
    for i, (a, b) in enumerate(zip(reference, actual)):
        for field in ("cycle", "level", "scr", "ssr"):
            if a[field] != b[field]:
                return dict(index=i, field=field, mame=a[field], project=b[field], cycle=a["cycle"])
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
                or manifest.get("returncode") != 0 or manifest.get("live_bridge_completed") is not True
                or manifest.get("rom_identity", {}).get("sha256") != "4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe"
                or manifest.get("panel_profile") != "idle-experiment"
                or manifest.get("dsp_profile") != "firmware-contract"
                or manifest.get("eg_readback") != "an1x-level-experiment"
                or manifest.get("dsp_sample_execution") is not False
                or manifest.get("dms_board") != "absent" or manifest.get("midi_input") is not None
                or manifest.get("midi_control") != "note-on-90-3c-64"
                or manifest.get("midi_boundary_observation_enabled") is not True):
            raise ValueError("MAME manifest or matched profile differs")
        reference_inputs, reference = mame_capture(raw.decode().splitlines())
        results, previous = [], None
        for path in args.native_report:
            report = json.loads(path.read_text())
            actual_inputs, actual = native_capture(report)
            if previous is not None and (actual_inputs, actual) != previous:
                raise ValueError("Native slice repeats disagree")
            previous = (actual_inputs, actual)
            results.append(dict(slice_report=path.name, counts=validate(actual),
                                first_input_state_difference=input_difference(reference_inputs, actual_inputs),
                                first_access_difference=first_difference(reference, actual)))
        print(json.dumps(dict(window=[FIRST, LAST], midi_lines=30, mame_counts=validate(reference),
                              comparisons=results, hardware_validated=False), indent=2))
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(2, f"Comparison error: {error}\n")


if __name__ == "__main__":
    main()
