#!/usr/bin/env python3
"""Compare the last write to the bounded SCI1 caller's NVRAM input."""
import argparse
import hashlib
import json
from pathlib import Path
import re

from compare_sci1_caller_condition import reference_capture, compare as compare_condition
from compare_sci1_caller_condition import branch_summary
ORIGIN_ADDRESS = 0x2301d1
READ_CYCLE = 86_732_226


def reference_origin(raw, manifest):
    if (manifest.get('trace_sha256') != hashlib.sha256(raw).hexdigest() or
            manifest.get('sci1_operand_origin_enabled') is not True):
        raise ValueError('Missing or unmatched operand-origin capture')
    patterns = {
        'summary': re.compile(r'SCI1_OPERAND_ORIGIN writes=(\d+) reads=(\d+)$'),
        'write': re.compile(r'SCI1_OPERAND_WRITE value=([0-9a-f]{2}) mask=([0-9a-f]{4}) '
                            r'pc=([0-9a-f]{6}) ccr=([0-9a-f]{2}) cycle=(\d+)$'),
        'read': re.compile(r'SCI1_OPERAND_READ value=([0-9a-f]{2}) cycle=(\d+)$'),
        'end': re.compile(r'SCI1_OPERAND_END hardware_validated=0$'),
    }
    records = {}
    for line in raw.decode().splitlines():
        if 'YAMANIX SCI1_OPERAND_' not in line:
            continue
        body = line.split('YAMANIX ', 1)[1].strip()
        for kind, pattern in patterns.items():
            if match := pattern.fullmatch(body):
                if kind in records or 'end' in records:
                    raise ValueError('Duplicate or unordered operand record')
                records[kind] = match.groups()
                break
        else:
            raise ValueError('Malformed operand record')
    if list(records) not in (['summary', 'read', 'end'], ['summary', 'write', 'read', 'end']):
        raise ValueError('Incomplete or unordered operand capture')
    writes, reads = map(int, records['summary'])
    last = None
    if 'write' in records:
        value, mask, pc, ccr, cycle = records['write']
        last = dict(value=int(value, 16), mask=int(mask, 16), pc=int(pc, 16),
                    ccr=int(ccr, 16), cycle=int(cycle))
    read = None
    if 'read' in records:
        value, cycle = records['read']
        read = dict(value=int(value, 16), cycle=int(cycle))
    result = dict(writes=writes, reads=reads, last_write=last, read=read)
    validate_origin(result)
    return result


def validate_origin(origin):
    if not isinstance(origin, dict) or set(origin) != {'writes', 'reads', 'last_write', 'read'}:
        raise ValueError('Invalid operand capture shape')
    writes, reads, last, read = (origin[k] for k in ('writes', 'reads', 'last_write', 'read'))
    if type(writes) is not int or writes < 0 or type(reads) is not int or reads != 1:
        raise ValueError('Missing or repeated operand read')
    if (writes == 0) != (last is None):
        raise ValueError('Write count and last writer disagree')
    if last is not None and (set(last) != {'value', 'mask', 'pc', 'ccr', 'cycle'} or
            not 0 <= last['value'] <= 255 or last['mask'] not in (0x00ff, 0xffff) or
            not 0 <= last['pc'] <= 0xffffff or not 0 <= last['ccr'] <= 255 or
            not 0 <= last['cycle'] <= READ_CYCLE):
        raise ValueError('Invalid last write')
    if read is None or set(read) != {'value', 'cycle'} or read['cycle'] != READ_CYCLE or not 0 <= read['value'] <= 255:
        raise ValueError('Invalid selected read')


def verify_value(origin):
    # Fresh isolated NVRAM starts at zero in both profiles. A preceding write,
    # including a write of zero, takes precedence over that initial value.
    expected = origin['last_write']['value'] if origin['last_write'] else 0
    if origin['read']['value'] != expected:
        raise ValueError('Read value is not explained by the last write or fresh NVRAM')


def compare(reference, report):
    origin = report.get('sci1_operand_origin')
    validate_origin(origin)
    for field in ('writes', 'reads', 'last_write', 'read'):
        if reference[field] != origin[field]:
            if isinstance(reference[field], dict) and isinstance(origin[field], dict):
                for sub in reference[field]:
                    if reference[field][sub] != origin[field][sub]:
                        return dict(field=field + '.' + sub, mame=reference[field][sub], project=origin[field][sub])
            return dict(field=field, mame=reference[field], project=origin[field])
    verify_value(origin)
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
        condition = reference_capture(raw, manifest)
        reference = reference_origin(raw, manifest)
        verify_value(reference)
        if reference['read'] != {k: condition[1][0][k] for k in ('value', 'cycle')}:
            raise ValueError('Operand and caller read disagree')
        differences = []
        for path in args.native_report:
            report = json.loads(path.read_text())
            difference = compare_condition(condition, report) or compare(reference, report)
            differences.append(difference)
        print(json.dumps(dict(address=hex(ORIGIN_ADDRESS), origin=reference,
                              condition=branch_summary(condition[0]), first_differences=differences,
                              hardware_validated=False), indent=2))
        if any(differences):
            raise SystemExit(1)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(2, f'Invalid capture: {error}\n')


if __name__ == '__main__':
    main()
