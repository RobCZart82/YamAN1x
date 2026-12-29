"""Reproduce the local chip 0 delivery experiment from PR 529."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess

from tools.dsp_pass_summary import summarize

SIZES = (4096, 1000000)
ROUTES = {"idle": None, "zero": 0, "rx1": 100}
SEED = "YAMAN1X_SEED_127"
END = 95200000
LAST = 285600
# Independent #529 profile fingerprints, in chip order.
WRITES = {
    "base-idle": [16019, 4978], "base-zero": [16015, 4968], "base-rx1": [16037, 4948],
    "seed-idle": [16109, 5068], "seed-zero": [16079, 5038], "seed-rx1": [16117, 5028],
}


def schedule(route):
    velocity = ROUTES[route]
    if velocity is None:
        return []
    return [{"cycle": 95000000 + 5120 * i, "byte": value}
            for i, value in enumerate((144, 60, velocity))]


def command(probe, rom, size, route):
    args = [str(probe), str(rom), str(END), str(size), "100000000", "swap16",
            "lcd-meg-vop3-idle-panel-experiment-16mhz", "--vop3-clock-48k",
            "--fixed-two-cycle-bus-control", "--adc-scan=0,0,0,0,0,0,0,0",
            "--observe-sci1-rx-reads", "--observe-sci0-rx-reads",
            "--observe-irq=95000000", "--observe-startup-prefix=95050300:95050600",
            "--observe-data-window=95050300:95050600"]
    events = schedule(route)
    if events:
        args.extend("--midi-byte={cycle}:{byte}".format(**e) for e in events)
        args.append("--midi-rxd1")
    return args


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def capture(probe, rom, folder):
    before = digest(rom)
    folder.mkdir(mode=0o700, parents=True, exist_ok=False)
    try:
        for profile in ("base", "seed"):
            env = os.environ.copy()
            env.pop(SEED, None)
            if profile == "seed":
                env[SEED] = "1"
            for route in ROUTES:
                for size in SIZES:
                    stem = folder / f"{profile}-{route}-{size}"
                    print(stem.name, flush=True)
                    with stem.with_suffix(".json").open("xb") as out, stem.with_suffix(".log").open("xb") as log:
                        subprocess.run(command(probe, rom, size, route), env=env,
                                       check=True, stdout=out, stderr=log)
    finally:
        if digest(rom) != before:
            raise ValueError("Firmware identity changed")
    (folder / "identity.json").write_text(json.dumps(
        {"rom_sha256": before, "probe_sha256": digest(probe)}), encoding="utf-8")


def check_pass(rows):
    """Check selected operand sources, issue flags and last visible writes."""
    ops, issues, landed = {}, {}, {"L": {}, "T": {}}
    previous = -1
    for row in rows:
        kind, _, step, *fields = row.split()
        step = int(step)
        if step < previous or not 0 <= step < 512:
            raise ValueError("Invalid DSP step order")
        previous = step
        table = {"P": ops, "I": issues, **landed}[kind]
        if step in table or len(fields) != {"P": 13, "I": 4, "L": 2, "T": 1}[kind]:
            raise ValueError("Duplicate or malformed observation")
        table[step] = list(map(float, fields))

    for step, source in ((457, 66), (486, 68), (498, 0)):
        op = ops[step]
        if op[:4] != [76, source, 2 if not source else 0, int(not source)] or op[8] or op[12]:
            raise ValueError(f"Unexpected r76 producer at {step}")
    if ops[494][1:5] != [0, 2, 1, 0] or ops[494][7:9] != [-1, 0] or ops[494][12]:
        raise ValueError("Unexpected t1 source at 494")
    if issues[461] != [2, 1, 0, 0] or issues[494] != [2, 0, 32768, 0]:
        raise ValueError("Unexpected t1 write mode or result")
    for kind, step, read in (("L", 460, 466), ("L", 489, 499), ("L", 501, 501),
                             ("T", 464, 486), ("T", 497, 502), ("T", 497, 504)):
        writes = landed[kind]
        if (max((s for s in writes if s <= read), default=None) != step
                or writes[step] != ([76, 0] if kind == "L" else [0])):
            raise ValueError(f"Unexpected {kind} delivery at {step}")
    for step in (466, 499):
        if ops[step][1] != 76 or ops[step][3] or ops[step][8]:
            raise ValueError(f"Unexpected r76 read at {step}")
    for step in (486, 502, 504):
        if ops[step][9:11] != [2, 1] or ops[step][7]:
            raise ValueError(f"Unexpected t1 gain at {step}")


def verify_case(stem, route):
    data = json.loads(stem.with_suffix(".json").read_text(encoding="utf-8"))
    events = schedule(route)
    if (data["status"] != "cycle_limit" or data["completed_slice_cycles"] != END
            or data["vop3_writes"] != WRITES[stem.name.rsplit("-", 1)[0]]
            or data["vop3_sample_passes"] != [LAST, LAST]
            or data["midi_byte_schedule"] != (events or None)
            or data["midi_input_events_consumed"] != len(events) * 10
            or data["midi_rx_channel"] != (1 if events else None)):
        raise ValueError(f"{stem.name}: unexpected endpoint or MIDI input")
    log = stem.with_suffix(".log")
    lines = log.read_text(encoding="ascii").splitlines()
    _, active = summarize((s for s in lines if s.startswith(("W ", "O "))),
                          passes=LAST, writes=data["vop3_writes"], after=285000)
    groups = {}
    for line in lines:
        if not line.startswith(("W ", "O ")):
            groups.setdefault(int(line.split()[1]), []).append(line)
    if list(groups) != list(range(285000, LAST + 1)):
        raise ValueError(f"{stem.name}: incomplete DSP window")
    for tick, rows in groups.items():
        try:
            check_pass(rows)
        except (KeyError, ValueError) as error:
            raise ValueError(f"{stem.name} pass {tick}: {error}") from error
    if active != [10, 0]:
        raise ValueError(f"{stem.name}: sparse output changed: {active}")
    return digest(log), active


def verify(folder):
    for profile in ("base", "seed"):
        for route in ROUTES:
            name = f"{profile}-{route}"
            a, b = [verify_case(folder / f"{name}-{size}", route) for size in SIZES]
            if a != b:
                raise ValueError(f"{name}: slice traces differ")
            print(name, "matched, nonzero slots through/after pass 285000", a[1])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    run = modes.add_parser("run")
    for key in ("probe", "rom", "folder"):
        run.add_argument(key, type=Path)
    modes.add_parser("verify").add_argument("folder", type=Path)
    args = parser.parse_args()
    if args.mode == "run":
        capture(args.probe.resolve(strict=True), args.rom.resolve(strict=True), args.folder)
    verify(args.folder)


if __name__ == "__main__":
    main()
