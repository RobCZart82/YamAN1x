import unittest

from tools.output_coefficients import OutputCoefficients


class OutputTest(unittest.TestCase):
    def test_select_and_resume(self):
        tap = OutputCoefficients()
        self.assertIsNone(tap.feed(12, 0x440000, 0x81fb, 65535))
        self.assertEqual(tap.feed(38, 0x440016, 32767, 65535), (12, 38, 507, 32767))
        self.assertIsNone(tap.feed(44, 0x440014, 17, 65535))
        for args in [(43, 0x440016, 65535), (48, 0x480016, 65535),
                     (48, 0x440017, 65535), (48, 0x440016, 255)]:
            with self.assertRaises(ValueError):
                tap.feed(args[0], args[1], 0, args[2])
        self.assertEqual(tap.feed(46, 0x440016, 0, 65535), (12, 46, 509, 0))
        tap.feed(50, 0x440000, 0x83ff, 65535)
        self.assertIsNone(tap.feed(52, 0x440016, 1, 65535))
        self.assertEqual(tap.selector, 0x8200)
        tap.feed(70, 0x440000, 509, 65535)
        for t in (82, 108):
            self.assertEqual(tap.feed(t, 0x440016, 1, 65535), (70, t, 509, 1))
