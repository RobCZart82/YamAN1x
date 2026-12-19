"""Check selector 8 through return in the fixed two-cycle startup profile."""
import json
from pathlib import Path
import sys

from compare_sci1_e5_origin import instruction_words
from compare_stack_store import capture
from sci_access_trace import parse_sci_access


def check(events, displacement, offset):
    entry, cmp8, branch, taken, low, high, ret, resumed = events
    if (entry['pc'], entry['cycle'], entry['registers'][0] & 255) != (0x03c734, 76520816, 8):
        raise ValueError('Unexpected selector entry')
    if (cmp8['pc'], cmp8['opcode'], cmp8['cycle'], cmp8['registers'][0] & 255) != (
            0x03c768, 0xa808, 76520974, 8):
        raise ValueError('Unexpected byte compare')
    flags = (cmp8['ccr'] & ~0x2f) | 4
    if (branch != dict(cmp8, pc=0x03c76a, opcode=0x5870, cycle=76520976, ccr=flags)
            or branch['pc'] + 4 + displacement != 0x03c826
            or taken != dict(branch, pc=0x03c826, opcode=0x0dd0, cycle=76520982)):
        raise ValueError('Unexpected compare flags or branch')
    value = taken['registers'][13]
    base = (taken['registers'][12] << 16) | taken['registers'][4]
    for event, pc, op, cycle, address, byte in (
            (low, 0x03c82a, 0x6ec8, 76520986, base + offset, value & 127),
            (high, 0x03c838, 0x68c8, 76521002, base, (value >> 7) & 7)):
        regs = event['registers']
        if (base != 0x2298da or offset != 1 or (event['pc'], event['opcode'], event['cycle']) !=
                (pc, op, cycle) or (regs[12] << 16 | regs[4]) != base or regs[0] & 255 != byte
                or address not in (0x2298da, 0x2298db)):
            raise ValueError('Unexpected RAM store operands')
    if (ret['pc'], ret['opcode'], ret['cycle'], ret['registers'][7]) != (0x03c900, 0x5470, 76521102, 0x1b2):
        raise ValueError('Unexpected return')
    regs = ret['registers'][:]
    regs[7] += 4
    if regs[15] != 0x23 or resumed != dict(ret, pc=0x03d586, opcode=0x0100,
                                          cycle=76521112, registers=regs):
        raise ValueError('Unexpected caller continuation')
    return value


def main(directory, rom, *paths):
    events, _, _ = capture(directory, paths, 356, capacity=1024)
    image = rom.read_bytes()
    for event in events[:53]:
        if instruction_words(image, event['pc'])[0] != event['opcode']:
            raise ValueError('Local image differs')
    value = check([events[i] for i in (1, 30, 31, 32, 34, 40, 51, 52)],
                  instruction_words(image, 0x03c76a)[1], instruction_words(image, 0x03c82a)[1])
    with (directory / 'trace.log').open() as stream:
        sci = parse_sci_access(stream)
    if not sci or not sci['events'] or any(e['op'] == 'W' and
            76520806 * 125 <= 2 * e['time_ns'] <= 76522850 * 125 for e in sci['events']):
        raise ValueError('Missing reference or unexpected SCI write')
    for path in paths:
        if json.loads(path.read_text())['sci_write_observations'] != dict(capacity=256, dropped=0, events=[]):
            raise ValueError('Missing native observer or unexpected SCI write')
    print(f'Selector 8 returned with no SCI write in the window, E5={value:04x}')


if __name__ == '__main__':
    if len(sys.argv) != 5:
        sys.exit('Expected MAME directory, local ROM and two native reports')
    main(*map(Path, sys.argv[1:]))
