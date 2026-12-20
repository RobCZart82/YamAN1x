"""Vector 57 regression from the bounded MIDI replay."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from check_rxd1_replay import check_irq


class ReceiveInterrupt(unittest.TestCase):
    def setUp(self):
        self.events = []
        for request, bus, cpu, flags in [(95004896, 95005124, 95005126, 196),
                                         (95010016, 95010032, 95010034, 192),
                                         (95015136, 95015150, 95015152, 225)]:
            self.events.append(dict(kind="request", vector=57, bus_cycle=request))
            self.events.append(dict(kind="accepted", vector=57, bus_cycle=bus,
                                    cpu_cycle=cpu, handler_pc=5834, raw_ccr=flags))
        self.irq = dict(first_cycle=95000000, events=self.events, dropped=0)
        self.report = dict(irq_observations=self.irq)

    def test_interleaved_timer(self):
        self.events.insert(2, dict(kind="request", vector=28, bus_cycle=95005568))
        check_irq(self.report)

    def test_changed_fields(self):
        for index, field in [(0, "bus_cycle"), (1, "vector"), (1, "cpu_cycle"),
                             (3, "handler_pc"), (3, "bus_cycle"), (5, "raw_ccr")]:
            with self.subTest(field=field, index=index):
                self.events[index][field] ^= 1
                with self.assertRaises(ValueError):
                    check_irq(self.report)
                self.events[index][field] ^= 1

    def test_truncation(self):
        self.irq["dropped"] = 1
        with self.assertRaises(ValueError):
            check_irq(self.report)
        self.irq["dropped"] = 0
        self.events.pop()
        with self.assertRaises(ValueError):
            check_irq(self.report)


if __name__ == "__main__":
    unittest.main()
