# H8 MIDI input route

Date: 2026-10-26. This records the first MIDI input connection in the separate
MAME research target. It is not part of the plugin engine.

## Routing evidence, 2026-12-19

The local AN1x Service Manual.pdf (SHA-256
`484558998c35ca9e1040c4548362077cce10428be90b5973b4d10960d842022e`)
disagrees with itself. PDF page 11 (printed 14) assigns MIDI IN to
pin 16 and keyboard input to 17. On PDF page 51 follow JK9 through
IC14 output 5 and the junction feeding the THRU inverter. Follow
the lower line up across the OUT path without a junction, around the
upper bend and down past pin 15 to IC1 pin 17 (P93/RXD1). Pin 16
turns down separately. This visual reading needs a physical continuity
check for hardware acceptance.

[Original driver](https://github.com/mamedev/mame/blob/706dbb73281320c54d7c2f16262c1c3786f2be01/src/mame/yamaha/yman1x.cpp)
uses a 16 MHz H83002 and comments out the MIDI include. RXD0 is a
project patch choice. Neither the unmodified driver nor a successful
synthetic SCI1 injection establishes board wiring.

Replayed the archived no-input setup comparison for cycles 86,732,400
through 86,732,700 with 4096 and 1000000 cycle slices. At 86,732,524
the high byte of 0xFFFFBA receives 0x70 (RE set), resuming at 0x00F7C8
with opcode 0x5E00 and CCR 0. SCI0 SCR would be 0xFFFFB2.
For the next line test use 90 3C 64 from cycle 95,000,000 at 512 cycles
per bit. Compare engines within each route for line level, SSR flags,
IRQ vector, RDR value and return PC before comparing routes. Use the
previous SCI1 buffer copy at 0x23FB0A as a downstream check only.

## Historical patch route

The AN1x service manual's H8 pin table identifies CPU RXD0 as MIDI IN and
RXD1 as keyboard receive. The MAME H83002 model exposes these receive inputs as
SCI channel 0 and channel 1. The ninth research patch connects MAME's `midiin`
image port to `h83002_device::sci_rx_w<0>`, leaving the keyboard serial input
separate. It counts RXD0 line transitions for diagnostics; the counter is not a
UART-byte or firmware-event counter.

## File input and observation

MAME's emulated MIDI input accepts `.mid` and `.syx` images. File playback is
scheduled no earlier than ten seconds after machine start, so the probe's
`--midi-file` option requires `--seconds` greater than ten. The run manifest
records the supplied file's name, size and SHA-256, not its contents.

A locally generated MIDI file with one note-on and one note-off was played in
a 30-second run using the corrected bus taps. It showed 21 line transitions on
H8 RXD0 and MAME exited successfully. The tap observed one SCI0 SCR write (`0x00`) and no
reads from the SCI0 receive-data register (RDR). In the observed driver state,
the H8 SCI receiver is disabled; the run therefore verifies the serial line
connection only, not UART byte reception. It does not prove that firmware
accepts or acts on a note, or that either VOP3 produces audio. The PKS, synth
output routing, table-ROM access and MEG paths remain incomplete.

The H8 program bus is 16-bit and big-endian. A read of RDR at `0xFFFFB5`
reaches a tap at aligned address `0xFFFFB4` with the low-byte mask set. SCR at
`0xFFFFB2` uses the high-byte lane; adjacent TDR writes use the low lane and
must be excluded. The initial audit got these lanes wrong. Its RDR/SCR claims
are superseded by the corrected 30-second run above, which independently
reconfirmed the zero RDR count and SCR value. No UART state was changed by
these observation taps.

## Reproduction

Apply the ninth patch after `mame-timed-vop3-experiment.patch`, rebuild the
headless MAME target, and provide a local `.mid` or `.syx` file:

```sh
python3 tools/run_h8_probe.py --mame /absolute/path/to/yamanix --rom '/absolute/path/to/YAMAHA AN1x 1.04.zip' --midi-file /absolute/path/to/test.mid --work /absolute/path/to/new-midi-run --seconds 12
```

The file remains external and is not copied into the work directory. `NO_USE_MIDI=1`
disables MAME's host MIDI backend in the documented build; the emulated MIDI
image port remains available for file playback. The research target and its
MAME licensing requirements remain separate from the product engine.
