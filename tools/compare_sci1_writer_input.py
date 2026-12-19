#!/usr/bin/env python3
"""Compare the bounded input and write preceding the SCI1 caller read."""
import argparse
import hashlib
import json
from pathlib import Path
import re

from compare_sci0_reset import ROM_SHA256
from compare_timer_preroll import validate_native_profile

FIRST, LAST = 86_732_198, 86_732_220
SOURCE, DESTINATION = 0x2298ff, 0x2301d1
PATH = (0xce2a, 0xce30, 0xce34, 0xce3a)
OPCODES = (0x6a28, 0x6ee8, 0x6a28, 0x6e69)
DISPATCH = re.compile(r'SCI1_WRITER_DISPATCH seq=(\d+) pc=([0-9a-f]{6}) opcode=([0-9a-f]{4}) '
                      r'ccr=([0-9a-f]{2}) cycle=(\d+) registers=([0-9a-f]{4}(?:,[0-9a-f]{4}){15})$')
ACCESS = re.compile(r'SCI1_WRITER_ACCESS seq=(\d+) op=([RW]) address=([0-9a-f]{6}) pc=([0-9a-f]{6}) '
                    r'mask=([0-9a-f]{4}) value=([0-9a-f]{2}) ccr=([0-9a-f]{2}) cycle=(\d+)$')
END = re.compile(r'SCI1_WRITER_END dropped=(\d+) hardware_validated=0$')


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
            manifest.get('midi_control') is not None or manifest.get('sci1_writer_input_enabled') is not True):
        raise ValueError('MAME manifest or matched inputs differ')
    dispatches, accesses, ended = [], [], False
    for line in raw.decode().splitlines():
        if 'YAMANIX SCI1_WRITER_' not in line:
            continue
        body = line.split('YAMANIX ', 1)[1].strip()
        if ended:
            raise ValueError('Writer records after completion')
        if match := DISPATCH.fullmatch(body):
            seq, pc, opcode, ccr, cycle, regs = match.groups()
            if int(seq) != len(dispatches):
                raise ValueError('Invalid dispatch sequence')
            dispatches.append(dict(pc=int(pc, 16), opcode=int(opcode, 16), ccr=int(ccr, 16),
                                   cycle=int(cycle), registers=[int(r, 16) for r in regs.split(',')]))
        elif match := ACCESS.fullmatch(body):
            seq, op, address, pc, mask, value, ccr, cycle = match.groups()
            if int(seq) != len(accesses):
                raise ValueError('Invalid access sequence')
            accesses.append(dict(write=op == 'W', address=int(address, 16), pc=int(pc, 16),
                                 mask=int(mask, 16), value=int(value, 16), ccr=int(ccr, 16), cycle=int(cycle)))
        elif match := END.fullmatch(body):
            if int(match.group(1)) != 0:
                raise ValueError('MAME writer capture dropped records')
            ended = True
        else:
            raise ValueError('Malformed writer record')
    if not ended:
        raise ValueError('Incomplete writer capture')
    trace = dict(capacity=8, dropped=0, dispatches=dispatches, accesses=accesses)
    validate_trace(trace)
    verify_flow(trace)
    return trace


def validate_trace(trace):
    if (not isinstance(trace, dict) or set(trace) != {'capacity', 'dropped', 'dispatches', 'accesses'} or
            trace['capacity'] != 8 or trace['dropped'] != 0 or
            len(trace['dispatches']) != 4 or len(trace['accesses']) != 2):
        raise ValueError('Missing, repeated or dropped writer records')
    for event in trace['dispatches']:
        if (set(event) != {'pc', 'opcode', 'ccr', 'cycle', 'registers'} or
                not 0 <= event['pc'] <= 0xffffff or not 0 <= event['opcode'] <= 0xffff or
                not 0 <= event['ccr'] <= 255 or not FIRST <= event['cycle'] <= LAST or
                len(event['registers']) != 16 or
                any(type(r) is not int or not 0 <= r <= 0xffff for r in event['registers'])):
            raise ValueError('Invalid writer dispatch')
    for event in trace['accesses']:
        if (set(event) != {'write', 'address', 'pc', 'mask', 'value', 'ccr', 'cycle'} or
                type(event['write']) is not bool or not 0 <= event['address'] <= 0xffffff or
                not 0 <= event['pc'] <= 0xffffff or event['mask'] not in (0xff, 0xffff) or
                not 0 <= event['value'] <= 255 or not 0 <= event['ccr'] <= 255 or
                not FIRST <= event['cycle'] <= LAST):
            raise ValueError('Invalid writer access')
    for stream in (trace['dispatches'], trace['accesses']):
        if any(a['cycle'] > b['cycle'] for a, b in zip(stream, stream[1:])):
            raise ValueError('Unordered writer capture')


def verify_flow(trace):
    dispatches, accesses = trace['dispatches'], trace['accesses']
    if tuple(d['pc'] for d in dispatches) != PATH or tuple(d['opcode'] for d in dispatches) != OPCODES:
        raise ValueError('Writer instruction path differs')
    read, write = accesses
    regs = dispatches[1]['registers']
    # The observed store uses the low byte of R0 and signed displacement -3 from ER6.
    destination = (((regs[14] << 16) | regs[6]) - 3) & 0xffffff
    if (read['write'] or not write['write'] or read['address'] != SOURCE or
            write['address'] != DESTINATION or destination != write['address'] or
            read['mask'] != 0xff or write['mask'] != 0xff or
            read['pc'] != dispatches[1]['pc'] or write['pc'] != dispatches[2]['pc'] or
            read['cycle'] != dispatches[1]['cycle'] or write['cycle'] != dispatches[2]['cycle'] or
            read['value'] != (regs[0] & 255) or write['value'] != (regs[0] & 255)):
        raise ValueError('Writer address, value or continuation is unexplained')
    # MOV.B sets N/Z and clears V while preserving the other condition bits.
    value = read['value']
    flags = (dispatches[0]['ccr'] & ~0x0e) | (8 if value & 0x80 else 0) | (4 if value == 0 else 0)
    if dispatches[1]['ccr'] != flags or write['ccr'] != flags or dispatches[2]['ccr'] != flags:
        raise ValueError('Writer condition flags do not follow the observed byte')
    return dict(source=read['address'], destination=write['address'], value=value,
                load_pc=dispatches[0]['pc'], store_pc=dispatches[1]['pc'],
                continuation_pc=dispatches[2]['pc'], ccr=flags)


def compare(reference, report):
    validate_native_profile(report, fixed_two_cycle=True)
    if report['completed_slice_cycles'] <= LAST or report.get('midi_input_events_consumed') != 0:
        raise ValueError('Native run did not complete the matched window')
    actual = report.get('sci1_writer_input')
    validate_trace(actual)
    # Bus access occurs before the next dispatch when their cycle is equal.
    timeline = sorted((event['cycle'], stream != 'accesses', stream, i)
                      for stream in ('dispatches', 'accesses')
                      for i, event in enumerate(reference[stream]))
    for _, _, stream, i in timeline:
        left, right = reference[stream][i], actual[stream][i]
        for field in left:
            if left[field] != right[field]:
                if field == 'registers':
                    reg = next(j for j, (a, b) in enumerate(zip(left[field], right[field])) if a != b)
                    return dict(stream=stream, index=i, field=field, register=reg,
                                mame=left[field][reg], project=right[field][reg])
                return dict(stream=stream, index=i, field=field, mame=left[field], project=right[field])
    verify_flow(actual)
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
        print(json.dumps(dict(window=[FIRST, LAST], flow=verify_flow(reference), first_differences=differences,
                              hardware_validated=False), indent=2))
        if any(differences):
            raise SystemExit(1)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(2, f'Invalid capture: {error}\n')


if __name__ == '__main__':
    main()
