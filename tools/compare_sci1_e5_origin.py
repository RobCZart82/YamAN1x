#!/usr/bin/env python3
"""Compare the last observed E5 value change before the selected SCI1 load."""
import argparse
import hashlib
import json
from pathlib import Path
import re

from compare_sci0_reset import ROM_SHA256
from compare_sci1_source_writer import reference_trace as writer_reference, compare as compare_writer, verify_flow as verify_writer
from compare_sci1_source_origin import reference_origin, compare as compare_origin, verify_link
from compare_sci1_writer_input import reference_capture, compare as compare_input

ROLES = ('before', 'after', 'predecessor', 'target')
SUMMARY = re.compile(r'SCI1_E5_CONTEXT reached=([01])$')
DISPATCH = re.compile(r'SCI1_E5_CONTEXT_DISPATCH role=(before|after|predecessor|target) '
                      r'pc=([0-9a-f]{6}) opcode=([0-9a-f]{4}) ccr=([0-9a-f]{2}) '
                      r'cycle=(\d+) registers=([0-9a-f]{4}(?:,[0-9a-f]{4}){15})$')
READS = re.compile(r'SCI1_E5_CONTEXT_READS count=(\d+) dropped=(\d+)$')
READ = re.compile(r'SCI1_E5_CONTEXT_READ seq=(\d+) address=([0-9a-f]{6}) '
                  r'value=([0-9a-f]{4}) mask=([0-9a-f]{4}) cycle=(\d+)$')
END = re.compile(r'SCI1_E5_CONTEXT_END hardware_validated=0$')


def validate(trace):
    if (not isinstance(trace, dict) or set(trace) != {'reached', 'dropped', 'reads', *ROLES} or
            trace['reached'] is not True or type(trace['dropped']) is not int or trace['dropped'] != 0 or
            not isinstance(trace['reads'], list) or len(trace['reads']) != 2):
        raise ValueError('Missing or dropped E5 context')
    for role in ROLES:
        d = trace[role]
        if (not isinstance(d, dict) or set(d) != {'pc', 'opcode', 'ccr', 'cycle', 'registers'} or
                any(type(d[k]) is not int for k in ('pc', 'opcode', 'ccr', 'cycle')) or
                not 0 <= d['pc'] <= 0xffffff or not 0 <= d['opcode'] <= 0xffff or
                not 0 <= d['ccr'] <= 255 or d['cycle'] < 0 or not isinstance(d['registers'], list) or
                len(d['registers']) != 16 or
                any(type(r) is not int or not 0 <= r <= 0xffff for r in d['registers'])):
            raise ValueError('Invalid E5 dispatch')
    for r in trace['reads']:
        if (not isinstance(r, dict) or set(r) != {'address', 'value', 'mask', 'cycle'} or
                any(type(v) is not int for v in r.values()) or not 0 <= r['address'] <= 0xffffff or
                not 0 <= r['value'] <= 0xffff or not 0 <= r['mask'] <= 0xffff or r['cycle'] < 0):
            raise ValueError('Invalid E5 read')


def reference(raw, manifest):
    if (manifest.get('trace_sha256') != hashlib.sha256(raw).hexdigest() or
            manifest.get('sci1_e5_origin_enabled') is not True):
        raise ValueError('Missing or unmatched E5 capture')
    trace, count, ended = {}, None, False
    reads = []
    for line in raw.decode().splitlines():
        if 'YAMANIX SCI1_E5_CONTEXT' not in line:
            continue
        body = line.split('YAMANIX ', 1)[1].strip()
        if ended:
            raise ValueError('E5 records after completion')
        if m := SUMMARY.fullmatch(body):
            if trace:
                raise ValueError('Repeated E5 summary')
            trace['reached'] = m[1] == '1'
        elif m := DISPATCH.fullmatch(body):
            role, pc, op, ccr, cycle, regs = m.groups()
            if ('reached' not in trace or count is not None or role in trace or
                    len(trace) > len(ROLES) or role != ROLES[len(trace) - 1]):
                raise ValueError('Unordered E5 dispatch')
            trace[role] = dict(pc=int(pc, 16), opcode=int(op, 16), ccr=int(ccr, 16),
                               cycle=int(cycle), registers=[int(r, 16) for r in regs.split(',')])
        elif m := READS.fullmatch(body):
            if count is not None or not all(role in trace for role in ROLES):
                raise ValueError('Unordered E5 read summary')
            count, dropped = map(int, m.groups())
            trace['dropped'] = dropped
        elif m := READ.fullmatch(body):
            seq, address, value, mask, cycle = m.groups()
            if count is None or int(seq) != len(reads):
                raise ValueError('Unordered E5 read')
            reads.append(dict(address=int(address, 16), value=int(value, 16), mask=int(mask, 16), cycle=int(cycle)))
        elif END.fullmatch(body):
            ended = True
        else:
            raise ValueError('Malformed E5 record')
    if not ended or count != len(reads):
        raise ValueError('Incomplete E5 capture')
    trace['reads'] = reads
    validate(trace)
    return trace


def instruction_words(rom, pc):
    # The local AN1x image uses the swap16 view used by the matched native run.
    if hashlib.sha256(rom).hexdigest() != ROM_SHA256 or pc & 1 or pc + 6 > len(rom):
        raise ValueError('Local ROM identity or instruction address differs')
    return tuple((rom[a + 1] << 8) | rom[a] for a in range(pc, pc + 6, 2))


def verify_flow(trace, words, writer):
    validate(trace)
    before, after, prev, target = (trace[k] for k in ROLES)
    prefix, operand, displacement = words
    if (before['pc'] != 0x09a694 or before['opcode'] != prefix or prefix != 0x0100 or
            operand & 0xff08 != 0x6f00 or after['pc'] != before['pc'] + 6 or
            after['cycle'] != before['cycle'] + 10):
        raise ValueError('E5 producer instruction or continuation differs')
    base, dest = (operand >> 4) & 7, operand & 7
    if dest != 5:
        raise ValueError('The selected instruction does not write ER5')
    regs = before['registers'][:]
    offset = displacement if displacement < 0x8000 else displacement - 0x10000
    address = (((regs[base + 8] << 16) | regs[base]) + offset) & 0xffffff
    hi, lo = trace['reads']
    if (hi['address'] != address or lo['address'] != (address + 2) & 0xffffff or
            hi['mask'] != 0xffff or lo['mask'] != 0xffff or
            hi['cycle'] != before['cycle'] + 8 or lo['cycle'] != before['cycle'] + 10):
        raise ValueError('E5 source address, lane or timing differs')
    value = (hi['value'] << 16) | lo['value']
    regs[dest], regs[dest + 8] = value & 0xffff, value >> 16
    flags = (before['ccr'] & ~0x0e) | (8 if value & 0x80000000 else 0) | (4 if value == 0 else 0)
    if (before['registers'][13] == after['registers'][13] or after['registers'] != regs or
            after['ccr'] != flags):
        raise ValueError('E5 value or flags are not explained by the long load')
    # BEQ uses a signed byte displacement relative to the following instruction.
    delta = prev['opcode'] & 255
    delta = delta if delta < 128 else delta - 256
    if (prev['pc'] != 0x03c748 or prev['opcode'] >> 8 != 0x47 or not prev['ccr'] & 4 or
            target['pc'] != (prev['pc'] + 2 + delta) & 0xffffff or
            target['cycle'] != prev['cycle'] + 4 or target['ccr'] != prev['ccr'] or
            target['registers'] != prev['registers'] or target['registers'][13] != regs[13] or
            target['cycle'] != 76549268 or target != writer['dispatches'][0]):
        raise ValueError('E5 branch or source-writer continuation differs')
    return dict(load_pc=hex(before['pc']), source=hex(address), value=value, e5=regs[13],
                read_cycles=[hi['cycle'], lo['cycle']], branch_pc=hex(prev['pc']),
                continuation=hex(target['pc']), ccr=after['ccr'])


def compare(trace, report):
    actual = report.get('sci1_e5_origin')
    validate(actual)
    timeline = [(trace[role]['cycle'], 1, role, None) for role in ROLES]
    timeline += [(r['cycle'], 0, 'reads', i) for i, r in enumerate(trace['reads'])]
    for _, _, role, index in sorted(timeline):
        left = trace[role] if index is None else trace[role][index]
        right = actual[role] if index is None else actual[role][index]
        for field in left:
            if left[field] != right[field]:
                if field == 'registers':
                    reg = next(i for i, (a, b) in enumerate(zip(left[field], right[field])) if a != b)
                    return dict(role=role, index=index, field=field, register=reg, mame=left[field][reg], project=right[field][reg])
                return dict(role=role, index=index, field=field, mame=left[field], project=right[field])
    return None


def verify_stack(rows, trace):
    # Address, writes, last cycle, byte, bus mask, exposed PC and CCR.
    if not isinstance(rows, list) or len(rows) != 4:
        raise ValueError('Missing stack lanes')
    for i, row in enumerate(rows):
        read = trace['reads'][i // 2]
        if (not isinstance(row, list) or len(row) != 7 or any(type(v) is not int for v in row)):
            raise ValueError('Malformed stack lane')
        address, count, cycle, value, mask, pc, ccr = row
        if (address != 0x2301aa + i or count <= 0 or not 0 <= cycle < read['cycle'] or
                mask not in (0xffff, 0xff if i % 2 else 0xff00) or
                not 0 <= pc <= 0xffffff or not 0 <= ccr <= 255 or
                value != ((read['value'] >> (0 if i % 2 else 8)) & 255)):
            raise ValueError(f'Unexplained stack byte at lane {i}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mame-trace', type=Path, required=True)
    parser.add_argument('--mame-manifest', type=Path, required=True)
    parser.add_argument('--rom', type=Path, required=True, help='Local unchanged AN1x image')
    parser.add_argument('--native-report', type=Path, action='append', required=True)
    args = parser.parse_args()
    try:
        raw = args.mame_trace.read_bytes()
        manifest = json.loads(args.mame_manifest.read_text())
        inputs = reference_capture(raw, manifest)
        origin = reference_origin(raw, manifest)
        verify_link(origin, inputs)
        writer = writer_reference(raw, manifest)
        verify_writer(writer, origin)
        trace = reference(raw, manifest)
        words = instruction_words(args.rom.read_bytes(), trace['before']['pc'])
        flow = verify_flow(trace, words, writer)
        lanes = [list(map(int, line.split('YAMANIX STACK_LANE ', 1)[1].split()))
                 for line in raw.decode().splitlines() if 'YAMANIX STACK_LANE ' in line]
        if lanes:
            verify_stack(lanes, trace)
        differences = []
        for path in args.native_report:
            report = json.loads(path.read_text())
            if lanes or 'sci1_stack' in report:
                verify_stack(report.get('sci1_stack'), report['sci1_e5_origin'])
                if lanes != report['sci1_stack']:
                    raise ValueError(f'Stack write history differs in {path.name}')
            differences.append(compare(trace, report) or compare_writer(writer, report) or
                               compare_origin(origin, report) or compare_input(inputs, report))
            if not differences[-1]:
                verify_flow(report['sci1_e5_origin'], words, report['sci1_source_writer'])
        print(json.dumps(dict(flow=flow, stack_lanes=lanes, first_differences=differences, hardware_validated=False), indent=2))
        if any(differences):
            raise SystemExit(1)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(2, f'Invalid capture: {error}\n')


if __name__ == '__main__':
    main()
