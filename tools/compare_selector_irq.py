"""Resolve the eight interrupted selector edges in the bounded startup replay."""
from pathlib import Path
import sys

from compare_sci1_e5_origin import instruction_words
from compare_stack_store import capture

# Original dispatch cycle, original PC, final RTE cycle.
EDGES = ((71598388, 0x3d980, 71599280), (72110390, 0x3c748, 72111276),
         (72494386, 0x3d980, 72495278), (73102388, 0x3d980, 73116052),
         (73614390, 0x3c748, 73628048), (77966384, 0x3d582, 77980048),
         (81006382, 0x3d582, 81007274), (83726388, 0x3d582, 83727290))


def check(path, words, end):
    start, handler = path[:2]
    rte, resumed = path[-2:]
    pc, cycle = start['pc'], start['cycle']
    regs = start['registers'][:]
    if regs[0] & 255 != 1 or start['opcode'] != words[0]:
        raise ValueError('Selector or local opcode mismatch')
    if pc == 0x3c748:
        if words[0] != 0x4754 or not start['ccr'] & 4:
            raise ValueError('Expected taken BEQ')
        target, opcode, delay = pc + 2 + (words[0] & 255), 0x0dd0, 18
    else:
        if words[0] != 0x5c00 or pc + 4 + (words[1] ^ 0x8000) - 0x8000 != 0x3c734:
            raise ValueError('Incorrect BSR target')
        target, opcode, delay = 0x3c734, 0x0100, 24
        regs[7] -= 4
    stacked = regs[:]
    stacked[7] -= 4
    if handler != dict(start, pc=0x15b8, opcode=0x100, cycle=cycle + delay,
                       ccr=start['ccr'] | 0xc0, registers=stacked):
        raise ValueError('Unexpected interrupt entry')
    if (rte['pc'] != 0x7e0 or rte['opcode'] != 0x5670 or rte['cycle'] != end
            or rte['registers'] != stacked or any(e['pc'] == target for e in path[1:-1])):
        raise ValueError('Unexpected return frame or premature continuation')
    if resumed != dict(start, pc=target, opcode=opcode, cycle=end + 10, registers=regs):
        raise ValueError('Incorrect restored context')


def main(directory, rom, *paths):
    events, _, _ = capture(directory, paths, 21238, capacity=70000)
    image = rom.read_bytes()
    index = {e['cycle']: i for i, e in enumerate(events)}
    if list(index) != sorted(index) or len(index) != len(events):
        raise ValueError('Unordered or duplicate cycles')
    for cycle, pc, end in EDGES:
        path = events[index[cycle]:index[end] + 2]
        if path[0]['pc'] != pc:
            raise ValueError('Missing interrupted caller')
        check(path, instruction_words(image, pc), end)
    print('Matched six interrupted calls and two taken branches')


if __name__ == '__main__':
    if len(sys.argv) != 5:
        sys.exit('Expected MAME directory, local ROM and two native reports')
    main(*map(Path, sys.argv[1:]))
