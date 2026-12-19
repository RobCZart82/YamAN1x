#!/usr/bin/env python3
"""Compare the bounded reachable SCI1 setup path against pinned MAME."""
import argparse
import hashlib
import json
from pathlib import Path

from compare_init_writes import first_difference, mame_events, native_events
from compare_sci0_reset import ROM_SHA256
from compare_startup_windows import ROW, END
from compare_timer_preroll import validate_native_profile

FIRST, LAST = 86_732_400, 86_732_700
NATIVE_WINDOW = (FIRST - 60, LAST + 60)
CALLER_WINDOW = (86_732_000, 86_732_524)
CPU_FIELDS = ("pc", "opcode", "ccr", "cycle")


def mame_dispatches(lines, first=FIRST, last=LAST):
    events, footer = [], None
    for line in lines:
        marker = line.find("YAMANIX BOOT_WINDOW")
        if marker < 0:
            continue
        if footer is not None:
            raise ValueError("Dispatch records after footer")
        record = line[marker:].strip()
        if match := END.fullmatch(record):
            footer = tuple(map(int, match.groups()))
        elif match := ROW.fullmatch(record):
            seq, pc, opcode, ccr, cycle, _ = match.groups()
            if int(seq) != len(events) or len(events) >= 128:
                raise ValueError("Invalid dispatch sequence")
            events.append(dict(pc=int(pc, 16), opcode=int(opcode, 16),
                               ccr=int(ccr, 16), cycle=int(cycle)))
        else:
            raise ValueError("Malformed dispatch record")
    if not events or footer != (first, last, len(events), 0):
        raise ValueError("Incomplete or dropped MAME dispatch capture")
    validate_dispatches(events, first, last)
    return events


def validate_dispatches(events, first=FIRST, last=LAST):
    previous = first
    for e in events:
        if (set(e) != set(CPU_FIELDS) or not 0 <= e["pc"] <= 0xffffff
                or not 0 <= e["opcode"] <= 0xffff or not 0 <= e["ccr"] <= 255
                or not previous <= e["cycle"] <= last):
            raise ValueError("Invalid dispatch address, opcode, flags or time")
        previous = e["cycle"]


def reference_capture(raw, manifest, first=FIRST, last=LAST, require_caller=False):
    if (manifest.get("trace_sha256") != hashlib.sha256(raw).hexdigest()
            or manifest.get("returncode") != 0 or manifest.get("live_bridge_completed") is not True
            or manifest["rom_identity"].get("sha256") != ROM_SHA256
            or manifest["rom_identity"].get("matches_known_an1x_104") is not True
            or manifest.get("panel_profile") != "idle-experiment"
            or manifest.get("dsp_profile") != "firmware-contract"
            or manifest.get("eg_readback") != "an1x-level-experiment"
            or manifest.get("dsp_sample_execution") is not False
            or manifest.get("init_write_observation_enabled") is not True
            or manifest.get("init_write_window") != [first, last]
            or manifest.get("boot_cpu_window") != [first, last]
            or manifest.get("dms_board") != "absent" or manifest.get("midi_input") is not None
            or manifest.get("midi_control") is not None):
        raise ValueError("MAME manifest or matched inputs differ")
    lines = raw.decode().splitlines()
    dispatches = mame_dispatches(lines, first, last)
    writes = mame_events(lines, first, last)
    expected = dict(address=0xffffba, mask=0xff00, data=0x7000, pc=0x00f7c8, ccr=0,
                    cycle=86_732_524, continuation=dict(pc=0x00f7c8, opcode=0x5e00,
                                                        ccr=0, cycle=86_732_524))
    if writes != [expected] or not any(e["pc"] == 0x00f7c6 and e["opcode"] == 0x38ba
                                       and e["cycle"] == 86_732_520 for e in dispatches):
        raise ValueError("Reference lacks the SCI1 receive-enable positive control")
    if require_caller:
        # The observed return leads to the call at F124 and then SCI1 setup.
        # These addresses do not establish an SCI0 selection.
        chain = (0x061b12, 0x09ac54, 0x061b16, 0x00f124, 0x00f7b4, 0x00f7c6, 0x00f7c8)
        remaining = iter(dispatches)
        if not all(any(e["pc"] == pc for e in remaining) for pc in chain):
            raise ValueError("Reference lacks the observed SCI1 caller path")
    return dispatches, writes


def compare(reference, report, first=FIRST, last=LAST, native_window=NATIVE_WINDOW):
    validate_native_profile(report, fixed_two_cycle=True)
    if (report.get("completed_slice_cycles", 0) <= native_window[1]
            or report.get("midi_input_events_consumed") != 0):
        raise ValueError("Native capture did not complete the matched window")
    window = report.get("startup_prefix_window")
    if (not window or (window.get("first_cycle"), window.get("last_cycle")) != native_window
            or window.get("capacity") != 128 or window.get("dropped") != 0):
        raise ValueError("Native dispatch window or capacity differs")
    # The native capture is filtered on bus time. Select by CPU time from a
    # wider capture so that the comparison uses the same clock as MAME.
    actual = [dict(pc=e["pc"], opcode=e["opcode"], ccr=e["raw_ccr"], cycle=e["cpu_cycle"])
              for e in report["startup_prefix"] if first <= e["cpu_cycle"] <= last]
    if not actual:
        raise ValueError("Missing native dispatches")
    validate_dispatches(actual, first, last)
    writes = native_events(report, first, last)
    expected_dispatch, expected_writes = reference
    difference = None
    for index, (left, right) in enumerate(zip(expected_dispatch, actual)):
        for field in CPU_FIELDS:
            if left[field] != right[field]:
                difference = dict(index=index, field=field, mame=left[field], project=right[field])
                break
        if difference:
            break
    if difference is None and len(expected_dispatch) != len(actual):
        difference = dict(field="length", mame=len(expected_dispatch), project=len(actual))
    return dict(dispatches=len(actual), dispatch_difference=difference,
                writes=len(writes), write_difference=first_difference(expected_writes, writes))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mame-trace", type=Path, required=True)
    parser.add_argument("--mame-manifest", type=Path, required=True)
    parser.add_argument("--native-report", type=Path, action="append", required=True)
    parser.add_argument("--caller-window", action="store_true", help="Include the observed caller before F124")
    args = parser.parse_args()
    first, last = CALLER_WINDOW if args.caller_window else (FIRST, LAST)
    native_window = (first - 60, last + 60)
    try:
        reference = reference_capture(args.mame_trace.read_bytes(), json.loads(args.mame_manifest.read_text()),
                                      first, last, args.caller_window)
        results = [compare(reference, json.loads(path.read_text()), first, last, native_window)
                   for path in args.native_report]
        print(json.dumps(dict(window=[first, last], reference_dispatches=len(reference[0]),
                              sci1_enable=reference[1][0], comparisons=results,
                              hardware_validated=False), indent=2))
        if any(r["dispatch_difference"] or r["write_difference"] for r in results):
            raise SystemExit(1)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(2, f"Invalid capture: {error}\n")


if __name__ == "__main__":
    main()
