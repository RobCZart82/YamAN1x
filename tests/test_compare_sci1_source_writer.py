import copy
import hashlib
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from compare_sci1_source_writer import PATH, OPCODES, CYCLES, reference_trace, compare, verify_flow


def fixture():
    # Exercise nonzero and sign-bit data, independently of the observed zero byte.
    regs = [0] * 16
    regs[0], regs[4], regs[12], regs[13] = 0x1234, 0x98ff, 0x22, 0x8081
    events = []
    for i, (pc, op, cycle) in enumerate(zip(PATH, OPCODES, CYCLES)):
        if i == 1:
            regs[0] = 0x8081
        if i == 2:
            regs[0] = 0x8001
        events.append(dict(pc=pc, opcode=op, ccr=(1 if i != 1 else 9),
                           cycle=cycle, registers=regs[:]))
    trace = dict(capacity=8, dropped=0, dispatches=events)
    origin = dict(writes=1, reads=1, last_write=dict(value=1, mask=255, pc=PATH[3],
                  ccr=1, cycle=CYCLES[3]), read=dict(value=1, cycle=86732206))
    return trace, origin


def reference_fixture():
    trace, _ = fixture()
    lines = ['YAMANIX SCI1_STORE_CONTEXT count=5 dropped=0']
    for i, d in enumerate(trace['dispatches']):
        regs = ','.join(f'{r:04x}' for r in d['registers'])
        lines.append(f"YAMANIX SCI1_STORE_CONTEXT_DISPATCH seq={i} pc={d['pc']:06x} "
                     f"opcode={d['opcode']:04x} ccr={d['ccr']:02x} cycle={d['cycle']} registers={regs}")
    lines.append('YAMANIX SCI1_STORE_CONTEXT_END hardware_validated=0')
    raw = ('\n'.join(lines) + '\n').encode()
    return raw, dict(trace_sha256=hashlib.sha256(raw).hexdigest(), sci1_source_writer_enabled=True)


class SourceWriterTests(unittest.TestCase):
    def test_reference_and_flow(self):
        raw, manifest = reference_fixture()
        trace, origin = fixture()
        self.assertEqual(reference_trace(raw, manifest), trace)
        self.assertIsNone(compare(trace, dict(sci1_source_writer=copy.deepcopy(trace))))
        flow = verify_flow(trace, origin)
        self.assertEqual(flow['address'], '0x2298ff')
        self.assertEqual(flow['value'], 1)
        self.assertEqual(flow['write_instruction'], '0x3c7a2')
        self.assertEqual(flow['continuation'], '0x3c8f8')

    def test_independent_comparison_fields(self):
        trace, _ = fixture()
        for field, value in (('pc', 0x03c7a6), ('opcode', 0x68c9), ('ccr', 0x81),
                             ('cycle', CYCLES[2] + 1)):
            changed = copy.deepcopy(trace)
            changed['dispatches'][2][field] = value
            self.assertEqual(compare(trace, dict(sci1_source_writer=changed))['field'], field)
        changed = copy.deepcopy(trace)
        changed['dispatches'][2]['registers'][4] ^= 2
        diff = compare(trace, dict(sci1_source_writer=changed))
        self.assertEqual((diff['field'], diff['register']), ('registers', 4))

    def test_address_value_flags_timing_and_continuation(self):
        trace, origin = fixture()
        for index, field, value in ((1, 'ccr', 1), (2, 'ccr', 9), (3, 'ccr', 9),
                                    (4, 'pc', 0x03c8fa), (2, 'cycle', CYCLES[2] + 1)):
            changed = copy.deepcopy(trace)
            changed['dispatches'][index][field] = value
            with self.assertRaises(ValueError):
                verify_flow(changed, origin)
        for index, reg in ((0, 13), (1, 0), (2, 4), (2, 12), (4, 0)):
            changed = copy.deepcopy(trace)
            changed['dispatches'][index]['registers'][reg] ^= 1
            with self.assertRaises(ValueError):
                verify_flow(changed, origin)
        for reg in (4, 12):
            changed = copy.deepcopy(trace)
            for event in changed['dispatches']:
                event['registers'][reg] ^= 1
            with self.assertRaises(ValueError):
                verify_flow(changed, origin)
        for field, value in (('value', 2), ('mask', 0xff00), ('pc', 0x03c7a6),
                             ('ccr', 9), ('cycle', CYCLES[3] + 1)):
            changed = copy.deepcopy(origin)
            changed['last_write'][field] = value
            with self.assertRaises(ValueError):
                verify_flow(trace, changed)

    def test_reject_incomplete_and_unmatched(self):
        raw, manifest = reference_fixture()
        with self.assertRaises(ValueError):
            reference_trace(raw, dict(manifest, sci1_source_writer_enabled=False))
        with self.assertRaises(ValueError):
            reference_trace(raw, dict(manifest, trace_sha256='wrong'))
        for old, new in ((b'dropped=0', b'dropped=1'), (b'seq=2', b'seq=3'),
                         (b'STORE_CONTEXT_END', b'STORE_CONTEXT_MISSING')):
            bad = raw.replace(old, new)
            with self.assertRaises(ValueError):
                reference_trace(bad, dict(manifest, trace_sha256=hashlib.sha256(bad).hexdigest()))


if __name__ == '__main__':
    unittest.main()
