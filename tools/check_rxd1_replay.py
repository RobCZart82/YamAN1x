"""Check the bounded RXD1 observations against the 2026-12-20 MAME replay."""
import json
import sys
from pathlib import Path


def check_irq(report):
    """Match INTC requests and CPU acceptance using their respective clocks."""
    irq = report["irq_observations"]
    if irq["first_cycle"] != 95000000 or irq["dropped"] != 0:
        raise ValueError("Incomplete IRQ window")
    expected = []
    for request, taken, flags in ((95004896, 95005126, 0xc4),
                                  (95010016, 95010034, 0xc0),
                                  (95015136, 95015152, 0xe1)):
        expected.extend([
            dict(kind="request", vector=57, bus_cycle=request),
            dict(kind="accepted", vector=57, bus_cycle=taken-2, cpu_cycle=taken,
                 handler_pc=0x16ca, raw_ccr=flags)])
    if [e for e in irq["events"] if e["vector"] == 57] != expected:
        raise ValueError("RXD1 interrupt sequence differs")


def check(report):
    if (report["status"] != "cycle_limit" or report["completed_slice_cycles"] != 95018000
            or report["midi_rx_channel"] != 1 or report["midi_input_events_consumed"] != 30):
        raise ValueError("Incomplete RXD1 run")
    check_irq(report)
    samples = report["midi_input_snapshots"]
    bits = "0000010011" "0001111001" "0001001101"
    if samples != [dict(cycle=95000000 + 512*i, level=int(bit), scr=0x70,
                        ssr=0xc4 if i == 10 else 0x84) for i, bit in enumerate(bits)]:
        raise ValueError("RXD1 input or status differs")
    window = report["startup_prefix_window"]
    if (window["dropped"] or window["first_cycle"] != 95004890
            or window["last_cycle"] != 95005180 or len(report["startup_prefix"]) != 51):
        raise ValueError("Incomplete CPU window")
    entry = [(e["cpu_cycle"], e["pc"], e["opcode"], e["raw_ccr"])
             for e in report["startup_prefix"] if e["cpu_cycle"] >= 95005128]
    if entry != [(95005128, 0x16ca, 0x0100, 0xc4), (95005140, 0x16d2, 0x7a07, 0xc0),
                 (95005146, 0x16d8, 0x0100, 0xc0), (95005156, 0x16dc, 0x0100, 0xc4),
                 (95005166, 0x16e0, 0x0100, 0xc4), (95005176, 0x16e4, 0x0100, 0xc4)]:
        raise ValueError("Handler entry or continuation differs")
    reads = report["sci1_rx_read_observations"]
    actual = [(e["cycle"], e["address"], e["width"], e["value"])
              for e in reads["events"] if e["cycle"] >= 95000000]
    if reads["dropped"] or actual != [
            (95005220, 0xffffbd, 1, 0x90), (95005224, 0xffffbc, 1, 0xc4),
            (95010128, 0xffffbd, 1, 0x3c), (95010132, 0xffffbc, 1, 0xc4),
            (95015246, 0xffffbd, 1, 0x64), (95015250, 0xffffbc, 1, 0xc4)]:
        raise ValueError("SCI1 data or status reads differ")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Supply one or more local RXD1 report paths")
    for path in sys.argv[1:]:
        check(json.loads(Path(path).read_text()))
    print("Bounded RXD1 reference observations match")
