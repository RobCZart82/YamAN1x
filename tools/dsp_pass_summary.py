"""Summarize local bridge writes and sparse nonzero output observations."""

import math

from tools.output_coefficients import OutputCoefficients


def summarize(lines, *, passes, writes, after):
    """W records count completed passes before a write. O uses one-based passes.

    The caller must capture every write and every nonzero slot after run().
    Sparse records alone cannot prove that the output observer was active.
    """
    if not 0 <= after < passes or len(writes) != 2:
        raise ValueError("Invalid pass window or chip count")
    selectors = [OutputCoefficients(), OutputCoefficients()]
    counts = [0, 0]
    targets = []
    active = [0, 0]
    previous = (-1, -1, -1)
    for line in lines:
        kind, chip, tick, *fields = line.split()
        chip, tick = int(chip), int(tick)
        if chip not in (0, 1) or not 0 <= tick <= passes:
            raise ValueError("Invalid chip or pass")
        if kind == "W":
            reg, value, selector = map(int, fields)
            tap = selectors[chip]
            if selector != tap.selector:
                raise ValueError("Unexpected selector before write")
            event = tap.feed(tick, 0x440000 + 2 * reg, value, 0xffff)
            if chip == 0 and event:
                targets.append(event)
            counts[chip] += 1
            key = (tick, 2, 0)
        elif kind == "O":
            slot, sample = fields
            slot, sample = int(slot), float(sample)
            key = (tick, chip, slot)
            if (not tick or not 0 <= slot < 16 or not math.isfinite(sample)
                    or sample == 0 or key == previous):
                raise ValueError("Invalid nonzero output")
            active[int(tick > after)] += 1
        else:
            raise ValueError("Unknown observation")
        if key < previous:
            raise ValueError("Out-of-order observation")
        previous = key
    if counts != list(writes):
        raise ValueError("Incomplete write capture")
    return targets, active
