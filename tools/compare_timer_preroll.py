#!/usr/bin/env python3
"""Compare bounded, profile-matched local timer captures. ROMs are never read."""
import argparse
import hashlib
import json
from pathlib import Path
import re

TSTR_ADDRESS = 0xFFFF60
TSTR_FIELDS = ("address", "width", "value", "pc", "ccr", "cycle")
IRQ_REQUEST_FIELDS = ("vector", "cycle")
IRQ_ACCEPT_FIELDS = ("vector", "handler_pc", "ccr", "cycle")
IRQ_DISPATCH_FIELDS = ("pc", "opcode", "ccr", "cycle")
WINDOW_FIELDS = ("pc", "opcode", "ccr", "relative_cycle")

IRQ_LINE = re.compile(
    r"YAMANIX BOOT_IRQ seq=\d+ kind=(\w+) value=([0-9a-f]+) "
    r"pc=([0-9a-f]+) ccr=([0-9a-f]+) mask=([0-9a-f]+) time_ns=(\d+)", re.I)
WINDOW_LINE = re.compile(
    r"YAMANIX BOOT_WINDOW seq=\d+ pc=([0-9a-f]+) opcode=([0-9a-f]+) "
    r"ccr=([0-9a-f]+) cpu_cycle=(\d+)", re.I)


def cycles_at_16mhz(time_ns):
    """MAME prints integer nanoseconds; round to the nearest 62.5 ns cycle."""
    return (time_ns * 2 + 62) // 125


def mame_events(lines, include_dispatch=False):
    first = {}
    complete = False
    panel_profile = False
    for line in lines:
        if "YAMANIX PANEL_PROFILE profile=idle-experiment hardware_validated=0" in line:
            panel_profile = True
        if "YAMANIX BOOT_IRQ_END " in line:
            complete = "dropped=0" in line and "pending=0" in line
        match = IRQ_LINE.search(line)
        if not match:
            continue
        kind, value, pc, ccr, mask, ns = match.groups()
        value, pc, ccr, mask = (int(x, 16) for x in (value, pc, ccr, mask))
        cycle = cycles_at_16mhz(int(ns))
        if kind == "tstr" and "tstr" not in first:
            if mask != 0xff00:
                raise ValueError("First MAME TSTR event is not a high-byte write")
            first["tstr"] = dict(address=TSTR_ADDRESS, width=1, value=value,
                                 pc=pc, ccr=ccr, cycle=cycle)
        elif kind == "request" and "request" not in first:
            first[kind] = dict(vector=value, cycle=cycle)
        elif kind == "accepted" and "accepted" not in first:
            first[kind] = dict(vector=value, handler_pc=pc, ccr=ccr, cycle=cycle)
        elif kind == "dispatch" and include_dispatch and "accepted" in first and "dispatch" not in first:
            first[kind] = dict(pc=pc, opcode=value, ccr=ccr, cycle=cycle)
    expected = {"tstr", "request", "accepted"} | ({"dispatch"} if include_dispatch else set())
    if not panel_profile or not complete or set(first) != expected:
        raise ValueError("MAME capture is incomplete or lacks a TSTR, request or acceptance")
    return first


def validate_native_profile(report, fixed_two_cycle=False):
    if (report.get("status") != "cycle_limit" or report.get("cpu_failed") or
            report.get("completed_slice_cycles") != report.get("cycles_requested")):
        raise ValueError("Native capture did not complete its cycle budget")
    if report.get("lcd_profile") != "lcd-meg-vop3-idle-panel-experiment-16mhz":
        raise ValueError("Native capture is not the idle-panel profile")
    if report.get("adc_scan_values") != [0] * 8:
        raise ValueError("Native ADC inputs do not match the MAME default")
    if (report.get("vop3_profile") != "native-registers-experimental-upload-and-level" or
            report.get("vop3_sample_clock_hz") != 0 or report.get("midi_byte_schedule") is not None or
            report.get("rom_view") != "swap16"):
        raise ValueError("Native DSP, MIDI or ROM view does not match the comparison profile")
    expected = "fixed-two-cycle-control" if fixed_two_cycle else "an1x-wait-profile"
    # Older captures predate the explicit label and used the selected wait profile.
    if report.get("bus_cost_profile", "an1x-wait-profile") != expected:
        raise ValueError("Native bus cost does not match the explicitly selected comparison")


def native_events(report, fixed_two_cycle=False, cpu_acceptance_cycle=False):
    validate_native_profile(report, fixed_two_cycle)
    tstr, irq = report["tstr_observations"], report["irq_observations"]
    if tstr["dropped"] or irq["dropped"]:
        raise ValueError("Native capture dropped TSTR or IRQ observations")
    try:
        write = tstr["writes"][0]
        request = next(e for e in irq["events"] if e["kind"] == "request")
        accepted = next(e for e in irq["events"] if e["kind"] == "accepted")
    except (IndexError, StopIteration) as exc:
        raise ValueError("Native capture lacks a TSTR, request or acceptance") from exc
    result = {
        "tstr": dict(address=write["address"], width=write["width"], value=write["value"],
                     pc=write["before"]["pc"], ccr=write["raw_ccr"], cycle=write["cycle"]),
        "request": dict(vector=request["vector"], cycle=request["bus_cycle"]),
        "accepted": dict(vector=accepted["vector"], handler_pc=accepted["handler_pc"],
                         ccr=accepted["raw_ccr"], cycle=accepted["bus_cycle"]),
    }
    if cpu_acceptance_cycle:
        if "cpu_cycle" not in accepted:
            raise ValueError("Native acceptance lacks a CPU timestamp")
        if accepted["cpu_cycle"] < accepted["bus_cycle"]:
            raise ValueError("Native acceptance precedes its last bus access")
        result["accepted"]["cycle"] = accepted["cpu_cycle"]
        window = report.get("startup_prefix_window")
        if (not window or window["dropped"] or window["first_cycle"] > accepted["bus_cycle"] or
                window["last_cycle"] < accepted["cpu_cycle"]):
            raise ValueError("Native IRQ dispatch window is absent or incomplete")
        try:
            dispatch = next(e for e in report["startup_prefix"]
                            if e["cpu_cycle"] >= accepted["cpu_cycle"])
        except StopIteration as exc:
            raise ValueError("Native capture lacks the first IRQ dispatch") from exc
        result["dispatch"] = dict(pc=dispatch["pc"], opcode=dispatch["opcode"],
                                  ccr=dispatch["raw_ccr"], cycle=dispatch["cpu_cycle"])
    return result


def first_difference(reference, actual, fields):
    for field in fields:
        if reference[field] != actual[field]:
            return dict(field=field, mame=reference[field], project=actual[field])
    return None


def mame_window(lines):
    events = []
    for line in lines:
        match = WINDOW_LINE.search(line)
        if match:
            pc, opcode, ccr, cycle = match.groups()
            events.append(dict(pc=int(pc, 16), opcode=int(opcode, 16),
                               ccr=int(ccr, 16), cycle=int(cycle)))
    return events


def compare_window(reference, actual, anchor):
    def from_anchor(events):
        index = next((i for i, event in enumerate(events) if event["pc"] == anchor), None)
        if index is None:
            raise ValueError("Dispatch anchor is absent from a capture")
        base = events[index]["cycle"]
        return [dict(pc=e["pc"], opcode=e["opcode"], ccr=e["raw_ccr"]
                     if "raw_ccr" in e else e["ccr"], relative_cycle=e["cycle"] - base)
                for e in events[index:]]
    left, right = from_anchor(reference), from_anchor(actual)
    for index, (expected, observed) in enumerate(zip(left, right)):
        difference = first_difference(expected, observed, WINDOW_FIELDS)
        if difference:
            return dict(index=index, **difference)
    if len(left) != len(right):
        return dict(field="window_length", mame=len(left), project=len(right))
    return None


def checked_trace(directory):
    manifest = json.loads((directory / "run.json").read_text())
    required = {"returncode": 0, "panel_profile": "idle-experiment",
                "dsp_profile": "firmware-contract", "eg_readback": "an1x-level-experiment",
                "dms_board": "absent", "dsp_sample_clock": "disabled",
                "live_bridge_completed": True, "midi_input": None}
    if any(manifest.get(key) != value for key, value in required.items()):
        raise ValueError("MAME capture does not use the matched experimental profile")
    if not manifest.get("rom_identity", {}).get("matches_known_an1x_104"):
        raise ValueError("MAME capture does not identify the expected local firmware")
    trace = directory / "trace.log"
    digest = hashlib.sha256()
    with trace.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    if digest.hexdigest() != manifest["trace_sha256"]:
        raise ValueError("MAME trace does not match its manifest")
    return trace


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mame-run", type=Path, required=True)
    parser.add_argument("--native-report", type=Path, action="append", required=True,
                        help="Provide two independent slice-size reports")
    parser.add_argument("--mame-window", type=Path, help="Local bounded dispatch trace.log")
    parser.add_argument("--native-window", type=Path, help="Local bounded native JSON report")
    parser.add_argument("--anchor-pc", type=lambda x: int(x, 0))
    parser.add_argument("--fixed-two-cycle-bus-control", action="store_true",
                        help="Require explicitly labelled fixed two-cycle native captures")
    parser.add_argument("--cpu-acceptance-cycle", action="store_true",
                        help="Compare CPU-time acceptance and first handler dispatch; requires a bounded native prefix")
    args = parser.parse_args()
    if len(args.native_report) != 2 or len(set(args.native_report)) != 2:
        parser.error("Provide two distinct --native-report paths")
    if any((args.mame_window, args.native_window, args.anchor_pc is not None)) and not all(
            (args.mame_window, args.native_window, args.anchor_pc is not None)):
        parser.error("Provide both window paths and --anchor-pc together")
    try:
        trace = checked_trace(args.mame_run)
        with trace.open(errors="replace") as stream:
            reference = mame_events(stream, args.cpu_acceptance_cycle)
        reports = [json.loads(path.read_text()) for path in args.native_report]
        actual = [native_events(report, args.fixed_two_cycle_bus_control, args.cpu_acceptance_cycle)
                  for report in reports]
        for field in ("tstr_observations", "irq_observations", "sci_write_observations",
                      "sci0_rx_read_observations", "sci1_rx_read_observations"):
            if reports[0][field] != reports[1][field]:
                raise ValueError(f"Native slice-size reports disagree on {field}")
        result = {kind: first_difference(reference[kind], actual[0][kind], fields)
                  for kind, fields in (("tstr", TSTR_FIELDS), ("request", IRQ_REQUEST_FIELDS),
                                       ("accepted", IRQ_ACCEPT_FIELDS))}
        if args.cpu_acceptance_cycle:
            for field in ("startup_prefix", "startup_prefix_window"):
                if reports[0][field] != reports[1][field]:
                    raise ValueError(f"Native slice-size reports disagree on {field}")
            result["dispatch"] = first_difference(reference["dispatch"], actual[0]["dispatch"],
                                                  IRQ_DISPATCH_FIELDS)
        if args.mame_window:
            if checked_trace(args.mame_window.parent) != args.mame_window:
                raise ValueError("MAME window must be the manifest's trace.log")
            run_manifest = json.loads((args.mame_run / "run.json").read_text())
            window_manifest = json.loads((args.mame_window.parent / "run.json").read_text())
            if any(run_manifest[key] != window_manifest[key]
                   for key in ("mame_sha256", "bridge_sha256", "rom_identity")):
                raise ValueError("MAME window uses a different executable, bridge or firmware")
            window = json.loads(args.native_window.read_text())
            validate_native_profile(window, args.fixed_two_cycle_bus_control)
            if window["startup_prefix_window"]["dropped"]:
                raise ValueError("Native dispatch window is incomplete")
            native = [dict(pc=e["pc"], opcode=e["opcode"], raw_ccr=e["raw_ccr"],
                           cycle=e["cpu_cycle"]) for e in window["startup_prefix"]]
            with args.mame_window.open(errors="replace") as stream:
                lines = list(stream)
            if not any("BOOT_WINDOW_END" in line and "dropped=0" in line for line in lines):
                raise ValueError("MAME dispatch window has no zero-drop end marker")
            result["dispatch_window"] = compare_window(mame_window(lines), native, args.anchor_pc)
        print(json.dumps({"scope": "bounded experimental profiles only",
                          "native_bus_cost": "fixed-two-cycle-control" if args.fixed_two_cycle_bus_control else "an1x-wait-profile",
                          "acceptance_clock": "cpu" if args.cpu_acceptance_cycle else "last-bus-access",
                          "first_differences": result},
                         indent=2))
    except (OSError, KeyError, ValueError, TypeError) as exc:
        parser.exit(2, f"Comparison unavailable: {exc}\n")


if __name__ == "__main__":
    main()
