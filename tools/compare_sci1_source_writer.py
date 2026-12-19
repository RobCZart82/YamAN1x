#!/usr/bin/env python3
"""Compare the bounded instruction path that wrote the SCI1 source byte."""
import argparse
import hashlib
import json
from pathlib import Path
import re

from compare_sci1_source_origin import (
    reference_origin, compare as compare_origin, verify_link,
)
from compare_sci1_writer_input import SOURCE, reference_capture as writer_reference, compare as compare_writer

PATH = (0x03c79e, 0x03c7a0, 0x03c7a2, 0x03c7a4, 0x03c8f8)
OPCODES = (0x0dd0, 0xe87f, 0x68c8, 0x5a03, 0x5e09)
CYCLES = (76_549_268, 76_549_270, 76_549_272, 76_549_276, 76_549_282)
SUMMARY = re.compile(r'SCI1_STORE_CONTEXT count=(\d+) dropped=(\d+)$')
DISPATCH = re.compile(r'SCI1_STORE_CONTEXT_DISPATCH seq=(\d+) pc=([0-9a-f]{6}) '
                      r'opcode=([0-9a-f]{4}) ccr=([0-9a-f]{2}) cycle=(\d+) '
                      r'registers=([0-9a-f]{4}(?:,[0-9a-f]{4}){15})$')
END = re.compile(r'SCI1_STORE_CONTEXT_END hardware_validated=0$')


def validate_trace(trace):
    if (not isinstance(trace, dict) or set(trace) != {'capacity', 'dropped', 'dispatches'} or
            trace['capacity'] != 8 or trace['dropped'] != 0 or len(trace['dispatches']) != 5):
        raise ValueError('Missing, repeated or dropped source-writer dispatches')
    for d in trace['dispatches']:
        if (not isinstance(d, dict) or set(d) != {'pc', 'opcode', 'ccr', 'cycle', 'registers'} or
                any(type(d[k]) is not int for k in ('pc', 'opcode', 'ccr', 'cycle')) or
                not 0 <= d['pc'] <= 0xffffff or not 0 <= d['opcode'] <= 0xffff or
                not 0 <= d['ccr'] <= 255 or not CYCLES[0] <= d['cycle'] <= CYCLES[-1] or
                not isinstance(d['registers'], list) or len(d['registers']) != 16 or
                any(type(r) is not int or not 0 <= r <= 0xffff for r in d['registers'])):
            raise ValueError('Invalid source-writer dispatch')
    if any(a['cycle'] > b['cycle'] for a, b in zip(trace['dispatches'], trace['dispatches'][1:])):
        raise ValueError('Source-writer dispatches are unordered')


def reference_trace(raw, manifest):
    if (manifest.get('trace_sha256') != hashlib.sha256(raw).hexdigest() or
            manifest.get('sci1_source_writer_enabled') is not True):
        raise ValueError('Missing or unmatched source-writer capture')
    summary, dispatches, ended = None, [], False
    for line in raw.decode().splitlines():
        if 'YAMANIX SCI1_STORE_CONTEXT' not in line:
            continue
        body = line.split('YAMANIX ', 1)[1].strip()
        if ended:
            raise ValueError('Source-writer records after completion')
        if match := SUMMARY.fullmatch(body):
            if summary is not None or dispatches:
                raise ValueError('Repeated source-writer summary')
            summary = tuple(map(int, match.groups()))
        elif match := DISPATCH.fullmatch(body):
            if summary is None:
                raise ValueError('Missing source-writer summary')
            seq, pc, opcode, ccr, cycle, regs = match.groups()
            if int(seq) != len(dispatches):
                raise ValueError('Invalid source-writer sequence')
            dispatches.append(dict(pc=int(pc, 16), opcode=int(opcode, 16), ccr=int(ccr, 16),
                                   cycle=int(cycle), registers=[int(r, 16) for r in regs.split(',')]))
        elif END.fullmatch(body):
            ended = True
        else:
            raise ValueError('Malformed source-writer record')
    if not ended or summary != (len(dispatches), 0):
        raise ValueError('Incomplete or dropped source-writer capture')
    trace = dict(capacity=8, dropped=0, dispatches=dispatches)
    validate_trace(trace)
    return trace


def nzv(flags, value, bits):
    return (flags & ~0x0e) | (8 if value & (1 << (bits - 1)) else 0) | (4 if value == 0 else 0)


def verify_flow(trace, origin):
    validate_trace(trace)
    events = trace['dispatches']
    if (tuple(d['pc'] for d in events) != PATH or tuple(d['opcode'] for d in events) != OPCODES or
            tuple(d['cycle'] for d in events) != CYCLES):
        raise ValueError('Source-writer instruction path or timing differs')
    before, masked, store, after, continuation = events
    regs = before['registers'][:]
    # MOV.W E5,R0, then AND.B #0x7f,R0L. Register words are R0..R7,E0..E7.
    regs[0] = regs[13]
    if masked['registers'] != regs or masked['ccr'] != nzv(before['ccr'], regs[0], 16):
        raise ValueError('Source word or MOV.W flags do not explain the writer')
    regs[0] = (regs[0] & 0xff00) | (regs[0] & 0x7f)
    if store['registers'] != regs or store['ccr'] != nzv(masked['ccr'], regs[0] & 255, 8):
        raise ValueError('AND.B value or flags do not explain the store')
    address = ((regs[12] << 16) | regs[4]) & 0xffffff  # ER4
    value = regs[0] & 255  # R0L
    flags = nzv(store['ccr'], value, 8)
    last = origin['last_write']
    if (address != SOURCE or origin['writes'] != 1 or last is None or
            last != dict(value=value, mask=0xff, pc=after['pc'], ccr=flags, cycle=after['cycle']) or
            after['ccr'] != flags or continuation['ccr'] != flags or
            after['registers'] != regs or continuation['registers'] != regs):
        raise ValueError('Store address, value, flags or continuation is unexplained')
    return dict(word_source='E5', byte_source='R0L', address=hex(address), value=value,
                write_instruction=hex(store['pc']), exposed_pc=hex(after['pc']),
                continuation=hex(continuation['pc']), cycle=last['cycle'], ccr=flags)


def compare(trace, report):
    actual = report.get('sci1_source_writer')
    validate_trace(actual)
    for i, (left, right) in enumerate(zip(trace['dispatches'], actual['dispatches'])):
        for field in ('pc', 'opcode', 'ccr', 'cycle', 'registers'):
            if left[field] != right[field]:
                if field == 'registers':
                    j = next(j for j, (a, b) in enumerate(zip(left[field], right[field])) if a != b)
                    return dict(index=i, field=field, register=j, mame=left[field][j], project=right[field][j])
                return dict(index=i, field=field, mame=left[field], project=right[field])
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mame-trace', type=Path, required=True)
    parser.add_argument('--mame-manifest', type=Path, required=True)
    parser.add_argument('--native-report', type=Path, action='append', required=True)
    args = parser.parse_args()
    try:
        raw = args.mame_trace.read_bytes()
        manifest = json.loads(args.mame_manifest.read_text())
        writer = writer_reference(raw, manifest)
        origin = reference_origin(raw, manifest)
        verify_link(origin, writer)
        reference = reference_trace(raw, manifest)
        flow = verify_flow(reference, origin)
        differences = []
        for path in args.native_report:
            report = json.loads(path.read_text())
            writer_difference = compare_writer(writer, report)  # Also validates the matched run profile.
            origin_difference = compare_origin(origin, report)
            dispatch_difference = compare(reference, report)
            difference = dispatch_difference or origin_difference or writer_difference
            if not difference:
                verify_link(report['sci1_source_origin'], report['sci1_writer_input'])
                verify_flow(report['sci1_source_writer'], report['sci1_source_origin'])
            differences.append(difference)
        print(json.dumps(dict(flow=flow, first_differences=differences, hardware_validated=False), indent=2))
        if any(differences):
            raise SystemExit(1)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(2, f'Invalid capture: {error}\n')


if __name__ == '__main__':
    main()
