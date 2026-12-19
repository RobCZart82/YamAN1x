"""Compare bounded selector entries, retaining interrupted edges separately."""
from collections import Counter
import json
from pathlib import Path
import sys

from compare_stack_store import capture
from compare_sci1_e5_origin import instruction_words


def verify(group, words):
    prior, entry, branch, following = group
    pc = prior['pc']
    op, extension, _ = words[pc]
    if op != prior['opcode']:
        raise ValueError('Caller instruction mismatch')
    if op == 0x5c00:
        target = pc + 4 + (extension ^ 0x8000) - 0x8000
    elif op == 0x5e03:
        target = 0x30000 | extension
    elif (pc, op) == (0x7e0, 0x5670):
        target = None  # RTE obscures the original caller.
    else:
        raise ValueError('Unexpected predecessor')
    if (target not in (None, 0x03c734) or entry['pc'] != 0x03c734 or
            entry['opcode'] != 0x0100 or entry['cycle'] != prior['cycle'] + 10):
        raise ValueError('Incorrect entry or timing')
    value = entry['registers'][0] & 255
    if (branch['pc'] != 0x03c748 or branch['opcode'] != 0x4754 or
            branch['registers'][0] & 255 != value or value not in (1, 5, 8, 10, 18, 27, 28) or
            branch['ccr'] & 0x2f != (4 if value == 1 else 0) or
            branch['cycle'] - entry['cycle'] not in (112, 1004, 1014, 13776)):
        raise ValueError('Unexpected selector, compare flags or branch timing')
    if following['pc'] == 0x15b8:
        if (value != 1 or following['cycle'] != branch['cycle'] + 18 or
                following['ccr'] != 0xc4 or following['opcode'] != 0x0100):
            raise ValueError('Unexpected interrupt context')
    else:
        dest, opcode = (0x03c79e, 0x0dd0) if value == 1 else (0x03c74a, 0xa802)
        if following != dict(branch, pc=dest, opcode=opcode, cycle=branch['cycle'] + 4):
            raise ValueError('Incorrect continuation')
    return ('RTE' if target is None else hex(pc), value, hex(following['pc']))


def main(directory, rom, *paths):
    for path in paths:
        if json.loads(path.read_text())['completed_slice_cycles'] != 90000000:
            raise ValueError('Incomplete startup')
    events, _, _ = capture(directory, paths, 262196, capacity=270000)
    image = rom.read_bytes()
    words = {pc: instruction_words(image, pc) for pc in {e['pc'] for e in events}}
    counts = Counter()
    previous = -1
    for i in range(0, len(events), 4):
        group = events[i:i + 4]
        if group[0]['cycle'] <= previous or group[-1]['cycle'] >= 90000000:
            raise ValueError('Overlapping or late entry')
        counts[verify(group, words)] += 1
        previous = group[-1]['cycle']
    for key, count in sorted(counts.items()):
        print(*key, count)


if __name__ == '__main__':
    if len(sys.argv) != 5:
        sys.exit('Expected MAME directory, local ROM and two native reports')
    main(*map(Path, sys.argv[1:]))
