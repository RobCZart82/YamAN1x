#!/usr/bin/env python3
"""Compare the observed bounded SCI1 caller condition with pinned MAME."""
import argparse
import hashlib
import json
from pathlib import Path
import re

from compare_sci0_reset import ROM_SHA256
from compare_timer_preroll import validate_native_profile

WINDOW = (86_732_000, 86_732_524)
PATH = (0x00ce3a, 0x00ce3e, 0x00ce40, 0x00ce56, 0x00ce90)
OPCODES = (0x6e69, 0x1c98, 0x4714, 0x4038, 0x0b87)
FIELDS = ('pc', 'opcode', 'ccr', 'cycle', 'registers')
ROW = re.compile(r'SCI1_CALLER_CONDITION seq=(\d+) pc=([0-9a-f]{6}) opcode=([0-9a-f]{4}) '
                 r'ccr=([0-9a-f]{2}) cycle=(\d+) registers=([0-9a-f]{4}(?:,[0-9a-f]{4}){15})$')
END = re.compile(r'SCI1_CALLER_CONDITION_END count=(\d+) dropped=(\d+) capacity=(\d+) hardware_validated=0$')
READ = re.compile(r'SCI1_CALLER_READ seq=(\d+) address=([0-9a-f]{6}) value=([0-9a-f]{2}) cycle=(\d+)$')


def reference_capture(raw, manifest):
    if (manifest.get('trace_sha256') != hashlib.sha256(raw).hexdigest() or
            manifest.get('returncode') != 0 or manifest.get('live_bridge_completed') is not True or
            manifest.get('rom_identity', {}).get('sha256') != ROM_SHA256 or
            manifest.get('rom_identity', {}).get('matches_known_an1x_104') is not True or
            manifest.get('panel_profile') != 'idle-experiment' or
            manifest.get('dsp_profile') != 'firmware-contract' or
            manifest.get('eg_readback') != 'an1x-level-experiment' or
            manifest.get('dsp_sample_execution') is not False or
            manifest.get('dms_board') != 'absent' or manifest.get('midi_input') is not None or
            manifest.get('midi_control') is not None or
            manifest.get('sci1_caller_condition_enabled') is not True or
            manifest.get('boot_cpu_window') != list(WINDOW)):
        raise ValueError('MAME manifest or matched inputs differ')
    events, reads, ended = [], [], False
    for line in raw.decode().splitlines():
        if not any(marker in line for marker in ('YAMANIX SCI1_CALLER_CONDITION', 'YAMANIX SCI1_CALLER_READ')):
            continue
        body = line.split('YAMANIX ', 1)[1].strip()
        if ended:
            raise ValueError('Caller records after completion')
        if match := END.fullmatch(body):
            count, dropped, capacity = map(int, match.groups())
            if (count, dropped, capacity) != (len(events), 0, 16):
                raise ValueError('Incomplete or dropped caller capture')
            ended = True
        elif match := READ.fullmatch(body):
            seq, address, value, cycle = match.groups()
            if int(seq) != len(reads) or len(reads) >= 16:
                raise ValueError('Invalid caller read sequence')
            reads.append(dict(address=int(address, 16), value=int(value, 16), cycle=int(cycle)))
        elif match := ROW.fullmatch(body):
            seq, pc, opcode, ccr, cycle, regs = match.groups()
            if int(seq) != len(events) or len(events) >= 16:
                raise ValueError('Invalid caller sequence')
            events.append(dict(pc=int(pc, 16), opcode=int(opcode, 16), ccr=int(ccr, 16),
                               cycle=int(cycle), registers=[int(r, 16) for r in regs.split(',')]))
        else:
            raise ValueError('Malformed caller record')
    if not ended or tuple(e['pc'] for e in events) != PATH or tuple(e['opcode'] for e in events) != OPCODES:
        raise ValueError('Reference lacks the observed caller path')
    validate_events(events)
    validate_reads(reads)
    if len(reads) != 1 or reads[0]['address'] != operand_address(events[0]):
        raise ValueError('Reference read does not match the decoded displacement')
    if reads[0]['value'] != (events[1]['registers'][1] & 0xff):
        raise ValueError('Reference read did not reach R1L')
    branch_summary(events)
    return events, reads


def validate_events(events):
    previous = WINDOW[0]
    for event in events:
        if (set(event) != set(FIELDS) or not 0 <= event['pc'] <= 0xffffff or
                not 0 <= event['opcode'] <= 0xffff or not 0 <= event['ccr'] <= 255 or
                not previous <= event['cycle'] <= WINDOW[1] or len(event['registers']) != 16 or
                any(type(r) is not int or not 0 <= r <= 0xffff for r in event['registers'])):
            raise ValueError('Invalid caller address, value, flags, time or registers')
        previous = event['cycle']


def branch_summary(events):
    # CMP.B R1L,R0L at CE3E, followed by BEQ at CE40.
    compare, branch, continuation = events[1:4]
    source = compare['registers'][1] & 0xff
    destination = compare['registers'][0] & 0xff
    zero = bool(branch['ccr'] & 4)
    if zero != (source == destination) or continuation['pc'] != (0x00ce56 if zero else 0x00ce42):
        raise ValueError('Caller comparison flags or continuation do not agree')
    return dict(source_byte=source, destination_byte=destination, zero=zero,
                next_pc=continuation['pc'])


def operand_address(event):
    # 6E69 FFFD in the pinned ROM loads @(−3,ER6) into R1L.
    registers = event['registers']
    return (((registers[14] << 16) | registers[6]) - 3) & 0xffffff


def validate_reads(reads):
    for read in reads:
        if (set(read) != {'address', 'value', 'cycle'} or not 0 <= read['address'] <= 0xffffff or
                not 0 <= read['value'] <= 255 or not WINDOW[0] <= read['cycle'] <= WINDOW[1]):
            raise ValueError('Invalid caller operand read')


def timeline(events, reads):
    # A read at the same cycle as a dispatch precedes that dispatch.
    return sorted([('dispatch', e) for e in events] + [('read', r) for r in reads],
                  key=lambda item: (item[1]['cycle'], item[0] != 'read'))


def compare(reference, report):
    validate_native_profile(report, fixed_two_cycle=True)
    if report['completed_slice_cycles'] <= WINDOW[1] or report.get('midi_input_events_consumed') != 0:
        raise ValueError('Native run did not complete the matched input window')
    trace = report.get('sci1_caller_condition')
    if not trace or trace.get('capacity') != 16 or trace.get('dropped') != 0:
        raise ValueError('Native caller capture is absent or lossy')
    actual = trace['events']
    validate_events(actual)
    reads = trace['reads']
    validate_reads(reads)
    expected = timeline(*reference)
    # Match each stream by sequence before comparing timestamps. A changed
    # timestamp must be reported as a time difference, even across a boundary.
    streams = {'dispatch': iter(actual), 'read': iter(reads)}
    for i, (kind, left) in enumerate(expected):
        right = next(streams[kind], None)
        if right is None:
            return dict(index=i, field='missing', kind=kind)
        fields = FIELDS if kind == 'dispatch' else ('address', 'value', 'cycle')
        for field in fields:
            if left[field] != right[field]:
                if field == 'registers':
                    reg = next(j for j, (a, b) in enumerate(zip(left[field], right[field])) if a != b)
                    return dict(index=i, field=field, register=reg, mame=left[field][reg], project=right[field][reg])
                return dict(index=i, field=field, mame=left[field], project=right[field])
    if len(reference[0]) != len(actual) or len(reference[1]) != len(reads):
        return dict(field='length', mame=len(expected), project=len(actual) + len(reads))
    branch_summary(actual)
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mame-trace', type=Path, required=True)
    parser.add_argument('--mame-manifest', type=Path, required=True)
    parser.add_argument('--native-report', type=Path, action='append', required=True)
    args = parser.parse_args()
    try:
        reference = reference_capture(args.mame_trace.read_bytes(), json.loads(args.mame_manifest.read_text()))
        differences = [compare(reference, json.loads(path.read_text())) for path in args.native_report]
        print(json.dumps(dict(window=WINDOW, events=len(reference[0]), reads=reference[1],
                              condition=branch_summary(reference[0]),
                              first_differences=differences, hardware_validated=False), indent=2))
        if any(differences):
            raise SystemExit(1)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(2, f'Invalid capture: {error}\n')


if __name__ == '__main__':
    main()
