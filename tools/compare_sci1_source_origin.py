#!/usr/bin/env python3
"""Compare the source byte of the bounded SCI1 writer against pinned MAME."""
import argparse
import hashlib
import json
from pathlib import Path
import re

from compare_sci1_writer_input import (
    SOURCE, LAST, reference_capture as writer_reference, compare as compare_writer, verify_flow,
)

READ_CYCLE = 86_732_206


def validate_origin(origin):
    if not isinstance(origin, dict) or set(origin) != {'writes', 'reads', 'last_write', 'read'}:
        raise ValueError('Invalid source capture shape')
    writes, reads, last, read = (origin[k] for k in ('writes', 'reads', 'last_write', 'read'))
    if type(writes) is not int or writes < 0 or type(reads) is not int or reads != 1:
        raise ValueError('Missing or repeated source read')
    if (writes == 0) != (last is None):
        raise ValueError('Write count and last writer disagree')
    if last is not None and (not isinstance(last, dict) or
            set(last) != {'value', 'mask', 'pc', 'ccr', 'cycle'} or
            any(type(v) is not int for v in last.values()) or
            not 0 <= last['value'] <= 255 or last['mask'] not in (0x00ff, 0xffff) or
            not 0 <= last['pc'] <= 0xffffff or not 0 <= last['ccr'] <= 255 or
            not 0 <= last['cycle'] <= READ_CYCLE):
        raise ValueError('Invalid last source write')
    if (not isinstance(read, dict) or set(read) != {'value', 'cycle'} or
            any(type(v) is not int for v in read.values()) or read['cycle'] != READ_CYCLE or
            not 0 <= read['value'] <= 255):
        raise ValueError('Invalid selected source read')


def verify_value(origin):
    # The isolated fresh NVRAM starts at zero; a preceding zero write still counts.
    expected = origin['last_write']['value'] if origin['last_write'] else 0
    if origin['read']['value'] != expected:
        raise ValueError('Source read is not explained by last write or fresh NVRAM')


def reference_origin(raw, manifest):
    if (manifest.get('trace_sha256') != hashlib.sha256(raw).hexdigest() or
            manifest.get('sci1_source_origin_enabled') is not True):
        raise ValueError('Missing or unmatched source-origin capture')
    patterns = {
        'summary': re.compile(r'SCI1_SOURCE_ORIGIN writes=(\d+) reads=(\d+)$'),
        'write': re.compile(r'SCI1_SOURCE_WRITE value=([0-9a-f]{2}) mask=([0-9a-f]{4}) '
                            r'pc=([0-9a-f]{6}) ccr=([0-9a-f]{2}) cycle=(\d+)$'),
        'read': re.compile(r'SCI1_SOURCE_READ value=([0-9a-f]{2}) cycle=(\d+)$'),
        'end': re.compile(r'SCI1_SOURCE_END hardware_validated=0$'),
    }
    records = {}
    for line in raw.decode().splitlines():
        if 'YAMANIX SCI1_SOURCE_' not in line:
            continue
        body = line.split('YAMANIX ', 1)[1].strip()
        for kind, pattern in patterns.items():
            if match := pattern.fullmatch(body):
                if kind in records or 'end' in records:
                    raise ValueError('Duplicate or unordered source record')
                records[kind] = match.groups()
                break
        else:
            raise ValueError('Malformed source record')
    if list(records) not in (['summary', 'read', 'end'], ['summary', 'write', 'read', 'end']):
        raise ValueError('Incomplete or unordered source capture')
    writes, reads = map(int, records['summary'])
    last = None
    if 'write' in records:
        value, mask, pc, ccr, cycle = records['write']
        last = dict(value=int(value, 16), mask=int(mask, 16), pc=int(pc, 16),
                    ccr=int(ccr, 16), cycle=int(cycle))
    value, cycle = records['read']
    result = dict(writes=writes, reads=reads, last_write=last,
                  read=dict(value=int(value, 16), cycle=int(cycle)))
    validate_origin(result)
    return result


def compare(reference, report):
    actual = report.get('sci1_source_origin')
    validate_origin(actual)
    for field in ('writes', 'reads', 'last_write', 'read'):
        if reference[field] != actual[field]:
            if isinstance(reference[field], dict) and isinstance(actual[field], dict):
                for sub in reference[field]:
                    if reference[field][sub] != actual[field][sub]:
                        return dict(field=field + '.' + sub, mame=reference[field][sub],
                                    project=actual[field][sub])
            return dict(field=field, mame=reference[field], project=actual[field])
    verify_value(actual)
    return None


def verify_link(origin, writer):
    validate_origin(origin)
    verify_value(origin)
    flow = verify_flow(writer)
    if (flow['source'] != SOURCE or origin['read'] !=
            dict(value=flow['value'], cycle=writer['accesses'][0]['cycle'])):
        raise ValueError('Source origin and writer input disagree')
    return flow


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
        reference = reference_origin(raw, manifest)
        flow = verify_link(reference, writer)
        differences = []
        for path in args.native_report:
            report = json.loads(path.read_text())
            difference = compare_writer(writer, report) or compare(reference, report)
            if not difference:
                verify_link(report['sci1_source_origin'], report['sci1_writer_input'])
            differences.append(difference)
        print(json.dumps(dict(address=hex(SOURCE), origin=reference, flow=flow,
                              first_differences=differences, hardware_validated=False), indent=2))
        if any(differences):
            raise SystemExit(1)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(2, f'Invalid capture: {error}\n')


if __name__ == '__main__':
    main()
