import copy
import hashlib
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from compare_sci1_e5_origin import ROLES, reference, compare, verify_flow, instruction_words


def fixture():
    regs = [0] * 16
    regs[7], regs[15], regs[5], regs[13] = 0x01ba, 0x23, 0x1111, 1
    before = dict(pc=0x09a694, opcode=0x0100, ccr=3, cycle=76547540, registers=regs[:])
    regs[5], regs[13] = 0x4567, 0x8001
    after = dict(pc=0x09a69a, opcode=0x0100, ccr=9, cycle=76547550, registers=regs[:])
    prev = dict(pc=0x03c748, opcode=0x4754, ccr=4, cycle=76549264, registers=regs[:])
    target = dict(pc=0x03c79e, opcode=0x0dd0, ccr=4, cycle=76549268, registers=regs[:])
    reads = [dict(address=0x2301aa, value=0x8001, mask=0xffff, cycle=76547548),
             dict(address=0x2301ac, value=0x4567, mask=0xffff, cycle=76547550)]
    trace = dict(reached=True, dropped=0, before=before, after=after, predecessor=prev, target=target, reads=reads)
    writer = dict(dispatches=[copy.deepcopy(target)])
    # Signed displacement exercises the address calculation independently.
    words = (0x0100, 0x6f75, 0xfff0)
    return trace, writer, words


def reference_fixture():
    trace, _, _ = fixture()
    lines = ['YAMANIX SCI1_E5_CONTEXT reached=1']
    for role in ROLES:
        d = trace[role]
        regs = ','.join(f'{r:04x}' for r in d['registers'])
        lines.append(f"YAMANIX SCI1_E5_CONTEXT_DISPATCH role={role} pc={d['pc']:06x} "
                     f"opcode={d['opcode']:04x} ccr={d['ccr']:02x} cycle={d['cycle']} registers={regs}")
    lines.append('YAMANIX SCI1_E5_CONTEXT_READS count=2 dropped=0')
    for i, r in enumerate(trace['reads']):
        lines.append(f"YAMANIX SCI1_E5_CONTEXT_READ seq={i} address={r['address']:06x} "
                     f"value={r['value']:04x} mask={r['mask']:04x} cycle={r['cycle']}")
    lines.append('YAMANIX SCI1_E5_CONTEXT_END hardware_validated=0')
    raw = ('\n'.join(lines) + '\n').encode()
    return raw, dict(trace_sha256=hashlib.sha256(raw).hexdigest(), sci1_e5_origin_enabled=True)


class E5OriginTests(unittest.TestCase):
    def test_reference_and_value(self):
        raw, manifest = reference_fixture()
        trace, writer, words = fixture()
        self.assertEqual(reference(raw, manifest), trace)
        self.assertIsNone(compare(trace, dict(sci1_e5_origin=copy.deepcopy(trace))))
        flow = verify_flow(trace, words, writer)
        self.assertEqual((flow['source'], flow['value'], flow['e5']), ('0x2301aa', 0x80014567, 0x8001))

    def test_comparison_fields(self):
        trace, _, _ = fixture()
        for field in ('pc', 'opcode', 'ccr', 'cycle'):
            changed = copy.deepcopy(trace)
            changed['before'][field] ^= 1
            self.assertEqual(compare(trace, dict(sci1_e5_origin=changed))['field'], field)
        changed = copy.deepcopy(trace)
        changed['after']['registers'][13] ^= 1
        diff = compare(trace, dict(sci1_e5_origin=changed))
        self.assertEqual((diff['role'], diff['field'], diff['register']), ('after', 'registers', 13))
        for field in ('address', 'value', 'mask', 'cycle'):
            changed = copy.deepcopy(trace)
            changed['reads'][0][field] ^= 1
            self.assertEqual(compare(trace, dict(sci1_e5_origin=changed))['field'], field)

    def test_independent_address_value_flags_timing_and_continuation(self):
        trace, writer, words = fixture()
        for role, field, value in (('after', 'ccr', 1), ('after', 'pc', 0x09a69c),
                                   ('after', 'cycle', 76547551), ('predecessor', 'ccr', 0),
                                   ('target', 'pc', 0x03c7a0), ('target', 'cycle', 76549269)):
            changed = copy.deepcopy(trace)
            changed[role][field] = value
            with self.assertRaises(ValueError):
                verify_flow(changed, words, writer)
        for field, value in (('address', 0x2301a8), ('value', 0), ('mask', 0xff), ('cycle', 76547549)):
            changed = copy.deepcopy(trace)
            changed['reads'][0][field] = value
            with self.assertRaises(ValueError):
                verify_flow(changed, words, writer)
        for reg in (5, 13):
            changed = copy.deepcopy(trace)
            changed['after']['registers'][reg] ^= 1
            with self.assertRaises(ValueError):
                verify_flow(changed, words, writer)
        with self.assertRaises(ValueError):
            verify_flow(trace, (0x0100, 0x6f74, 0xfff0), writer)
        with self.assertRaises(ValueError):
            verify_flow(trace, (0x0100, 0x6f75, 0x0010), writer)

    def test_incomplete_and_unmatched(self):
        raw, manifest = reference_fixture()
        with self.assertRaises(ValueError):
            reference(raw, dict(manifest, sci1_e5_origin_enabled=False))
        with self.assertRaises(ValueError):
            reference(raw, dict(manifest, trace_sha256='wrong'))
        for old, new in ((b'seq=1', b'seq=2'), (b'dropped=0', b'dropped=1'),
                         (b'CONTEXT_END', b'CONTEXT_MISSING')):
            bad = raw.replace(old, new)
            with self.assertRaises(ValueError):
                reference(bad, dict(manifest, trace_sha256=hashlib.sha256(bad).hexdigest()))

    def test_local_rom_identity_and_word_order(self):
        rom = bytes((0x00, 0x01, 0x75, 0x6f, 0x10, 0x00))
        with patch('compare_sci1_e5_origin.ROM_SHA256', hashlib.sha256(rom).hexdigest()):
            self.assertEqual(instruction_words(rom, 0), (0x0100, 0x6f75, 0x0010))
            with self.assertRaises(ValueError):
                instruction_words(rom, 1)
            with self.assertRaises(ValueError):
                instruction_words(rom[:-1], 0)


if __name__ == '__main__':
    unittest.main()
