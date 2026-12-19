import copy
import hashlib
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from compare_sci1_source_origin import reference_origin, compare, verify_value, verify_link
from test_compare_sci1_writer_input import trace_fixture

T = 86_732_206
WRITE = dict(value=0, mask=0xff, pc=0x03c7a4, ccr=4, cycle=76_549_276)
ORIGIN = dict(writes=1, reads=1, last_write=WRITE, read=dict(value=0, cycle=T))


def fixture(with_write=True):
    lines = ['YAMANIX SCI1_SOURCE_ORIGIN writes=' + ('1' if with_write else '0') + ' reads=1']
    if with_write:
        lines.append('YAMANIX SCI1_SOURCE_WRITE value=00 mask=00ff pc=03c7a4 ccr=04 cycle=76549276')
    lines += ['YAMANIX SCI1_SOURCE_READ value=00 cycle=86732206',
              'YAMANIX SCI1_SOURCE_END hardware_validated=0']
    raw = ('\n'.join(lines) + '\n').encode()
    return raw, dict(trace_sha256=hashlib.sha256(raw).hexdigest(), sci1_source_origin_enabled=True)


class SourceOriginTests(unittest.TestCase):
    def test_write_and_initial_are_distinct(self):
        raw, manifest = fixture()
        self.assertEqual(reference_origin(raw, manifest), ORIGIN)
        self.assertIsNone(compare(ORIGIN, dict(sci1_source_origin=copy.deepcopy(ORIGIN))))
        raw, manifest = fixture(False)
        initial = reference_origin(raw, manifest)
        self.assertIsNone(initial['last_write'])
        verify_value(initial)
        initial['read']['value'] = 1
        with self.assertRaises(ValueError):
            verify_value(initial)

    def test_independent_fields(self):
        for key, value in (('value', 1), ('mask', 0xffff), ('pc', 0x03c7a6),
                           ('ccr', 0x84), ('cycle', 76_549_277)):
            changed = copy.deepcopy(ORIGIN)
            changed['last_write'][key] = value
            self.assertEqual(compare(ORIGIN, dict(sci1_source_origin=changed))['field'], 'last_write.' + key)
        for field in ('writes', 'reads'):
            changed = copy.deepcopy(ORIGIN)
            changed[field] += 1
            if field == 'reads':
                with self.assertRaises(ValueError):
                    compare(ORIGIN, dict(sci1_source_origin=changed))
            else:
                self.assertEqual(compare(ORIGIN, dict(sci1_source_origin=changed))['field'], field)
        changed = copy.deepcopy(ORIGIN)
        changed['read']['value'] = 1
        self.assertEqual(compare(ORIGIN, dict(sci1_source_origin=changed))['field'], 'read.value')
        changed['read']['cycle'] += 1
        with self.assertRaises(ValueError):
            compare(ORIGIN, dict(sci1_source_origin=changed))

    def test_reject_incomplete_and_unmatched(self):
        raw, manifest = fixture()
        with self.assertRaises(ValueError):
            reference_origin(raw, dict(manifest, sci1_source_origin_enabled=False))
        with self.assertRaises(ValueError):
            reference_origin(raw, dict(manifest, trace_sha256='wrong'))
        for old, new in ((b'writes=1', b'writes=0'), (b'mask=00ff', b'mask=ff00'),
                         (b'cycle=76549276', b'cycle=86732207'),
                         (b'SCI1_SOURCE_END', b'SCI1_SOURCE_MISSING')):
            bad = raw.replace(old, new)
            with self.assertRaises(ValueError):
                reference_origin(bad, dict(manifest, trace_sha256=hashlib.sha256(bad).hexdigest()))

    def test_source_links_to_writer_address_value_flags_and_continuation(self):
        writer = trace_fixture()
        self.assertEqual(verify_link(ORIGIN, writer)['source'], 0x2298ff)
        for stream, index, field, value in (
                ('accesses', 0, 'address', 0x2298fd), ('accesses', 0, 'value', 1),
                ('accesses', 1, 'ccr', 0), ('dispatches', 2, 'pc', 0xce36),
                ('accesses', 0, 'cycle', T + 1)):
            changed = copy.deepcopy(writer)
            changed[stream][index][field] = value
            with self.assertRaises(ValueError):
                verify_link(ORIGIN, changed)


if __name__ == '__main__':
    unittest.main()
