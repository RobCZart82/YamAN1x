"""Match non-one selectors through RTS and check SCI writes at 16 MHz."""
from collections import Counter
import json
from pathlib import Path
import sys

from compare_stack_store import capture
from sci_access_trace import parse_sci_access

DURATIONS = {5: 272, 8: 296, 10: 312, 18: 316, 27: 334, 28: 356}
COUNTS = {5: 903, 8: 1, 10: 2580, 18: 4386, 27: 4774, 28: 774}


CALLERS = {0x22fe3e: 0x03d7ba, 0x232321: 0x03d586, 0x232325: 0x03d586, 0x2301b2: 0x03d586}


def check(group):
    entry, branch, fall, ret, resumed = group
    selector = entry['registers'][0] & 255
    start = entry['cycle']
    if (selector not in DURATIONS or entry['pc'] != 0x03c734 or entry['opcode'] != 0x100
            or branch['pc'] != 0x03c748 or branch['opcode'] != 0x4754
            or branch['cycle'] != start + 112 or branch['registers'][0] & 255 != selector
            or branch['ccr'] & 0x2f or fall != dict(branch, pc=0x03c74a, opcode=0xa802,
                                                   cycle=start + 116)):
        raise ValueError(f'Unexpected selector or fall-through at {start}')
    regs = ret['registers'][:]
    if (ret['pc'] != 0x03c900 or ret['opcode'] != 0x5470 or
            regs[7::8] != entry['registers'][7::8] or CALLERS.get((regs[15] << 16) | regs[7]) != resumed['pc'] or
            ret['cycle'] + 10 != start + DURATIONS[selector]):
        raise ValueError(f'Unexpected return at {start}')
    regs[7] += 4
    if resumed != dict(ret, registers=regs, pc=resumed['pc'], opcode=0x100, cycle=ret['cycle'] + 10):
        raise ValueError(f'Unexpected continuation at {start}')
    return selector


def writes(events):
    result = []
    for event in events:
        ticks = event['time_ns'] * 2
        if event['op'] != 'W' or not 5000000 * 125 <= ticks < 90000000 * 125:
            continue
        if ticks % 125 or event['mask'] != 255:
            raise ValueError('Unaligned or partial SCI write')
        result.append(dict(address=0xffffb0 + event['channel'] * 8 + event['reg'],
                           value=event['data'], cycle=ticks // 125))
    return result


def main(directory, *paths):
    events, _, _ = capture(directory, paths, 67090, capacity=70000)
    with (directory / 'trace.log').open() as stream:
        sci = parse_sci_access(stream)
    expected = writes(sci['events'])
    if (Counter(e['address'] for e in expected) != {0xffffba: 79, 0xffffbb: 6, 0xffffbc: 6}
            or expected[0]['cycle'] != 86732524 or events[-1]['cycle'] != 76522152):
        raise ValueError('SCI timeline differs')
    for path in paths:
        report = json.loads(path.read_text())
        if (report['completed_slice_cycles'] != 90000000 or
                report['sci_write_observations'] != dict(capacity=256, dropped=0, events=expected)):
            raise ValueError(f'SCI capture differs in {path.name}')
    counts = Counter()
    previous = 4999999
    for i in range(0, len(events), 5):
        if events[i]['cycle'] <= previous:
            raise ValueError('Overlapping calls')
        counts[check(events[i:i+5])] += 1
        previous = events[i+4]['cycle']
    if counts != COUNTS:
        raise ValueError('Counts differ from selector census')
    print(counts, 'last return', previous, 'first write', expected[0])


if __name__ == '__main__':
    if len(sys.argv) != 4:
        sys.exit('Expected MAME directory and two native reports')
    main(*map(Path, sys.argv[1:]))
