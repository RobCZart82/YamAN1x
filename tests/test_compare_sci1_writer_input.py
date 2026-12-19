import copy
import hashlib
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from compare_sci1_writer_input import (FIRST, LAST, SOURCE, DESTINATION, PATH, OPCODES,
                                       reference_capture, compare, verify_flow)
from compare_sci0_reset import ROM_SHA256


def trace_fixture():
    registers = [0] * 16
    registers[6], registers[14] = 0x1d4, 0x23
    dispatches = [dict(pc=pc, opcode=op, ccr=4, cycle=cycle, registers=registers[:])
                  for pc, op, cycle in zip(PATH, OPCODES, (FIRST, FIRST + 8, FIRST + 14, LAST))]
    accesses = [dict(write=False, address=SOURCE, pc=PATH[1], mask=255, value=0, ccr=4, cycle=FIRST + 8),
                dict(write=True, address=DESTINATION, pc=PATH[2], mask=255, value=0, ccr=4, cycle=FIRST + 14)]
    return dict(capacity=8, dropped=0, dispatches=dispatches, accesses=accesses)


def native(trace):
    return dict(status='cycle_limit', cpu_failed=False, completed_slice_cycles=90_000_000,
                cycles_requested=90_000_000, lcd_profile='lcd-meg-vop3-idle-panel-experiment-16mhz',
                adc_scan_values=[0] * 8, vop3_profile='native-registers-experimental-upload-and-level',
                vop3_sample_clock_hz=0, midi_byte_schedule=None, rom_view='swap16',
                bus_cost_profile='fixed-two-cycle-control', midi_input_events_consumed=0,
                sci1_writer_input=trace)


def reference_fixture():
    trace = trace_fixture()
    lines = []
    for i, d in enumerate(trace['dispatches']):
        regs = ','.join(f'{r:04x}' for r in d['registers'])
        lines.append(f"YAMANIX SCI1_WRITER_DISPATCH seq={i} pc={d['pc']:06x} opcode={d['opcode']:04x} "
                     f"ccr={d['ccr']:02x} cycle={d['cycle']} registers={regs}")
    for i, a in enumerate(trace['accesses']):
        op = 'W' if a['write'] else 'R'
        lines.append(f"YAMANIX SCI1_WRITER_ACCESS seq={i} op={op} address={a['address']:06x} "
                     f"pc={a['pc']:06x} mask={a['mask']:04x} value={a['value']:02x} "
                     f"ccr={a['ccr']:02x} cycle={a['cycle']}")
    lines.append('YAMANIX SCI1_WRITER_END dropped=0 hardware_validated=0')
    raw = ('\n'.join(lines) + '\n').encode()
    manifest = dict(trace_sha256=hashlib.sha256(raw).hexdigest(), returncode=0, live_bridge_completed=True,
                    rom_identity=dict(sha256=ROM_SHA256, matches_known_an1x_104=True),
                    panel_profile='idle-experiment', dsp_profile='firmware-contract',
                    eg_readback='an1x-level-experiment', dsp_sample_execution=False, dms_board='absent',
                    midi_input=None, midi_control=None, sci1_writer_input_enabled=True)
    return raw, manifest


class WriterInputTests(unittest.TestCase):
    def test_reference_and_flow(self):
        raw, manifest = reference_fixture()
        trace = reference_capture(raw, manifest)
        self.assertEqual(trace, trace_fixture())
        self.assertEqual(verify_flow(trace)['destination'], DESTINATION)
        self.assertIsNone(compare(trace, native(copy.deepcopy(trace))))

    def test_independent_fields_and_first_difference(self):
        trace = trace_fixture()
        for field, value in (('address', SOURCE - 2), ('pc', 0xce32), ('mask', 0xffff),
                             ('value', 1), ('ccr', 0x84), ('cycle', FIRST + 7), ('write', True)):
            changed = copy.deepcopy(trace)
            changed['accesses'][0][field] = value
            result = compare(trace, native(changed))
            self.assertEqual((result['stream'], result['index'], result['field']), ('accesses', 0, field))
        for field, value in (('pc', 0xce32), ('opcode', 0x6ee9), ('ccr', 0x84), ('cycle', FIRST + 7)):
            changed = copy.deepcopy(trace)
            changed['dispatches'][1][field] = value
            self.assertEqual(compare(trace, native(changed))['field'], field)
        changed = copy.deepcopy(trace)
        changed['dispatches'][1]['registers'][0] = 1
        self.assertEqual(compare(trace, native(changed))['register'], 0)
        changed['accesses'][0]['value'] = 1
        self.assertEqual(compare(trace, native(changed))['stream'], 'accesses')

    def test_flow_rejects_unexplained_address_value_flags_and_continuation(self):
        for stream, index, field, value in (('accesses', 0, 'address', SOURCE - 2),
                ('accesses', 1, 'value', 1), ('accesses', 1, 'pc', 0xce36),
                ('dispatches', 1, 'ccr', 0), ('dispatches', 2, 'pc', 0xce36)):
            changed = trace_fixture()
            changed[stream][index][field] = value
            with self.assertRaises(ValueError):
                verify_flow(changed)
        changed = trace_fixture()
        changed['dispatches'][1]['registers'][6] += 2
        with self.assertRaises(ValueError):
            verify_flow(changed)

    def test_incomplete_or_unmatched_captures_rejected(self):
        raw, manifest = reference_fixture()
        with self.assertRaises(ValueError):
            reference_capture(raw, dict(manifest, trace_sha256='wrong'))
        with self.assertRaises(ValueError):
            reference_capture(raw, dict(manifest, midi_control='note'))
        bad = raw.replace(b'dropped=0', b'dropped=1')
        with self.assertRaises(ValueError):
            reference_capture(bad, dict(manifest, trace_sha256=hashlib.sha256(bad).hexdigest()))
        changed = trace_fixture()
        changed['dispatches'].pop()
        with self.assertRaises(ValueError):
            compare(trace_fixture(), native(changed))


if __name__ == '__main__':
    unittest.main()
