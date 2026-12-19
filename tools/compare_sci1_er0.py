"""Check the SCI1 selector load and the path preserving ER0 through RTS."""
from pathlib import Path
import sys

from compare_stack_store import capture
from compare_sci1_e5_origin import instruction_words
from compare_sci1_source_writer import nzv
from compare_sci1_return import check as check_return


def check_load(before, after, displacement, image):
    regs = before['registers'][:]
    if (before['pc'], before['opcode'], before['cycle'], displacement) != (
            0x03d57e, 0x6e28, 76549136, 4):
        raise ValueError('Unexpected MOV.B displacement load')
    address = ((regs[10] << 16) + regs[2] + displacement) & 0xffffff
    if address != 0x0c7ef4:
        raise ValueError('Unexpected selector address')
    byte = image[address ^ 1]  # swap16
    regs[0] = (regs[0] & 0xff00) | byte
    if after != dict(before, registers=regs, pc=0x03d582, opcode=0x5c00,
                     cycle=76549142, ccr=nzv(before['ccr'], byte, 8)):
        raise ValueError('Selector value, flags, timing or continuation differs')
    return byte


# Exact decoded forms between the byte load and RTS. Neither call, the
# frame setup nor the stack loads/stores write any part of ER0.
PATH = (
    (0x03d582, (0x5c00, 0xf1ae)),
    (0x03c734, (0x0100, 0x6df6)),
    (0x03c738, (0x0ff6,)),
    (0x03c73a, (0x5e09, 0xa6b2)),
    (0x09a6b2, (0x0100, 0x6df4)),
    (0x09a6b6, (0x0100, 0x6df3)),
    (0x09a6ba, (0x0100, 0x6df2)),
    (0x09a6be, (0x0100, 0x6f72, 12)),
    (0x09a6c4, (0x0100, 0x6df2)),
    (0x09a6c8, (0x0100, 0x6ff5, 16)),
    (0x09a6ce, (0x0100, 0x6f72, 4)),
    (0x09a6d4, (0x5470,)),
)


def verify(events, e5, image):
    check_return(events[-8:], e5)
    before, after = events[-20:-18]
    opcode, offset, _ = instruction_words(image, before['pc'])
    if opcode != before['opcode'] or check_load(before, after, offset, image) != 1:
        raise ValueError('Selector instruction or byte differs')
    cycle = after['cycle']
    for event, (pc, words) in zip(events[-19:-7], PATH):
        if (event['pc'] != pc or event['cycle'] != cycle or event['opcode'] != words[0]
                or instruction_words(image, pc)[:len(words)] != words
                or event['registers'][0::8] != after['registers'][0::8]):
            raise ValueError(f'ER0 path differs at {pc:06x}')
        cycle += 2 if pc == 0x03c738 else 10


if __name__ == '__main__':
    if len(sys.argv) != 5:
        sys.exit('Expected MAME directory, local ROM and two native reports')
    directory, rom, *paths = map(Path, sys.argv[1:])
    events, _, e5 = capture(directory, paths, 276, capacity=1024)
    verify(events, e5, rom.read_bytes())
    print('Matched 276 dispatches: selector at 0x0c7ef4 supplies R0L=1')
