"""Compare sampled startup dispatch windows from the native probe and pinned MAME."""
import argparse
import json
from pathlib import Path
import re


ROW = re.compile(r"YAMANIX BOOT_WINDOW seq=(\d+) pc=([0-9a-f]{6}) "
                 r"opcode=([0-9a-f]{4}) ccr=([0-9a-f]{2}) cpu_cycle=(\d+) time_ns=(\d+)")
END = re.compile(r"YAMANIX BOOT_WINDOW_END first=(\d+) last=(\d+) count=(\d+) dropped=(\d+)")
FIELDS = {"pc": 0xffffff, "opcode": 0xffff, "raw_ccr": 0xff, "bus_cycle": 2**64 - 1}


def compare_window(probe, mame_lines):
    """Return the common prefix and first unequal sampled tuple, if any."""
    window = probe.get("startup_prefix_window") if isinstance(probe, dict) else None
    if not isinstance(window, dict):
        raise ValueError("native probe must contain a bounded startup window")
    first, last = window.get("first_cycle"), window.get("last_cycle")
    if type(first) is not int or type(last) is not int or not 0 <= first <= last:
        raise ValueError("invalid native window bounds")
    completed = probe.get("completed_slice_cycles")
    if probe.get("status") != "cycle_limit" or type(completed) is not int or completed <= last:
        raise ValueError("native probe must complete beyond the window")
    if type(window.get("dropped")) is not int or window["dropped"] != 0:
        raise ValueError("native window reports dropped dispatches")
    native = probe.get("startup_prefix")
    if not isinstance(native, list) or not 1 <= len(native) <= 128:
        raise ValueError("native window must contain 1 through 128 dispatches")
    for event in native:
        if not isinstance(event, dict) or any(type(event.get(key)) is not int or
                not 0 <= event[key] <= maximum for key, maximum in FIELDS.items()):
            raise ValueError("invalid native dispatch tuple")
    native = [{key: event[key] for key in FIELDS} for event in native]

    reference = []
    footer = None
    for line in mame_lines:
        marker = line.find("YAMANIX BOOT_WINDOW")
        if marker < 0:
            continue
        record = line[marker:].strip()
        if footer is not None:
            raise ValueError("MAME window record after footer")
        match = END.fullmatch(record)
        if match:
            footer = tuple(map(int, match.groups()))
            continue
        match = ROW.fullmatch(record)
        if not match or int(match[1]) != len(reference) or len(reference) >= 128:
            raise ValueError("invalid MAME window record or sequence")
        reference.append(dict(pc=int(match[2], 16), opcode=int(match[3], 16),
                              raw_ccr=int(match[4], 16), bus_cycle=int(match[5])))
    if not reference or footer != (first, last, len(reference), 0):
        raise ValueError("MAME footer must confirm matching bounds, record count and zero drops")

    for events in (native, reference):
        cycles = [event["bus_cycle"] for event in events]
        if any(not first <= cycle <= last for cycle in cycles) or cycles != sorted(cycles):
            raise ValueError("dispatch cycles must be ordered within the window")
    matched = 0
    for left, right in zip(native, reference):
        if left != right:
            break
        matched += 1
    difference = None
    if matched != len(native) or matched != len(reference):
        difference = dict(index=matched, native=native[matched] if matched < len(native) else None,
                          mame=reference[matched] if matched < len(reference) else None)
    return dict(first_cycle=first, last_cycle=last, native_count=len(native),
                mame_count=len(reference), matching_prefix_count=matched,
                first_sample_difference=difference)


def read_comparison(native_report, mame_trace):
    probe = json.loads(native_report.read_text(encoding="utf-8"))
    with mame_trace.open(encoding="utf-8") as trace:
        return compare_window(probe, trace)


def compare_series(index):
    """Compare a chronological series without treating gaps as evidence."""
    pairs = json.loads(index.read_text(encoding="utf-8"))
    if not isinstance(pairs, list) or not pairs:
        raise ValueError("series index must contain a nonempty list of capture pairs")
    windows, gaps = [], []
    first_difference = previous_match = None
    for number, pair in enumerate(pairs, 1):
        keys = ("native_report", "mame_trace")
        if not isinstance(pair, dict) or any(type(pair.get(key)) is not str or not pair[key]
                                              for key in keys):
            raise ValueError(f"pair {number} requires native_report and mame_trace paths")
        try:
            report = read_comparison(*(index.parent / pair[key] for key in keys))
        except (OSError, ValueError) as error:
            raise ValueError(f"pair {number}: {error}") from error
        bounds = [report["first_cycle"], report["last_cycle"]]
        if windows:
            next_cycle = windows[-1]["last_cycle"] + 1
            if bounds[0] < next_cycle:
                raise ValueError(f"pair {number} overlaps or precedes the previous window")
            if bounds[0] > next_cycle:
                gaps.append([next_cycle, bounds[0] - 1])
        if first_difference is None:
            if report["first_sample_difference"] is None:
                previous_match = bounds
            else:
                first_difference = bounds
        windows.append(report)
    return dict(windows=windows, unsampled_gaps=gaps,
                first_differing_window=first_difference, preceding_matching_window=previous_match)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("native_report", nargs="?", type=Path)
    parser.add_argument("mame_trace", nargs="?", type=Path)
    parser.add_argument("--series", type=Path, help="JSON index of ordered capture pairs")
    args = parser.parse_args()
    try:
        if args.series and args.native_report is None and args.mame_trace is None:
            result = compare_series(args.series)
        elif not args.series and args.native_report and args.mame_trace:
            result = read_comparison(args.native_report, args.mame_trace)
        else:
            parser.error("provide two capture paths or --series INDEX")
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
