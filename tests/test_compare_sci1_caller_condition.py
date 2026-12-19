import copy
import hashlib
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from compare_sci1_caller_condition import (WINDOW, PATH, OPCODES, reference_capture,
    compare, branch_summary, operand_address)
from compare_sci0_reset import ROM_SHA256


def fixture():
    registers = [0, 0x9800, 0, 1, 0x9100, 2, 0x1d4, 0x1d0,
                 0x23, 0x22, 0, 0, 0x22, 0, 0x23, 0x23]
    lines = []
    for i, (pc, opcode, cycle) in enumerate(zip(PATH, OPCODES, (86732220, 86732226, 86732228, 86732232, 86732236))):
        regs = registers.copy()
        if i == 0:
            regs[1] += 1
        lines.append(f'YAMANIX SCI1_CALLER_CONDITION seq={i} pc={pc:06x} opcode={opcode:04x} '
                     f'ccr=04 cycle={cycle} registers=' + ','.join(f'{r:04x}' for r in regs))
    lines += ['YAMANIX SCI1_CALLER_READ seq=0 address=2301d1 value=00 cycle=86732226',
              'YAMANIX SCI1_CALLER_CONDITION_END count=5 dropped=0 capacity=16 hardware_validated=0']
    raw = ('\n'.join(lines) + '\n').encode()
    manifest = dict(trace_sha256=hashlib.sha256(raw).hexdigest(), returncode=0,
                    live_bridge_completed=True, rom_identity=dict(sha256=ROM_SHA256, matches_known_an1x_104=True),
                    panel_profile='idle-experiment', dsp_profile='firmware-contract',
                    eg_readback='an1x-level-experiment', dsp_sample_execution=False, dms_board='absent',
                    midi_input=None, midi_control=None, sci1_caller_condition_enabled=True,
                    boot_cpu_window=list(WINDOW))
    reference = reference_capture(raw, manifest)
    report = dict(status='cycle_limit', cpu_failed=False, cycles_requested=90000000,
                  completed_slice_cycles=90000000, lcd_profile='lcd-meg-vop3-idle-panel-experiment-16mhz',
                  adc_scan_values=[0]*8, vop3_profile='native-registers-experimental-upload-and-level',
                  vop3_sample_clock_hz=0, midi_byte_schedule=None, midi_input_events_consumed=0,
                  rom_view='swap16', bus_cost_profile='fixed-two-cycle-control',
                  sci1_caller_condition=dict(capacity=16, dropped=0,
                      events=copy.deepcopy(reference[0]), reads=copy.deepcopy(reference[1])))
    return raw, manifest, reference, report


class CallerConditionTests(unittest.TestCase):
    def test_address_value_flags_time_and_continuation(self):
        _, _, reference, report = fixture()
        self.assertIsNone(compare(reference, report))
        self.assertEqual(operand_address(reference[0][0]), 0x2301d1)
        self.assertEqual(branch_summary(reference[0]), dict(source_byte=0, destination_byte=0,
                                                           zero=True, next_pc=0xce56))
        for field in ('address', 'value', 'cycle'):
            changed = copy.deepcopy(report)
            changed['sci1_caller_condition']['reads'][0][field] += 1
            self.assertEqual(compare(reference, changed)['field'], field)
        for field in ('pc', 'opcode', 'ccr', 'cycle', 'registers'):
            changed = copy.deepcopy(report)
            event = changed['sci1_caller_condition']['events'][2]
            if field == 'registers':
                event[field][6] += 1
            else:
                event[field] += 1
            self.assertEqual(compare(reference, changed)['field'], field)
        changed = copy.deepcopy(report)
        changed['sci1_caller_condition']['events'][3]['pc'] = 0xce42
        self.assertEqual(compare(reference, changed)['field'], 'pc')

    def test_reject_incomplete_or_unmatched(self):
        raw, manifest, reference, report = fixture()
        with self.assertRaises(ValueError):
            reference_capture(raw, dict(manifest, boot_cpu_window=[0, 1]))
        for old, new in ((b'dropped=0', b'dropped=1'), (b'value=00', b'value=01'),
                         (b'address=2301d1', b'address=2301d0')):
            bad = raw.replace(old, new)
            with self.assertRaises(ValueError):
                reference_capture(bad, dict(manifest, trace_sha256=hashlib.sha256(bad).hexdigest()))
        report['sci1_caller_condition']['dropped'] = 1
        with self.assertRaises(ValueError):
            compare(reference, report)


if __name__ == '__main__':
    unittest.main()
