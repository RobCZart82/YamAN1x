"""Check the dedicated SCI1 stack-store window against local firmware and pinned MAME."""
import json
import sys
from pathlib import Path

from compare_sci1_e5_origin import instruction_words, reference, verify_stack
from compare_sci1_source_writer import DISPATCH, nzv
from compare_sci1_writer_input import reference_capture, compare


def check(events, lanes, words):
    start, end = events
    regs = start['registers']
    if (words != (0x0100, 0x6ff5, 0x0010) or start['pc'] != 0x09a6c8 or
            start['opcode'] != words[0] or start['cycle'] != 76547472 or len(regs) != 16):
        raise ValueError('Unexpected MOV.L instruction or timing')
    address = ((regs[15] << 16) + regs[7] + words[2]) & 0xffffff
    value = (regs[13] << 16) | regs[5]
    flags = nzv(start['ccr'], value, 32)
    if address != 0x2301aa or end != dict(start, pc=start['pc'] + 6, cycle=start['cycle'] + 10, ccr=flags):
        raise ValueError('Stack address, flags or continuation differs')
    if len(lanes) != 4:
        raise ValueError('Incomplete store')
    for i, byte in enumerate(value.to_bytes(4, 'big')):
        a, count, cycle, data, mask, pc, ccr = lanes[i]
        if (count < 1 or a != address + i or cycle != start['cycle'] + 8 + 2 * (i // 2)
                or data != byte or mask != 65535 or pc != end['pc'] or ccr != flags):
            raise ValueError(f'Unexplained stack write at byte {i}')
    return value


def capture(directory, paths, count, capacity=8):
    raw = (directory / 'trace.log').read_bytes()
    manifest = json.loads((directory / 'run.json').read_text())
    inputs = reference_capture(raw, manifest)
    e5 = reference(raw, manifest)
    records = [line.split('YAMANIX ', 1)[1] for line in raw.decode().splitlines()
               if 'YAMANIX SCI1_STORE_CONTEXT' in line]
    if (manifest.get('sci1_source_writer_enabled') is not True or len(records) != count + 2 or
            records[0] != f'SCI1_STORE_CONTEXT count={count} dropped=0' or
            records[-1] != 'SCI1_STORE_CONTEXT_END hardware_validated=0'):
        raise ValueError('Incomplete store window')
    events = []
    for line in records[1:-1]:
        match = DISPATCH.fullmatch(line)
        if not match or int(match[1]) != len(events):
            raise ValueError('Invalid dispatch')
        events.append(dict(pc=int(match[2], 16), opcode=int(match[3], 16), ccr=int(match[4], 16),
                           cycle=int(match[5]), registers=[int(x, 16) for x in match[6].split(',')]))
    lanes = [list(map(int, line.split('STACK_LANE ')[1].split())) for line in raw.decode().splitlines()
             if 'YAMANIX STACK_LANE ' in line]
    verify_stack(lanes, e5)
    for path in paths:
        report = json.loads(path.read_text())
        if (report['sci1_source_writer'] != dict(capacity=capacity, dropped=0, dispatches=events)
                or report['sci1_stack'] != lanes or report['sci1_e5_origin'] != e5
                or compare(inputs, report)):
            raise ValueError(f'Capture differs in {path.name}')
    return events, lanes, e5


def main(directory, rom, *paths):
    events, lanes, _ = capture(directory, paths, 2)
    value = check(events, lanes, instruction_words(rom.read_bytes(), events[0]['pc']))
    print(f'ER5={value:08x}, matched reports={len(paths)}')


if __name__ == '__main__':
    if len(sys.argv) != 5:
        sys.exit('Expected MAME directory, local ROM and two native reports')
    main(*map(Path, sys.argv[1:]))
