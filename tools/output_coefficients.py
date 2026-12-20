"""Follow chip 0 output coefficients in ordered full-word writes from reset."""


class OutputCoefficients:
    def __init__(self):
        self.selector = 0
        self.selected_at = None
        self.last_cycle = -1

    def feed(self, cycle, address, value, mask):
        """Return (select cycle, write cycle, step, raw value) for either target."""
        if (cycle < 0 or cycle < self.last_cycle or mask != 0xffff
                or not 0 <= value <= 0xffff or address & 1
                or not 0x440000 <= address <= 0x4400fe):
            raise ValueError("Expected ordered chip 0 word writes")
        self.last_cycle = cycle
        if address == 0x440000:
            self.selector = value
            self.selected_at = cycle
            return None
        step = self.selector & 511
        if self.selector & 0x8000:
            self.selector = (self.selector & 0xfe00) | ((step + 1) & 511)
        if address == 0x440016 and step in (507, 509):
            return self.selected_at, cycle, step, value
        return None
