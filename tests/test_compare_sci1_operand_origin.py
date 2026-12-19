import copy
import hashlib
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from compare_sci1_operand_origin import reference_origin, compare, verify_value

T = 86732226
WRITE = dict(value=0, mask=0xff, pc=0xce34, ccr=4, cycle=86732212)
ORIGIN = dict(writes=3813, reads=1, last_write=WRITE, read=dict(value=0, cycle=T))


def fixture(with_write=True):
    lines = ['YAMANIX SCI1_OPERAND_ORIGIN writes=' + ('3813' if with_write else '0') + ' reads=1']
    if with_write:
        lines.append('YAMANIX SCI1_OPERAND_WRITE value=00 mask=00ff pc=00ce34 ccr=04 cycle=86732212')
    lines += ['YAMANIX SCI1_OPERAND_READ value=00 cycle=86732226',
              'YAMANIX SCI1_OPERAND_END hardware_validated=0']
    raw = ('\n'.join(lines) + '\n').encode()
    return raw, dict(trace_sha256=hashlib.sha256(raw).hexdigest(), sci1_operand_origin_enabled=True)


class OriginTests(unittest.TestCase):
    def test_write_and_initial_value_are_distinct(self):
        raw, manifest = fixture()
        self.assertEqual(reference_origin(raw, manifest), ORIGIN)
        self.assertIsNone(compare(ORIGIN, dict(sci1_operand_origin=copy.deepcopy(ORIGIN))))
        raw, manifest = fixture(False)
        initial = reference_origin(raw, manifest)
        self.assertEqual(initial['writes'], 0)
        self.assertIsNone(initial['last_write'])
        verify_value(initial)
        initial['read']['value'] = 1
        with self.assertRaises(ValueError):
            verify_value(initial)

    def test_independent_fields(self):
        for key in ('value', 'mask', 'pc', 'ccr', 'cycle'):
            changed = copy.deepcopy(ORIGIN)
            changed['last_write'][key] = {'value': 1, 'mask': 0xffff, 'pc': 0xce36,
                                           'ccr': 0x84, 'cycle': 86732213}[key]
            self.assertEqual(compare(ORIGIN, dict(sci1_operand_origin=changed))['field'], 'last_write.' + key)
        changed = copy.deepcopy(ORIGIN)
        changed['writes'] += 1
        self.assertEqual(compare(ORIGIN, dict(sci1_operand_origin=changed))['field'], 'writes')
        changed = copy.deepcopy(ORIGIN)
        changed['read']['value'] = 2
        self.assertEqual(compare(ORIGIN, dict(sci1_operand_origin=changed))['field'], 'read.value')
        changed = copy.deepcopy(ORIGIN)
        changed['read']['cycle'] += 1
        with self.assertRaises(ValueError):
            compare(ORIGIN, dict(sci1_operand_origin=changed))

    def test_reject_incomplete_or_unmatched(self):
        raw, manifest = fixture()
        with self.assertRaises(ValueError):
            reference_origin(raw, dict(manifest, sci1_operand_origin_enabled=False))
        for old, new in ((b'writes=3813', b'writes=0'), (b'mask=00ff', b'mask=ff00'),
                         (b'cycle=86732212', b'cycle=86732227'),
                         (b'SCI1_OPERAND_END', b'SCI1_OPERAND_MISSING')):
            bad = raw.replace(old, new)
            with self.assertRaises(ValueError):
                reference_origin(bad, dict(manifest, trace_sha256=hashlib.sha256(bad).hexdigest()))
        with self.assertRaises(ValueError):
            reference_origin(raw, dict(manifest, trace_sha256='wrong'))


if __name__ == '__main__':
    unittest.main()
