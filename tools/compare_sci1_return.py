"""Verify the bounded SCI1 return path with the local swap16 image."""
from pathlib import Path
import sys

from compare_stack_store import capture
from compare_sci1_e5_origin import instruction_words
from compare_sci1_source_writer import nzv


def check(events, e5):
    if len(events) != 8 or events[-2:] != [e5['predecessor'], e5['target']]:
        raise ValueError('Missing branch or mismatched continuation')
    regs = events[0]['registers'][:]
    flags = events[0]['ccr']
    if (len(regs) != 16 or regs[15] != 0x23 or regs[7] != 0x19a or
            regs[8] != 0 or regs[13] != 0 or regs[0] & 255 != 1):
        raise ValueError('Unexpected return inputs')

    def expect(i, pc, opcode, cycle):
        if events[i] != dict(registers=regs, ccr=flags, pc=pc, opcode=opcode, cycle=cycle):
            raise ValueError(f'Unexpected return state at index {i}')

    expect(0, 0x09a6d4, 0x5470, 76549244)
    regs[7] += 4
    expect(1, 0x03c73e, 0x0c8d, 76549254)
    byte = regs[0] & 255
    regs[5] = (regs[5] & 0xff00) | byte
    flags = nzv(flags, byte, 8)
    expect(2, 0x03c740, 0x0d8d, 76549256)
    regs[13] = regs[8]
    flags = nzv(flags, regs[13], 16)
    expect(3, 0x03c742, 0x0f94, 76549258)
    regs[4], regs[12] = regs[1], regs[9]
    flags = nzv(flags, (regs[12] << 16) | regs[4], 32)
    expect(4, 0x03c744, 0x0cd8, 76549260)
    regs[0] = (regs[0] & 0xff00) | (regs[5] & 255)
    flags = nzv(flags, regs[0] & 255, 8)
    expect(5, 0x03c746, 0xa801, 76549262)
    # CMP.B #1,R0L with equal operands clears H,N,V,C and sets Z.
    flags = (flags & ~0x2f) | 4
    expect(6, 0x03c748, 0x4754, 76549264)
    expect(7, 0x03c748 + 2 + 0x54, 0x0dd0, 76549268)


if __name__ == '__main__':
    if len(sys.argv) != 5:
        sys.exit('Expected MAME directory, local ROM and two native reports')
    directory, rom, *paths = map(Path, sys.argv[1:])
    events, _, e5 = capture(directory, paths, 8)
    check(events, e5)
    image = rom.read_bytes()
    for event in events:
        if instruction_words(image, event['pc'])[0] != event['opcode']:
            sys.exit('Local instruction differs')
    print('Matched both reports: E0=0, R0L=1, BEQ taken')
