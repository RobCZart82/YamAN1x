## Portable DSP diagnostics — candidate, 2026-12-29

#529 merged at 1e64ecb. Use the [capture guide](DSP_DELIVERY.md) to
repeat the twelve runs before tracing m[2] and the accumulator at 494,
then r66 at 457 and r68 at 486. REAPER sound remains unverified.

All four checks passed on #529 and main. Two macOS runner acquisition
failures preceded the successful main check. No review, request or thread
was visible on #529. Required approvals were zero. The cause of the
missing automated review is unknown.

A separate clean source export with the diagnostic patch reproduced
all twelve original local logs byte for byte on the same Mac. The ROM
hash remained unchanged. Cross-machine replay is still pending. The
pinned MAME reference covers the earlier idle H8 comparison only.

## Last writes to r76 and t1 — merged (#529), 2026-12-29

#528 merged at e92cf62. The zero reads of r76 at steps 466 and 499
came from different writes (457 and 486). Step 494 supplied zero to
t1 for both 502 and 504. Next trace m[2] and the accumulator entering
494, then r66 at 457 and r68 at 486. Hardware and REAPER sound remain unverified.

All four checks passed on #528 and main. No review, request or thread was
visible. Zero approvals were required. The cause of the missing review is unknown.

Repeated the twelve #528 runs through cycle 95200000 with an unchanged
local ROM hash. Chip 0 interpreter traces matched across slice sizes
for each case, including all passes 285000–285600. Writes and sparse
output matched #526. The r76 writes became visible at 460 and 489.
The write at 498 arrived at 501, after the second read. The fractional
t1 write at 461 arrived at 464 for step 486. The result at 494 used
zero m[2] and a zero addend and reached t1 at 497. These zeros apply
only to the sampled reads. A synthetic test isolates the signed result
path with a zero addend and checks old and new gains at 496 and 497
across two passes. Pinned MAME covers earlier idle H8 behavior only.

## Gain selection and register inputs — merged (#528), 2026-12-29

#527 merged at 3263d98. Steps 502 and 504 both used t1, which stayed
zero. Steps 466 and 499 both read zero from r76. Only velocity 100
produced a nonzero t5 gain at step 466. Next trace t1 deliveries and
the last r76 write before each read separately. No hardware or REAPER
sound acceptance.

All four checks passed on #527 and main after macOS capacity retries.
No review, request or thread was visible. Zero approvals were required.
The cause of the missing automated review is unknown.

Repeated all twelve #527 runs to cycle 95200000 with unchanged local ROM
hash and chip 0 interpreter observations for passes 285000–285600.
Both slice sizes matched per case. Writes and sparse output matched #526
byte for byte. Pinned MAME 706dbb73281320c54d7c2f16262c1c3786f2be01
covers the earlier idle H8 comparison only. The gain results describe
the local DSP model.

Both final register producers at 502 and 504 used multiplier selector 2
and index 1. Their gain came from t1, so the prior zero coefficient
uploads alone do not explain it. Step 466 multiplied r76 by t5 and
delivered zero to r92 at 469. Step 499 multiplied r76 by t11 and
delivered zero to r94 at 502. Both r76 reads and t11 were zero throughout.
With velocity 100 the first nonzero t5 observation at 466 was pass
285158 for initial byte 0 and 285140 for 127 (443 and 461 nonzero
observations respectively). Both idle and zero velocity stayed at zero.

The synthetic test keeps the index fixed while varying all four selectors.
It checks signed coefficient scaling, both t banks and independent changes
across two passes. No runtime defaults changed.

## Last register deliveries before output — merged (#527), 2026-12-29

#526 merged at e0e5f09. In both NVRAM profiles, steps 502 and 504
supplied zero to r77 and r79 before the final products. Both the
multiplier gains and the r92/r94 inputs were zero. Next identify the
gain sources at those steps and the last writes supplying r92/r94.
No hardware or REAPER sound acceptance.

Four checks passed on #526 and main. No review, request or thread was
visible. Zero approvals were required. The cause of the missing automated
review is unknown.

Repeated the twelve #526 runs through cycle 95200000 with chip 0 using
the interpreter for passes 285000–285600 inclusive. Local taps recorded
effective operands, decoded selectors and register deliveries. Both slice
sizes matched per case. Write and sparse output streams also matched #526
byte for byte. ROM hash unchanged. The pinned MAME reference
706dbb73281320c54d7c2f16262c1c3786f2be01 covers earlier idle H8 behavior
only. The DSP observations are specific to the local model.

For each of 601 passes in every case, step 502 used r92 and delivered
r77 at 505. Step 504 used r94 and delivered r79 at 507. Both products
had zero gain, zero register input and no addend. Step 507 read r77
before the r95-based replacement issued at 505 landed at 508. Step 509
read r79. The last observed chip 0 coefficient uploads for 502 and 504
were zero after passes 23167 and 23169. Check the multiplier selector
before attributing effective gain to these uploads.

The synthetic test uses distinct signed inputs, half-scale producers
and a later nonzero replacement. It checks delayed reads, cell addresses,
pass boundaries and silence after clearing only the two earlier gains.

## MIDI response with two NVRAM inputs — merged (#526), 2026-12-29

#525 merged at eba6d05. With synthetic 127 at 2297ED, velocity 100
changed chip 0 coefficient 507 from 32767 to 430. Both chips remained
silent for the 600 passes after input began. Next trace r77 and r79
at steps 507 and 509 back to their last producers under both inputs.
Keep defaults unchanged. Hardware and REAPER sound remain unverified.

All four checks passed on #525 and main after macOS capacity retries.
No review, request or thread was visible. Zero approvals were required.
The cause of the missing automated review is unknown.

Repeated #524 native controls with local 1.04 swap16, 16 MHz, fixed
two-cycle bus, idle panel, ADC zeros, assumed 48 kHz. Compare idle and
experimental RXD1 bytes 144, 60, velocity (0 or 100) from cycle 95000000
spaced 5120 cycles apart. All twelve runs reached 95200000 cycles with
285600 passes per chip. ROM hash unchanged. The #525 pinned reference
706dbb73281320c54d7c2f16262c1c3786f2be01 covers idle H8 observations
only. These new bridge results are native, with no independent DSP oracle.

Local taps emitted W chip completed_passes register value selector_before
for every full-word write and O chip completed_passes slot value for
every nonzero core.out slot immediately after each run(). Log streams
matched byte for byte between 4096 and 1000000 cycle slices per case.
Use tools.dsp_pass_summary.summarize with passes=285600, after=285000
and the per-chip write counts from the probe. Pass numbers are not CPU
cycles. The sparse format requires an active observer throughout.

Chip 0/1 writes in idle, zero, 100 order were 16019/4978, 16015/4968,
16037/4948 for zero-filled memory and 16109/5068, 16079/5038, 16117/5028
for synthetic 127. Only velocity 100 rewrote 507 after input, to zero
after pass 285151 or to 430 after pass 285133 respectively. All six
cases had the same ten nonzero startup slot observations on chip 0
between passes 22898 and 23089. All 16 slots per chip were zero in
passes 285001–285600. This 12.5 ms window cannot exclude later sound.

## Matched idle NVRAM controls — merged (#525), 2026-12-29

#524 merged at 726e849. The instrumented MAME research build reproduced
both local results at 23841A, including write cycles. The synthetic 127
input is not a factory setting. Next trace DSP writes and output for both
inputs with idle, velocity zero and velocity 100. Keep defaults unchanged.
Hardware fidelity and audible REAPER output remain unverified.

All four checks passed on #524 and main. Only the cancelled macOS
job was requested again after hosted capacity failure. No automated
review, request or thread was visible. Zero approvals were required.

Local MAME 706dbb73281320c54d7c2f16262c1c3786f2be01 with research driver,
H8 observers and headless patches, executable SHA256
ffc700c4f319a1ea1ae2dc1ca506263a292c1628b4dd2e2f656cea89758c4d0e.
This checks the original H8 execution with experimental peripherals.
Use local 1.04 swap16, 16 MHz, no MIDI, default low ADC, idle panel,
YAMANIX_DMS_BOARD=absent (P9 high), firmware-contract and assumed-48k
with the local bridge. Installed DMS moved the 2298D5 initialization
358 cycles earlier and was excluded. Run one second with -nonvram_save,
-autoboot_delay 0 and -log. The local autoboot observer reads the two
initial bytes at 2297EC and installs program-space read/write taps on
word pairs at 2297EC, 2298D4 and 23841A. Record only masked values,
address, operation and time within 6145200–8253780 inclusive.
Use separate 262144-byte zero-filled an1x/nvram files. In the second
set only file offset 297EC hex to 127 on this little-endian MAME build.
Offset 297ED instead affected the neighbouring byte. Check initial CPU
bytes 00 00 or 00 7F before comparing. Native offsets use CPU order.

YAMANIX_BOOT_CPU_WINDOW=6145200:6145668 matched all 78 dispatches
(PC, opcode, CCR and CPU cycle) per input against both #524 slice sizes.
The low lane at 2297EC retained 0 or 127 at 6145236 and 6145668.
The copy read at 7997392 and wrote 2298D5 at 7997402. A second window
8253200:8253780 showed 04B73C with CCR E5 continuing at 04B814 for
zero and E1 continuing at 04B740 for 127. Writes to 23841A were
0 at 8253254 and 32767 at 8253724 respectively. Tap times use rounded
machine seconds times 16 MHz. Agreement covers these observations only.

## Persistent byte and coefficient value — merged (#524), 2026-12-29

#523 merged at 2deb9e8. With zero-filled memory the firmware read and
wrote back zero at 2297ED. A local idle control starting that byte at
127 retained it and wrote 32767 to 23841A instead of zero. Next compare
the same two initial images on pinned MAME, then trace the resulting DSP
writes through MIDI input with idle and zero-velocity controls. Keep the
default unchanged. Factory state, hardware fidelity and sound remain open.

All four #522 and five #523 checks passed on each PR and corresponding
main commit. Codex reported a review usage limit on #522. No review or
review request was visible for #523. Its cause is unknown.

On #523 with the #522 firmware and inputs, both 4096 and 1000000 cycle
slices reached 95200000 for all three profiles. All six captures matched
(78 dispatches from 6145200, 72 data events from 6145236, through
6145668 inclusive, no drops). PC 03C56C read zero at 6145236 and
03C7A2 returned zero to the same byte at 6145668.

For a separate idle control, write 127 to bus address 2297ED once in
the local probe Host constructor after bus creation, before CPU execution.
Run to 8300000 without the later IRQ observer. Both slice sizes agreed
with no drops in paired windows. The same read and write retained 127.
The copy read 127 at 7997392 and wrote it to 2298D5 at 7997402.
At 8253306 PC 04B738 read 127. PC 04B73C had Z clear and continued at
04B740. Compare by destination because execution shifted. PC 04B80A
wrote 32767 at 23841A at 8253724 versus the #522 zero at 8253254.
The ROM hash stayed unchanged. This synthetic input is not a factory dump.

MAME 706dbb73281320c54d7c2f16262c1c3786f2be01 src/mame/yamaha/yman1x.cpp
maps 200000–23FFFF with DEFAULT_ALL_0. src/devices/machine/nvram.cpp
requires a full-length saved read. This is a source comparison only.
The ROM-free lifecycle test checks source offset 297ED, its neighbour,
the independent destination, cold preservation, explicit clearing and
400 cycles of unrelated synthetic execution against one-cycle slices.

## Data accesses before coefficient clears — merged (#523), 2026-12-28

After #522 (e01286e), pair `--observe-data-window=6145236:6145668`
with `--observe-startup-prefix=6145200:6145668` on the same local run.
Compare reads and writes around 2297ED across both slice sizes, then
check reset versus saved NVRAM with original MAME. No new firmware
capture, audio acceptance or change to initial values.

The optional data_window object records successful byte and word data
accesses in inclusive bus cycles with dispatch PPC, address, width,
operation and value. Keep reports private. Check run completion and
both dropped counters before interpreting a gap. The first 256 data
events are retained. Synthetic coverage exercises odd-byte and aligned
word accesses, slice equivalence, endpoints, overflow and bad options.

## Indexed copy before DSP coefficient clears — merged (#522), 2026-12-22

#521 merged at 56283a0. Four checks passed on PR and main. Codex
reported no findings. In all three native profiles, the copy at 045452
replaced 127 at 2298D5 with zero from 2297ED. The first observed read
of 2297ED already returned zero. Next trace the transformation between
cycles 6145236 and 6145668 and compare reset and saved-state inputs
with original MAME before changing defaults. Audio and hardware remain unverified.

Local firmware 1.04, unchanged hash, same inputs as #521. Two native
tap builds (source pair from reset and copy/branch windows) each reached
95200000 cycles for idle, velocity zero and velocity 100. Within each
build and profile the recorded events matched across 4096 and 1000000
cycle slices. The only observed byte write to 2297ED was zero at 6145668.
05734E loaded 127 into R0L and 057350 stored it at cycle 6504522.
04544A read 2297AE + 63 into R0L at 7997392, 64965464 and 85802788.
045452 wrote 229896 + 63 ten cycles after each read.

In the velocity 100 run before MIDI input, 04B738 read zero at 8253226,
setting Z. BEQ.W at 04B73C reached 04B814. 04B81C cleared R1 and
04B81E stored zero at 23841A at 8253254. This does not establish why
the source was zero or whether another value would produce sound.
Original MAME 706dbb73281320c54d7c2f16262c1c3786f2be01
src/devices/cpu/h8/h8.lst MOV.B 78006a20/78006aa0 confirms indexed
addressing and NZV semantics only. No new MAME transaction trace.
Synthetic H8 tests cover four byte values, distinct addresses, adjacent
data, flags and bus events in single-cycle slices 26 and 36 (zero-based)
against uninterrupted execution.

## RAM writes before coefficient clears — merged (#521), 2026-12-21

#520 merged at ae89538. Four checks passed on PR and main. Codex
reported no findings. In all three experimental profiles, firmware
replaced 127 at 2298D5 with zero before the first coefficient clears.
Both source words also received explicit zeros. Next trace the source
of the byte store at 045452 and compare it with the initialization at
057350. Check the link to 04B81E independently. No audio or hardware
acceptance.

Rebuilt the native probe with local dispatch and byte/word taps
on aligned pairs 2298D4, 238416 and 23841A from reset. With the #520
inputs, both slice sizes (4096 and 1000000) yielded identical logs
within each profile through cycle limit 95200000. Chip 0 write totals
16019/16015/16037 matched #520 for idle/zero/velocity 100. ROM hash
unchanged. Original MAME 706dbb73281320c54d7c2f16262c1c3786f2be01
src/mame/yamaha/yman1x.cpp maps 200000–23FFFF as zero-default NVRAM.
Previous temporary MAME traces were unavailable. These new RAM events
are native observations only, without fresh MAME transaction validation.

At cycle 6504522 PC 057350 wrote 127 to 2298D5. PC 045452 wrote
zero at 7997402, 64965474 and 85802798 in every profile. The last
preceded the note read at 95050344. After earlier 8000 hex stores
at 04F038, PC 04B81E wrote zero to 238416 and 23841A at 8253098
and 8253254. Reads of 2298D5 at 04B738 preceded both stores by
28 cycles. Timing alone does not establish a data dependency.
The ROM-free test replaces an odd byte, checks its neighbor and
word readback, flags and single-cycle continuation.

## Coefficient sources — merged (#520), 2026-12-20

#519 merged at 7cca49e. All four checks passed on PR and main.
Codex reported no findings. The first clears read RAM words 238416
and 23841A. The velocity 100 update followed a zero byte at 2298D5
and a taken branch to 04C17E. Next trace the last writers of those
three locations from reset, distinguishing unwritten memory from
explicit zeros. The silent DSP register inputs remain a separate
question. No audio or hardware acceptance.

Revalidated #514 instrumented MAME traces at
706dbb73281320c54d7c2f16262c1c3786f2be01 and repeated #519 chip 0
write comparison to cycle 95200000 exclusive. All three profiles
matched. Native dispatch and data taps agreed byte for byte between
4096 and 1000000 cycle slices. MAME confirms the bus writes only.
The PC in the MAME log points past the native store in these cases.

At 056058 ER4 advanced from 0D1DFE and 0D1E16 respectively, with
R0 becoming 32767 before stores at 056066. Later 0565AE read zero
from 238416 at cycle 8254254 and 23841A at 8254522. Stores at
0565BC followed 20 cycles later in all profiles.

With velocity 100, a byte read from 2298D5 at cycle 95050344 set Z
(CCR 25 hex). BEQ.W at 04C0B8 reached 04C17E six cycles later.
R0 cleared there. The zero was stored at 22E13A and reloaded into
R5 before the call at 04C1A8. At 0564BC R5 supplied zero to 440016
at cycle 95050544 after SELECT 507. No such write in either control.
The synthetic regression checks byte address, signed flag cases, both
branch paths, cycle boundary and single-cycle continuation.

## Explicit coefficient clears — merged (#519), 2026-12-20

#518 merged at 438f7ae. Four checks passed on PR and main. Codex
reported no findings. Firmware wrote 32767 to chip 0 coefficients
507 and 509 before clearing both. Velocity 100 also rewrote zero
to 507. Next trace the value sources at write PCs 0565BE and 0564BE
and compare their caller state with the earlier 056068 writes.
Investigate zero register inputs separately. No audio or hardware claim.

Revalidated #514 trace hashes and compared all chip 0 full-word
writes from reset to cycle 95200000 exclusive against instrumented
MAME 706dbb73281320c54d7c2f16262c1c3786f2be01. The shared bridge
limits this comparison to bus behavior. Native slice sizes 4096 and
1000000 matched cycle, address, mask and value in order for 16019
idle, 16015 velocity-zero and 16037 velocity-100 writes. Same local
ROM hash before and after. Feed all chip 0 writes to OutputCoefficients
including intervening writes that can advance SELECT.

Each target had eight explicit selections and writes in both controls.
After initial zeros, cycles 7723744 and 7724188 set 507 and 509 to
32767. Cycles 8254274 and 8254542 cleared them. Later writes remained
zero, including the additional 507 selection at 95050532 and write
at 95050544 for velocity 100. No automatic increment on these target
writes. This rules out a missing upload for these coefficients in this
profile. The cause of the clears and the silent register inputs is open.

## Final output products — merged (#518), 2026-12-20

#517 merged at a955773. Four checks passed on PR and main. Codex
reported no findings. In the experimental RXD1 profile, both the
coefficients and register inputs of the final products for cells
3 and 27 were zero. Next trace chip 0 SELECT and COEF writes from
reset for steps 507 and 509, including auto-increment and later
updates. Check upstream register inputs separately. No audio or
hardware acceptance.

Rechecked #514 bus evidence using instrumented MAME
706dbb73281320c54d7c2f16262c1c3786f2be01 through cycle 95059999.
The shared bridge cannot validate synthesis. Repeated #517 with
local interpreter taps on the final twelve steps, recording source
selectors, operands, products and deliveries. Native runs reached
95200000 cycles. Slices of 4096 and 1000000 agreed for idle, zero
velocity and velocity 100. The local ROM hash was unchanged.

Across passes 285156–285600 the chip 0 result writes at 507 and 509
used r77 and r79 respectively, no addend and a factor of two. Both
registers and both coefficients were zero at use. Cell 3 landed at
510 and cell 27 at step 0 of the following pass. They supplied
outputs at steps 4 and 70 respectively. Only 444 complete adjacent
pass pairs per profile link observed producers to both reads. All
2670 serial writes per profile remained zero. These observations
cannot distinguish uninitialized coefficients from explicit zeros.

A ROM-free test supplies signed quarter coefficients through indexed
writes, checks the selector flag and stride, then independently zeros
one coefficient and the other register. It checks pending delivery
and both serial slots over three passes without changing the model.

## Register reuse and output cells — merged (#517), 2026-12-20

#516 merged at a7db9f5. Four checks passed on PR and main. Codex
reported no findings. In the experimental RXD1 profile, changed r79
values reached three products and r83 reached two addends. The DSP
overwrote the changed r88 value before reading it. All writes to the
five serial source cells matched both controls. Next trace the final
producers of cells 3 and 27 before output, including pass boundaries,
and check their operands and write selectors. Audio remains unverified.

Rechecked #514 bus evidence with the instrumented MAME reference
706dbb73281320c54d7c2f16262c1c3786f2be01 through cycle 95059999.
It shares the bridge and cannot validate synthesis. Repeated #516
locally to cycle limit 95200000 with disposable interpreter taps for
executed register sources, products, addends and delivered output cell
writes. Both slice sizes agreed across passes 285156–285600. Idle and
velocity zero matched. The local ROM hash was unchanged.

On chip 0, velocity 100 changed r83 addends at steps 13 and 46 and
r79 products at 54, 86 and 176 on 442 passes each. The r88 delivery
at 17 was replaced at 247 before the read at 260. Another write at
325 preceded the read at 332. Neither read differed from controls.
All 17355 deliveries per profile to cells 3, 27, 7, 46 and 47 agreed,
including nonzero intermediate values. All 2670 serial writes were
zero. This does not establish a hardware fault or a missing opcode.
The synthetic regression checks consecutive replacements, signed
quarter products and isolated serial slots across two passes.

## Envelope arithmetic — merged (#516), 2026-12-20

#515 merged at 9213ad9. All four checks passed on PR and main.
Codex reported no findings. In the experimental 48 kHz RXD1 profile,
velocity 100 changed the accumulator on pass 285158 and register
writes from pass 285159. All 2670 serial writes per profile were
zero. Next trace reads of registers 79, 83 and 88 before overwrite
and follow their products towards the serial output cells. Neither
audible output nor hardware fidelity has been established.

Rechecked the #514 bus window against instrumented MAME
706dbb73281320c54d7c2f16262c1c3786f2be01. That comparison ends at
95060000 cycles and shares the bridge. The extension to 95200000
cycles is native only. Used #515 local interpreter taps from pass
285156 through 285600, adding chip 0 operand fetches for cells 13,
1 and 8, post-step accumulator and compare flag, and register deliveries.
Slice sizes 4096 and 1000000 agreed for all three profiles. Idle and
velocity zero matched across all recorded arithmetic events.

Cells 13 and 1 reached multiplier inputs at steps 355 and 449 of
the same pass. Cell 8 reached steps 8 and 230 of the next pass.
Velocity 100 first changed the accumulator at step 355. Across 227840
step observations the compare flag matched controls. Of 89890 register
deliveries, 884 differed for r79, 442 for r83 and 411 for r88. These
are correlated changes, not proof of a particular causal path.
The ROM-free test uses a separate synthetic program to check prior-pass
input, signed doubling, register visibility two and three steps later
and positive-only output across five passes. No vendor changes.

## Envelope delivery and silent writes — merged (#515), 2026-12-20

#514 merged at 8dbc577. Four checks passed on PR and main. Codex
reported no findings. In the experimental 48 kHz RXD1 profile, chip 0
received three changed envelope values in DSP memory from pass 285158.
All six serial writes per pass were zero on passes 285156–285180.
Chip 1 issued no serial writes. Next trace the first arithmetic reads
of those cells before reuse and compare accumulator and register results
against both controls over a longer interval. No audio or hardware claim.

Rechecked #514 bus evidence against instrumented MAME
706dbb73281320c54d7c2f16262c1c3786f2be01. The shared bridge rules
out independent synthesis validation. In a disposable native build
forced the interpreter for the final 25 passes only. Logged executed
EG moves, pending m writes at delivery and serial writes after skip
decisions. Both slice sizes (4096 and 1000000) agreed through cycle
95060000. Removing these taps reproduced #514 sample and bus logs.
Idle and velocity zero had identical tapped events.

With velocity 100, chip 0 EG1, EG6 and EG7 changed at steps 61, 221
and 253. Their scaled values (9.288445, 8.380182 and 54.711555 on
pass 285158) landed unchanged in cells 13, 1 and 8 at steps 64, 224
and 256 respectively. Only those three deliveries differed from
controls for each of the last 23 passes. Slots 0, 2, 4, 8, 10 and 12
received zeros in every profile. This does not exclude intermediate
register changes. The synthetic regression routes signed inputs to
observable slots and checks early reads, output enable and a second pass.

## Clocked RXD1 envelope response — merged (#514), 2026-12-20

#513 merged at d885214. All four checks passed on PR and main.
Codex completed without findings. At the experimental 48 kHz rate,
velocity 100 moved chip 0 envelopes 6 and 1 on pass 285158. Neither
chip showed a nonzero output peak on passes 285090–285180. Next
follow these envelope inputs through the uploaded program to its
output writes, retaining idle and zero velocity controls. Physical
routing, clock rate and audible output remain unverified.

Replayed #513 with --vop3-clock-48k and MAME --dsp-sample-clock
assumed-48k. Same three profiles and two native slice sizes. Reference
706dbb73281320c54d7c2f16262c1c3786f2be01 with #513 local taps.
All 56/46/50 dispatches, 0/21/21 RAM accesses and 60/60/91 DSP events
matched by profile in the #513 windows. Matched scheduled line levels
and status snapshots. All native runs reached 285180 passes per chip.

The first raw tap discrepancy at 95051622 was an observation-order
issue. The NOTE tap sees zero before the bridge supplies the read.
The existing DSP log after m_bridge_read records FF01 at 5940726375 ns
and 3FFF at 5940745750 ns (cycles 95051622 and 95051932), matching
native reads of 440044. Used post-bridge DSP events throughout, with
chip base plus twice the register index, direction, mask, data and time.
The register-only #513 hashes remain specific to that earlier profile.

For a separate native diagnostic, sampled chip state after run() for
91 passes per chip. Both slice sizes agreed and the observed bus logs
were unchanged. Chip 0 rates for channels 6 and 1 were 255 on pass
285093. Rate 13 writes at 95052526 and 95052572 preceded pass 285158,
where levels rose from approximately -4 and 0 to 33.521 and 37.154.
The ROM-free ABI regression uses synthetic starting levels, independent
exponential expectations, split advances, status and chip isolation.
No nonzero peak across 16 core output slots in the sampled interval.
MAME shares the experimental bridge, so the comparison checks bus
behavior only. It cannot validate the synthesis algorithm or board.

## RXD1 velocity and VOP3 writes — merged (#513), 2026-12-20

#512 merged at 0f95740. Four checks passed on PR and main. Codex
completed without findings. The firmware copied the note into RAM.
Only velocity 100 wrote to 0x440056 in the observed interval. Both
native slices matched pinned MAME. Next trace the selected VOP3
channels and register effects through the first sample-clock boundary
with idle and zero velocity controls. RXD0 remains the default.
Neither audible output nor physical MIDI routing is verified.

Reused #512 input conditions with fresh runs. Local MAME driver
instrumentation changed the last line byte to 00 for the zero control.
Both non-idle runs used RXD1 exclusively. The runner's generic control
name is shared. The 30 actual line samples per profile, including SCR
and SSR, matched native. Sample execution remained disabled.
A preliminary native schedule with a ten-cycle typo was rejected for
overlapping frames and excluded. The verified starts are 95,000,000,
95,005,120 and 95,010,240.

Compared both native slices (4096 and 1000000) with instrumented MAME
706dbb73281320c54d7c2f16262c1c3786f2be01. In [95000000,95060000)
observe data reads and writes at 234ECC–234ECF, 23FB0A–23FB0F and
the two 256-byte VOP3 windows at 440000 and 480000 (hex). Native local
tap in observe_writer_input and MAME program-space taps emit ordered
LF lines formatted as %llu %c %06x %04x %04x (cycle, r/w, aligned address,
masked big-endian data, lane mask). Pass the local report and this
trace to tools/check_rxd1_velocity.py after the profile name. The stock
probe does not emit the separate tap file. Dispatch window 95025260
through 95025560 covers the velocity branch in this profile.

| Profile | Matched accesses | Matched PC/opcode/CCR/cycle rows |
| --- | ---: | ---: |
| idle | 60 | 56 |
| zero | 81 | 46 |
| note | 112 | 50 |

Both messages wrote 90, 3C and velocity to 23FB0A–23FB0C at
95024802, 95024816 and 95024830. At 95025412 BEQ at 059854 saw
CCR 25 for zero and 21 for 100. Four cycles later execution reached
05985E and 059856 respectively. Both inputs had earlier common DSP
traffic. The first subsequent write at velocity 100 selected 6 at
440000 (95030864), followed by 00FF at 440056 (95030888).
Zero selected 3 at 95037556. These timings supersede no earlier
synthetic profile. The two runs share the experimental VOP3 bridge,
so this comparison covers CPU transactions only.

## RXD1 interrupt replay — merged (#512), 2026-12-20

#511 merged at bf3d16b. All four checks passed on PR and main.
Codex completed without findings. Both native slices match pinned MAME
from before input through all three vector 57 returns in the sampled
window. Next follow the isolated Note On into the firmware buffer and
first VOP3 writes against idle and zero velocity. Keep RXD0 as default.
Hardware routing and audio remain unverified.

Repeated #511 with fresh runs, the same ROM hash, bridge and line schedule.
Local trace capacities increased to 10,000 on both sides. Logged vector 57
at entry to internal_interrupt and interrupt_taken in h8_intc.cpp. Its
original SHA-256 matched research/h8-internal-irqs-provenance.json at
706dbb73281320c54d7c2f16262c1c3786f2be01. Restored both cached sources.
Compared PC, opcode, CCR and CPU cycle over 94,999,900–95,017,900.
Idle and RXD0 each matched 3,544 dispatches with no vector 57. RXD1
matched 3,289, all 30 line snapshots and six data/status reads at both
4096 and 1000000 cycle slices. No dropped CPU or IRQ events. Pre-input
coverage is limited to dispatch state.

| Request | CPU acceptance | Entry CCR | RTE cycle at 0x07E0 | Next PC | Next cycle |
| --- | --- | --- | --- | --- | --- |
| 95004896 | 95005126 | C4 | 95006226 | 0x133E | 95006250 |
| 95010016 | 95010034 | C0 | 95010940 | 0x9AC64 | 95010950 |
| 95015136 | 95015152 | E1 | 95016204 | 0x55BF0 | 95016214 |

Request time matches the native bus event. CPU acceptance matches
MAME directly, two cycles after the native acceptance bus callback.
Each handler begins at 0x16CA two cycles after CPU acceptance.
Vector 28 intervenes on the first return. The next dispatch is its
handler, so it cannot establish a direct return to foreground code.
The offline #510 check now requires the IRQ window. Three ROM-free
tests cover altered timing, flags, vector, address and missing events.

## MIDI line replay — merged (#511), 2026-12-20

#510 merged at 815e8a8. All five checks passed on PR and main.
Codex completed without findings. Both native slices match the sampled
MAME dispatches for idle, RXD0 and RXD1 (61, 61 and 51 respectively).
Only RXD1 yielded the three SCI1 data reads. Next compare interrupt
request and acceptance directly, pre-input CPU state and return from
the handler. Keep RXD0 as default pending physical confirmation.
No sound or hardware acceptance.

Reused the six #510 reports. Three fresh 11-second MAME runs used
the same 1.04 ROM, idle panel, absent DMS, fresh NVRAM, firmware-contract
bridge and experimental level readback with sample execution off.
Use pinned 706dbb73281320c54d7c2f16262c1c3786f2be01 with the research
patches and a local driver overlay. Move the control timer to 95,000,000,
send 90 3C 64 at 512 cycles per bit on the selected SCI pin, sample that
SCI before each bit and log 0xFFFFBC read masks through 95,018,000.
Idle disables the timer. The stock driver alone has no MIDI route.

All 30 line levels and times matched the requested schedule per active
route in MAME. RXD1 also matched native SCR and SSR snapshots, including
SSR C4 at bit index 10. RXD0 has no native snapshots in these reports.
Compared PC, opcode, CCR and CPU cycle over 95,004,890–95,005,180.
RXD1 dispatched 0x16CA at 95,005,128 with CCR C4 then 0x16D2 at
95,005,140 with CCR C0. MAME low-byte reads at 95,005,220 / 95,010,128 /
95,015,246 returned 90 / 3C / 64. Each high-byte read four cycles later
returned C4. No difference in these samples. IRQ request and acceptance
are still native-only measurements. The missing keyboard controller
dump remains outside this isolated line experiment.

Run tools/check_rxd1_replay.py on the #510 RXD1 reports to check the
fixed line, six handler dispatches and read observations. Both passed.
Seven single-field mutations failed as expected (PC, CCR, CPU time,
line level, SSR, address and data). This subset check does not replace
the full trace comparison.

## Isolated RXD1 probe — merged (#510), 2026-12-20

#509 merged at c124fac. All four checks passed on PR and main.
Codex completed without findings. Only RXD1 produced three vector 57
acceptances and RDR reads of 90 3C 64 in six native runs. The first
handler dispatch was at 95,005,128. Keep RXD0 as default. Next replay
the same idle and two line profiles in instrumented pinned MAME through
the first difference. Earlier synthetic SCI1 results are separate.
No board wiring or audio acceptance.

Reproduction with the local unchanged 1.04 swap16 image, fresh state,
95,018,000 cycles, 100,000,000 callback limit, idle panel at 16 MHz,
fixed two-cycle control, eight zero ADC inputs, no sample clock.
Observe both SCI receive reads, --observe-irq=95000000 and
--observe-startup-prefix=95004890:95005180. Leave idle empty.
For RXD0 add --midi-byte=95000000:144 --midi-byte=95005120:60
--midi-byte=95010240:100. For RXD1 also add --midi-rxd1.
The latter excludes synthetic replies and the SCI0 boundary observer.
Snapshots sample SCR and SSR before each scheduled line level.

Slices 4096 and 1000000 agree except for callback counts. First RXD1
request at 95,004,896, acceptance callback at bus 95,005,124, CPU
95,005,126. Dispatch at 0x16CA with CCR C4 and opcode 0100 two cycles
later. Reads at 0xFFFFBD occurred at 95,005,220 / 95,010,128 / 95,015,246.
Each following 0xFFFFBC read returned C4. Neither control accepted
vector 57. The older A5/F8 entry at 95,004,918 uses different inputs.
Do not infer a timing error or parity from that comparison. Match the
current pre-input CPU state, line schedule, status, vector and continuation
against MAME 706dbb73281320c54d7c2f16262c1c3786f2be01 before DSP work.

## MIDI input route — merged (#509), 2026-12-19

#508 merged at 2929a49. Five PR checks and three main workflows passed.
Codex reported no findings. The [board drawing](midi-input-milestone.md)
points to RXD1 despite the RXD0 pin table. Stock MAME leaves MIDI disconnected.
Rechecking both archived native slices against instrumented MAME matched
45 dispatches and one SCI1 enable write. No routing change or audio claim.

Next, isolate an opt-in RXD1 input from synthetic SCI1 traffic. Compare
idle, RXD0 control and RXD1 with identical Note On timing through the
first differing receive event. Keep the existing default pending evidence.

## Interrupted selector paths — merged (#508), 2026-12-19

PR #507 merged at 90ee4ab. Five PR checks and three main workflows passed.
Codex reported no findings. Both native slices match pinned MAME across
21,238 dispatches. The six entries obscured by RTE in #505 came from three
calls each at 0x03D980 and 0x03D582. Both interrupted branches resumed at
0x03C79E (cycles 72,111,286 and 73,628,058). Three longer paths passed
through 0x000E68 before the final RTE. All eight restored the expected
registers, stack pointer and CCR. These are dispatch observations only.

After merge and green main, check SCI0 setup independently. Verify the
MIDI input routing against pinned MAME and available board evidence before
choosing the next receive probe. MIDI reception and audio remain unverified.

## Selector returns — merged (#507), 2026-12-19

PR #506 merged at cf44b90. Five PR checks and three main workflows passed.
Codex reported no findings. Both native slices match pinned MAME at five
points per call for all 13,418 fall-through cases from #505. Selectors
5, 8, 10, 18, 27 and 28 resumed after 272, 296, 312, 316, 334 and 356
cycles respectively. The last resumed at cycle 76,522,152. All 91 writes
in cycles 5,000,000–89,999,999 went to SCI1, starting at 86,732,524.
This excludes direct SCI writes during those calls. Later effects of RAM
changes remain possible. The matched stack pointers include 104 odd values
at entry. Their physical bus alignment remains unverified.

After merge and green main, resolve the six RTE predecessors and two
interrupted continuations from #505. Then check SCI0 setup independently.
MIDI reception, hardware equivalence and REAPER audio remain open.

## Selector 8 — merged (#506), 2026-12-19

PR #505 merged at 8632710. Five PR checks and three main workflows passed.
Codex reviewed 775dfd9 without findings. The revised head had no recorded
automatic review, pending threads or required approvals.

Both native slices match pinned MAME across 356 dispatches. Selector 8
entered at cycle 76,520,816 and branched to 0x03C826. The two store operands
indicate 0x2A at 0x2298DB and 0x01 at 0x2298DA. RAM writes were inferred
from registers and instructions. Execution resumed at 0x03D586 after 296
cycles. Neither SCI channel recorded a write in the measured window.

After merge and green main, follow selectors 5, 10, 18, 27 and 28 to SCI
writes or return. Interrupted edges, MIDI reception and audio remain open.

## Selector calls — merged (#505), 2026-12-19

PR #504 merged at 233899a. All five PR checks and three main workflows
passed. Codex found no issues. Both native slices match pinned MAME for
65,549 entries at 0x03C734 in 90 million cycles. Four direct call sites
account for 65,543 entries. Six follow RTE, obscuring the original caller.
Selector 1 led directly to 0x03C79E 52,129 times. Two further next PCs
were 0x0015B8 with interrupt masks set. The other 13,418 entries reached
0x03C74A with decimal selectors 5, 8, 10, 18, 27 or 28.

PR #505 revision. Codex found no issues on 775dfd9. All three platforms
failed only the notice coverage test in run 50512719895. The project-only
observer was packaged as a research patch. The standalone header now builds
directly in a disposable probe and matches the applied patch except for its
introductory comment. Local coverage, observer and repository checks passed.
No third-party terms or checks changed. The revised head needs fresh review.

After merge and green main, follow each fall-through selector to SCI writes
or return, starting with the sole 8 at entry cycle 76,520,816. Check the
interrupted edges separately. SCI0 reception and audio remain unverified.

## SCI1 selector source — merged (#504), 2026-12-19

PR #503 merged at 40e05a9. Five head checks and three main workflows passed.
Codex reported no findings. Both native slices match pinned MAME across 276
dispatches. At cycle 76,549,136 MOV.B at 0x03D57E loads R0L from ER2 + 4
(0x0C7EF4). The local swap16 byte is 1. Six cycles later ER0 is 0x00007E01.
The decoded path through RTS preserves it. This identifies the branch input
from the instruction and registers. The bus read was not independently logged.

After merge and green main, compare all observed calls to 0x03C734 in a
bounded startup run. Record caller, selector and branch destination to test
whether any path reaches SCI0. MIDI reception and REAPER audio remain open.

## SCI1 return and branch — merged (#503), 2026-12-19

PR #502 merged at 7399ead. Five head checks and three main workflows passed.
Codex reported no findings. Both native slices match pinned MAME across eight
dispatches from cycle 76,549,244 to 76,549,268. At return E0 was already zero.
The copy at 0x03C740 leaves E5 zero. R0L passes through R5L and back.
Comparing that byte with 1 sets Z at 0x03C746, so BEQ reaches 0x03C79E.

After merge and green main, identify the instruction supplying ER0 before
RTS at 0x09A6D4, including writes that preserve its value. The return stack
read, SCI0 reception, hardware equivalence and REAPER audio remain unverified.

## SCI1 stack store — merged (#502), 2026-12-19

PR #501 merged at 489e631. Five head checks and three main workflows passed.
Codex reported no findings. Pinned MAME and both native slices agree on
MOV.L ER5,@(0x10,ER7) at 0x09A6C8 (cycle 76,547,472). ER7 was 0x23019A.
ER5 held 1. The two words reached 0x2301AA and 0x2301AC after 8 and 10
cycles. Execution resumed at 0x09A6CE with CCR 00 and unchanged registers.

This explains a saved register. After merge and green main, trace E0 at
the same-value write to E5 at 0x03C740 and verify the branch at 0x03C748.
SCI0 reception, hardware equivalence and REAPER audio remain open.

## SCI1 stack writes — merged (#501), 2026-12-19

PR #500 merged at 5ea3ab4. All five PR checks and three main workflows
passed. Codex completed its review without findings.

Pinned MAME and both native slices agree. Each byte at 0x2301AA–AB had
18,901 writes and each at 0x2301AC–AD had 18,890. The last full words were
0000 and 0001 at cycles 76,547,480 and 76,547,482, with exposed PC
0x09A6CE and CCR 00. Both reads followed 68 cycles later. The observer
compares counts and last writes per byte. Earlier individual writes are
outside this comparison. After merge and successful main checks, identify
the store and its input registers. SCI0 reception and audio remain unverified.

## SCI1 E5 origin — 2026-12-19 (candidate)

[PR #499](https://github.com/RobCZart82/YamAN1x/pull/499) merged as
`ccf181dafe18883f53b0fd302480d4cc801a4d4f`. All five exact-head checks
and three exact-main workflows passed. Codex summary failed and its separate
comment explicitly reported the code-review usage limit. No submitted review,
inline comment or thread was present. Ruleset 25910947 required zero approvals
and resolved threads. No bypass was used.

Pinned MAME and both native slices match the last observed E5 value change.
MOV.L @(0x10,ER7),ER5 at 0x09A694 reads 0000 from 0x2301AA at cycle
76,547,548 and 0001 from 0x2301AC at 76,547,550. E5 changes from 0001
to 0000, while R5 remains 0001 and CCR is 00. At 0x03C748, BEQ with Z
set continues to 0x03C79E at cycle 76,549,268, where the source-word
comparison begins. The local image's hash-checked instruction extensions
confirm the displacement and registers. No records dropped.

Pinned MAME source `706dbb73281320c54d7c2f16262c1c3786f2be01`, binary
`3de15bd5a0df0180c33a8bc8300de4e4a12bf89290564f912e884c81e147f29d`,
trace `3e06a57fb39b756324609dc959d517f162c24b13186ef379e9758f1d9287a7a3`.
Native binary `9e5101c922db644ba04223bafd02611f04a21039447f876ed471bf1790a8b8b6`.
Reports `5d98e5d507aa093ccb20985b46444b61c394e064866080550f6586c376b4a38f`
and `928af3e378e0f1293a861bbee99ab05d3627dcdfcf7e3bb3e788395961708d77`.
The ledger records the local ROM and bridge identities.

Both engines used fresh NVRAM, idle panel, zero ADC and no MIDI, with shared
experimental VOP3 without sample clock and fixed two-cycle native control.
The observer finds the last value change, not necessarily the last same-value
write. Next trace the earlier writes or initial state of the two stack words
at 0x2301AA and 0x2301AC. Full boot, SCI0 enablement, MIDI acceptance,
physical timing and REAPER audio remain unverified. ROM and raw captures stay local.

## SCI1 source writer context — 2026-12-19 (candidate)

[PR #498](https://github.com/RobCZart82/YamAN1x/pull/498) merged as
`f2c74a6a15673007fa2107f79daedec7e1ce3794`. All five exact-head checks
and three exact-main workflows passed. Codex summary failed and its separate
comment explicitly reported the code-review usage limit. No submitted review,
inline comment or thread was present. Ruleset 25910947 required zero approvals
and resolved threads. No bypass was used.

Pinned MAME and both native slices match all five dispatches and all 16 register
words from 0x03C79E through the continuation at 0x03C8F8. MOV.W E5,R0 supplies
0000; AND.B #7F,R0L leaves 00. MOV.B R0L,@ER4 at 0x03C7A2 writes 00 to
0x2298FF at cycle 76,549,276. ER4 supplies the address, the exposed PC is
0x03C7A4 and CCR is 04. The following jump continues at 0x03C8F8. The comparison
checks the register transitions, flags, cycles, write and later SCI1 input.
No records dropped.

Pinned MAME source `706dbb73281320c54d7c2f16262c1c3786f2be01`, binary
`45d6ed5191144b48e42b79442fa0dcda044fa4cab2877a68ddc68c4232af1f24`,
trace `c1cb3f851e97135f8addb4a4cb2123d71c9ca704d5f00bba64d4d8073cd52d8f`.
Native binary `7ef2128d702aad2588e5ee65b09fdb9847a8c9ba774eac09f39b1c9eb4f44751`.
Reports `028e000b76e34a1bd41d6f91f4f56910dfcab8c628e163e0214a8f9628994c22`
and `61912df5f339d5f34acbf688208eff76ff67d31ec6f8488d8202b5ca6b3d6554`.
The ledger records the local ROM and bridge identities.

Both engines used fresh NVRAM, idle panel, zero ADC and no MIDI, with shared
experimental VOP3 without sample clock and fixed two-cycle native control.
Next trace the preceding producer of E5 and the branch into the store. Full
boot, SCI0 enablement, MIDI acceptance, physical timing and REAPER audio remain
unverified. ROM and raw captures stay local.

## SCI1 source-byte origin — 2026-12-19 (candidate)

[PR #497](https://github.com/RobCZart82/YamAN1x/pull/497) merged as
`72912a5d3357cb804fd0244da18f272bf71b904e`. All five exact-head checks
and three exact-main workflows passed. Codex summary failed and its separate
comment explicitly reported the code-review usage limit. No submitted review,
inline comment or thread was present. Ruleset 25910947 required zero approvals
and resolved threads. No bypass was used.

Pinned MAME and both native slices match one preceding write to 0x2298FF.
It writes 00 on the low byte lane at cycle 76,549,276, exposed PC 0x03C7A4
and CCR 04. The selected read returns 00 at cycle 86,732,206. The writer
comparison independently checks the subsequent load, store to 0x2301D1,
flags and continuation at 0x00CE34. The write count and last writer agree;
this does not identify the writing instruction or its inputs.

Pinned MAME source `706dbb73281320c54d7c2f16262c1c3786f2be01`, binary
`ce42064fce984cff7188bdd05c1215b66c4ba6d539e9a6da2bc3397c15d70cc6`,
trace `2ff126332031f1ae9aeede2350ed829f485d78bebea36306b7f656c8a7d44292`.
Native binary `861c1f64e71e4b5459283a321bd58e9d443e852a415506503a85ddb6519780f0`.
Reports `ebb8e295ab7c376dac18043263e691d6fbc0a06e9c4cadcd42b8297128b48eaf`
and `c4b8efe07ee51c59720f205a54d38c17fd21429badd2aa712ca36c71adf1993d`.
The structured ledger records the local ROM and bridge identities.

Both engines used fresh NVRAM, idle panel, zero ADC and no MIDI, with the
shared experimental VOP3 without sample clock. Native uses fixed two-cycle
control. Next trace the instruction and inputs of the earlier write. Full
boot, SCI0 enablement, MIDI acceptance, physical timing and REAPER audio
remain unverified. ROM and raw captures stay local.

## SCI1 writer input and continuation — 2026-12-19 (candidate)

[PR #496](https://github.com/RobCZart82/YamAN1x/pull/496) merged as
`77d089eaa5ad5fd2d74b6fb3ec6a0fa7ccd62496`. All five exact-head checks
and three exact-main workflows passed. Codex summary failed and a separate
comment explicitly reported the code-review usage limit. No submitted review,
inline comment or thread was present. Ruleset 25910947 required zero approvals
and resolved threads. No bypass was used.

The matched MAME and both native slices agree on four dispatches, all 16
register words and two bus accesses. The instruction at 0x00CE2A reads 00
from 0x2298FF at cycle 86,732,206. The instruction at 0x00CE30 stores that
byte to 0x2301D1 at cycle 86,732,212. The exposed PCs at the accesses are
0x00CE30 and 0x00CE34 respectively. The next dispatch is 0x00CE34.
The destination uses ER6 minus three. The selected byte, lane, flags and
cycles agree. No records dropped.

Pinned MAME source `706dbb73281320c54d7c2f16262c1c3786f2be01`, binary
SHA-256 `8856d7930a593745bbf03f111e1a366a46ccb8783fa4945c6e05d257f40a6723`,
trace `f3c6d717ebf1d5604415e37779aa76ac93adb010b3aca31fdc5e594f0f41a1ce`.
Native binary `6b0e128a57d4d8fcc1fc8ec719445fe0bd8b7687ec5cc9023373fb909bfffdfa`.
Native reports `5b54bf839b114526d33ef72c9ffb68b9e6e4f875645ae6294fe34096cbe2ccf6`
and `7e90db5e9f42cc0d1bce2126654a8577fbf3f2da40ddd9504917cd51a04e86bd`.
Local ROM and bridge identities are in the structured ledger.

The fresh-NVRAM, idle-panel, zero-ADC, no-MIDI profile uses the shared
experimental VOP3 without sample clock and fixed two-cycle native control.
After merge and successful main checks, trace the preceding write to
0x2298FF or establish that the byte is initial NVRAM. The full boot, SCI0
enablement, MIDI acceptance, physical timing and REAPER audio remain unverified.

## SCI1 caller operand origin — 2026-12-19 (candidate)

The pinned MAME and both native slice sizes record 3,813 writes to
0x2301D1 before its selected read. The last write supplies 00 on the low
byte lane at cycle 86,732,212, exposed PC 0x00CE34 and CCR 04. The read
returns 00 at cycle 86,732,226. The preceding caller comparison still
sets Z and continues at 0x00CE56. The exposed PC is distinct from the
writing instruction address. The count and last writer agree; this does
not compare every earlier write individually.

Pinned MAME source `706dbb73281320c54d7c2f16262c1c3786f2be01`, binary
SHA-256 `6121d9b70c16be224f282ef662ea35fa6dce4c7174e0921cfe071f148cde90b7`,
trace `a9ba9c11a6ddf01ea3ec1a1c2b02126367b76208904f882e36f3766fd0b39601`.
Native binary `267a5a28085cfdb02f975ed9776299a4fcca35d34e646231f523857ec3aad7ef`;
reports `6082610fb399dc63fadd0bc48a12d321cab5cdc838369fa74952c5895ffffab9`
and `5680a7cd7e94da9e7d535a1bed717ee8416ded4d21ca3e8579ef6f2ea14013a0`.
Local ROM and bridge identities are in the structured ledger.

The matched fresh-NVRAM, idle-panel, zero-ADC and no-MIDI profile uses the
shared experimental VOP3 and fixed two-cycle native control. Next trace the
input to the last writer. SCI0 enablement, full boot, MIDI acceptance,
physical timing and REAPER audio remain unverified.

## SCI1 caller condition and operand — 2026-12-19 (candidate)

[PR #495](https://github.com/RobCZart82/YamAN1x/pull/495) merged as
`c4fe94ffc25af3a64ed60a086208d2cc3d50fc5c` from
`d4fa02eca7e23373e5f5f05a0d4376b9c1d59288`. All five exact-head checks
and three exact-main workflows passed. Codex summary failed; a separate
comment explicitly reported the code-review usage limit. There were zero
submitted reviews, inline comments and threads. Ruleset 25910947 required
zero approvals and resolved threads. No bypass was used.

The bounded MAME and native captures match five dispatches, all 16 register
words, and one actual byte read at both native slice sizes (4,096 and
1,000,000). The read at 0x2301D1 returned 00 at cycle 86,732,226.
The 0x00CE3A load uses ER6=0x002301D4 with displacement −3. At 0x00CE3E
both compared bytes are 00; the zero flag is set at 0x00CE40 and execution
continues at 0x00CE56. The selected PC, opcode, CCR, cycle and register
values agree through 0x00CE90. No records dropped.

Pinned MAME source `706dbb73281320c54d7c2f16262c1c3786f2be01`, binary
SHA-256 `c580220eae866b1889fb7d329940b9d69e0f16c5df0f801c48804ed8775cfb9c`,
trace `6d678aede88be08eb4b9951b4b0438b4b4ae4131079397a6951b000b8ed583a7`.
Native binary `84c7b5c2272cddd7b3781b9dcd3b3940cdafe4b441b0ff2f3015161409cfb9bf`;
reports `04e2864eee06abce70f17ddccbd369b367d326706a67430cd69fe5e9584923ad`
and `a4dca3b844745bfaef22be91c2b14c89299923d2c60f3327fca4768e5597aa7a`.
The structured ledger records the local ROM and bridge identities.

Both engines used the unchanged local ROM, idle panel, zero ADC, no MIDI
and the shared experimental VOP3. The native run used the fixed two-cycle
control. This comparison does not establish the byte's provenance, an
SCI0 enable path, full boot, physical timing, MIDI acceptance or audio.
Next determine the origin of the byte in the matched NVRAM profile.

## SCI1 caller path before setup — 2026-12-18 (candidate)

[PR #494](https://github.com/RobCZart82/YamAN1x/pull/494) merged as
`8c47989b05e5f021e24bce2d711f63d5292dd946` from
`57e0310d93a5eca57a7e533cd0574fb30da6e00e`. All five exact-head checks
and three exact-main workflows passed. Codex summary failed; a separate
comment explicitly reported the code-review usage limit. There were zero
submitted reviews, inline comments and threads. Ruleset 25910947 required
zero approvals and resolved threads. No bypass was used.

Both native slice sizes, 4,096 and 1,000,000, match 85 CPU dispatches
and one SCI1 SCR=70 write in cycles 86,732,000–86,732,524. The comparison
checks PC, opcode, CCR and CPU time, plus write address, lane, data and
continuation. No records dropped. The observed ordered path includes
0x061B12 → 0x09AC54 → 0x061B16 → 0x00F124 → 0x00F7B4 → 0x00F7C6 →
0x00F7C8. The write to 0xFFFFBA occurs at cycle 86,732,524. The instruction
at 0x00F7C6 and exposed PC 0x00F7C8 are distinct observations.

Pinned MAME source `706dbb73281320c54d7c2f16262c1c3786f2be01`, binary
SHA-256 `2a75c6cb25ea5c8ea700f67e7b7b538d781d8b630fcf41963a92979796668b9a`,
trace `14304fc34bc9051c6fd0faf4de224510bfb3f084702c86d1548a277df42937d1`.
Native report hashes are `3af25af904cda0f69caa90a07496e5a7db3a47feeb7cb5efb48cd0e826717ab6`
and `64467bb07c7d7be73d684369ebab06f8f18db69b25e56a7305f149dc9f830789`.
The local ROM and bridge identities are in the structured ledger. Both
engines used the unchanged local ROM, idle panel, zero ADC, no MIDI and
shared experimental VOP3; native used the fixed two-cycle control. Native
capture uses a 60-cycle bus margin and is filtered by CPU time.

The observed condition at 0x00CE40 has opcode 4714 and CCR 04. Compare its
operand and continuation next, and follow any observed route to SCI0
separately. This path establishes SCI1 setup only. Full boot, MIDI acceptance,
physical timing and REAPER audio remain unverified.
## SCI1 setup dispatch control — 2026-12-18 (candidate)

PR #493 merged as `2a30ca03874399632786ea67f92b8768d0a99f6d` from
`527479223d042a5fd340e752783b51ec29848b72`. All five exact-head checks
and three exact-main workflows passed. Codex summary failed; a separate
comment explicitly reported the code-review usage limit. There were zero
submitted reviews, inline comments and threads. Ruleset 25910947 required
zero approvals and resolved threads. No bypass was used.

The bounded MAME capture records SCI1 SCR=70 at 0xFFFFBA, cycle 86,732,524.
The writing instruction is 0x00F7C6 (opcode 38BA, CCR 00); the exposed PC
and following dispatch are 0x00F7C8 (opcode 5E00, CCR 00). Both native
slice sizes match all 45 CPU dispatches and the selected write in cycles
86,732,400–86,732,700, with no dropped records. The path calls 0x00F7B4
from 0x00F124. The first native capture was bounded by bus time, while MAME
uses CPU time; the final comparison uses a wider native bus window and
filters by CPU time. The apparent initial boundary mismatch is not a
firmware divergence.

Pinned MAME source `706dbb73281320c54d7c2f16262c1c3786f2be01`, binary
SHA-256 `2a75c6cb25ea5c8ea700f67e7b7b538d781d8b630fcf41963a92979796668b9a`,
trace `d7db9412ce8321eb2a5004624c1df32cc3accbbfe16c14def50fd3b19e284b17`.
Native report hashes for 4,096 and 1,000,000 slices are
`9b9540aeb365e1539cf9c1cb8e61f99ce88e2b0337c54fdf8dccffb2cae0042a` and
`3466d2cc7e62dbcfeb4d8406d5a6d4ca0830a39aeb4f437de3ab4c1ec57543cc`.
The unchanged local ROM and experimental bridge hashes are recorded in the
structured ledger. Both engines used idle panel, zero ADC, no MIDI and the
shared experimental VOP3; native uses the fixed two-cycle control.

This is a reachable SCI1 setup control. It does not show SCI0 receive
enablement or a branch selecting SCI0. Next trace the immediate caller and
its input before 0x00F124, then test any observed route to SCI0 separately.
No physical timing, full boot, MIDI acceptance or REAPER audio is established.

## SCI0 reset write and dispatch context — 2026-12-18 (candidate)

PR #492 merged as `03955df787b87759e7cb42cdf440302325a07cf3` from
`ccedbbdc67113825cd6aae685498ba989c86d48c`. All five head checks and
three exact-main workflows passed. Codex summary failed on the exact head;
a separate comment explicitly reported the code-review usage limit. Zero
submitted reviews, inline comments and threads were present. Ruleset 25910947
required zero approvals and resolved threads. No bypass was used.


[PR #491](https://github.com/RobCZart82/YamAN1x/pull/491) merged as
`198745c08d0d0a66cb03512c0c98435b92c2e4fe` from
`53127447a809d4102f62594cde69067b9287dbbd`. All five head checks and
three exact-main workflows passed. Codex's summary failed on the exact head;
a separate comment explicitly reported the code-review usage limit. No
submitted reviews, inline comments or threads were present. Ruleset 25910947
required zero approvals and resolved threads. No bypass was used.

The candidate adds an opt-in inclusive initialization-write window to the
native probe and pinned MAME. With unchanged local 1.04 firmware, idle panel,
zero ADC, no MIDI and the shared experimental VOP3, all six selected writes
in cycles 300–550 match at native slices 4,096 and 1,000,000. The SCI0 SCR
write at instruction 0x000AD2 writes 00 to 0xFFFFB2 at cycle 366. The exposed
PC is 0x000AD4, CCR C4, and the recorded dispatch context is
PC 0x000AD4, opcode F80F, CCR C4, cycle 366. The write and exposed PC
are distinct observations. No differing selected event was found in this
window.

Pinned MAME source `706dbb73281320c54d7c2f16262c1c3786f2be01`;
instrumented binary SHA-256
`2a75c6cb25ea5c8ea700f67e7b7b538d781d8b630fcf41963a92979796668b9a`;
trace SHA-256 `6c8e8cc30fe7dae72ce5901fd8e5218feb76086cad77eaa9c5f4d4517bfdded3`.
Both native reports SHA-256
`fe8b611b966eb8de91eaff6e28a15d76daadaa73b15769b27c8aa98d2d2aa4ce`;
native binary `3648ac8f7681ea42df47e67bfd77af6f447877ea7e1ee1e02d42385d1658b41d`;
bridge `d783c6940a5db5e45007a8d7555a0cb054ba63605b1fc3307650856b25fdc0a4`.
The ROM remains local and unchanged, SHA-256
`4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe`.

Synthetic tests vary address, lane, value, flags, time, dispatch and window
endpoints independently. The locked patch preflight and local MAME build
passed. This control establishes the reset write only. It does not identify a
receive-enable decision or establish full boot, MIDI acceptance, hardware
timing or REAPER audio. The next step is to identify an actually reachable
SCI0 setup path and compare one observable input or branch before following
it to a nonzero receive-enable write.

## ADC results and SCI status/receive reads — 2026-12-18 (candidate)

## Matched MIDI input and SCI0 boundary — 2026-12-18 (candidate)

[PR #490](https://github.com/RobCZart82/YamAN1x/pull/490) merged as
`3825b428f8bec99627f4b9b31353d2d0b73ec6d2` from
`6bcc227572c71a79d58bb0a823bb4f12118e8b52`. All five head checks and the
three exact-main workflows passed. Codex's summary failed on the exact head;
a separate comment explicitly reported the code-review usage limit. GitHub
recorded zero submitted reviews, inline comments and threads. Ruleset
25910947 required zero approvals and resolved threads; no bypass was used.

The candidate adds an opt-in, synthetic MAME MIDI line control matching the
native 90 3C 64 schedule. It verifies all 30 line levels and cycle times and
samples SCI0 SCR/SSR without side effects before each line event. Both native
slice sizes (4,096 and 1,000,000) and pinned MAME agree at all 30 samples:
SCR=00, SSR=84. The bounded 160,000,000–176,000,000-cycle window contains no
SCI0 SCR writes, status reads or receive reads in either instrument. There is
no differing event in this capture; an empty access window does not show
firmware acceptance or an IRQ. The previous last observed SCI0 SCR write in
MAME was 00 at PC 000AD4. A separate earlier control-flow comparison is needed.

The local ROM remains SHA-256
`4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe`.
Pinned MAME revision `706dbb73281320c54d7c2f16262c1c3786f2be01`;
instrumented executable SHA-256
`21806e0c9b9d00993bd6acaf146ddfc2d8fc559c31c21bcd1401e7b192f985c8`,
trace SHA-256 `95dc27ccbfe6b3a4edf55d96aca65d4bb9a68398f59c1142e4e628860c490dfa`.
The shared bridge SHA-256 is
`d783c6940a5db5e45007a8d7555a0cb054ba63605b1fc3307650856b25fdc0a4`.
Native report hashes are
`3a82fb7c502106e868dc5cc3ac374a0a3679305636eb7465a0bb740e35ed4a1f`
and `f67d02c9a9cfd38212cf00d263820351f505434e10ab961cee1fbcfd1489942e`
(4,096 and 1,000,000 respectively). Full CTest passed 144/144, the locked
patch preflight and local MAME build passed. Synthetic tests vary address,
lane, value, flags, time, following dispatch and input state independently.
The fixed two-cycle control, idle panel, zero ADC and shared experimental
VOP3 are research assumptions. No physical timing, full boot, MIDI acceptance
or REAPER audio is established. Candidate CI and review remain to be checked.

[PR #489](https://github.com/RobCZart82/YamAN1x/pull/489) merged at
`e235eebab004687bcd2adef6d3f438b79d7fd1df` from
`f869b27608cda04dfa17c3e78a4606bcaef45ed8`. All five head checks and the
three exact-main workflows passed. Hosted macOS jobs were not acquired on
two head attempts and on the main platform and MAME workflows. Explicit
capacity annotations and zero steps supported targeted retries after each
containing workflow completed. The Codex summary failed on the exact head;
a separate comment explicitly reported the code-review usage limit. GitHub
recorded no submitted reviews, inline comments or threads. Ruleset 25910947
required zero approvals and resolved threads. No bypass was used.

The optional observer retains eight reads per group: ADC results, SCI status
and SCI receive. Both 4,096 and 1,000,000-cycle native slices match pinned
MAME on address, lane, data, exposed PC, raw CCR, CPU cycle and following
dispatch. The first ADC result is `0xFFFFE6 = 0x0000` at 65,635,182,
PC `0x001B6C`, CCR `0x21`. The first SCI status is `0xFFFFBA = 0x70`
at 86,804,210, PC `0x00F134`, CCR `0x24`. The first SCI receive read is
`0xFFFFBC = 0x84` at 87,035,736, PC `0x0018BE`, CCR `0xC0`.
No MIDI input was supplied, so the receive read does not demonstrate MIDI
acceptance. The selected groups end at different times.

The unchanged local 1.04 ROM SHA-256 is
`4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe`.
The pinned MAME revision is `706dbb73281320c54d7c2f16262c1c3786f2be01`.
The instrumented MAME executable and trace SHA-256 values are
`7115d81e63b6ff81095bbd976b850cd4da99f94c0751d59466e27b48b96bb9c5` and
`37c7234ea22b7c89f63d2e30a3d074e5557f43512f69fcc2e7005364a1013549`.
The shared bridge SHA-256 is
`d783c6940a5db5e45007a8d7555a0cb054ba63605b1fc3307650856b25fdc0a4`.
Native report hashes are
`6f7b846145b33d0e18b541ec5abebaade9c9251fa5ad7cce0871617859c05980`
and `89ceda3ae96ce026841a034817939dc05a3040430c22560fdbfb8f7ff1348dda`.

Both runs used the idle panel, zero ADC, shared experimental VOP3 without
sample clock or MIDI; the native run used the fixed two-cycle control.
Full CTest passed 143/143, the locked patch preflight passed, and the local
MAME build completed. Synthetic tests independently vary address, lane, value,
flags, timing and continuation. No physical hardware, full boot, MIDI or
REAPER audio acceptance is established. Candidate CI and review remain pending.

## ADC and SCI initialization reads — 2026-12-18 (candidate)

[PR #488](https://github.com/RobCZart82/YamAN1x/pull/488) merged at
`7a888cbb7d97f4364fe7698456aa7aaeb3cdc829` from
`a7499a361be62cea69b7fb2e531b250aee7d5175`. All five head checks and the
three exact-main workflows passed. Confirmed hosted macOS capacity failures
were retried only after the containing workflows completed. The Codex
summary failed on an earlier head and a separate comment explicitly reported
the code-review usage limit. No updated-head automated review, submitted
review or thread was recorded. Ruleset 25910947 required zero approvals and
resolved threads. No bypass was used.

The optional read observer retains the first 16 reads per device after cycle
65,442,118. The quotas prevent repeated ADC polling from hiding SCI reads.
Both 4,096 and 1,000,000-cycle native slices match pinned MAME on address,
lane, data, exposed PC, raw CCR, CPU cycle and following dispatch. The first
ADC read is `0xFFFFE8 = 0x23` at 65,634,900, PC `0x001B62`, CCR `0x21`.
The first SCI read is `0xFFFFBA = 0x70` at 86,804,210, PC `0x00F134`, CCR
`0x24`. ADC observations contain only control reads; SCI observations cover
`0xFFFFBA` and `0xFFFFBC`. Later reads are outside the comparison.

The local ROM remains unchanged with SHA-256
`4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe`.
The pinned MAME revision is `706dbb73281320c54d7c2f16262c1c3786f2be01`.
The MAME executable SHA-256 is
`587dbe5582ab61f4b936966d6f63e0e7b0375c9517df6ef1e1860c650ba7faa2`;
the shared bridge is `d783c6940a5db5e45007a8d7555a0cb054ba63605b1fc3307650856b25fdc0a4`.
The MAME trace SHA-256 is
`0ff78202944b331ab17841cdeb739fff632ff3a84d19650b117b537aab767d05`;
the native reports are
`34933afb4e9732958b00795632dc0516b7a0fc430264ed567e9a8e9fbaf89e25`
and `5ab4250f0734a7d783c34b060d6139b9790dc9a13788764e1c94dc3315bb8da1`.

The unchanged local 1.04 ROM, idle panel, zero ADC, shared experimental VOP3
without a sample clock or MIDI, and native fixed two-cycle control form this
bounded comparison. Full CTest passed 142/142 and the locked patch preflight
passed. Synthetic tests independently vary address, value, flags, timing and
continuation. No complete boot, physical hardware, MIDI or REAPER audio
acceptance is established. Candidate CI and review remain pending.

## ADC and SCI initialization writes — 2026-12-18 (candidate)

[PR #487](https://github.com/RobCZart82/YamAN1x/pull/487) merged at
`33b349a2a2c452445e61b558cd77aaa75a8c3b6c` from
`e8ae048cccbdfe1589bc64928cb80f93b05b140b`. All five head checks and the
three main workflows passed on the exact merge commit. The initial macOS jobs
were not acquired due to documented hosted-runner capacity; only those jobs
were retried after their workflows ended. Codex's summary failed and a separate
comment explicitly reported the code-review usage limit. GitHub had no submitted
reviews or threads. Ruleset 25910947 required zero approvals and resolved
threads. No bypass was used.

The optional observer compares the first 32 selected configuration writes
after the first timer IRQ acceptance at 65,442,118. The 20 ADC and 12 SCI writes
match in both native slice sizes and the pinned MAME reference. Each record
includes aligned address, lane mask, data, exposed PC, raw CCR and CPU cycle,
plus the following dispatch hook. The first ADC write is `0xFFFFE8 = 0x23`
at cycle 65,634,896, PC `0x001B62`, CCR `0x21`. The first SCI write is
`0xFFFFBA = 0x70` at 86,732,524, PC `0x00F7C8`, CCR `0x00`.
The capture ends intentionally at cycle 87,221,620. No difference was found
within this window.

The unchanged local 1.04 ROM SHA-256 is
`4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe`.
The pinned MAME revision is `706dbb73281320c54d7c2f16262c1c3786f2be01`.
The instrumented MAME binary and trace SHA-256 values are
`2af4622804231e00cc47a15d14e4e6d0a11ef2a42c3a74944773493f684142ec` and
`fddb0eb43b5e114cef5e6629aceb7fada481f90efe7c8c7658a9b23bc412f6a0`.
The shared bridge SHA-256 is
`d783c6940a5db5e45007a8d7555a0cb054ba63605b1fc3307650856b25fdc0a4`.
Native report hashes for 4,096 and 1,000,000-cycle slices are
`968d6dafe988f08f2d294e762c82741c067ab4bf47d64983071514602e399b7e`
and `f8b4a19c0c968202a8673a0bd72e87dd01fcd951bfc547c8d5d5d35d490c7798`.
Both runs reached 112 million cycles with zero ADC, idle panel, no MIDI and
a shared experimental DSP with its sample clock disabled. The native run
used the fixed two-cycle control; normal wait selection is unchanged.

The source patch and comparison are reproducible using the locked MAME
source and the instructions in [research](../research/README_HUN.md).
Synthetic tests independently check address, lanes, values, flags, timing,
following dispatch and incomplete captures. Local CTest passed 141/141.
The first PR-head MAME build failed because Clang treated a range-loop copy
as an error. The observer patch now binds the pair by const reference. The
local MAME rebuild, source preflight and repeated 32-write comparison passed.
The original head's Codex summary failed and its separate comment explicitly
reported the code-review usage limit; GitHub recorded no submitted reviews or
threads. The updated head needs its own checks and review diagnostics.

This is a write-only bounded comparison. ADC/SCI reads, full boot, hardware,
MIDI and REAPER audio remain unverified. Next compare the bounded reads and
continuation after the candidate merges and main checks pass. Own CI and review
remain pending.

## Interrupt-entry CPU sampling and continuation — 2026-12-18 (candidate)

[PR #486](https://github.com/RobCZart82/YamAN1x/pull/486) merged at
`b069ee032fe2324e2f8b9d071626e609de211825` from
`b14c6bf53c5b72ce5bb70e625460fbfeaf7ac555`. The three platform checks,
initial-decode MSan and MAME research build passed on the head and exact merge
commit. The Codex summary failed on the head and a separate comment explicitly
reported the code-review usage limit. GitHub recorded zero submitted reviews
and review threads. Ruleset 25910947 required zero approvals and resolved
threads. No bypass was used.

The native observer now records both the last bus access and the CPU time at
IRQ acceptance, after the entry's internal cycles and before handler prefetch.
The original H8H reference executes a synthetic vector-52 entry and RTE across
1, 7, 64 and 160-cycle slices. It checks the vector read, handler address, raw
CCR, bus operations, CPU state, acceptance time and resumed dispatch. The
last vector read precedes acceptance by two cycles in this fixture. The
existing bus timestamp is retained for older comparisons.

In two local 66-million-cycle fixed-control runs (4,096 and 1,000,000-cycle
slices), TSTR `0xFFFF60 = FF` matched at 8,262,708 cycles. Vector 40 was
requested at 65,442,104. The project last-bus marker is 65,442,116; its CPU
acceptance and the MAME acceptance both occur at 65,442,118 with handler
`0x0015B8` and raw CCR `E5`. The first handler dispatch matches at 65,442,120.
The bounded 65,442,100–65,442,160 window also matches PC, opcode, raw CCR and
relative timing through `0x0015CE`; both native slice sizes retained identical
observations and no observer dropped events. The MAME window trace SHA-256 is
`8e37f032abd7e23abdaba40731fb64a1de25ad450756ad0ae97aae37ccd2fc4d`.
The pinned MAME executable and shared experimental bridge SHA-256 values are
`c32ca1db16d8f0b35697021b18ea78d5256b2f645ebc9f89c59e759829269176` and
`d783c6940a5db5e45007a8d7555a0cb054ba63605b1fc3307650856b25fdc0a4`.
Native report hashes for 4,096 and 1,000,000 slices were
`f0ce4b7903645ec8b69b977bddf99e84d997626e85dd16cfd304fc45f27d6aab` and
`3045a34286be8050e9554ea15c51e63c0eb8945b4b378496488564fff878f067`.
The local 1.04 ROM retained SHA-256
`4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe`.

Use `--cpu-acceptance-cycle` and `--fixed-two-cycle-bus-control` with the
bounded native prefix and MAME window to reproduce this comparison. The
selected wait profile remains unchanged. This establishes only the observed
entry and short continuation under the diagnostic control. Next compare the
first ADC and SCI initialization accesses with matched inputs. The DSP is
shared and experimental. Physical timing, full boot, MIDI acceptance and
REAPER sound remain unverified. Raw captures and ROM remain local.

## Matched idle-panel timer comparison — 2026-12-18 (candidate)

## ROM-free dispatch timing and fixed bus control — 2026-12-18 (candidate)

[PR #485](https://github.com/RobCZart82/YamAN1x/pull/485) merged at
`088ec62b3149eff3cca6b175288e70464535c4b8` from
`aa01aeaa2161c09354d3990a7ef24b53d386e056`. The three platform checks,
initial-decode MSan and MAME research build passed on the head and exact merge
commit. The Codex summary failed on the head; a separate comment explicitly
reported the code-review usage limit. GitHub recorded zero submitted reviews
and review threads. Ruleset 25910947 required zero approvals and resolved
threads; no bypass was used.

The pinned original MAME H8H helper charges two cycles per instruction fetch
when `m_has_exr` is false. A synthetic MOV/NOP/AND/branch sequence is now
checked at the original `execute_run` debugger dispatch boundary against the
project observer. The reference checks PC, opcode, raw CCR, absolute cycle,
bus operations and CPU state. Native checks additionally exercise the
three-cycle case and 64 split histories for each cost. The original source
archive SHA-256 is `acffc3d3c4d8ffab148d07de5ab0416e54841a1ac99375cfdf641eec5eca7a6e`.
The original reference run passed 200,000 additional slices.

A local read-only diagnostic at the observed ROM fetches around PC
`0x000B54` recorded cost 3 with ASTCR `0F`, WCR `F0`, WCER `FF`.
The temporary instrumented source and fetch log SHA-256 values were
`24b1342892d3aadeb1e8cfb0818bc6f32a897d85165e72d7cfc0c3ecb1953334`
and `c68942819de422bd79d4aadb5c90eeb69d4012627cd599a8de54cae15527db`.
The selected wait model explains the local 2-versus-3 interval. It remains
the default research profile. The MAME helper has a fixed cost and does not
validate the physical board's waits.

The probe now exposes `--fixed-two-cycle-bus-control`, labelled in its
report. The comparator requires the same explicit flag for these reports.
Two 66-million-cycle runs at slice sizes 4,096 and 1,000,000 had identical
bounded TSTR, IRQ and SCI observations with zero drops. The first TSTR write
matched MAME at 8,262,708 cycles, and vector 40 was requested at 65,442,104
cycles on both. Handler `0x0015B8` and raw CCR `E5` matched. The first
remaining difference was the acceptance marker at 65,442,116 project versus
65,442,118 MAME cycles. The reports' SHA-256 values were
`7cbac4a7bf92ab2a36f7f778222818fc76fdf7cd042fdc16ac0babb9c47c1a12`
and `bdfebcd0fcab40b0bd45077dd31610b426c990be9c9b893b62583fc106b1d6af`.
The unchanged local 1.04 input retained SHA-256
`4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe`.
Raw captures and the ROM remain local.

Next compare interrupt-entry sampling and continuation at the first remaining
difference. Follow ADC and SCI only after that boundary is understood.
This is a bounded diagnostic control with a shared experimental DSP, and
does not establish physical timing, full boot, MIDI or audio acceptance.


PR #484 merged at `c01dc6c3d1ba2613326ee35240d5257f7638b7e8` from
`193c83fd9702f6e04284a3200ca11a614e630e2f`. Its three platform checks
and initial-decode MSan passed on the PR head. Exact-main run `50265486114`
completed successfully on attempt 2 after only the cancelled macOS job was
retried. The first attempt's annotation reported that a hosted macOS arm64
runner was not acquired after multiple attempts because of capacity. MSan run
`50265486242` also passed on the merge commit. The Codex summary failed on
`dd7aa76509e8dd3c06343d93c10217df1df2f7a3`; its separate comment explicitly
reported the code-review usage limit. GitHub recorded zero submitted reviews
and zero inline comments. The active ruleset required zero approvals and
resolved threads; no bypass was used. This is not a clean automated review.

The candidate adds an opt-in MAME idle-panel readback experiment and an
explicit runner setting. The default remains unmapped. Both instruments use
all-released `FF` panel input, zero ADC inputs, no MIDI and the experimental
unclocked VOP3 register/level model. The MAME H8 core is the pinned upstream
reference with observation hooks. Both instruments share the project VOP3
bridge/model, so this is not independent DSP or hardware validation. The local
1.04 ROM remained unchanged (SHA-256
`4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe`).

Two seven-second MAME runs produced identical trace SHA-256
`13ed8bc59a02ac597163ffbe57ca753a18dd934632f109dc5a5f64e9585a0d4c`.
The IRQ observer retained 6,945 events with zero drops or pending events.
The executable SHA-256 was
`c32ca1db16d8f0b35697021b18ea78d5256b2f645ebc9f89c59e759829269176`;
the local bridge SHA-256 was
`d783c6940a5db5e45007a8d7555a0cb054ba63605b1fc3307650856b25fdc0a4`.
Two native 100-million-cycle runs at 4,096- and 1,000,000-cycle slices
retained identical TSTR, IRQ and SCI observations with zero drops. Their
report hashes were
`f3a5f079f245ef6ee6e1257ac5c89ba11c3c0189833c43c1e539bc5db985c4e5`
and `993dae560cb4bfd2cf27ec60412bc5e2bb1287ded1ee79faf724a09c093dd0e1`.

At the first TSTR write, address `0xFFFF60`, byte `FF`, PC `0x000B5E`
and CCR `29` agree. The observed time differs: MAME 8,262,708 cycles
(516,419,250 ns), project 11,925,102 cycles. The first timer request is vector
40 in both, at 65,442,104 and 95,318,896 cycles respectively. Acceptance
enters `0x0015B8` in both at 65,442,118 and 95,318,910 cycles, with raw
observer CCR `E5` and `C0`. These raw values are retained without
assuming identical sampling semantics. Neither capture establishes SCI0
receive acceptance.

A separate bounded dispatch window begins at PC `0x000B54`. The next observed
PC, opcode and CCR agree, while the first relative interval is 2 MAME cycles
and 3 project cycles. MAME window trace SHA-256
`42ba83dbb99490c75f8aded73ab9b07ac76ec69ea0eca20bfc2d78cc974fd497`;
native window report hashes
`064c6327ee70472fcd23206f2c396f9ed0c9de8870c3e05d5d2caa72944db1bb`
and `cb43d3fd608c9b51c2fe4179e844dbd198b55af0d7417bcb8df151cba0c41f95`.
This establishes a local timing difference in the observed window, not the
first difference in the entire boot trace. Raw captures and ROM remain local.

The new comparison tool verifies the MAME trace manifest, checks the selected
profiles and two native observation sets, and reports the first differing field
for each boundary. Independent synthetic tests cover address, value, flags,
timing and continuation. The 20-patch MAME preflight and local MAME build
passed. Local CTest passed 140/140 after adding the new patch to the existing
source-notice coverage list. Next, isolate the observed instruction-interval
difference with ROM-free instruction tests against the pinned H8 reference
before changing timing. Then repeat the matched comparison and continue to
ADC and SCI initialization. No audio, REAPER, hardware or full-boot acceptance
is claimed.

## PR #483 merged; bounded timer/IRQ pre-roll is not profile-matched — 2026-12-18

PR [#483](https://github.com/RobCZ82/YamAN1x/pull/483) merged to main at
`a358538ae009ceda963518144b3f3dcbbaf36c7f` from head
`8a1414b8f4c9465cc832ceda84809e695d33207a`. The PR-head ROM-free platform
checks passed in run `50234078891`, initial-decode MSan in `50234078981`; on
the exact merge commit, required platform checks passed in `50239286882` and
MSan in `50239286993`. The documentation-only PR did not trigger the MAME
research workflow. Codex review failed to complete: comments explicitly
reported the account code-review usage limit; GitHub recorded zero submitted
reviews and zero threads. Ruleset `25910947` required the three platform
checks, zero approvals and resolved threads; no bypass was used.

Two fresh project pre-roll runs on the local 1.04 image used the probe binary
SHA-256 `e33aab0ca57ebfb40eeaaec5a20f7c8d585d3f68f92f3196908e604d51d9e586`,
the `lcd-meg-vop3-idle-panel-experiment-16mhz` profile, eight explicit zero ADC
values, and no MIDI before cycle 100,000,000. Runs at 4,096- and 1,000,000-cycle
slices both completed 100,000,000 cycles, stopped without CPU failure or a
fault, and retained identical TSTR and IRQ observations with zero drops. The
first TSTR write was byte `FF` at cycle 11,925,102 (`CCR=29`). The first timer
request was vector 40 at 95,318,896; it was accepted at 95,318,910, entering
`0x0015B8` with raw CCR `C0`. There were 260 request/acceptance events, no
observer drops, and no SCI0 receive reads. Report SHA-256 values:
`93eb462c5ea9d06edce86e7c2cded716cabbd0ff5f44a977f60d4c32f9bfab87`
(4,096-cycle slices) and
`a4e9f6a9c389027718202c8d4a20bb559f44f3f5623ddde749ae96f0f18cc3bb`
(1,000,000-cycle slices).

A fresh six-second run of the pinned MAME research build used executable
SHA-256 `2b0eeeaa5d7bddae1d510146c068913c03eef78358176a2cdbc14290c81b7f8e`
and the local timing-observer driver SHA-256
`342e47a47705b7369cfbcf8dd137cf6fa6eae067fa5a65dcc900ee70b2dcf3e4`. The
unchanged ROM was SHA-256
`4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe`; MAME
ran with NVRAM saving disabled and no MIDI event occurs before the documented
10-second file-playback start. The MAME trace hash is
`04a06f9f8f96f4fb846950b66290f7898fafd42fe600bd2c48ba2c17fed8be28`; it had
zero IRQ-observer drops. It recorded TSTR `FF` at 494,269,750 ns (7,908,316
cycles at 16 MHz, `PC=0x000B5E`, `CCR=29`), then its first request, vector 28,
at 4,067,982,000 ns (65,087,712 cycles). The CPU accepted vector 28 at
4,067,983,000 ns (65,087,728 cycles), entering `0x0015B8` with CCR `C4`.
MAME's SCI0 SCR remained zero and it recorded no SCI0 RDR reads.

These are not a matched firmware comparison. The project used an explicit
experimental VOP3 contract and modeled an all-released panel as `FF`; this MAME
capture used the passive DSP profile, and the pinned driver's empty input-port
map leaves the observed `0x680000` read at its unmapped default `00`. The
different TSTR/IRQ values and times therefore do not establish a firmware
defect. The 100-million-cycle project runs also do not include the scheduled
MIDI bytes because those begin at cycle 160,000,000. A separate 176-million
project run that tried to include the full note exceeded the 512-entry IRQ
observer by 7,726 records and is excluded from IRQ comparison. These runs did
not modify the repository copy of the ROM, MAME source or firmware.

Two additional native runs reached the complete ordered MIDI schedule at
176,000,000 cycles, using the same two slice sizes but without the IRQ
observer. Both consumed all 30 scheduled line events, reported the same panel
counts, TSTR writes and SCI0 transmit-register writes, had zero drops in the
bounded TSTR/SCI observers, and recorded no SCI0 receive-register reads. The
input schedule was `90 3C 64` at cycles 160,000,256, 160,005,376 and
160,010,496. Their report SHA-256 values are
`8a581f9c04455cb10f8008d404a42e62a822496c5177d2397bcba9381d6f2162`
(4,096-cycle slices) and
`45b46bf8bfc8bba14c0710f761103fbb64db8cb8ae80315c2e72b1cd088d227d`
(1,000,000-cycle slices). This confirms deterministic scheduled input and
the observed native continuation across slice sizes; because no IRQ observer
was enabled and the MAME board profiles still differ, it does not establish a
matched interrupt comparison or firmware receive acceptance.

Next: configure equivalent all-released panel readback and the same VOP3
readback policy on both instruments, then compare the matched pre-roll and
10-second ordered MIDI input. If needed, add an opt-in bounded IRQ observer so
the capture can retain zero drops at both slice sizes. Stop at the first
reproducible difference; do not infer acceptance or correct behavior from
these profile-mismatched captures. No hardware, audio, REAPER or full-boot
acceptance is claimed.

## Ordered multi-byte MIDI input merged — 2026-12-18 (#482)

PR #482 merged from head `464c60d4ef581d2b05209ae4112b21c9595019d0` at main
commit `b9f4b213f76434bd2f15011502e2ca8e5251f2bc` on 2026-12-18T04:01:44Z.
The local probe accepts multiple `--midi-byte=CYCLE:BYTE` options and reports
the ordered schedule. Frames must be ordered, non-overlapping ten-bit serial
frames and fit within the requested cycle budget.

ROM-free synthetic coverage schedules Note On bytes `90 3C 64` at cycles
1024, 6144 and 11264. It checks the schedule manifest, all 30 serial line
levels, overlap/order rejection and end-of-budget rejection. The local build
completed and CTest passed 140/140. These checks validate only the bounded
input interface; they do not establish firmware readback, accepted MIDI,
hardware behavior or sound.

Exact PR-head checks: ROM-free CI run `50217423884`, initial-decode MSan run
`50217423647`, and ROM-free MAME research build run `50217423900`; all passed
on `464c60d4ef581d2b05209ae4112b21c9595019d0`. Exact-main checks: ROM-free CI
run `50221541498`, initial-decode MSan run `50221541515`, and ROM-free MAME
research build run `50221541504`; all passed on
`b9f4b213f76434bd2f15011502e2ca8e5251f2bc`. The local build completed and
CTest passed 140/140. Synthetic coverage schedules Note On bytes `90 3C 64` at
cycles 1024, 6144 and 11264; it checks the schedule manifest, all 30 serial
line levels, overlap/order rejection and end-of-budget rejection. This only
validates stimulus scheduling, not firmware readback, accepted MIDI, hardware
behavior or sound.

The Codex PR review failed to complete. Its PR comment explicitly reports the
account's code-review usage limit; the GitHub review API has no submitted
reviews and no review threads. The active ruleset requires the three platform
checks, zero approvals and resolved review threads. The PR was merged without
a ruleset bypass. This review limitation is evidence, not a clean review.

Next: compare the identical bounded three-byte schedule on the local probe
and pinned MAME, stopping at the first reproducible SCI/MMIO or CPU
continuation difference. At `0xFFFF60`, record the timer IRQ request, accepted
CPU vector, handler and continuation; then align ADC and SCI initialization.
Use the unchanged firmware image, record executable hashes and clock/reset
assumptions, and require a repeatable result with two slice sizes and zero
observation drops. If the MAME build cannot express the same stimulus, stop at
that harness limitation. No REAPER or hardware acceptance is claimed.

## Opt-in native VOP3 sample clock — merged PR #480

PR #480 merged at `3a59ad24d6c80a31a5f2c278db97027cd0b7ba61` from head
`952fbfae19f376bc897af6c4a7f529cf7bab36d9`. The PR's Ubuntu, macOS and Windows
checks, initial-decode MSan and MAME research build passed. On main, the three
required platform checks and initial-decode MSan passed. The additional MAME
research workflow was cancelled before any job step and reported no cause; it
is not required by the active ruleset, and no retry was started.

Focused validation on the PR build: `yamanix_an1x_boot_probe` and
`yamanix_an1x_vop3_research` passed (2/2). The CLI fixture verifies the first
48 kHz edge at cycle 333, 48 kHz sample totals at the bounded endpoint, slice
invariance for three slice sizes, explicit profile labeling, and rejection of
duplicate or inapplicable clock options. This is test coverage for the local
model, not validation against hardware.

Codex review could not run because the account reached its code review usage
limit. GitHub recorded no review submission and no review thread. The active
main ruleset requires zero approvals and resolved review threads; no ruleset
bypass was used.

No matched clocked MAME VOP3 readback comparison or nonzero audio result is
recorded here. Next, run the same bounded input in both models with their
assumed sample clocks enabled from reset, then compare the first differing
transaction and CPU continuation. The earlier unclocked MAME value at
`0x440044` remains a reference point only. The rejected local invocation in
`work/clocked-align/903c64-1000000.json` was an invalid option combination,
not evidence about VOP3 behavior.

## Clocked velocity comparison

PR #478 merged as `ec786c5`. PR and main passed platform checks
and MSan. Codex completed review without findings on the final head.

Candidate based on #478. Repeat the three normal-boot inputs and both
slice sizes with default tables and the #453 read-only chip 0 preload.
Start the local 48 kHz clock at cycle 94,000,000 to include 3,000
passes before injection. As in the T7 experiment, advance before
VOP3 writes and at slice ends. Reads do not independently advance time.

All twelve runs reach cycle 112,000,000. Each chip executes 54,000
passes per run. All 16 serial slots on both chips are zero on every
pass, including with the preload. This result is limited to this
native clock profile. The earlier T7 service experiment used a
different startup path.

Compare against the saved #478 pinned MAME bus traces with the
firmware contract and no sample clock. Idle and zero velocity match
all 13,480 and 13,140 accesses respectively. For velocity 100 the
first 33 accesses match. At cycle 95,044,478 the word read at
0x440044 returns 0xFF01 locally and zero in the reference. Both
table settings and slice sizes reproduce it. In total two reads
and three writes differ among 13,491 accesses. The selected CPU
dispatch records still match. They do not cover every instruction.

Next align sample advancement before reads and writes in both
harnesses and check register 0x22 selection, clock phase and
readback at that first difference. The unclocked reference cannot
decide which value is hardware-correct. REAPER sound remains open.

## Velocity branch and first VOP3 accesses

PR #477 merged as `d250382`. PR and main passed platform checks
and MSan. Codex completed review without findings on the final head.

Candidate based on #477. Keep its serial framing and native slices.
Compare idle, 90 3C 00 and 90 3C 64. Extend the byte watch at
0x23FB0A–0x23FB0F to 112 million cycles. From cycle 95000000
compare every CPU access in the 256-byte windows at 0x440000 and
0x480000 by cycle, direction, address, data and mask. Both slices
match the pinned MAME harness for all three profiles, including
the earlier dispatch, register, RAM, SCI and IRQ comparisons.

Both messages read velocity from 0x23FB0C at 95018280. At 95018364
BEQ at 0x059854 (MAME h8.lst) sees CCR 0x25 for zero and 0x21
for 100. Four cycles later zero reaches 0x05985E and 100 reaches
0x059856. Idle never accesses the six watched bytes in the window.

| Input | First write to 0x440000 | Value | Total port accesses |
| --- | ---: | ---: | ---: |
| Idle | 95052632 | 3 | 13480 |
| Zero velocity | 95052928 | 3 | 13140 |
| Velocity 100 | 95023816 | 6 | 13491 |

Velocity 100 alone produces 51 transactions before 95052632,
including a write of 0x00FF to 0x440056 at 95023840. This is a
velocity-dependent bus response. The register-only research sink
does not advance samples, so zero sample passes cannot establish
silence. Next adapt the clocked T7 serial probe to these same inputs
and check both chips for nonzero output, timing and slice invariance.
Keep clocked results separate from the bus reference. No external
MIDI, hardware or REAPER audio acceptance.

## Ordered SCI1 input and Note On bytes

PR #476 merged as `92a95dc`. PR and main passed platform checks
and MSan. Codex completed review without findings on the final head.

Candidate based on #476. Keep its native binary, windows and slices.
Send three SCI1 frames starting at cycle 95,000,000 with 512 cycles
per bit, one start bit, eight data bits LSB first and one stop bit.
The local MAME driver selects a separate byte for each frame.
All six native runs match the corresponding pinned MAME dispatches,
five-register samples, RAM byte accesses and SCI writes. Accepted
vectors match with the previously measured two-cycle callback offset.

Both A5 A6 A7 and A7 A6 A5 retain their order at R2L (0x1750),
buffer slots 0x234ECC–0x234ECE on write and read, and R1L (0x05A080).
The same holds for 90 3C 64, a channel 1 Note On for note 60 at
velocity 100. For this input CCR at 0x1752 is E9, C1, E1. Execution
resumes at 0x057D4A at cycles 95008800, 95015094 and 95017438.

Only the Note On probe among these three reaches the following
copy in the RAM window ending at 95,018,000. The firmware reads
90, 3C, 64 from 0x23FAEF–0x23FAF1 at 95017746, 95017760 and
95017774 and writes them eight cycles later to 0x23FB0A–0x23FB0C.
It writes 0x0002 at 0x23FB0E at 95017790. The three destination
bytes have no further accesses before the window closes.

By 112 million cycles native VOP3 write counts are 22207/11118
for Note On and 22149/11102 for either ordering control. These
aggregate differences cannot identify a voice. Both sample pass
counts remain zero. Next compare 90 3C 64 against 90 3C 00 and
idle, following the copy into its consumer and the first differing
VOP3 transactions. Internal SCI1 injection alone establishes neither
external MIDI support nor REAPER sound or hardware acceptance.

## A5 buffer to caller

PR #475 merged as `7dbea55`. PR and main passed platform checks
and MSan. Codex completed review without findings on the final head.

Candidate based on #475. Repeat the same profiles and slice sizes.
From 95,004,890 through 95,018,000 inclusive compare R0, R1, R2,
R5 and R6 at dispatch and each accessed byte in 0x200000–0x23FFFF
by cycle, direction, address and value. Both slices match pinned
MAME exactly, including the previous flag and continuation checks.

At 0x1750 R2L directly reads A5 or F8 on all three respective passes.
The A5 path enters 0x38EC with A5 in R1L on the first pass. Extending
the earlier 0x00FA20 observation gives the following matched timeline.

| Slot | A5 written | A5 read | Entry at 0x05A080 |
| --- | ---: | ---: | ---: |
| 0x234ECC | 95005160 | 95007634 | 95007914 |
| 0x234ECD | 95010674 | 95013916 | 95014196 |
| 0x234ECE | 95015394 | 95016238 | 95016518 |

Relative to each slot read, 0x22E227 receives A5 at +4 and returns
it at +74. At +280 the callee sees R1=0x00A5, R5=0xFFA5 and
R0=R6=2. At +422 and +426 the firmware writes then reads A5 at
0x23FB00. Neither control nor F8 touches these five addresses in
the window. Repeated identical bytes cannot prove ordering by
value alone. Next use distinguishable bytes under matched serial
timing to test order and identify which downstream writes persist.
This internal SCI1 experiment establishes no MIDI or audio acceptance.

## Vector 57 input decision

PR #474 merged as `6802553`. The initial Codex review failed without
a reported cause. A requested retry completed without findings on the
same head. PR and main passed the platform checks and MSan.

Candidate based on #474. Add all dispatches from 95,004,890 through
95,018,000 inclusive to the prior filter. Both native slices match
pinned MAME for PC, opcode, CCR, R0 and cycle in all three profiles.
The prior RAM, SCI and interrupt assertions still pass.

Both injected profiles first enter 0x16CA at 95,004,918. The first
control-flow split follows CMP.B #0xF8,R2L at 0x1750. The instruction
decode uses MAME h8.lst and h8.h. R2L itself was not sampled. On all
three entries per input the comparison starts at entry +158 cycles
with CCR 0xC4 and R0 0x004E. BNE at 0x1752 follows two cycles later.

| Input | CCR at BNE | PC at entry +166 | Subsequent dispatch |
| --- | --- | --- | --- |
| A5 | 0xE9 | 0x1762 | 0x38EC at +188 |
| F8 | 0xC4 | 0x1756 | 0x5072 at +184 |

Only A5 reaches BSR at 0x057D46 in this window. Each of the three
calls enters 0x05A080 after 10 cycles and resumes at 0x057D4A after
896 cycles measured from BSR. The first call follows intervening
RTE instructions. The branch alone does not establish how the data
reaches this caller. Next compare writes from the 0x38EC path with
reads around 0x057AA2–0x057AEE and sample R2L directly. Preserve
the F8 and idle controls. No MIDI, hardware or sound acceptance.

## Interrupts inside serial loop gaps

PR #473 merged as `6188e06`. PR and main passed platform checks and
MSan. Codex completed review without findings on the final head.

Candidate based on #473. Keep its three inputs and both slice sizes.
Add the inclusive cycle windows in the ledger to the previous PC filter.
The expanded traces match pinned MAME by cycle, PC, opcode, CCR and R0.
From 95,000,000 through 112,000,000 the accepted vector, handler and
CCR sequences agree. The raw MAME acceptance callback consistently
reports two cycles later than the native callback. Retain that difference.
In each gap the first handler instruction dispatches at the same cycle
on both machines, four cycles after the native callback.

| Input | Native acceptance | Vector | Handler PC | RTE at 0x07E0 |
| --- | ---: | ---: | --- | ---: |
| Control | 104712804 | 28 | 0x133E | 104714996 |
| A5 | 106042692 | 40 | 0x15B8 | 106043564 |
| A5 | 106043584 | 28 | 0x133E | 106044566 |
| F8 | 99322690 | 40 | 0x15B8 | 99323562 |

CCR is 0xC4 at each listed entry and RTE. Ten cycles after the last
RTE, CCR is 0x04. Control resumes at 0xF15E at 104715006. A5 and F8
resume at 0xF148 at 106044576 and 99323572 respectively. These
interrupts account for the gaps without changing the branch outcome.

Under the original #473 filter, A5 adds three visits to each of 54 PCs.
After cycle 95,000,000 only A5 visits 0x05A080–0x05A1C8. The three
sequences start at 95007914, 95014196 and 95016518. Their PC order
and relative timing match, with RTS at +666 cycles. Both A5 and F8
accept vector 57 three times. Next compare the path from the first
0x16CA entry to the A5 call and the corresponding F8 decision.
The routine also runs before injection. Its MIDI role is unproven.
No hardware or playable-note acceptance.

## Later flag writers and branch timing

PR #472 merged as `1f14837`. Codex completed review without findings.
The PR passed after a hosted macOS runner capacity cancellation and
targeted retry. Main passed all three platforms and MSan.

Candidate based on #472. Repeat its inputs and native slices. Watch
0x058000–0x062FFF plus 0x00F148, 0x00F15E and 0x017A14 through
112,000,000 cycles. PC, opcode, CCR, R0 and cycle match pinned MAME
for 43,825 / 43,987 / 43,825 dispatches (control / A5 / F8).
All runs visit 587 distinct watched PCs. None are in 0x05D000–0x05EFFF.
Neither proposed writer nor its nearby conditions execute. SCI writes
and all 500 accesses to 0x23F7B8 still match #472.

Correction to #472. MAME h8.lst MOV.B abs32 store uses h8.h r8_r.
Register index 6 selects R6H, not R6L. The static path at 0x05E244
loads 1 into R6H before three calls and the store at 0x05E260.
Preservation across those calls is unproven. At 0x05DE7E a word
comparison against 5 precedes BNE at 0x05DE82. Inequality skips
the immediate 1 and store at 0x05DE86.

All 499 reads per run pair with BEQ (Z set) and continuation at
0x00F15E with unchanged CCR. Normally the branch dispatch coincides
with the read and continuation follows four cycles later. Exceptions
are identical across engines and slice sizes (one-based passes).

| Input | Pass | Read cycle | Cycles to branch | Branch to continuation |
| --- | ---: | ---: | ---: | ---: |
| Control | 340 | 104712790 | 0 | 2216 |
| A5 | 369 | 106042682 | 1894 | 4 |
| F8 | 222 | 99322680 | 892 | 4 |

Next compare accepted vectors and returns inside these intervals
and isolate the extra 162 A5 dispatches by PC before attributing
any delay to serial input. No MIDI, hardware or sound acceptance.

## Serial loop flag provenance

PR #471 merged as `4e91163`. Codex reported no findings on the final head.
PR and main passed platform checks and MSan. On main GitHub reported
no hosted runner acquired for macOS. Attempt 2 passed.

Candidate based on #471. Repeat its three profiles and two native slice
sizes through 112,000,000 cycles. Compare dispatch PC, opcode, CCR and R0
at cycles 304,840–304,980 inclusive and at the four PCs listed in the
ledger throughout. All 538 records per run agree with pinned MAME.

The zero at 0x23F7B8 is the high byte of a word store in a copy loop.
MOV.W at 0x09AE0A starts at 304,906. The byte tap fires at 304,910,
when execution reaches 0x09AE0C with CCR 0xC4. The comparison at
304,912 leaves CCR 0xC0 for the branch at 304,914. The next load
at 0x09AE08 starts at 304,918. Both engines record this one write
and 499 zero reads, the first at 88,576,602. All 499 BEQ dispatches
at 0x00F148 have Z set. Neither the call, its fallthrough at 0x00F14E,
nor the callee entry executes. Serial writes still match (548/551/551).
SCI0 SCR receives only zero at cycle 366.

Static decode using MAME src/devices/cpu/h8/h8.lst shows a wrapper
at 0x017A14 saving ER0–ER6, calling 0x0118D6, 0x0110F4, 0x010F22
and 0x010FE8, then writing 1 to 0x2367AC if all return. An aligned
scan finds 16 possible absolute calls including 0x00F14A. These
are patterns, not established callers. Next trace candidate byte
stores at 0x05DE86 (possible constant 1) and 0x05E260 (R6L)
and their upstream conditions before attributing any MIDI role.
Keep the flag untouched. No hardware or playable-note acceptance.

## Startup return and serial loop

PR #470 merged as `7783a33`. The final head and main passed platform
checks and MSan. Codex completed review without findings.

Candidate on #470. Repeat the three profiles and both slice sizes.
From cycle 88,441,598 through 88,999,999 watch dispatches between
0x00F120 and 0x00F7DA inclusive. Continue watching 0x00F128,
0x00F12C and 0x00F134 through 112,000,000. All 1,184 selected
dispatches per run match pinned MAME by PC, opcode, raw CCR, R0
and cycle. The three extended sites occur 1, 499 and 499 times.

The return at 0x00F7D8 reaches 0x00F128 at 88,575,970. Two jumps
lead through 0x00F736 to 0x00F12C. Reading zero at 0x22B6E8
leaves CCR 0x24 at 0x00F132. The branch falls through to BSET
bit 4 at 0x00F134. It writes 0x70 to SCI1 SCR at 88,576,002.
This repeats an existing enable. SCI0 SCR still receives only zero.

On the first pass 0x23F7B8 reads zero at 88,576,602. BEQ at
0x00F148 has CCR 0x04 and skips the call at 0x00F14A to 0x017A14.
The next two checks read 01 at 0x23C950 and 0x2367AB and reach
the calls at 0x00F170 and 0x00F18E. The first flag clears at
88,577,340. Both engines match all 43 accesses to the four watched
bytes in the early window through 89,000,000 and all serial writes
through the full bound (548 control, 551 A5, 551 F8).

The longer MAME tap alone records one zero write to 0x23F7B8 at
304,910 and 499 zero reads per profile. Next cross-check that
writer and classify the skipped routine. Its relationship to
MIDI remains unknown. No hardware or playable-note acceptance.

## Serial initialization store targets

PR #469 merged as `bd9ef7b`. Platform checks and MSan passed on
the final head and main. Codex completed review without findings.

Candidate on #469. Reuse the three startup profiles and both slice
sizes. Compare cycles 0–599 and 88,439,000–88,444,000. Both windows
precede the SCI1 stimuli. Per run, 1,654 dispatches match pinned MAME
in PC, opcode, CCR, cycle and the sampled ER register. All 73 byte
writes in 0x230000–0x23FFFF match by lane, value and cycle.

For the H8 MOV.B indirect, predecrement and displacement forms in
the pinned h8.lst, reconstruct the address from the dispatch register
and signed offset, masking to 24 bits. Match it to a native write
through the next dispatch and independently decode MAME byte lanes.
All 56 observed indirect stores land between 0x2301D1 and 0x23FF75.

The SCI0 reset instruction at 0x000AD2 writes 00 to 0xFFFFB2 at
cycle 366. At 88,441,598 the call at 0x00F124 enters 0x00F7B4.
At 88,441,630 the direct store at 0x00F7C6 has CCR 00. It writes
70 hex to SCI1 SCR at 0xFFFFBA at 88,441,634. Execution continues
at 0x00F7C8 and reaches 0x004E80 ten cycles later.

Across the full 112,000,000-cycle comparison the ordered SCI
writes match in address, value and cycle (548 without input,
551 each for A5 and F8). SCI0 SCR receives only the reset write.
The two windows cannot exclude indirect writes in other routines
or boot modes. Next trace the caller's continuation and setup
branches. MIDI readiness and hardware acceptance remain open.

## SCI0 short store candidate at 0x0183C0

PR #468 merged as `48749b0`. Platform checks and MSan passed on
the final head and main. Codex completed review without findings.

Candidate on #468. A read-only aligned scan of the first 0x80000
bytes of the local 1.04 swap16 view found nine words matching
the H8 short byte store encoding for 0xFFFFB2. This scan has an
explicit range and does not assume each word starts an instruction.
Pinned MAME h8.lst defines 5C00 as BSR rel16. At 0x0183BE the
following word at 0x0183C0 supplies the displacement to 0x01BF74.

With no input, A5 and F8, the two native slice sizes and instrumented
MAME agree on all five watched dispatches per run. Of the nine
candidate addresses only the reset writer at 0x000AD2 ran. Both
engines recorded only a zero SCR write. The branch at 0x0183B2
and continuation at 0x0183C2 each ran twice before the stimulus.

A second no-input comparison matched 181 dispatches by PC, opcode,
raw CCR and cycle without drops. Caller 0x01BE18 reached 0x0183A0.
The read instruction at 0x0183AA targets 0x236994. Masking bit 0
left Z set (CCR 04), so BNE at 88,934,562 fell through to the call
at 0x0183B6. Execution reached 0x01BF0E, returned to 0x0183BA
and branched to 0x0183C2 at 88,934,674. The other call is decoded
only. No alternate entry or indirect writer is ruled out.

Next compare effective addresses and values of indirect stores
during serial initialization. MIDI readiness remains open.

## Interrupt eligibility before FE

PR #467 merged as `21eb3bc`. Platform checks and MSan passed on
the final head and main. Codex completed review without findings.

Candidate using #467 inputs and time limits. Both native slice sizes
match the instrumented MAME reference on every ITU0 TIER byte write
at 0xFFFF66 from 95,000,000 through 96,867,376. Decode the upper
byte separately from TSR on the lower lane. Only F8 sets overflow
enable (bit 2), first observed at 95,005,164 with value 0xFE.

| Input | Writes | Last cycle | TIER | Pending low word after vector 30 | ICR filter |
| --- | ---: | ---: | --- | --- | ---: |
| None | 88 | 96,850,920 | FA | 40000000 | 2 |
| A5 | 86 | 96,852,862 | FA | 40000000 | 0 |
| F8 | 92 | 96,847,616 | FE | 44000000 | 2 |

At the common deadline 96,867,376, both controllers agree on the
pending bits after latching and the IPR filter is −1. Align native
request records to the last 26/30 requests before the first post-input
FE write. The full run continues beyond the IRQ capture window.

A5 has CCR 00 at the request callback and accepts vector 30 first.
Without input, CCR C0 masks the request until the return at PC 0x0007E0
on 96,867,752. F8 has CCR C4 and latches 26 before 30. The same
return runs at 96,867,884 and again at 96,868,254, with vector 26
serviced between them. The vector 30 entry times repeat #467.
PC, opcode, raw CCR and cycle match for 182/137/177 dispatches
respectively from 96,867,330 through 96,868,310 with no drops.

This explains the local service order. It does not establish a direct
ITU2 cause or MIDI readiness. Next trace the firmware gate for SCI0
receive enable. Full hardware timing remains open.

## Vector 30 and the next FE write

PR #466 merged as `b8b8b77`. Platform checks and MSan passed on
the final head and main. Codex completed review without findings.

Candidate using the #466 inputs, clock and 112,000,000-cycle native
budget. Both slice sizes and the instrumented pinned MAME agree on
the ITU1 deadline at 96,867,376. For vector 30 at handler 0x0014AC,
the native timestamp is the final vector read. The MAME acceptance
callback follows two cycles later, as in #465.

| Input | Native vector read | MAME acceptance | SCI1 FE write |
| --- | ---: | ---: | ---: |
| None | 96,867,772 | 96,867,774 | 96,868,282 |
| A5 | 96,867,390 | 96,867,392 | 96,867,900 |
| F8 | 96,868,274 | 96,868,276 | 96,868,784 |

Only F8 has a concurrent vector 26 request here. Its handler at
0x0012AE precedes vector 30. Both traces read 03 at 0x234A78 on
96,867,948 and write 04 ten cycles later. This ordering alone
does not establish that the byte controls FE transmission.

Relative to each FE write, both engines read 07 at 0x234A63
at −260 cycles and 00 at 0x234940 at −242. Vector 58 reaches
0x00186A with CCR 0xE9. The FE write follows the vector 30
callback by 508 cycles in every case. Each window from −294 to
+46 matches across engines for 54 dispatches by PC, opcode, CCR
and cycle. Native dispatch, IRQ and SCI write captures dropped
no events. Both engines recorded only a zero write to SCI0 SCR.

The timing spread is already present at vector 30 acceptance.
Next compare pending requests, CPU masking and ITU0 setup before
this boundary. No MIDI readiness or hardware timing claim.

## ITU2 deadlines and CPU time

PR #465 merged as `800f0f5`. Platform checks and MSan passed on
the final head and main. Codex completed review without findings.

Candidate on #465. Repeat the same three profiles with the same native
binary at both slice sizes. In the pinned MAME build, log m_event_time,
current_time and m_cpu->total_cycles() before update_counter in
h8_timer16_channel_device::internal_update, filtered to the prior
window. Select timer16:2. The deadline and update argument agree
with the native request cycle at all 17 per-profile event times.
All 29 ordered requests match by vector and deadline, including pairs.
The CPU clock reproduces the previous callback timestamps exactly.
MAME register writes and IRQ records and native IRQ records repeat #465.

Without input, both CPUs dispatch 0x5235 at PC 0x001E12 on cycle
96,344,948 and 0x0AD0 at PC 0x001E14 on 96,344,970 with CCR 0xA1.
The timer was due at 96,344,952. Reading the CPU clock inside the
callback therefore adds 18 cycles to the reported timestamp.
The later control and F8 offsets of two cycles have the same explanation.

Across cycles 96,344,880–96,345,180 both slice sizes match MAME
by PC, opcode, raw CCR and cycle for 51 control, 53 A5 and 50 F8
dispatches. Native capture dropped none. This window targets only
the first control discrepancy. Leave scheduling unchanged. Next
trace the path from ITU2 to the next FE decision. SCI0 readiness
and hardware timing remain open.

## ITU2 writes and interrupt observations

PR #464 merged as `0ed7022`. Codex reported no findings on the final
head. Platform checks and MSan passed on that head and main.

Candidate measurement on #464. Repeat normal startup with three A5
or three F8 bytes from cycle 95,000,000 on SCI1, or no input. Observe
95,295,000 through 97,000,000 inclusive. The native IRQ buffer filled
before this interval in the unrestricted trial. Filtering before storage
gave zero drops at both slice sizes. The local MAME driver logged
write taps at 0xFFFF7A–7F and IRQ callbacks for vectors 32–34 using
total_cycles(). Decode byte lanes from the 16-bit masks.

All writes match by address, width, value and cycle (A5 8, F8 25,
control 8). F8 writes 0x00AA to GRA at 95,296,612 and 0xFB to TIER
at 95,296,620. Both report vector 32 requested at 95,297,744.
Native records the last vector read at 95,305,782 and MAME records
acceptance at 95,305,784. Both identify handler 0x003CCE with raw
CCR 0xE1. Both write 0xFE to TSR at 95,305,920 and 0x0155 to GRA
at 95,306,006.

All observed IRQ sequences, accepted PCs and CCRs agree. Acceptance
timestamps are consistently two cycles later at the MAME hook.
Request times differ for paired vectors 32 and 33. Native/MAME first
differ at 96,344,952/96,344,970 without input and 96,350,424/96,350,426
with F8. A5 request times agree. Next capture the scheduled compare
time separately from the CPU callback and compare adjacent dispatches
at the control mismatch before changing timing. No conclusion yet
about FE causality, MIDI readiness or hardware timing.

## Matched A5 and F8 RAM consumers

Four native runs and two pinned MAME runs reused the #463 binaries
and inputs. Both 4,096- and 1,000,000-cycle native slices agreed with
MAME by PC, opcode, raw CCR and cycle across 25 A5 dispatches and
29 F8 dispatches. The dispatch and SCI captures had zero drops, and
the native RAM traces reproduced #463 through the same cycle limit.

A5's consumer loads the 0x23C960 count at PC 0x00FA0C and reads the
indexed buffer at PC 0x00FA20. The first byte read completed as A5
at 0x234ECC on cycle 95,007,634. The path returned to PC 0x057AE2
at cycle 95,007,696 before branching onward.

F8's later consumer at PC 0x004408 reads 0x00AB from 0x234A74
at cycle 95,296,604. It adds that word to R1 and reaches the
decoded word store to 0xFFFF7E (ITU2 GRA) at PC 0x004410,
followed by a decoded bit set on ITU2 TIER at PC 0x004414.
The target addresses here come from instruction decode and the
pinned H83002 register map. Next, measure the compare write and
interrupt timing at the bus and CPU boundaries. The probe has
yet to isolate any effect on the next FE or on SCI0 enable.

## Matched A5 and F8 RAM accesses

PR #463 merged as `20e867c`. Platform CI and MSan passed on the final
head and main. Codex review reported no findings on the final head.

Both native slice sizes and the instrumented MAME build pinned at
`706dbb73281320c54d7c2f16262c1c3786f2be01` repeated the #461
stimuli and no-input control. The local observers compared byte lanes
at 0x234ECC–0x234F0B, 0x234A74–0x234A78 and 0x23C960–0x23C961
from cycle 95,005,042 through 97,000,000. Address, byte value,
direction and cycle matched across 0 control, 30 A5 and 48 F8 lane
events.

A5 wrote the three bytes to 0x234ECC–0x234ECE, advancing the word at
0x23C960 through 1, 2 and 3. The first byte was written at cycle
95,005,160 and read back at 95,007,634. F8 first wrote zero to
0x234A78, then 0x72B4 to 0x234A76 and 0x1CAD to 0x234A74.
The second F8 handler read back 0x72B4 at cycle 95,010,292.
The later continuation read 0x00AB from 0x234A74 at cycle 95,296,604.

All native runs reached cycle 112,000,000 with the three SCI0 setup
writes and zero SCI0 receive reads. The corresponding MAME dispatch
windows and SCI traces had zero dropped entries. Next, identify the
consumer instructions for the A5 buffer and F8 state and test the
connection to FE timing. This profile leaves MIDI acceptance open.

## Matched A5 and F8 receive-handler branches

PR #462 merged as `ce8df70`. Platform CI and MSan passed on the final
head and main. Codex review reported no findings on the final head.

Fresh six-second captures reused the #461 executables and
stimuli, with a dispatch window at cycles 95,005,042–95,005,400.
Pinned MAME and both native slice sizes agreed on all 71 A5
and 59 F8 dispatches in PC, opcode, raw CCR and cycle, with
zero drops. Native runs reached cycle 96,000,000.

Both inputs dispatch the CMP at 0x001750 at cycle 95,005,076.
At the BEQ at 0x001752 two cycles later, A5 has raw CCR 0xE9
and branches to 0x001762. F8 has raw CCR 0xC4 and falls
through to 0x001756. Both continuations first dispatch at
cycle 95,005,084. The differing Z flag agrees with the
immediate comparison against 0xF8 in the local image.

The A5 path dispatches stores at 0x00390E and 0x003922.
Their decoded destinations are 0x234ECC plus an ER2 index
and 0x23C960. The F8 path dispatches stores at 0x005140,
0x005152 and 0x00516E, with decoded destinations 0x234A78,
0x234A76 and 0x234A74. These addresses come from instruction
decode. Next, measure data, effective addresses and cycles
at these sites and trace which state is consumed before
the next FE. Both native runs for each stimulus retained the
three reset SCI0 writes and zero SCI0 receive reads.

## Matched SCI1 input after normal-boot FE

PR #461 merged as `37862e6`. Platform CI and MSan passed on the final
head and main. Main macOS passed on attempt two after an annotated
runner-capacity cancellation. Codex review reported no findings
on the final head.

Three control settings used AN3 zero and the normal-boot
idle-panel profile. The native probe repeated each at slices of
4,096 and 1,000,000 cycles. The stimulus cases reused the #430
synthetic A5 and F8 triplets, each starting at cycle 95,000,000
with 512 cycles per bit. A third case supplied no input. All
native runs reached cycle 112,000,000 and MAME ran seven nominal
seconds.

Both models dispatched the SCI1 RXI handler at cycle 95,004,918
with CCR 0xC0 for each stimulus. The three reads at 0xFFFFBD
matched by byte and cycle. A5 reads occurred at 95,005,010,
95,010,524 and 95,015,244. F8 reads occurred at 95,005,010,
95,010,128 and 95,015,594. The no-input run had zero RDR reads.
The 95,004,900–95,005,050 dispatch windows agreed in PC, opcode,
CCR and cycle, with 42 control dispatches and 16 per stimulus.
All captured windows had zero drops.

The next FE write at 0xFFFFBB shifted from cycle 96,868,282 in the
control to 96,867,900 for A5 and 96,868,784 for F8. Every TDR write
matched the corresponding MAME run. SCI0 retained the three
reset writes and zero reads. Next, follow where the receive-handler
continuations first differ and identify their state writes. The
synthetic triplets establish no hardware peer protocol or MIDI note.

## Matched normal-boot SCI1 FE train

PR #460 merged as `184f2b8`. Platform CI and MSan passed on the final
head and main. Codex review reported no findings on the final head.

Four fresh native runs repeated the #459 inputs with a dedicated
byte-write observer for SCI1 TDR (0xFFFFBB). Both slice sizes
(4,096 and 1,000,000) reproduced their corresponding #459 reports
and matched every TDR write by value and cycle against the pinned
MAME captures. Both AN3 settings sent E0 00 20 E0 00 00, then 28 FE
bytes through the 208,000,000-cycle budget. The MAME access traces
had zero drops. SCI0 retained the three reset writes and zero reads.

At AN3 zero, the first and last FE writes occurred at 92,674,076
and 205,919,800 cycles. The 27 intervals were 4,193,690–4,194,914
cycles. At AN3 1023 the endpoints were 92,673,596 and 205,920,102,
with intervals of 4,193,786–4,194,824 cycles. This bounds the
transmit continuation in the no-input startup profile, with no
SCI1 byte other than FE after the two initial triplets.

Use this repeatable train as the no-reply control for a matched
SCI1 input after an FE send. Observe the first RDR read, its
dispatch continuation and the resulting SCR state on SCI0. The
test branch and the normal startup path remain distinct profiles.

## Normal boot SCI0 polling control

PR #459 merged as `a4dc245`. Platform CI and MSan passed on the final
head and main. Codex review reported no findings on the final head.

A read-only aligned opcode scan found four short-form RDR-looking
words below 0x020000 at 0x0142C0, 0x0142E0, 0x01432E and 0x01453E.
These are raw candidates. Neither engine dispatched those PCs in
the bounded runs. The observer also watched the two known SCI0
reset-site PCs and the SCI1 transmit-handler entry.

The no-note boot profile used AN3 values 0 and 1023, changing
only that input. Both native slice sizes (4,096 and 1,000,000)
matched the pinned MAME watched dispatches in PC, opcode,
raw CCR and cycle: 67 at AN3 zero and 65 at AN3 high. The reset
writer at 0x000AD2 ran once and 0x000C56 did not run. The two
profiles reached the 208,000,000-cycle budget. Native peripheral
time ended at 208,000,000 or 208,000,002 respectively.

Across these runs both engines observed the same three SCI0
configuration writes, with zero SCI0 data reads, including SSR
and RDR. The project probe covered CPU byte and word reads in
the SCI0 range and the pinned MAME tap covered bus lanes.
MAME retained 2,742 SCI accesses at AN3 zero and 2,746 at AN3
high, with zero drops. The firmware image stayed local and
unchanged. This bounds polling and effective register access
under these inputs. Next, trace the normal-startup continuation
after the repeated SCI1 FE sends and identify its input or state
dependency. The musical note remains unverified.

## Normal boot SCI vector control

PR #458 merged as `c57468e`. Platform CI and MSan passed on the final
head and main. The PR macOS check passed on attempt two after a
runner-capacity cancellation. Codex review reported no findings
on the final head.

The pinned H83002 source assigns vectors 52–55 to SCI0 and
56–59 to SCI1. A read-only decode of the local 1.04 image
resolves the four SCI0 entries to 0x000DFA, 0x000DFE, 0x000E02
and 0x000E06. Each is a JSR to the same exception routine at
0x0008F8. In contrast, the SCI1 RXI entry at 0x0016CA leads
to a read from SCI1 RDR at 0x0016F4, and the TXI entry is
0x00186A. The SCI1 TEI entry uses the same exception stub pattern.

A bounded 13-second no-note replay watched these vector targets,
the shared routine and the reset SCI0 write at 0x000AD2.
Pinned MAME and both native slice sizes (4,096 and 1,000,000)
matched all 67 watched dispatches in PC, opcode, raw CCR and cycle.
One was the reset writer at cycle 362. The remaining 66 were
SCI1 TXI entries, beginning at cycle 88,528,090. SCI0 retained
the three setup writes and zero RDR reads from #456. All runs
reached the cycle limit and the SCI captures had zero drops.

This identifies the ROM vector destinations and exercises the
observer with an active SCI1 handler. Polling, indirect register
access and other startup profiles remain open. Next, inspect
indirect accesses and test their effective addresses against the
matched SCI0 setup control. The first firmware note remains open.

## Matched normal-boot MIDI input

PR #457 merged as `979f6c4`. Platform CI and MSan passed on the final
head and main. The PR macOS check passed on attempt two after a
runner-capacity cancellation. Codex review reported no findings
on the final head.

The #456 profile was repeated with a channel-1 Note On for middle C
at velocity 100 and with a no-note control. Each model delivered
the same 30 RXD0 bit levels for 0x90 0x3C 0x64, starting at cycle
192,000,000 with 512 cycles per bit. Native captures at slices of
4,096 and 1,000,000 recorded each delivered level at the same cycle
as the instrumented MAME callback. MAME counted 13 transitions in
the stimulus run and zero in the control.

Through cycle 208,000,000, both models repeated the three #456
SCI0 configuration writes with the same addresses, values and
cycles. SCI0 SCR was written with zero at cycle 366 and no later
SCI0 write enabled it. Neither model read SCI0 RDR. The two
MAME runs also had identical 2,742-event SCI access streams with
zero drops. Native reset dispatch captures, final display and the
cycle limit matched their corresponding no-note controls.

The MAME source remains pinned at
`706dbb73281320c54d7c2f16262c1c3786f2be01`, with local diagnostic
instrumentation. This bounds the observed block to receiver
enable in this boot profile. Next, trace indirect SCI0 control
writers and the startup conditions that reach them. The firmware
note and hardware audio acceptance remain open.

## Normal boot SCI0 no-note control

PR #456 merged as `fef6b39`. Platform CI and MSan passed on the final
head and main. Codex review reported no findings on the final PR head.

The native probe and pinned MAME started with unchanged local 1.04
firmware, zero ADC inputs, idle panel, no serial input and no DSP sample
advancement. The native probe used the zero-byte idle-panel control and
the two-cycle timing controls. A preliminary native run with the
0xFF idle panel differed from MAME by the first SCI1 enable and its
unfiltered write trace overflowed. The final native runs filtered the
SCI0 range before capture and recorded byte writes and both lanes of
word writes. The two native slice sizes were 4,096 and 1,000,000.

Through 208,000,000 cycles (13 nominal seconds), SCI0 writes matched in
address, value and cycle. SMR received 0 at cycle 360, SCR received 0 at
366, and BRR received 0x0F at 372. Both native runs matched all 47
dispatches within the reset window previously verified in #445 and
reached the cycle limit. There were zero SCI0 receive-register reads
and zero drops in the final captures. MAME sampled SCR as zero
throughout, including its final sample. This agreement covers the SCI0
boundary and the sampled reset window.

The MAME build uses source pinned at
`706dbb73281320c54d7c2f16262c1c3786f2be01` with local instrumentation
and the firmware-contract profile. Next, replay the same reset-relative
MIDI frames in both engines, confirm physical RXD0 stimulus in the
models and compare against this no-note control. Normal MIDI reception
and hardware audio remain open.

## Matched T7 coefficient state and slot 0

PR #455 merged as `7aed7e4`. Platform CI and MSan passed on the final
head and main. Codex review reported no findings on the final head.

Read-only snapshots immediately before and after each store repeated
the four #454 sink controls at both slice sizes. Chip 0 SELECT was
already 0x001A at cycle 103,240,966 and stayed there in all controls.
Step 0x1A COEF was zero until the store at cycle 103,240,978. It
became 0x0800 only when that second write reached VOP3. Suppressing
the first store therefore leaves the coefficient destination unchanged
in this profile.

The pinned decoder routes the step 0x1A product from cell 1 into
cell 2, which step 0x1E sends to slot 0, as documented in the earlier
[T7 route analysis](#t7-coefficient-state-and-serial-route--2026-11-29).
The fresh snapshots establish the coefficient destination, and the
#454 intervention establishes the observed slot response. All eight
runs reproduced the #454 dispatch, sample and end-cycle captures
exactly apart from the added snapshots. The reference stays pinned
to the #450 MAME firmware trace.

Slot 0 held −0.0859375 from pass 723 through pass 27,000 when the
coefficient write reached VOP3. It held zero over the same interval
when that write was suppressed. This constant diagnostic level leaves
the firmware-driven musical note unverified. Next, return to matched
normal boot and identify the state that enables SCI0 receive, with an
otherwise identical no-note control. Hardware output remains open.

## Isolated T7 VOP3 write

PR #454 merged as `f9a80e2`. Platform CI and MSan passed on the final
head and main. Codex review reported no findings on the final head.

Eight local runs used the correct SCI1 reply and the #453 table preload.
The probe advanced the sample clock and retained bus timing at both
stores. It suppressed their delivery to VOP3 independently and together.
The native probe logged 0x001A at 0x440000 on cycle 103,240,966 and
0x0800 at 0x440016 on cycle 103,240,978, matching pinned MAME #450.
All 33 sampled dispatches matched that reference in cycle, PC, opcode
and raw CCR, with zero drops. All runs continued to cycle 112,000,000.

At both slice sizes, suppressing the 0x440016 write alone or suppressing
both writes reproduced every serial sample of the #453 altered-reply
control. Suppressing only 0x440000 reproduced every correct-reply sample,
as did forwarding both writes. The first changed slot 0 sample on pass
723 was −0.0859375 when the 0x440016 write was forwarded, and zero when it
was suppressed. Slot 8 stayed at −1.375 on that pass. The comparison
covered 27,000 passes on both chips and all 16 slots per pass.

The intervention establishes the cause of the serial change in this
native experimental profile. MAME supplies the firmware reference.
Next, trace the selected VOP3 step to serial slot 0 and explain why
the preceding selector write is redundant here. Normal SCI0 notes
and hardware audio remain open.

## Matched T7 serial slot comparison

PR #453 merged as `795b035`. Platform CI and MSan passed on the final
head and main. The PR macOS check passed on attempt three after two
runner-capacity cancellations. Codex review reported no findings
on the final head.

Eight local native runs repeated #452, changing only the probe's output
capture. Each run compared all 16 slots on both chips for 27,000 passes
through cycle 112,000,000. The 4,096- and 1,000,000-cycle slices gave
identical samples within each control. Both replies stayed silent with
the default table. With the local table preload, all slots matched
through pass 722. Only chip 0 slot 0 differed thereafter, on 26,278
passes through the end of the run. The first difference was −0.0859375
versus 0 in core units on pass 723 (cycle 103,241,000 on the
experimental 48 kHz clock). Slot 8 carried matching table-dependent
output. Chip 1 stayed silent.

All eight dispatch windows matched their corresponding #450 pinned
MAME reference through the sampled range, with 33 correct-reply and
38 altered-reply dispatches and zero drops. The first differing sample
follows the reference writes at cycles 103,240,966 and 103,240,978.
MAME supplies the firmware reference. The serial-slot data come from
the native experimental profile. Next, suppress only the two VOP3
writes at the sink with the correct reply and compare the resulting
samples and continuation. Normal MIDI and hardware audio remain open.

## Local table preload and T7 serial output control

PR #452 merged as `535434d`. Platform CI and MSan passed on the final
head and main. The macOS PR check succeeded on attempt three. Codex
review reported no findings on the final head.

The #451 native clock probe was repeated with the local table ROM
loaded read-only and with the default table state. The preload
filled only chip 0 RAM at the first clock advance, decoding 65,536
little-endian signed words at word / 256 in core units. All eight
runs used the same executable, the same clock interval and both
good and altered replies at slices of 4,096 and 1,000,000.

All runs reached cycle 112,000,000 with 27,000 passes per chip.
The default table remained silent. With the preload, both replies
produced nonzero chip-0 serial output on all 27,000 passes, with
a peak of 1.375 in core units. Chip 1 stayed silent. The first
nonzero pass preceded the reply-dependent T7 VOP3 writes. These
aggregate counters do not resolve whether a later slot changes
in response to the command.

Both native dispatch windows remained identical to their corresponding
#450 pinned MAME captures with zero drops. The local preload is
an experimental RAM mapping. MAME supplies the firmware reference
only. Next, compare serial slots sample by sample around the command
to distinguish T7 output from the table-dependent baseline. Normal
SCI0 notes and hardware audio remain open.

## Clocked T7 serial output control

PR #451 merged as `d4b94f2`. Platform CI and MSan passed on the final
head and main. Codex review reported no findings.

A local native probe from main 130d038 retained two-cycle external
accesses and ran the #450 service profile with the good and altered
SCI1 replies. It enabled the experimental 48 kHz sample clock at
cycle 103,000,000, advanced before VOP3 writes and at slice ends,
and counted samples with any nonzero serial slot on each chip.
The probe used the bridge's default table state.

All four runs reached cycle 112,000,000 and executed 27,000 passes
per chip. All 16 serial slots on each chip remained zero, with
both 4,096- and 1,000,000-cycle slices. The 33 correct-reply and
38 altered-reply dispatches around the command matched #450's
pinned MAME windows without drops. The correct reply reached T7
and added two chip-0 writes. The altered reply remained in T6.

MAME supplies the firmware dispatch reference. The serial-slot
measurement is native-only. Next, inspect table reads under
this matched timing profile and compare read-only local table input
against the default table state. The first firmware-driven note
and hardware audio remain open.

## Matched T7 output command timing

PR #450 merged as `130d038`. The final PR head passed platform CI
after a targeted macOS retry following a GitHub runner capacity
cancellation. MSan and main CI passed. Codex review reported no findings.

Fresh runs reused the #449 service profile and the correct and
altered SCI1 replies, with DSP sample advancement disabled. Both
native slice sizes matched pinned MAME in cycles
103,240,900–103,241,099. All 33 correct-reply and 38 altered-reply
dispatches agreed in PC, opcode, raw CCR and cycle, with zero drops.

Only the correct reply reached the two VOP3 word-store dispatches
at 0x0564B2 and 0x0564BC, at cycles 103,240,962 and 103,240,974.
The dispatch CCR values were 0x04 and 0x00. Pinned MAME observed
the corresponding full-word writes of 0x001A to 0x440000 and
0x0800 to 0x440016 at cycles 103,240,966 and 103,240,978.
The native probe counted two additional chip-0 writes on the
correct reply at both slice sizes. The values and bus timestamps
come from MAME. The matched dispatches establish 12-cycle spacing
under this profile, following the earlier comparison that measured
18 project cycles without the timing controls.

The native probe recorded zero DSP sample passes in both controls.
Next, advance the DSP under an explicit local sample clock and
compare the first serial output samples after the command against
the altered-reply control. Normal-boot MIDI acceptance remains open.

## Matched T6 SCI1 reply acceptance

PR #449 merged as `348b6a1`. Its macOS CI passed on the second attempt
after a hosted-runner capacity cancellation. The final head and
main passed platform CI and MSan. Codex review reported no findings.

The matched service profile from #448 replayed the same STORE
schedule with two synthetic SCI1 replies beginning at cycle
101,000,000. Each used three contiguous 8N1 frames, 512 cycles
per bit. The last byte alone differed between AA 50 5F and
AA 50 5E. Pinned MAME scheduled one event per bit. The native
probe used its SCI1 reply option at slices 4,096 and 1,000,000.

Both engines read exactly three bytes from SCI1 RDR at 0xFFFFBD,
at cycles 101,005,004, 101,010,122 and 101,015,242. The bytes
matched the supplied reply, and each cycle matched the MAME
timestamp at 16 MHz. MAME reports PC 0x0016F6 at all three reads.
The captures had zero drops. The good reply produced OK and
advanced to T7 in MAME. Both native runs ended in T7 with
Doing1k. The altered reply produced NG in both engines and
remained in T6. The #448 no-frame control also produced NG.

SCI0 SCR remained zero in both MAME captures, and both engines
recorded no SCI0 RDR read. This identifies a firmware acceptance
condition for the synthetic SCI1 diagnostic reply. Physical MIDI
loopback and normal SCI0 note input remain open. Next, compare
the T7 output command and reachable audio state under this
matched service profile, while keeping normal note acceptance
as a separate milestone.

## Matched service-mode entry and T6 execution

PR #448 merged as `53dbb6f`. The final PR head passed platform CI
after a targeted macOS retry following a GitHub runner capacity
cancellation. MSan and main CI passed. Codex review completed
without findings.

With the existing two-cycle timing controls, the native service
profile and pinned MAME used unchanged local 1.04 firmware, fresh
NVRAM, zero ADC inputs and no serial stimulus. Both applied the
same power-on chord through 4.2 seconds and five PROGRAM plus
pulses beginning at 5.0 seconds. Both also ran a selection-only
control that omitted the 6.20–6.32-second STORE pulse.

The first eight panel reads matched in selector, value, raw CCR
and cycle at both native slice sizes (4,096 and 1,000,000).
The sampled window was 63,378,000–63,400,000 with zero drops.
The first read at 63,379,492 returned FF, followed by F7 and
77 at selectors 5 and 6. The native instruction PC is 0x00EA90.
MAME's bus log uses its advanced PC for those accesses.

Both implementations reached the T6 MIDI test and reported NG
after STORE. The selection-only controls reached the MIDI menu
without NG. All 11 SCI writes in cycles 98,500,000–112,000,000
matched in address, value and cycle in the STORE runs, with zero
drops. The first is SCI1 SCR 0xF0 at cycle 100,913,302. Both
selection-only controls had zero writes in that window. MAME
reported only the initial SCI0 SCR zero write and no RDR reads
in either seven-second run. Native also observed zero SCI0
RDR reads. The ROM was kept local and unchanged.

This restores the repeatable service-mode diagnostic on the
native timing profile. Next, use the STORE versus selection
control to trace the T6 SCI1 transmit and return decision, and
identify where the documented MIDI loopback is evaluated. This
profile has not established normal-boot MIDI acceptance.

## DMS presence control and the SCI0 gate

PR #447 merged as `d0c5c6c`. The final PR head passed platform CI
after a targeted macOS retry following a GitHub runner capacity
cancellation. MSan and main CI passed. Codex review completed
without findings.

Two fresh eight-second MAME runs per setting used the #446
executable, idle panel, AN3 zero, fresh NVRAM and no serial input.
The only changed input was P92, through the existing DMS presence
option. At the observed P9 read (0xFFFFD2) the byte was 0xDE
with DMS absent and 0xDA with DMS present. The firmware wrote
0 or 1 to 0x23CBC3 respectively, following the two paths around
0x06C578. The MAME tap reports the low lane of 0x23CBC2–0x23CBC3.
This verifies that the firmware observed the input change.

The two repeats per setting reproduced the SCI access stream,
P9 access records, DMS flag writes and watched dispatch records.
The first SCI1 TDR write moved from cycle 88,528,218 to
88,983,394. The seven-byte prefix remained E0 00 20 E0 00 00 FE.
SCI0 SCR had only its initial zero write, and SCI0 RDR had
no reads in either case. The SCI captures contained 919 and 909
accesses respectively with zero drops.

This is a pinned-MAME input control. The absent case uses the
earlier matched native profile. The installed case is a presence
signal experiment and has no matched native run or hardware
validation. The signal alone does not open SCI0 in this window.
Next, compare the documented power-on service chord with the
timing-adjusted native probe and watch for a reproducible SCI0
configuration path.

## SCI0-looking literals in a firmware stack frame

PR #446 merged as `1ea2ca2`. Platform CI and MSan passed on the final
head and main. Codex review completed without findings.

A read-only decode corrected the two literal-load PCs to 0x02673E
and 0x02686C, and their first call PCs to 0x026746 and 0x026874.
The earlier #432 and #433 notes used extension-word addresses
for some of these PCs. The loads use 0xFFFFFFB0 as a displacement
added to ER6. Nearby instructions also access ER6-relative locals,
including the long reload at displacement -0x48. The enclosing
routine at 0x025A08 saves ER6, copies ER7 to ER6 at 0x025A0C,
then reserves stack space. The direct caller is at 0x02020C.

A pinned MAME dispatch observer recorded ten calls and returns in
each eight-second AN3 run. After the frame setup on the first
call, ER6 and ER7 both held 0x00230170. That frame would resolve
the -0x50 displacement to 0x230120 in NVRAM. Neither corrected
literal load nor its first call dispatched in these runs, so
the effective address at those specific sites remains unobserved.
The reset SCI0 writer at 0x000AD2 was captured as a positive control.
The SCI traces had zero drops and only the initial SCI0 SCR zero write.

Both native slice sizes (4,096 and 1,000,000) matched all 35
pinned MAME dispatches for each first-call window, with zero
drops. The first call dispatch was at 87,803,568 for AN3 zero
and 87,756,634 for high AN3. Register values are from MAME.
This establishes the stack-frame interpretation for the observed
calls. Next, look for a writer with independently verified SCI0
effective addressing, or a startup state that triggers such a
write. No board-level MIDI acceptance is established.

## Direct SCI0 writer encoding check

PR #445 merged as `589a4c7`. Platform CI and MSan passed on the final
head and main. Codex review completed without findings.

A read-only aligned scan of the local 1.04 image used the
absolute-address instruction forms from the pinned MAME H8
opcode table. It found no matching direct byte, word or long
MOV store using an absolute 16- or 24/32-bit effective address
that overlaps SCI0 SCR at 0xFFFFB2. It also found no matching
absolute bit-modify instruction for that byte. Of the previously
listed short store candidates, the two confirmed reset writes
at 0x000AD2 and 0x000C56 both load zero. This scan does not
resolve register-indirect writes or the provenance of their
effective addresses.

Fresh idle-panel runs used AN3 zero and the #444 MAME executable.
Both native slice sizes matched all 47 MAME dispatches in cycles
330–529 with zero drops. All six captured SCI configuration writes
also match by address, value and cycle. SCI0 SCR received zero at
cycle 366. This provides a direct-write control for the next probe.

Next, identify candidate SCI setup helpers that accept register
addresses indirectly, then trace their caller context and effective
addresses. Keep receiver enable gated on an actual nonzero SCR
write with RE set. The hardware remains unverified.

## ITU1 status acknowledgement on the SCI1 FE path

PR #444 merged as `8c1ba4b`. The final PR head passed platform CI and
MSan, and Codex review completed without findings. The main macOS
job was cancelled twice due to hosted runner capacity. The targeted
third attempt passed and main platform CI and MSan are green.

Pinned MAME observed a byte read of 0xFE and a byte write of
0xFA at the ITU1 status register 0xFFFF71. In the AN3 zero run
they occurred at cycles 96,867,870 and 96,867,874. For AN3 at
1023 they occurred at 96,867,604 and 96,867,608. The mask was
0xFF throughout. The write clears overflow bit 2 and leaves
the other observed bits unchanged. The ROM read-only decode
and the #443 matched dispatch traces identify the bit clear
instruction at 0x0014D8 and continuation at 0x0014DC, with raw
CCR 0x80 at both PCs in both profiles. The access values come
from MAME. The prior native trace corroborates the dispatches.

At the FE counter threshold, the existing capture measured
0x234940 as zero. The branch at 0x00150C skips the send call
and reaches the counter reset at 0x001518 if that byte is
nonzero, as decoded from its displacement and the following
instructions. Suppression was not exercised in these runs.
Both seven-second MAME runs kept SCI0 SCR at zero, with no SCI0
RDR reads and no IRQ capture drops.

This bounds the recurring FE as an ITU1-driven path in the
local profile. Next, inspect the SCI0 control-register writer
paths and the startup conditions that can reach them. The
captured FE path has no demonstrated dependency on an SCI1
reply or relationship to SCI0 enable.

## ITU channel 1 overflow before the second SCI1 FE

With both #442 AN3 profiles, pinned MAME recorded vector 30
requests at cycles 95,818,800, 96,343,088, 96,867,376 and
97,391,664. The 524,288-cycle spacing is 32.768 ms at 16 MHz.
The pinned H83002 channel 1 starts at vector 28, and its
overflow uses vector 30. The unchanged firmware vector entry
points to 0x0014AC.

For the request at cycle 96,867,376, MAME accepted vector 30
at 96,867,774 with AN3 at 0 and 96,867,508 with AN3 at 1023.
Both accepted records name handler 0x0014AC and raw CCR 0xC4.
The first handler dispatch follows two cycles later. Both native
slice sizes (4,096 and 1,000,000) matched all 22 MAME dispatches
per input around the handler entry, including PC, opcode, CCR and
cycle. There were zero drops in the compared dispatch windows
and in the seven-second MAME IRQ traces. The native cumulative
IRQ observer overflowed before the target, so the exact native
request and acceptance records are not asserted here.

The adjacent #441 windows extend this same handler to its
second SCI1 FE send path. The earlier #442 taps measured the
counter reset. The comparison above records the associated
ITU1 status acknowledgement.

PR #443 merged as `755ebf4`. Platform CI and MSan passed on the final
head and main. Codex review completed without findings.

## SCI1 FE counter and inhibit-byte producers

A pinned MAME build added read and write taps for the low byte at
0x234A63 and the high byte at 0x234940. Seven-second local runs
reused the #441 inputs, unchanged firmware and fresh NVRAM.
Both recorded 103 matching-address accesses. All selected
byte masks were 0xFF. The taps record bus accesses. The earlier
#441 native comparison supplies instruction dispatch timing.

Before the second FE, 0x234A63 reads as 7 at cycles 96,868,022
and 96,867,756 for AN3 at 0 and 1023. The next tested byte,
0x234940, reads as zero at 96,868,040 and 96,867,774. The counter
then returns to zero at 96,868,750 and 96,868,484, respectively.
The repeated counter writes advance through 1–7 at the store
instruction at 0x001524, then write zero on the send path
at 0x00151A. These instruction addresses come from the firmware
extensions. The tap logs the subsequent PCs 0x00152A and
0x001520 at the actual write cycles.

The observed writes after initial setup to 0x234940 came in two
1-to-0 pairs in both profiles. The tap PCs were 0x0599F8 and
0x059A28, near the two initial E0 messages. Neither MAME run
enabled SCI0 or read its receive register, with zero dropped
SCI accesses. The IRQ comparison above identifies the source
and request period.

PR #442 merged as `63a633e`. Platform CI and MSan passed on the final
head and main. Codex review completed without findings.

## Matched firmware path for the second SCI1 FE

Fresh boot captures reused the #439 executable identities and
idle-panel profile with AN3 at 0 or 1023 and no serial stimulus.
Both native slice sizes (4,096 and 1,000,000) matched the MAME
PC, opcode, raw CCR and cycle across two adjacent windows for
each input, 36 and 30 dispatches per input with zero drops.
The window pairs start at cycle 96,867,920 or 96,867,654.

Before the second FE, the firmware loads a byte from 0x234A63
at 0x0014F8, adds one and compares with 8. The branch at
0x001502 falls through with CCR 0x84. It tests a byte from
0x234940, and the branch at 0x00150C falls through with
CCR 0x84. The caller loads FE into R0H at 0x001512 and calls
0x00FAB0. The send routine reaches the SCR write at 0x00FAE6
and the following transmit-handler sequence reaches the TDR
store at 0x0018B0 with CCR 0xC8. MAME logs the SCI1 TDR byte
FE at cycles 96,868,282 and 96,868,016, four cycles after
that dispatch. The same sequence and flags occur at a 266-cycle
offset between the inputs. The memory addresses come from
the read-only instruction extensions. The dispatch trace
does not measure the source bytes or identify their producers.

The taps above identify the writes to the two tested bytes.
This is a local startup profile with the SCI0 receiver still unverified.

PR #441 merged as `6038891`. Platform CI and MSan passed on the final
head and main. Codex review completed without findings.

## Matched SCI1 timing across AN3 inputs

Fresh native captures reused the #439 profile and pinned MAME
reference with AN3 at 0 or 1023 and no serial stimulus. Both
native slice sizes matched all 177 low-input and 179 high-input
SCI1 writes in cycles 87,000,000–96,000,000. Address, value and
cycle agreed with zero drops. MAME timestamps mapped exactly to
16 MHz cycles in this interval.

Both cases sent E0 00 20 E0 00 00 FE. The first TDR writes
occurred at cycles 88,528,218 and 88,729,394 for low and high
AN3. The second E0 followed after 279,864 or 9,922 cycles,
respectively. The first FE occurred at 92,674,076 or 92,673,596.
The captures include SCI1 status reads following the transmit
writes. MAME observed no SCI1 RDR reads through 13 nominal
seconds in either case. The first two messages and subsequent
FE therefore proceed without a received byte for these inputs.
SCI0 remained disabled in the same MAME captures.

The comparison above follows the second FE back to its caller.
This comparison establishes timing for a local profile.

PR #440 merged as `df0e5f6`. Platform CI and MSan passed on the final
head and main. Codex review completed without findings.

## Matched clearing of the secondary AN3 startup byte

A low-byte MAME tap at 0x23C987 recorded reset-time zero in both
AN3 runs at cycle 198,476. Only high AN3 wrote 1, at 65,636,976.
The byte returned to zero at 66,249,924 for high AN3 and was
written as zero at 66,249,928 for low AN3. The tap recorded no
reads of this byte through the 13-second bound in either run.

Both native slice sizes (4,096 and 1,000,000) matched the MAME
dispatch PC, opcode, raw CCR and cycle for all 36 low-input and
37 high-input records in cycles 66,249,880–66,250,079. There
were zero drops. In each profile the store at 0x00EC76 dispatches
eight cycles before the zero write observed by the MAME tap.
The trailing dispatch at 0x00EC7C has CCR 0x04 in both profiles.
The write values come from the MAME tap.

Both MAME runs kept SCI0 SCR at zero and recorded no SCI0 RDR
reads with zero SCI capture drops. The first seven SCI1 transmit
values remained E0 00 20 E0 00 00 FE in both captures. The timing
comparison above follows these writes. The secondary byte has no
observed read before its clear in this profile.

PR #439 merged as `4ac6aa2`. Platform CI and MSan passed on the final
head and main. Codex review completed without findings.

## Matched later AN3 flag decision

Fresh boots reused the #437 firmware, executable identities and
idle-panel inputs. Pinned MAME and both native slice sizes (4,096
and 1,000,000) matched PC, opcode, raw CCR and dispatch cycle for
all 27 low-input and 30 high-input dispatches around 0x00F926.
There were zero drops. The low-input window starts at 65,704,240
and the high-input window at 65,636,948. Each covers 200 cycles.

The byte load at 0x00F920 addresses 0x23CBAF. In MAME the flag
read returns 1 for low AN3 and 0 for high AN3. The BNE at 0x00F926
sees CCR 0x00 or 0x04, respectively. Low AN3 jumps to the return
at 0x00F942. High AN3 reaches 0x00F93A, which loads 1 into R0L,
and then executes the store at 0x00F93C. A read-only check of the
instruction extension identifies 0x23C987 as the store address.
Both paths return to dispatch 0x00F0CC and call 0x00D014.

MAME counted 373 and 274 LCD data writes in the six-second
captures. Their bounded textual prefix contains the same welcome
message, and native end-of-run LCD buffers match across inputs.
The data-write counts establish different LCD traffic. The capture
does not associate a specific display message with 0x23C987.
Both MAME runs recorded only SCI0 SCR 0x00 and zero SCI0 RDR
reads, with zero SCI capture drops. The comparison above tracks
the later clear at 0x23C987. The board remains unverified.

PR #438 merged as `794cb2d`. Platform CI and MSan passed on the final
head and main. Codex review completed without findings.

## Matched branch after the AN3 startup flag read

Under the #435 profile, a pinned MAME bus tap on the low byte of
0x23CBAE–0x23CBAF recorded 0x00 written at cycle 203,444 in both
AN3 runs. With AN3 at zero, it recorded 0x01 written at cycle
65,635,266 and read back at cycle 65,635,284. With AN3 at 1023,
the corresponding read returned 0x00 at cycle 65,635,262.

The load starts at 0x0275EC and the following BEQ at 0x0275F2
has raw CCR 0x01 on zero AN3 and 0x04 on high AN3. Its next
dispatch is 0x0275F4 at 65,635,288 or 0x0275FC at 65,635,266,
respectively. Both native slice sizes (4,096 and 1,000,000)
matched all 29 low-input and 38 high-input dispatches against
MAME in cycles 65,635,258–65,635,457, with zero drops. Read and
write values are from the MAME tap. The native comparison covers
PC, opcode, raw CCR and dispatch cycle.

At the later read associated with branch 0x00F926, the flag
remains 0x01 for low input and 0x00 for high input. The low-input
run clears it at cycle 89,101,334. The 13-second MAME runs
again recorded only SCI0 SCR 0x00 and zero SCI0 RDR reads,
with zero SCI capture drops. The comparison above resolves the
later branch. The board remains unverified.

PR #437 merged as `31eaab5`. Platform CI and MSan passed on the final
head and main. Codex review completed without findings.

## Matched AN3 result and threshold branch

A fresh bounded comparison reused the #435 profile, firmware and
executables with AN3 set to 0 or 1023. Both native slice sizes
(4,096 and 1,000,000) matched all 43 dispatch records per input
against pinned MAME in cycles 65,635,080–65,635,279. PC, opcode,
raw CCR and CPU dispatch cycle agreed, with zero dropped records.

Both cases dispatch the word load at 0x001B68 at cycle 65,635,160.
Its 0xFFE6 extension resolves to ADDRD at 0xFFFFE6. The next
dispatch at 0x001B6C has CCR 0x25 for zero and 0x29 for high.
The observed instructions shift the result right by six and store
it at 0x234910, then reload it at 0x00FB3C. The code shifts it
right three more bits and compares the low byte to 0x40 at 0x00FB48.
The shifts imply comparison operands 0x00 and 0x7F for these
inputs. The probe records dispatch and CCR, while those operand
values are derived from the instruction sequence and known inputs.

The unsigned carry-clear branch at 0x00FB4A dispatches at cycle
65,635,240, with CCR 0x09 on zero and 0x00 on high. The next
dispatch at 65,635,244 is 0x00FB4C for zero and 0x00FB5C for high.
The zero path reaches the byte store at 0x00FB56, whose instruction
encodes address 0x23CBAF and whose immediate predecessor loads 1
into R0L. The high path skips that store in the observed window.
The comparison above observes the subsequent flag read and branch.

PR #436 merged as `2e4a68f`. Platform CI and MSan passed on the final
head and main. Codex review completed without findings. The trace establishes the branch for the
experimental inputs. Board-level AN3 behavior remains open.

## Matched AN3-dependent startup transition

With the idle-panel and upload-contract controls, we varied only
AN3 (0 or 1023), using unchanged local 1.04 firmware, fresh NVRAM,
and no serial stimulus. Pinned MAME (`706dbb73281320c54d7c2f16262c1c3786f2be01`)
bound its channel-3 ADC callback to return 1023 when
`YAMANIX_LOCAL_AN3_HIGH` was present and zero otherwise. The native
probe used the eight-channel scan option with all other channels zero.
Its first AN3 sample was at cycle 65,634,880 in both cases.

Both inputs matched pinned MAME for all 40 dispatches in cycles
65,634,880–65,635,079. In cycles 65,635,960–65,636,159 the input
changed the continuation. At cycle 65,635,962, zero dispatched
0x09AC3A (opcode 0x6C0B, CCR 0x00) and high dispatched 0x000628
(opcode 0x0C8C, CCR 0xE5). Native slices of 4,096 and 1,000,000
cycles matched the MAME PC, opcode, raw CCR and cycle across all
52 low-input and 41 high-input dispatches, with zero drops.
The 13-second MAME
runs had 2,742 and 2,746 SCI accesses respectively, with zero drops,
only SCI0 SCR 0x00 and no SCI0 RDR read. Native runs reached 193
million cycles with no observed SCI0 RDR read.

Both engines therefore reproduced an input-dependent transition.
The comparison above identifies the intervening ADC-result branch.
This is a local experimental profile.

PR #435 merged as `bb26fd8`. Platform CI and MSan passed on the final
head and main. Codex review completed without findings.
See the ledger for the executable and observer identities.

## Matched later startup dispatch and MIDI receive state

Three fresh boot pairs reused the #426 executable and profile
identities with no serial or panel stimulus. The project reached
193 million cycles in 1,000,000-cycle slices. Pinned MAME ran for
13 nominal seconds. Three 200-cycle windows starting at 144,000,000,
160,000,000 and 192,000,000 matched in PC, opcode, raw CCR and CPU
dispatch cycle. They contained 53, 47 and 53 records respectively,
with zero drops. The gaps between windows remain unsampled.

The MAME runs reported only the initial SCI0 SCR write of 0x00
and zero SCI0 RDR reads. These samples extend the matched startup
reference beyond eight seconds while leaving receiver enable open.
The AN3 comparison above tests an input-dependent continuation.

PR #434 merged as `a0ed80b`. Platform CI and MSan passed on the final
head and main. Codex review completed without findings.

PR #433 merged as `8792769`. Platform CI and MSan passed on the final
head and main. Codex review completed without findings.

## SCI0 offset paths at runtime

The matched idle-panel and upload-contract profiles ran for eight
nominal seconds with local firmware 1.04 and no serial stimulus.
Both native slice sizes (4,096 and 1,000,000) matched all 62 watched
callee PC/cycle pairs against the pinned MAME build. Neither engine
dispatched the two literal loads at 0x02673A and 0x026868 or their
first calls at 0x026742 and 0x026870. The shared callees 0x09A17A
and 0x09A54C ran via other paths. Observed MAME ER0 values at those
entries were in NVRAM (0x230134–0x230184). This leaves the literal
paths and the SCI0 receive-enable condition open beyond the tested
profile. The next comparison needs an observed state transition
that distinguishes a path to MIDI initialization.

PR #432 merged as `15c4a17`. Platform CI and MSan passed on the final
head and main. Codex review completed without findings.

## SCI0 address-literal caller paths

A read-only swap16 inspection of the local 1.04 firmware checked
the two previously identified SCI0 base literals against the H8
opcode definitions at MAME `706dbb73281320c54d7c2f16262c1c3786f2be01`.
At 0x02673A and 0x026868 the code loads 0xFFFFFFB0 into ER0,
adds ER6 and calls 0x09A17A, followed by 0x09A54C. The literal
therefore supplies an offset. The first call reads through ER1,
ER2 and ER4 in its entry sequence, and the second reads through
ER0 at 0x09A55A. This inspection supplies neither the runtime ER6
value nor evidence of an SCI0 control write.

The watched addresses 0x02673E and 0x02686C in #431 are extension
words. Observe the actual dispatch PCs 0x02673A and 0x026868 and
their call sites before using a no-hit trace to assess reachability.
If reached, verify the caller context, computed address and the
next actual MMIO write. SCI0 receiver enable remains unverified.

PR #431 merged as `e986a62`. Platform CI and MSan passed on the final
head and main. Codex review completed without findings.

## SCI0 candidate sites under the matched startup profile

A temporary local CPU dispatch observer watched 14 candidate PCs in
the matched idle-panel profile with zero ADC inputs, fresh NVRAM and
no serial stimulus. Both 4,096- and 1,000,000-cycle slices reached
128 million cycles and logged one watched dispatch, 0x000AD2
(opcode 0x38B2, raw CCR 0xC4), at CPU cycle 362. The known zero write
at cycle 366 matches the pinned MAME startup SCI0 record in #421.
The earlier six-second MAME candidate study also observed 0x000AD2
at cycle 362. The other watched PCs, including 0x0008F8, did not
dispatch in these native runs. This bounded PC set leaves indirect
writers and different boot states open.

The next diagnostic should trace the state and caller path leading
to a receiver-enable operation, rather than replay the same SCI1
stimulus. The first firmware-handled MIDI note remains open.

PR #430 merged as `3a738cc`. Platform CI and MSan passed on the final
head and main. Codex review completed without findings.

## Synthetic SCI1 replies with matched idle panel

Fresh local runs used the #429 native timing and idle-panel control
and a temporary probe change allowing the existing SCI1-only
injection in the idle profile. The public CLI requires the T6 profile.
No external MIDI was injected. Two slice sizes (4,096 and 1,000,000)
repeated a no-input run and two synthetic 8N1 triplets, A5 A5 A5
and F8 F8 F8, starting at cycle 95,000,000. All ran to 98,000,000.

The firmware read the three A5 bytes at cycles 95,005,010, 95,010,524
and 95,015,244. It read F8 at 95,005,010, 95,010,128 and 95,015,594.
The no-input run made no SCI1 RDR read. All SCI captures had zero
drops. No run wrote SCI0 SCR in cycles 94,500,000–98,000,000 or read
SCI0 RDR. This native-only stimulus checks consumption and bounds
its effect on the MIDI receive gate. The eight-second no-input
comparison against pinned MAME is recorded in #429.

PR #429 merged as `8ac61e8`. Platform CI and MSan passed on the final
head and main. Codex review completed without findings.

## Matched SCI activity from six to eight seconds

Fresh runs reused the #426 executable and profile identities with no
serial stimulus. The project ran to cycle 128,000,000 with 4,096-cycle
slices. Four disjoint bounded SCI write captures retained 182, 183, 181
and 184 records with zero drops. All 730 address, value and cycle
tuples matched the pinned MAME interval from 6 to 8 nominal seconds
after timestamp conversion at 16 MHz. There were eight SCI1 TDR byte
writes, all 0xFE, and no SCI0 writes. Neither observer reported an
SCI0 receive-data read. The initial wider native captures overflowed
the observer and were excluded from the complete comparison.

Next, target the firmware condition that enables SCI0 and use an
isolated SCI1 response control to distinguish a required response from
background status traffic. The matched no-input run measures startup
register activity and leaves MIDI acceptance open.

PR #428 merged as `89b220e`. Platform CI and MSan passed on the final
head and main. Codex review completed without findings.

## Matched dispatch after first SCI1 FE

Two fresh local boot pairs reused the #426 executable and profile
identities with no serial stimulus. The project used 4,096-cycle
slices through cycle 96,000,000 and MAME ran for six seconds.

The window containing the first SCI1 TDR write of 0xFE
(92,674,000–92,674,199) and the later window at
92,675,200–92,675,399 each matched all 26 dispatches in PC, opcode,
raw CCR and CPU cycle. Neither observer reported drops. The interval
between windows remains unsampled. Next, compare later SCI1 activity
and locate the firmware prerequisite for SCI0 receiver enable.

PR #427 merged as `b51b320`. Platform CI and MSan passed on the final
head and main. Codex review completed without findings.

## Matched first seven SCI1 transmit writes

Using the #426 executable identities and experimental profiles, fresh
native boots ran to 96 million cycles at both 4,096- and 1,000,000-cycle
slices. The comparison reused the two pinned MAME six-second runs from
#426. All seven SCI1 TDR byte writes at 0xFFFFBB matched in order, value
and time after converting MAME nanoseconds at 16 MHz.

| Bytes | Write cycles |
| --- | --- |
| E0 00 20 | 88,528,218 / 88,529,382 / 88,533,010 |
| E0 00 00 | 88,808,082 / 88,809,246 / 88,812,878 |
| FE | 92,674,076 |

The native write capture retained 183 records without drops at both
slice sizes. SCI0 logged only the initial three configuration writes
and zero receive-data reads. MAME logged SCI0 SCR 0x00 and zero RDR
reads. No injected serial data was present. The TDR comparison measures
register writes. Serial wire timing and the SCI0 receive gate remain
open. Next, compare firmware continuation after FE under this matched
normal-boot profile.

PR #426 merged as `101e422`. Platform CI and MSan passed on the final
head and main. Codex review completed without findings.

## Matched panel control through ADC and SCI1

Two fresh local boot pairs reused the temporary #425 native panel and
timing control. Pinned MAME gained a local ADC input observation in
its sample-buffer method and retained the experimental upload contract.
Both used the same local 1.04 firmware, fresh NVRAM, zero analog inputs
and no serial stimulus. The project reached 90 million cycles at both
4,096- and 1,000,000-cycle slices. MAME ran for six seconds.

The first lower-bank ADC scan sample cycles for channels 0–3 were
65,635,192, 65,635,458, 65,635,714 and 65,635,970 in the project.
MAME recorded 65,635,192, 65,635,458, 65,635,716 and 65,635,970.
The two-cycle difference is at the sampling observation points.
MAME read zero on all four channels and logged ADCSR 0x33.

Both wrote SCI1 SCR 0x70 at 0xFFFFBA at cycle 88,441,634 (MAME
5,527,602,125 ns). This aligns the landmark that differed by 1,709,110
cycles in #421. The native SCI write window ended at 88,500,000 and
retained seven writes without drops. MAME retained 189 SCI accesses
without drops across its full run. Compare later SCI1 frames and
SCI0 receiver enable in a fresh bounded continuation. The experimental
profile leaves hardware behavior and MIDI note acceptance open.

PR #425 merged as `9e45516`. Platform CI and MSan passed on the
final head and main. Codex review completed without findings.

## Matched idle panel control

A temporary local control changed the native idle panel byte from
0xFF to 0x00 for all selectors, retaining the two-cycle timing controls
and the experimental VOP3 upload contract. The comparison reused the
pinned MAME traces from #422 and #424, with the same local firmware,
fresh NVRAM, zero analog input and no panel or serial stimulus.

At both 4,096- and 1,000,000-cycle slices, selector 0 returned 0x00
at 0x680000 at cycle 63,379,492. All 41 CPU tuples in that window
matched, including CCR. All 32 tuples in cycles 65,442,000–65,442,199
also matched, including the first timer handler dispatch at 0x0015B8,
cycle 65,442,122, with CCR 0xC4. The project still requested vector 40
at 65,442,104 and logged acceptance at its own observer point at
65,442,118. No CPU-window records were dropped.

Continue with this matched diagnostic through the ADC and SCI1
landmarks. The hardware idle byte and full boot remain unverified.

PR #424 merged as `239e1c1`. Platform CI and MSan passed on the final
head and main. Codex review completed without findings.

## Startup idle panel readback

A fresh bounded capture used the #423 executable identities, local
firmware and timing controls, with no injected panel or serial stimulus.
Both instruments retained one panel read and zero drops in cycles
63,379,470–63,379,620. The 0x00EA90 instruction read the panel byte at
0x680000 with selector 0 at cycle 63,379,492. The project idle panel
returned 0xFF, while the default pinned MAME mapping returned 0x00
on the high byte lane (mask 0xFF00). The observers label the project's
instruction start as 0x00EA90 and MAME's prefetched continuation
as 0x00EA96. The resulting CCR values in #423 were 0x29 and 0x25.

The comparison exposes different idle readback behavior. Next, equalize
the idle byte in a temporary control and compare the continuation.
Hardware idle levels remain unverified.

PR #423 merged as `6fe4f79`. Platform CI and MSan passed on the final
head and main. Codex review completed without findings.

## Startup panel read before timer interrupt

The #422 experimental profile and executable pair matched all 37
dispatch tuples in cycles 63,379,200–63,379,399 at 4,096- and
1,000,000-cycle slices. The adjacent 200-cycle window had 41 records
and zero drops in each engine. Its first 18 records matched at both
slice sizes. The last matching record was 0x00EA90 (opcode 0x6A28,
CCR 0x29) at 63,379,484. Both reached 0x00EA96 (opcode 0x17D0)
at 63,379,492, with CCR 0x29 in the project and 0x25 in MAME.

The divergence precedes the first timer IRQ request at 65,442,104.
Compare the effective read address, panel selector, returned byte
and continuation after 0x00EA90. Earlier sparse samples leave gaps.

PR #422 merged as `2bd886c`. Platform CI and MSan passed on the
final head and main. Codex review completed without findings.

## First startup timer IRQ

Fresh boots reused #420 executable and profile identities. The project
reached 66 million cycles at both 4,096- and 1,000,000-cycle slices.
Pinned MAME ran for five seconds. The first three TSTR byte writes
matched at 8,262,708, 63,379,314 and 63,381,196 cycles with values
0xFF, 0xFB and 0xFF respectively. Both first requested vector 40 at
cycle 65,442,104. MAME timestamps are converted at 16 MHz.

Both accepted vector 40 and selected handler 0x0015B8. The project
logged acceptance at 65,442,116 with CCR 0xE5 and the first handler
dispatch at 65,442,120. MAME logged acceptance at 65,442,120 with
CCR 0xC4 and first handler dispatch at 65,442,122. Reported
acceptance refers to each instrument's own observation point.

The adjacent instruction history already differed at cycle 65,442,000,
before the IRQ request. Both CPU-window and IRQ captures reported
zero drops. Next, narrow the preceding CPU difference and compare
ADC start and sample events before attributing the later SCI1 gap.

PR #421 merged as `3479710`. Platform CI and MSan passed on the
final head and main. Codex review completed without findings.

## Startup SCI configuration and enable

Fresh local boots reused the executable and profile identities in #420.
The first six SCI byte writes matched at cycles 360, 366, 372, 378, 384
and 390 after converting MAME nanoseconds at 16 MHz. Both channels
wrote mode 0x00, control 0x00 and bit-rate divisor 0x0F in that order.

The next observed SCI write enabled SCI1 with SCR 0x70 at 0xFFFFBA.
The project logged cycle 86,732,524 at both slice sizes. MAME logged
5,527,602,125 ns (cycle 88,441,634), a 1,709,110-cycle difference.
The retained project window through cycle 87,100,000 had 19 writes
and zero drops. The MAME access log had 554 records and zero drops.
No SCI0 enable was observed through those bounds. Project ADC first
samples for channels 0 and 4 were at 65,635,208 and 86,906,760 at
both slice sizes. The first ADC sample times in MAME remain unmeasured.

The early 112-million-cycle attempt stopped at the callback guard.
A fresh run with a larger guard reached the bound, but its full SCI
and IRQ logs had drops. The repeat used a bounded SCI window for the
startup sequence. Compare the ADC start, timer interrupt and
continuation before the first SCI1 enable to narrow the later gap.

PR #420 merged as `f69c348`. Platform CI and MSan passed on the
final head and main. Codex review completed without findings.

## Matched CPU dispatch time after multiply

Two fresh local boot pairs repeated the 8,400,000–8,400,199 window
with the #419 CPU dispatch field, the #417 two-cycle timing controls
and the matched experimental upload contract. Both used the same local
firmware 1.04, fresh NVRAM, zero analog input and no serial stimulus.
The project used 4,096- and 1,000,000-cycle slices; pinned MAME used
the same word-read observer binary as #415.

All 30 PC, opcode, raw CCR and CPU-cycle tuples matched at both slice
sizes, with zero drops. At 0x03C6A2 the project bus stamp was 8,400,038
and its CPU dispatch stamp was 8,400,058, equal to MAME CPU time.
This accounts for the previously reported 20-cycle discrepancy in
this window. Continue with CPU timestamps and compare ADC and SCI
activity under the matched experimental profile.

PR #419 merged as `e818f51`. Platform CI, MSan and the MAME research
build passed on the final head and main. Codex review completed
without findings.

## Separate CPU dispatch and bus timestamps

The startup probe now reports the CPU dispatch cycle alongside the
existing bus timestamp. The capture window still uses bus time.
The ROM-free MULXU.W regression independently checks the two-cycle
instruction fetch followed by twenty internal cycles from the pinned
MAME H8/3002 handler. At every tested slice split, the next dispatch
reports the full 22-cycle advance while the last bus access is only
two cycles later. The multiply result is also checked.

PR #418 merged as `79829e1`. Platform CI and MSan passed on the
final head and main. Codex review completed without findings.

## Startup multiply dispatch timestamp

The #417 matched profile at 4,096- and 1,000,000-cycle slices showed
the same single timestamp difference in the 30-record window beginning
at 8,400,000, with no drops. Both engines dispatched MULXU.W (0x5291)
at 0x03C6A0 at 8,400,036. The next PC, 0x03C6A2, appeared at
8,400,038 in the native bus timestamp and 8,400,058 in MAME CPU
time. Both recorded 0x03C6A4 at 8,400,060, and all later tuples in
the window matched. PC, opcode and raw CCR matched throughout.

The native observer reports the last bus cycle. The multiply handler
prefetches before charging its internal delay, so the timestamp can
lag the CPU. Verify this with a ROM-free multiply and following
instructions across a slice boundary before changing the observer.
The captured sequence gives no evidence of a persistent CPU lag here.

PR #417 merged as `52bf0ac`. Platform CI and MSan passed on the
final head and main. Codex review completed without findings.

## Matched first TSTR write

Fresh local captures reused the #416 executable identities and input
conditions, including the experimental upload contract in MAME with
its live bridge disabled. The sampled windows starting at 7,500,000,
7,700,000, 7,900,000 and 8,000,000 all matched in dispatch PC,
opcode, raw CCR and cycle under the local timing controls.

Both engines reported a byte write of 0xFF to TSTR at 0xFFFF60
with raw CCR 0x29. The project reported cycle 8,262,708 and MAME
reported 516,419,250 ns, equivalent at 16 MHz. Both adjacent dispatch
windows spanning cycles 8,262,620–8,263,019 matched, with 36 and 52
records. The project logged no IRQ through its 9,000,000-cycle limit.
MAME's boot IRQ trace contained only the TSTR event and reported
zero dropped records. These bounded traces leave later IRQ and
firmware initialization open.

At 8,400,000 the first ten dispatches matched, then 0x03C6A2
differed by 20 cycles with matching opcode and CCR. The sparse
8,700,000 sample matched again. Inspect the 8,400,000 transition
and compare subsequent ADC and SCI events under the matched profile.

PR #416 merged as `d733a5e`. Linux, macOS, Windows and MSan passed
on the final head and main. Codex review completed without findings.

## Matched VOP3 upload contract

The project adapter serves register 1 from its experimental
`UploadControlContract`. The 0x0001 write requests the stopped state,
whose readback sets bit 15. The passive MAME observer leaves this
contract disabled. The same pinned MAME executable used in #415 supports
`--dsp-profile firmware-contract`, which enables its experimental
upload-control readback. The control changed only that MAME run option
and left the live DSP bridge disabled.

With the same local firmware, fresh NVRAM, zero analog inputs, no
serial stimulus and the project timing controls from #415, MAME now
read 0x8000 at 0x440002, matching the project. All 31 dispatch tuples
matched in cycles 7,468,200–7,468,399 at both project slice sizes
(4,096 and 1,000,000), including CCR and the branch continuation.
This isolates the effect of the profile difference in that window.
Continue checking the startup with the matched experimental upload
contract. Hardware readback and acknowledgement timing remain open.

PR #415 merged as `3ca0f31`. Linux, macOS, Windows and MSan passed on
the final head and main. Codex review completed without findings.

## Startup VOP3 readback divergence

Two local boot pairs repeated #414 with bounded word-read observers.
The project used 4,096- and 1,000,000-cycle slices and the #413 timing
controls. The MAME observer was based on
`706dbb73281320c54d7c2f16262c1c3786f2be01`. Both started from fresh
NVRAM with local firmware 1.04, zero analog input and no serial stimulus.

The word read at 0x0567B6 addressed 0x440002 in both engines. MAME
entered the read at cycle 7,468,286 and got 0x0000. The project completed
it at 7,468,288 with 0x8000. Both dispatched 0x0567B8 at 7,468,288,
with CCR 0xE5 in MAME and 0xE9 in the project. At 0x0567BC the project
fell through to 0x0567BE, while MAME branched to 0x0567C2. Both next
dispatches were at 7,468,296. MAME then returned to 0x0567B2.

Trace how each model produces the word at 0x440002 and test a local
readback control at this decision. The observed MAME word is a reference
result. Yamaha hardware readback remains unverified.

PR #414 merged as `27f3d26`. Linux, macOS, Windows and MSan passed on
the final head and main. Codex review completed without findings.

## Startup word read flags

Two fresh local boot pairs used the executable identities and the
ROM/NVRAM/MEG/VOP3 timing controls recorded in #413. Both engines used
local firmware 1.04, fresh NVRAM, zero analog inputs and no serial
stimulus. The project used 4,096- and 1,000,000-cycle slices.

All 31 dispatch tuples matched in cycles 7,468,000–7,468,199 at both
slice sizes. The adjacent 200-cycle capture had 31 project records
and 58 pinned MAME records, with no drops. Both runs matched the first
16 tuples of that window. Both dispatched 0x0567B6 (opcode 0x6900)
at cycle 7,468,284 with raw CCR 0xE1. At 0x0567B8 (opcode 0x6640),
both recorded cycle 7,468,288, with raw CCR 0xE9 in the project and
0xE5 in MAME. Compare the effective address and returned word of
0x0567B6, as well as register, flag and branch continuation, before
choosing a model change. The two adjacent samples leave the earlier
sparse-capture gaps open.

PR #413 merged as `95d92a7`. Linux, macOS, Windows and MSan passed on
the final head and main. Codex review completed without findings.

## Two-cycle VOP3 word control

The local instrumented project build added a two-cycle cost for enabled
VOP3 word accesses to the existing ROM/NVRAM/MEG timing control. Captures
used the passive MAME observer pinned to
`706dbb73281320c54d7c2f16262c1c3786f2be01`, the same local 1.04
firmware, fresh NVRAM, zero analog inputs and no serial stimulus. The
project slice size was 4,096 cycles.

The 0x0001 write to 0x440002 completed at cycle 7,468,098. All 31
dispatch tuples matched in cycles 7,468,000–7,468,199. The window
starting at 7,500,000 differed at its first dispatch, with 57 project
and 75 MAME records. The samples beginning at 7,700,000, 7,900,000
and 8,000,000 also differed. Narrow the gap after the matching window.
The controls and samples describe emulator timing. Physical timing
remains unverified.

PR #412 merged as `d3f6d19`. Linux, macOS, Windows and MSan passed on
the final head and main. Codex review completed without findings.

## Startup VOP3 word write cost

Two fresh local boot pairs repeated the #411 boundary using the local
two-cycle ROM/NVRAM/MEG control and the passive MAME observer pinned to
`706dbb73281320c54d7c2f16262c1c3786f2be01`. A bounded word-write log
was added to each local executable. Both used the same local 1.04
firmware, fresh NVRAM, zero analog inputs and no serial stimulus. The
project slice sizes were 4,096 and 1,000,000 cycles.

At cycle 7,468,094 both dispatched 0x0565F0 (opcode 0x6981, raw CCR
0xC0) and wrote the word 0x0001 to 0x440002. MAME logged write entry
at 7,468,096 and charged two cycles. The project logged completion
at 7,468,099 with a configured cost of three. Both continued at
0x0565F2 with raw CCR 0xC0, at 7,468,098 in MAME and 7,468,099 in
the project. The first 18 dispatch tuples matched in the 200-cycle
capture, with 31 total dispatches and no drops per engine.

Next, test whether a temporary two-cycle VOP3 word-access control
restores the match locally and sample the continuation. Physical bus
timing remains unverified.

PR #411 merged as `cefe1fc`. Linux, macOS, Windows and MSan passed on
the final head and main. Codex review completed without findings.

## Startup word write boundary

With the same local ROM/NVRAM/MEG timing control and pinned MAME executable
as #410, fresh captures used local firmware 1.04, fresh NVRAM, zero
analog inputs and no serial stimulus. All 26 dispatches matched in cycles
7,467,800–7,467,999 at the 1,000,000-cycle slice size.

In the adjacent 7,468,000–7,468,199 window, both engines captured 31
dispatches without drops. The first 18 tuples matched at both project
slice sizes (4,096 and 1,000,000). Both dispatched 0x0565F0 (0x6981,
raw CCR 0xC0) at 7,468,094. At 0x0565F2 (0x0100, raw CCR 0xC0),
MAME recorded 7,468,098 and the project 7,468,099. Earlier sparse
samples leave gaps. Next, measure the word write at 0x0565F0 in both
engines before choosing a timing control.

PR #410 merged as `cb251fa`. Linux, macOS, Windows and MSan passed on
the final head and main. Codex review completed without findings.

## Two-cycle MEG window control

A local instrumented build from `4b3401d` kept the two-cycle ROM and
NVRAM control and used two cycles for the enabled MEG window at
0x400000–0x40003F. Both engines used the same local 1.04 firmware, fresh
NVRAM, zero analog input and no serial stimulus. The project slice was
4,096 cycles and MAME was pinned to
`706dbb73281320c54d7c2f16262c1c3786f2be01`.

The write of 0x00 to 0x400007 completed at cycle 6,505,122, and all 32
dispatch tuples matched in the 200-cycle window starting at 6,505,000.
The windows starting at 6,600,000, 6,700,000 and 7,000,000 also matched
all 43, 27 and 42 tuples respectively. The window starting at 7,900,000
differed from its first dispatch. The project captured 63 dispatches and
MAME captured 35. Narrow the gap between the last matching sample and
this differing window. This comparison used sparse samples and local
timing controls. Physical timing remains unverified.

PR #409 merged as `55a7318`. Linux, macOS, Windows and MSan passed on
the final head and main. Codex review completed without findings.

## Startup MEG byte write timing

Two fresh local boot pairs repeated the #408 dispatch difference. The
project used main `4b3401d` with the two-cycle ROM/NVRAM control and a
byte-write observer. MAME used `706dbb73281320c54d7c2f16262c1c3786f2be01`
with the passive startup observer and a bounded byte-write log. Both used
the same local 1.04 firmware, fresh NVRAM, zero analog inputs and no serial
stimulus. The project slice was 4,096 cycles.

Both dispatched 0x00D9EE (0x68DC) at cycle 6,505,118. It wrote one byte,
0x00, to the MEG window at 0x400007. MAME logged write entry at 6,505,120
and charged two cycles. The project logged write completion at 6,505,123
with a configured cost of three cycles. Both continued at 0x00D9F0 with
raw CCR 0xC4, at 6,505,122 in MAME and 6,505,123 in the project.

Next, measure a temporary two-cycle MEG-window control against MAME in
the same window and later startup samples. The comparison measures cost
in the two emulators. Physical bus timing requires independent evidence.

PR #408 merged as `4b3401d`. Linux, macOS, Windows and MSan passed on
the final head and main. Codex review completed without findings.

## Startup timing difference at 0x00D9F0

Repeated local captures used the two-cycle ROM/NVRAM control from
`5ab6197` with 4,096-cycle slices and the passive MAME observer pinned
to `706dbb73281320c54d7c2f16262c1c3786f2be01`. Both used the same
local 1.04 firmware, fresh NVRAM, zero analog input and no serial stimulus.

All 43 dispatches matched in cycles 6,504,800–6,504,999. In the next
200-cycle window, both captured 32 dispatches without drops and the
first 24 tuples matched. Both dispatched 0x00D9EE (opcode 0x68DC,
raw CCR 0xC0) at 6,505,118. At 0x00D9F0 (opcode 0x5E09, raw CCR
0xC4), MAME recorded cycle 6,505,122 and the project recorded
6,505,123. The delay persisted to 0x09A694. Earlier sparse windows
still leave unsampled gaps.

Capture the effective address, direction, value and cycle cost of
0x00D9EE in both engines before attributing the difference to a bus
region or CPU timing rule. The two-cycle control is a local diagnostic.

## Compare a series of startup dispatch windows

The comparator accepts `--series INDEX.json`. The index is a chronological
JSON list of objects with `native_report` and `mame_trace` paths, resolved
relative to the index. The report identifies the first differing sampled
window, the preceding matching window, and the unsampled gaps. Overlapping
or out-of-order windows are rejected. The original two-file command remains
available. Synthetic CLI tests pass with standard and optimized Python.

Use the series to analyze smaller matched capture windows within the
6.5–6.6 million cycle bracket. The next measurement still needs the pinned
MAME executable and native control with identical local inputs. An unsampled
gap remains open even when the sampled windows on either side match.

## Startup dispatch window comparison tool

Added a ROM-free comparison tool for the bounded native startup report and
pinned MAME BOOT_WINDOW records. It compares PC, opcode, raw CCR and cycle
in capture order and reports the common prefix and first unequal sampled
tuple. It rejects missing footers, drops, different window bounds, and a
native probe that stops before completing the window. Synthetic CLI checks
cover matching and differing captures and invalid input, including under
optimized Python.

Use the existing native `--observe-startup-prefix=FIRST:LAST` and MAME
`YAMANIX_BOOT_CPU_WINDOW=FIRST:LAST` options with the same bounds and matched
reset, ROM/NVRAM and input conditions. Run `python tools/compare_startup_windows.py
native.json mame-trace.log` on the two local files. The MAME footer describes
the observer records. Ensure the MAME run itself reaches beyond the window.
Apply this to smaller windows between the last matching sample at 6,500,000
and the differing sample at 6,600,000. A match describes only the sampled
window. Fresh firmware measurements and the SCI0 receive gate remain open.

## PKS trace content verification — 2026-12-04

New probe runs record the SHA-256 of the UTF-8 bytes written to trace.log.
The operand audit compares that digest before parsing. Historical manifests
without a digest retain line-count verification and report
`trace_sha256_verified: false`. Non-trace baseline comparisons allow different
trace digests. A synthetic CLI test covers a same-length byte replacement.

PR #404 merged as `07d9c459`. PR platform CI and MSan passed, and the final
Codex review completed without findings. The main MSan run passed. Main
platform CI results are tracked in run `47310940542`.

## PKS audit evidence checks — 2026-12-04

The operand audit compares the observed trace line count with its validated
manifest before reporting success. Synthetic CLI checks cover declared counts
below and above the actual count. The baseline remains a comparison of run
metadata. Line counts catch length mismatches and cannot identify a different
trace of the same length.

The instruction audit reports its separate checks of static disassembly text,
ordered runtime PCs and selected bus/CPU snapshots. Runtime opcodes are included
in the digest, and the report explicitly marks static opcode verification as
unperformed. The ledger records the completed #403 checks and uses the existing
merged #382 record in place of its stale candidate entry.

## Standalone PKS operand manifest validation — 2026-12-03

The standalone operand audit now requires a valid run.json before reporting
success. A synthetic CLI regression covers missing, malformed, incomplete
and failed manifests, plus a successful standalone run. The optional
baseline still compares the validated run identities. The local PKS
context audit suite passed all 40 tests without firmware inputs.

## Startup timing gap bracket — 2026-12-03

The two-cycle ROM/NVRAM control at main `5ab6197` and the locked passive
MAME runtime used the unchanged local 1.04 firmware, default NVRAM, zero
analog inputs and no serial stimulus. Contiguous 300-cycle windows from
197,061 through 199,460 matched. Sparse 300-cycle windows through six
million cycles matched at both project slice sizes.

The 4,096-cycle project slice and MAME then matched all 41 dispatches
in cycles 6,500,000–6,500,199. In the window starting at 6,600,000,
MAME recorded 43 dispatches, beginning at 0x00DA26 at cycle 6,600,002.
The project recorded 35, beginning at 0x09A6B2 at cycle 6,600,001.
This brackets an observed divergence and leaves unsampled cycles open.
Narrow the interval and trace the first differing bus transaction.

## Early startup loop exit — 2026-12-02

Two passive MAME runs at the locked revision and two project slice sizes
(4,096 and 1,000,000) compared cycles 196,750–197,060. The project build
used the temporary two-cycle ROM/NVRAM control on main `2345dbd`.
The local firmware, zero ADC inputs, fresh NVRAM and absence of serial
stimuli matched the preceding study. All 93 dispatch tuples matched
in PC, opcode, raw CCR and cycle, with no drops. Both engines first
left the repeated 0x09ADE8–0x09ADEE sequence at 0x09ADF0, cycle 196,990.

From that exit to the first TSTR write, the project took 8,079,869
cycles and MAME took 7,711,326. The measured 368,543-cycle gap develops
after this exit. This window is a timing comparison under the control,
and does not establish hardware or audio acceptance. Next, compare
intermediate dispatch windows and bus accesses between the exit and
the first TSTR write to narrow the gap.

## First TSTR relative timing — 2026-12-01

Two passive pinned MAME runs and two local CPU slice sizes repeated the
zero-input startup. The local probe used the previous two-cycle ROM/NVRAM
control. Each bounded capture contained 44 dispatches without drops.
The TSTR byte write was FF with CCR 29 in both. The project write was
at bus cycle 8,276,859. The MAME write coincided with the dispatch at
CPU cycle 7,908,316. The absolute difference was 368,543 cycles.

Aligning each capture to its write produced 43 identical PC, opcode,
CCR and relative cycle tuples in the common window, from -208 through
+24 cycles. The continuation reached 0x000B5E at offset 0 and
0x000872 at +6 in both. This localizes the timing gap upstream of the
matched window. The early loop exit is still unmeasured.

Next, capture the first exit from 0x09ADE8–0x09ADEE on both engines and
compare the elapsed cycles to the first TSTR write.

## Startup loop timing comparison — 2026-12-01

Extended the two-cycle ROM/NVRAM control comparison with twelve contiguous
300-cycle windows from 1201 through 4800. The previously built local project
control and the locked passive MAME runtime used the same ROM, zero analog
inputs, fresh NVRAM and no serial input. Both project slice sizes produced
the same dispatch records. Each window retained 100 records without drops,
and every PC, opcode, CCR and cycle tuple matched MAME.

The cumulative capture matches 1,567 dispatches. The new windows are inside
the repeated sequence at 0x09ADE8–0x09ADEE. The later first TSTR write still
differs in timing. Rather than extending the same loop in short windows,
capture its exit and align the bus events that lead to the first TSTR write.
The two-cycle override stays local to the diagnostic.

## Two-cycle startup prefix comparison — 2026-12-01

Two fresh passive MAME runs at the pinned 706dbb73281320c54d7c2f16262c1c3786f2be01
revision reproduced the first 128 startup dispatches and the 123 dispatches
in cycles 483–850. Comparing PC, opcode, raw CCR and cycle against the
previous two-cycle ROM and NVRAM project control yielded exact agreement
for every tuple. Both project slice sizes reproduced both windows.
One additional paired window at 851–1200 matched 116 more dispatches.
All observations used zero ADC inputs, the unchanged local firmware,
no serial stimuli and fresh default NVRAM.

Together the contiguous windows match 367 dispatches through cycle 1200.
This result is limited to the local timing control. The later TSTR/IRQ
differences remain open. Next, bracket the first post-prefix divergence
with equal-size dispatch windows before changing the default model.

## Normal startup NVRAM wait control — 2026-12-01

The instruction at 0x000A44 immediately preceding dispatch 0x000A4A
writes a byte to NVRAM address 0x23492E. A temporary build at
`c89717b660e767110e2e8e892802bb4097824133` repeated the two-cycle ROM
control and changed only NVRAM access to two cycles as well. With the
same unchanged firmware and zero ADC inputs, the project reported
cycle 172 at dispatch index 53 and 482 at index 127. Those two values
match the previously captured [pinned MAME reference](#fresh-normal-startup-mame-comparison--2026-11-30).
The ROM-only control reported 173 and 487 respectively.

Both CPU slices reached 144 million cycles without faults and matched
on startup, TSTR and IRQ observations. The first TSTR write occurred at
cycle 8,276,859. Vector 40 entered 0x0015B8 at cycle 65,456,273 with CCR
0xC0, differing from the pinned MAME entry CCR 0xC4.

The experiment isolates an NVRAM timing contribution. The timing
override is local to the diagnostic. Next, compare the complete prefix
and the first post-prefix divergence with fresh reference captures
before drawing conclusions about the normal firmware path.

## Normal startup ROM wait control — 2026-11-30

A temporary project build at `9785a1b138f77916960e9be05bbe99fe4c2338a0`
returned two cycles for external ROM access. Other bus regions retained
their existing timing. The 1.04 idle-panel inputs and 144-million-cycle
bound matched the preceding project run. Both CPU slice sizes retained
identical startup, TSTR and IRQ observations within this control profile.

Against the [fresh pinned MAME trace](#fresh-normal-startup-mame-comparison--2026-11-30),
all 128 PC/opcode/CCR tuples still matched. The first cycle mismatch
moved from dispatch index 10 to index 53 (both zero-based), PC 0x000A4A,
where MAME reported 172 and the project 173. At the final prefix entry,
MAME reported 482 and the control 487, compared with 639 in the default
project profile.

The first TSTR write moved from project cycle 11,925,102 to 8,360,327;
MAME reported 494,269,750 ns, equivalent to 7,908,316 cycles at 16 MHz.
The control accepted vector 40 at cycle 73,404,055 into 0x0015B8 with
CCR 0xC4, matching the MAME entry flags. The default profile reported
CCR 0xC0. Both project control runs reached the bound without faults or
SCI0 receive reads.

The forced timing was confined to the experiment. Inspect the access
preceding dispatch 0x000A4A and distinguish the remaining bus timing
difference from the observation hooks before proposing a model change.

## Fresh normal startup MAME comparison — 2026-11-30

Rebuilt the locked MAME commit `706dbb73281320c54d7c2f16262c1c3786f2be01`
with the reviewed research patches. Two nine-second runs used unchanged
AN1x 1.04, fresh default NVRAM, default zero analog inputs, no MIDI,
idle panel and a passive DSP profile. Both logs were byte-identical.
Two project runs at `54cf211f45ab5b74c09ed47a3818687f624b81ff` used
the same firmware, zero ADC inputs, no serial stimuli, the idle-panel
profile and 144 million cycles, at 4,096- and 1,000,000-cycle slices.
Their retained boot observations matched across slices.

All 128 initial PC/opcode/CCR tuples matched across engines. The first
timestamp difference was at index 10, PC 0x0009F0, with MAME CPU cycle 38
and project bus cycle 39. This reproduces the earlier
[startup split](#startup-instruction-prefix-and-first-timing-split--2026-11-22).
TSTR values were FF/FB/FF on both. The first write is at 494,269,750 ns
in passive MAME and cycle 11,925,102 in the project.

Both requested and accepted vector 40 first, entering 0x0015B8. MAME
recorded entry CCR 0xC4 and the next dispatch at that handler. The
project recorded entry CCR 0xC0. Later IRQ capture overflowed in both
engines, while the initial records remained retained. The timestamp hooks
and DSP profiles differ. Keep the next controlled comparison around
ASTCR and external ROM fetch timing before extending the window again.

## Normal boot F8 timer acknowledgment — 2026-11-30

On main `20f4ad57e0c16ad7d9c5ad92ad6cbc293bbca7d6`, repeat the
local 1.04 F8 stimulus and no-input control through 129 million cycles,
at 4,096- and 1,000,000-cycle slices. Pair the timer status byte trace
in cycles 128,316,900–128,842,000 with SCI0 SCR byte and word writes
throughout execution. Each input produced identical traces across slices.

| Vector 26 occurrence | ITU TSR0 read | ITU TSR0 write |
| --- | --- | --- |
| first | 0xFD at 128,317,093 | 0xF9 at 128,317,098 |
| second | 0xFD at 128,841,693 | 0xF9 at 128,841,698 |

The F8 pair clears TSR0 bit 2, as in the earlier
[pinned MAME F8 comparison](#sci1-f8-leads-to-an-accepted-itu-overflow-interrupt-in-mame--2026-11-25)
at its different injection time. The no-input control recorded no 0xF9
write. Both profiles wrote 0x00 to SCI0 SCR at cycle 483, with no other
SCR write or SCI0 receive-register read through the bound. The synthetic
F8 diagnostic therefore confirms timer acknowledgment while leaving the
normal MIDI enable condition open.

Continue with a matched normal-startup MAME comparison focused on the
observable settled state and first divergence. Retain the F8 sequence as
a timer control. The previous main macOS check initially failed to obtain
a hosted runner and passed on the second workflow attempt.

## Normal boot F8 timer interrupt — 2026-11-30

On main `7e0e86893764c3e40256938d439fa514f67f498a`, a temporary
observer captured request and acceptance separately for vectors 26
and 57. The local 1.04 idle-panel probe repeated the preceding six
normal-boot controls to 129 million cycles. For each input the IRQ
records matched across CPU slices, with zero drops.

Both SCI1 stimuli requested vector 57 at cycles 127,874,848,
127,879,968 and 127,885,088. The CPU accepted all three into
0x0016CA. Only the F8 sequence requested vector 26, at cycles
128,317,032 and 128,841,320. The CPU accepted these at cycles
128,317,048 and 128,841,648, both into 0x0012AE with CCR 0xC0.
The no-input run recorded neither vector.

A paired F8 continuation capture recorded 15 instructions without
drops. It entered the handler at 0x0012AE, then reached 0x000140 at
cycle 128,317,159 after the handler sequence. No SCI0 receive read
occurred in the original six runs.

The [earlier pinned MAME control](#sci1-f8-leads-to-an-accepted-itu-overflow-interrupt-in-mame--2026-11-25)
used another injection time and reached the same timer vector and
handler. An exact normal-boot runtime comparison remains pending.
Next, trace timer status acknowledgment and the firmware state that
persists after the handler, with focused SCI0 control capture.

## Normal boot SCI1 first-byte dispatch — 2026-11-30

A temporary observer at main `001301b6316e79448ba3d5b1d4769e560ad165ac`
tracked instruction fetches and completed byte writes over cycles
127,874,900–127,875,600. The local 1.04 idle-panel profile used AN3 at
1023 with all other ADC inputs zero. Each input from the preceding
receive control reproduced its trace at 4,096- and 1,000,000-cycle
slices, with all six runs reaching 129 million cycles without faults.

The first RDR byte was read at cycle 127,875,000 in both stimulus runs.
Their fetch traces first separated at cycle 127,875,110. A5 continued
at 0x001764 and was stored at 0x234ECC at cycle 127,875,220. F8 continued
at 0x001758 and wrote 0xFA and 0xFE to ITU TIER0 (0xFFFF66) at cycles
127,875,117 and 127,875,218. The no-input control showed neither write
path in the observed window.

The F8 path agrees in address and write order with the
[earlier pinned MAME control](#sci1-f8-changes-the-itu-overflow-interrupt-enable--2026-11-25).
That comparison used a different injection cycle. Next, follow the
timer request, accepted vector and resumed firmware at the normal-boot
injection point, then check for any ensuing SCI0 initialization.

## Normal boot SCI1 receive control — 2026-11-30

On main `606139e42a378071b311032021f13d2e0568fdbd`, a temporary
probe accepted the existing explicit SCI1 stimulus in the idle-panel
profile. The local 1.04 ROM stayed in swap16 view. AN3 was 1023 and the
other ADC inputs were zero. Two CPU slice sizes each ran three inputs
through 129 million cycles: no input, `A5 5A 00`, and `F8 F8 F8`.
The synthetic frame sequences began at cycle 127,870,000.

| Input | SCI1 RDR read cycles | Returned bytes |
| --- | --- | --- |
| none | none | none |
| A5 5A 00 | 127,875,000 / 127,880,118 / 127,885,237 | A5 5A 00 |
| F8 F8 F8 | 127,875,000 / 127,880,118 / 127,885,242 | F8 F8 F8 |

All runs reached the bound without faults. The transmit byte sequences
were unchanged, SCI0 receive reads were absent, and the
127,700,000–129,000,000 write window had zero drops and no SCI0 control
write. The differing third read cycle distinguishes two synthetic
inputs without establishing their meaning to the keyboard protocol.

The pinned [H8 SCI reference](h83002-sci-mmio-irq.md) supplies the register
and IRQ identities. A matched MAME runtime run remains open. Follow the
first receive-handler branch and subsequent RAM handoff for both inputs
before proposing a normal keyboard response.

## Normal boot SCI1 send continuation — 2026-11-30

On main `6b0efddbc149f6a688532ac7bf55920aee0d532d`, four local 1.04
idle-panel runs compared AN3 values 0 and 1023 with no serial input.
Both CPU slice sizes reached 129 million cycles without faults. The
instruction observer captured 626 fetches from cycles 127,851,150 to
127,854,000. All four traces matched byte for byte.

After the final 0x20 transmit-data write at cycle 127,851,151, execution
continued at fetch address 0x0018B4 at cycle 127,851,154. The next SCI1
status read returned 0x80 at cycle 127,851,177. The firmware continued
through other code and transmitted the second sequence without any
receive-data register read. This shows that an SCI1 reply is unnecessary
to reach the second send in this bounded profile.

SCI1 SCR was written with 0x70 or 0xF0 in the observed interval. Both
values include receive enable in the pinned [SCI reference](h83002-sci-mmio-irq.md).
No matched MAME runtime trace was captured for this interval. The next
local control should inject synthetic SCI1 input during the observed
enabled interval and follow the first receive-data read and dispatch.
A change in firmware behavior would still require identifying the
normal keyboard protocol before modeling a device response.

## Normal boot SCI1 send site — 2026-11-30

On main `3400098088982f7f4f1bf250dc55357dc24d4b3b`, the local 1.04
idle-panel probe compared AN3 values 0 and 1023, all other ADC inputs
zero, with no serial input and a 129-million-cycle bound. An instruction
fetch observer retained three fixed windows around the first and second
SCI1 transmissions. Each ADC setting reproduced byte-identical traces at
4,096- and 1,000,000-cycle slices, with zero drops in the paired SCI write
reports and no faults.

The first window contained the same 150 fetches including their cycle
values in both profiles. The fetch at 0x0018B2 at cycle 127,846,277
preceded the E0 write to 0xFFFFBB two cycles later. The local instruction
decodes as a byte store to the SCI1 transmit-data register. This agrees
with the earlier [PKS payload-path observation](pks-payload-path.md) at
the same last-fetch address. The later windows diverged, consistent with
the measured AN3-dependent timing of the second transmission.

The pinned MAME source remains the reference for the SCI register
contract. A matched runtime trace for these windows is pending.
Follow the continuation after the first transmission, rather than
assuming it is a request for a reply. Establish the branch and receive
state before testing a normal-mode external response.

## Normal boot SCI1 transmit timing — 2026-11-30

At main `80eedcc14ff0b7718eea0258bc090278031b7eee`, the local 1.04
idle-panel probe compared AN3 values 0 and 1023 with the other seven ADC
inputs zero, no serial input and a 300-million-cycle bound. Both CPU
slice sizes reproduced the same observations for each input.

The SCI1 transmit register wrote `E0 00 20` starting at cycle 127,846,279
in all four runs. The next sequence, `E0 00 00`, began at cycle
128,288,457 with AN3 zero and at 128,226,766 with AN3 high. These are
register write times. The 127,700,000–128,500,000 write trace had no
drops. Each run recorded 47 SCI1 status reads and zero receive-data
reads, without drops.

All four bounded ROM fetch traces matched at the six watched addresses.
Each recorded 0x000AD2 at cycle 478 and 0x0008F8 at cycle 11,932,385.
The latter is a shared routine identified by the earlier
[pinned MAME study](#sci0-enable-candidate-check-after-the-sci1-control--2026-11-25).
A fetch alone cannot identify its caller or attribute it to an SCI0
interrupt. The earlier MAME run used a shorter horizon and different
stimulus, leaving a matched runtime comparison open.

Next, capture the caller and branch at the first SCI1 transmission.
Determine whether the firmware waits for an external event before
initializing SCI0, using separate controls for send and receive.

## Normal boot SCI0 firmware sites — 2026-11-30

A local search of the 1.04 ROM in swap16 view found eight aligned
candidates for the H8 direct short byte-store form to 0xFFFFB2. The
search also found three absolute-address instruction candidates targeting
0x23FFB2, which is NVRAM in the project and pinned MAME maps.

A temporary read-only instruction-fetch observer watched all eleven
candidate addresses. With AN3 at 1023 and the other ADC inputs zero, the
idle-panel profile reached the 300-million-cycle bound at both slice
sizes (4,096 and 1,000,000). Both traces contained exactly one fetch,
at 0x000AD2 and cycle 478. The earlier bus trace saw the resulting
0xFFFFB2 write of zero at cycle 483. The second startup block at
0x000C56 also contains a zero write and was not fetched.

The search covers the observed direct encoding and selected absolute
candidates. Indirect and computed-address writes remain possible.
Compare the startup mode and state before the receive configuration
against the pinned MAME reference. Keep the note test gated on an
observed SCI0 receive-enable write and subsequent receive read.

## Normal boot SCI0 control writes — 2026-11-30

A temporary observer on main `db0e670fe03111acfbe5b4b07f605250704d682c`
filtered successful writes to 0xFFFFB0–0xFFFFB5 before counting them.
The local 1.04 idle-panel probe used swap16 view, AN3 at 1023 with all other
ADC inputs zero, and a 300-million-cycle bound. At both slice sizes (4,096
and 1,000,000), the 0x90 stimulus at cycle 250,000,000 and its no-input
control produced the same byte writes without overflow.

| Cycle | Address | Value |
| --- | --- | --- |
| 475 | 0xFFFFB0 | 0x00 |
| 483 | 0xFFFFB2 | 0x00 |
| 491 | 0xFFFFB1 | 0x0F |

A second observer included word writes. Both stimulus runs returned the
same three records without drops. The SCI0 control register kept RE clear,
which explains why the input frame did not start reception in this profile.
The pinned [H8 SCI reference](h83002-sci-mmio-irq.md) likewise gates
asynchronous receive start on RE. This comparison covers the register
contract. The matched-input MAME runtime comparison remains open.

The next measurement follows the startup or mode transition that should
write SCI0 SCR with RE set. Record the branch condition and confirm
reception before extending the probe to a complete MIDI Note On.

## Normal boot AN3 control — 2026-11-30

The local 1.04 idle-panel experiment compared ADC values 0 and 1023
at a 180-million-cycle bound and CPU slices of 4,096 and 1,000,000
cycles. All-zero inputs yielded Battery Low. All-high inputs removed the
warning. At the 1,000,000-cycle slice, raising each channel individually
isolated the effect to AN3. Each run delivered the same 0x90 frame at
cycle 160,000,000 and recorded zero SCI0 receive reads.

With only AN3 high, a repeat at both slice sizes reached 300 million
cycles without faults. Each run delivered ten input events from cycle
250,000,000, and neither captured a receive-register read or returned
to the warning. The wide SCI write trace dropped 1,606 events in each
run, so it cannot establish whether reception was enabled.

The pinned MAME driver source at
`706dbb73281320c54d7c2f16262c1c3786f2be01` matched its recorded SHA-256.
It maps the program ROM and zero-default battery-backed NVRAM, with no
AN3 input configured in that driver. The project's [board trace](FIRST_REAPER_SOUND_PLAN.md#an3-board-input-and-addrd-word-boundary--merged-in-231-2026-11-06)
identifies AN3 as an RC-filtered address line. The forced value is an
experimental input. Board-level voltage and the exact firmware branch
condition remain open. A matched-input MAME runtime comparison is still
pending. Continue by collecting SCI0 control writes without dropped
events and checking receive enable and interrupt state at injection.

## Normal boot SCI0 receive boundary — 2026-11-30

A clean probe built at main `a81a7428de926524f45a0c49f72e1fb12b1683c1` ran the local 1.04
firmware in swap16 view using the idle-panel 16 MHz profile, eight zero ADC
inputs, a 100,000,000 callback limit and a 180,000,000-cycle bound. At each
slice size (4,096 and 1,000,000 cycles), a run with one SCI0 MIDI Note On
status byte (0x90 at cycle 160,000,000) was paired with a no-input control.
This probe accepts one MIDI byte per run. A complete Note On remains to be
tested after firmware reception is observed.

All four runs reached the cycle limit without faults and ended with
`Battery Low` on the LCD. Input cases consumed ten scheduled line events;
controls consumed zero. All four recorded zero SCI0 SSR/RDR reads and
zero SCI0 writes in the 159,900,000–160,100,000 observation window,
with zero drops. A separate startup write capture saw the SCI0 control
register written with 0x00 at cycle 483. Its later coverage is incomplete
because other SCI traffic overflowed the capture.

Next, identify the firmware condition for Battery Low and capture SCI0
control writes in successive bounded windows. Compare matching startup
inputs with the pinned MAME reference before attributing the missing
receive read to the warning or changing the model. No end-to-end note or
physical hardware result was established.

## T7 post-reply host writes — 2026-11-30

On main `8bc65b221186812f0b77d00d5976ad19ca2e39cf`, a local read-only
AN1x 1.04 run traced MEG byte and VOP3 word writes from cycle 135,730,000
through cycle 180,000,000. The 16 MHz panel experiment used eight zero
ADC inputs, chord end at cycle 92,700,000 and a 34,000,000-cycle menu delay.
The SCI1 reply was injected at cycle 135,730,000.

| Cycle | Device | CPU address | Value |
| --- | --- | --- | --- |
| 139,166,520 | MEG | 0x400001 | 0x50 |
| 139,167,368 | MEG | 0x400013 | 0xFF |
| 139,179,438 | VOP3 | 0x440000 | 0x001A |
| 139,179,456 | VOP3 | 0x440016 | 0x0800 |

Both runs with reply `AA505F` and CPU slices of 4,096 and 1,000,000 cycles
produced these four events and ended at `07;OUTL / Doing1k`. The 4,096-cycle
slice with altered reply `AA505E` produced an empty trace and ended at
`06;MIDI / NG`. All three runs reached the cycle bound without faults.

The MEG adapter decodes the addresses as offsets 0x00 and 0x09. The first
selects entry 0x50 and the second stores 0xFF in that entry's byte bank.
This profile implements register storage. The existing pinned MAME
comparison covers the VOP3 pair, and the [MEG map](meg-host-write-adapter.md)
documents the separate source comparison. The T7 diagnostic still leaves
the changing test tone and hardware behavior unverified.

Continue with a normal-boot SCI0 note and a no-note control at the same
cycle bound and both slice sizes. Record reception and the first
firmware-visible divergence before choosing another peripheral change.

## T7 register producer control — 2026-11-30

The local interpreter trace recorded one scheduled write to R2 every
512 DSP steps, at program step 0x00, with the same value in both CPU
slice sizes. The previously captured step-0 coefficient divided by
256 yields the observed operand 56.59375. No trigger-path write
to R2 was recorded in the instrumented run.

An independent ROM-free program loaded signed coefficients 256, -512
and 0 into a synthetic class-1 instruction. Both interpreter and JIT
returned 1, -2 and 0 in R2. The focused serial I/O check passed.
The pinned MAME T7 comparison still records the update to step 0x1A.
Next, correlate the CPU coefficient writes with the DSP state that
should generate a changing test signal, and retain the separate SCI0
normal note milestone.

## T7 reset clock and index operand — 2026-11-30

With the experimental clock advanced from reset, two project slice
sizes reached the T7 observation bound without faults and produced
417,900 passes per chip. The local table was supplied to table reads
after the T7 write as in the late-clock experiment. Both runs
reproduced the same constant T7 samples and index value 7. The reset
clock also exposed nine saturated slot-2 samples before T7.

A follow-up trace measured all 64 observed executions of index step
0x04 with DSP register 2 at 56.59375 and gain 1/2048. The observed raw
result is their product. This shifts the next observation upstream of
index rounding: trace the producer of register 2 and any T7 parameter
that should update it. The pinned MAME T7 register trace remains the
firmware comparison point. No 1 kHz tone has been established.

## T7 constant table index — 2026-11-29

A late-clock interpreter probe supplied the unchanged local 64 Ki-word
table to table-relative reads after the T7 coefficient write. The
experimental conversion interprets each little-endian word as signed and
divides by 256. The two positive slice sizes produced identical traces.
Slots 0 and 8 each emitted 362 samples with a constant nonzero value.
The altered echo control stayed silent. The fixed values do not show
the requested 1 kHz tone.

The instrumented index writer at step 0x04 queued index 7 on all 64
observed passes after the coefficient update. The raw value reaching the
quantizer stayed constant as well. Changing index rounding alone would
not explain this observation. Next, trace the accumulator and operand
feeding step 0x04, and compare advancing from reset with the late start
before proposing a device model change. The paired pinned MAME T7
register trace remains the firmware comparison point.

## T7 table address and stimulus control — 2026-11-29

The RAM trace prints hexadecimal addresses. The three words are
0x0007, 0x1017 and 0x3827. The previous decimal interpretation
explains why only the first injected word was read. All three
instructions use table-relative addressing with an index. The local
table image described in an1x-clock-and-table-rom.md has nonzero
words at all three addresses.

An interpreter-only diagnostic substituted synthetic values +0.25,
-0.5 and +0.125 at those three reads. Both CPU slice sizes reproduced
the same trace. On pass 539, slot 0 emitted 0.0078125 in core units,
slot 8 emitted 0.125 and slot 2 stayed zero. The zero-table control
was silent. This establishes sensitivity to table input. The next
test loads the local table through a read-only path and checks the
numeric scaling and slot routing. The synthetic data proves neither
hardware timing nor firmware-driven musical output.

## T7 delay RAM capture — 2026-11-29

The late-clock local interpreter trace captured 64 delay RAM reads at
steps 0x03, 0x07 and 0x12 following the T7 coefficient update. Word
addresses 0x0007, 0x1017 and 0x3827 all returned zero. The next 64 observed
products at step 0x1A were zero, and both outgoing slots 0 and 2
were zero at every recorded emission. Two CPU slice sizes produced
identical traces. The later output emissions use cell 2 after the
step 0x1A result lands. Its earlier nonzero value at entry does not
reach those outputs in this window.

The pinned MAME comparison still identifies the T7 register writes.
Next, trace the initialization and address mapping of the three delay
RAM words, including whether the missing table ROM feeds them.
Keep a synthetic nonzero-input control separate from firmware PCM.

## T7 coefficient state and serial route — 2026-11-29

A temporary local observer took register snapshots at CPU cycles
139,179,450 and 139,179,480 around the T7 coefficient write. The
correct echo changed one byte of the 14,340-byte snapshot: chip 0's
step 0x1A coefficient became 0x0800. Both positive slice sizes gave
the same final snapshot. The altered reply matched the pre-write
snapshot. All four runs reached their bounds without a CPU fault.
The pinned MAME register trace supplies the matching write boundary.

The pinned VOP3 decoder uses cell 1 as the multiplicand at step 0x1A,
then schedules its result into cell 2. Steps 0x1E and 0x40 route cell 2
to serial slots 0 and 2. Earlier steps 0x08, 0x0C and 0x17 can write
cell 1 from the capture path in this model. Next, isolate the capture
producer and inspect the effective cell values during a sample pass.
The register snapshot does not contain those dynamic values.

## T7 late sample clock — 2026-11-29

A temporary instrumented build began sample stepping at CPU cycle
139,000,000. It advanced at 48 kHz before VOP3 register accesses
and drained to the final peripheral cycle near 150,000,000. Both
correct-echo runs (4,096 and 1,000,000 cycle slices) and the altered
reply control completed without a CPU fault. Each chip executed 33,000
sample passes. All 16 serial slots on both chips stayed at zero.
The local report hashes are in the ledger.

The locked MAME trace and project trace identify the same writes.
The pinned VOP3 implementation interprets register 0x00 as SELECT
and 0x0B as COEF, so the pair selects step 0x1A and stores its
0x0800 coefficient. Next, observe the uploaded instruction at that
step and its destination, plus any trigger or serial routing dependency.
This late-clock result covers the measured interval and does not
establish the behavior of a clock active from reset, hardware output,
or normal MIDI playback.

## Clocked VOP3 serial output control — 2026-11-29

The synthetic serial program produces normalized slot 0 samples
0, +0.25, -0.5 and 0 at 48 kHz, one pass after the matching input.
Other slots and a separate silent chip remain zero. Advancing twice
to the third sample edge produces only one tick at that time.
The four focused CTest groups passed. The pinned MAME T7 readout
remains the firmware register reference. Next, connect an explicit
sample clock to the bounded firmware probe and compare T7 to the
altered-reply control.

## VOP3 sample edge ordering — 2026-11-29

The standalone bridge test uses a synthetic envelope and a 48 kHz clock.
The third sample falls at 62,500 ns. A rate write before that edge changes
the envelope word to 0x0140, matching the closed-form calculation. Advancing
to the edge before applying the write leaves the word at zero. Both paths
step each chip exactly three times, with no change in chip 1's envelope.
The clock test and both Python timing variants passed. The earlier paired
T7 register trace remains the pinned MAME firmware reference. Next, verify
the serial sample route with a known ROM-free output and a silent control.

## Paired T7 register writes — 2026-11-29

The pinned MAME research build ran for eight seconds with fresh NVRAM
and the default service panel waveform. Local driver instrumentation
scheduled SCI1 8N1 bits at 16 MHz, starting at cycle 101,000,000 with
512 cycles per bit. Two correct AA 50 5F runs produced byte-identical
logs. The altered AA 50 5E control used the same schedule.

The correct reply added two full word writes on chip 0. MAME records
`0x001A` to `0x440000` at 6,462,870,750 ns (PC `0564B4`) then
`0x0800` to `0x440016` at 6,462,871,500 ns (PC `0564BE`).
Both are absent in the altered control after the shared DSP prefix.
Correct and altered counts were 9,242 and 9,240, with zero drops.
The project observed the same address, width, value and order at
cycles 139,179,438 and 139,179,456. The inter-write spacing is
12 equivalent 16 MHz cycles in MAME and 18 project cycles.

The next probe verifies a sample clock and equal-time ordering using an
independent ROM-free output program before measuring T7 samples.
This comparison covers register transactions. PCM and normal SCI0 MIDI
remain open. The ledger records the local executable and trace hashes.

## Project T7 VOP3 write boundary — 2026-11-29

A temporary local observer on the #371 main tree logged word writes
forwarded by the probe to the VOP3 sink, from cycle 135,730,000
through 150,000,000. With the correct T6 reply, both slice sizes
(4,096 and 1,000,000) logged `0x001A` at `0x440000` in cycle
139,179,438, then `0x0800` at `0x440016` in cycle 139,179,456.
The altered reply logged no writes in that interval. These are
project observations. The pinned MAME T6 echo result is the upstream
control for the diagnostic reply. A paired T7 register trace remains open.

The project service profile uses the register-only research sink.
Both VOP3 sample-pass counters remained zero. Next, compare the
two register writes against the pinned MAME T7 path, then test a bounded
sample clock with an independently checked ROM-free output program.
Normal SCI0 MIDI and REAPER playback remain open.

## Project T6 echo and T7 transition — 2026-11-28

After the timed T6 selection, the local probe sends the three diagnostic
SCI1 frames at cycle 135,730,000, with 512 cycles per bit. Firmware reads
the three expected bytes from `0xFFFFBD` at cycles 135,735,128,
135,740,118 and 135,745,239. At the 150-million-cycle bound, both correct
reply runs show `07;OUTL / Doing1k`. An altered last byte (5E) and no
reply leave `06;MIDI / NG`. The compared SCI observers have zero drops.
These distinguish reply acceptance in the service profile. The pinned
MAME control from November 27 recorded OK for the correct reply and NG
for the negative controls. The project observation captures the later
test transition and does not establish PCM output or normal SCI0 MIDI.

The next measurement follows the T7 output command path and independently
checks whether a real DSP sample stream is produced. The normal SCI0
note input remains a separate first-sound requirement.

## Project T6 request and timeout — 2026-11-28

On the #369 baseline, releasing the boot chord at cycle 92,700,000
allows the menu scan to resume at 113,004,001. The original fixed menu
pulses finish earlier. With a 34-million-cycle menu delay, the project
selects 06;MIDI and executes T6. Two runs through 150 million cycles
at slices of 4,096 and 1,000,000 produce the same SCI1 TDR bytes
`AA 50 5F` at cycles 135,643,472, 135,645,139 and 135,648,332.
Both display NG without a reply and have zero SCI observer drops.
A cut at 132 million cycles already shows 06;MIDI with no request yet.
The undelayed run reaches 01;RAM.

The pinned MAME no-frame control sends the same byte sequence and also
shows NG, with different reset-relative timing. The next comparison
schedules the diagnostic echo relative to the project request and tests
correct and altered replies. Normal MIDI through SCI0 remains a separate
milestone. The ROM remained local.

## Direct upper ADC scan in service mode — 2026-11-28

A local ADC tap on pinned MAME records byte writes `23` and `37` at
`0xFFFFE8` on cycles 63,483,082 and 63,483,532, followed by continued
conversion activity and a bank change. The project now accepts an upper
scan directly after the AN3 single conversion, retaining ADDRD until
the next conversion updates it. Independent ROM-free checks cover the
byte address, previous and new results, ADF, sample deadlines and split
execution. The three focused CTest groups passed.

Two local firmware runs with the held chord reached 112 million cycles
without an access fault. Both sampled AN4 first at cycle 92,666,318 and
retained the same LCD bytes (`Test Mod` and version text). The unchanged
firmware stayed local. The next comparison matches the post-start ADC
sequence and LCD byte writes, then releases the chord and tests selection.
The bounded service profile has yet to demonstrate T6 or normal MIDI.

## Service panel P6 mapping — 2026-11-28

Two runs per implementation reproduced the same raw P6 sequence
`7C 7A 7E 79 7D 7B 7F 78` in bounded local observers. The pinned MAME
research profile maps P6.2, P6.1 and P6.0 to selector bits 0, 1 and 2.
The project service profile used the low bits in place. Applying the
same mapping to the project service profile gives scan order 0–7 and
the same active-low values at the same scan positions.

Two local unchanged-firmware runs at slices of 4,096 and 1,000,000
cycles reached the partial LCD text `Test Mod` and stopped at the same
one-byte write of `37` to `0xFFFFE8`. They differed only in completed
slice cycles and callback count. The focused ROM-free test passed for
all eight selectors, checking the byte value, read cycle, CPU context
and continuation. Next, compare the faulting write with the locked MAME
device map and follow the service entry only after explaining it.

## Matched held panel input — 2026-11-28

The project at the #366 merge and the source-locked MAME research build
both held SF and SG from reset through the seven-second observation.
The panel at 0x680000 returned F7 for selector 5, 77 for selector 6 and FF
for the other selectors. The project scanned in order 0,4,2,6,1,5,3,7 and
MAME in order 0,1,2,3,4,5,6,7. Project reports at 4,096 and 1,000,000
cycles per slice differed only in callback count. Two MAME repeats used
fresh NVRAM and produced identical logs. The ledger records their hashes.

Starting at EA96 after the selector-5 read, 55 dispatches matched in PC,
opcode and raw CCR. At the next EA96, the project had read selector 3
(FF, cycle 92,383,513, CCR 29), while MAME had read selector 6
(77, cycle 63,026,372, CCR 21). The compared windows had zero drops.
Trace the raw P6 writes and selector mapping before interpreting the
downstream service-mode decision. The project still displayed Welcome.

## Held panel chord control — 2026-11-27

Two project runs built from `569777745de854016656841bf977e990ed96914d` used the
same local firmware, swap16, eight zero ADC inputs and a chord held through the
112-million-cycle bound. The 4,096- and 1,000,000-cycle slice reports differ only
in callback count. Both record zero observer drops, 128 pressed reads, no CPU
fault and a final Welcome display. The ledger records the executable and report hashes.

The project now reads selector 5 as `F7` at cycle 92,383,136 and selector 6 as
`77` at cycle 92,382,525. These values match the previously recorded pinned MAME
samples by selector. From the selector-5 read, dispatches EA96 through EAA6 match
the pinned trace in PC, opcode and CCR, including CCR `21` at EA9A. The read
order still differs. This control compares sampled bytes using different chord
release schedules. The next comparison needs an identical held waveform and
the downstream decision state to find where the paths separate.

PR #365 merged as `569777745de854016656841bf977e990ed96914d`. All five checks
passed on its final head and on the merge commit. The ledger contains the
check links and review observations.

## Project and pinned MAME panel scan contexts — 2026-11-27

This bounded local candidate extends the experimental T6 panel profile with
per-read CPU context in the project probe and a source-only panel observer for
the exact MAME source lock. It also makes the active-low row masks and panel
window selectable for independent synthetic tests. The observer only installs
in an explicit panel profile or trace run. No firmware, production host path,
GUI, license choice or distribution behavior changes.

The unchanged local firmware image SHA-256 is
`4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe` and it
remains outside the repository. The MAME source lock remains at commit
`706dbb73281320c54d7c2f16262c1c3786f2be01`; its prepared research chain now
contains 18 source-only patches. The project probe binary SHA-256 is
`179d366c20d0ef8dc7c19733d5756c812c87396f9fcc36dcaf8fc84709b9d89d`, and the
instrumented MAME binary SHA-256 is
`225686e9e362c08123c81ad72ca17c1da4d4fa4adca3e574eb187d563dbc6414`.

Two project runs at 112 million cycles, with 4,096- and 1,000,000-cycle slices,
reproduce the same eight first-read records with no observer drops or CPU fault.
The selector order is `0,4,2,6,1,5,3,7`, beginning at cycle `92381680`; the
scan instruction context is PC `EA92`, previous PC `EA90`, opcode/state `6A28`,
raw CCR `29`. The initial chord is already released at this point, so selector
5 returns `FF`. The exact source-locked MAME observer produces the same eight
events in repeated runs; its selector order is `0,1,2,3,4,5,6,7`, beginning at
cycle `63025100`. Its selector-5 read at `63026112` returns `F7` while the
reset-relative 4.2-second chord is still held. The CPU dispatch immediately
before both reads is at `EA90` with opcode `6A28` and raw CCR `29`. MAME's
read tap reports PC `EA96`; its following dispatched instructions include
`EA96/17D0`, `EA98/1710` and `EA9A/6EE8`. In the project trace, `EA9A` has raw
CCR `25` after the different sampled byte; MAME records `21`. This is
consistent with the inputs being sampled on different sides of the same
release schedule, and is not evidence of a CPU semantic defect.

The first scan difference is `29,356,580` cycles (about `1.834786` seconds at
16 MHz). A project control that held the chord to the 112-million-cycle bound
still read the panel 128 times and left the LCD at Welcome without a CPU fault.
That rules out the simple claim that extending the chord alone explains the
service decision. The MAME context window contains 125 dispatches with zero
drops; the matched project context window contains 74 with zero drops. The
bounded JSON reports are SHA-256
`805e1f968ab2502773cddd9e7a963d51812a4c844f29a600afc0eef304499e7c` (project,
4,096-cycle slices) and
`34cd43ace59ae4c971fe786eb8f0a7b4d5a83d6768a31c4f578ed958dfed003c` (project,
1,000,000-cycle slices). Repeated MAME run G's log SHA-256 is
`64a15db36769ff7ff9b7683897b00c182594483187934a7c97d730c99188c2e9`; run F
is byte-identical. Earlier same-binary runs B and C also reproduce the eight
panel events (log SHA-256 values `5f6ff35414eba6a2a3a1bc90486174829f7cc57cb490e0fc695f7e7b785f4595`
and `8d8c8fd76c3061881e683383e7306a3532be05dfd35d38c702c624779cea07d7`).

The #362 panel timing entry records SF/SG reads at `63380504` and `63380764`.
The corresponding selector-5/6 reads in these exact-source repeats are
`63026112` and `63026372`, exactly `354392` cycles earlier in both cases. The
older executable identity was not recorded, so this provenance discrepancy
remains open; neither value is silently replaced. The next
experiment repeats the reset-aligned 4.2-second waveform and adds a matched
held-through-project-scan control, then compares the complete scan decision
context. No Test Mode, normal MIDI, firmware-driven audio, DSP output or REAPER
acceptance is claimed.

Validation on the submitted PR #365 head `2a9f73e962b677716d702d1494adc1aaa38d9537`:
the focused `yamanix_an1x_boot_probe` CTest passed 1/1, the Python suite passed
147 tests, repository audit checked 706 files and 201 upstream identities,
license coverage checked 236 files and five license texts, and
`git diff --check` passed. The original archive preflight matched the locked
MAME commit, applied all 18 patches and verified 14 prepared files without
modifying the archive. The exact PR head passed Linux, macOS, Windows,
initial-decode MSan and MAME research checks (runs `46058037008`,
`46058037056` and `46058037012`). The PR remains open pending exact-main
checks after merge. No review submissions, comments or unresolved review
threads were present; the active ruleset requires zero approvals and resolved
threads. Legal clearance and binary distribution remain false/not verified.

## Project panel timing control — 2026-11-27

The experimental T6 panel profile delivers active-low SF/SG values via
the upper byte at 0x680000, selected by P6 output. Existing idle and
strict profiles are retained. The bounded probe reports per-selector
counts, first cycles, pressed reads and final LCD DDRAM. ROM-free
instruction tests compare selector values and release behavior at
three slice sizes.

With unchanged local firmware 1.04, swap16, eight zero ADC inputs,
112 million cycles and slice 4096, the original reference schedule
yields five pressed reads and final LCD Welcome. First SF and SG reads
are at 92,383,136 and 92,382,525 rather than the pinned reference's
63,380,504 and 63,380,764. Holding the chord until the project bound
yields 128 pressed reads but still Welcome; both complete without a
CPU fault. This is a timing difference, not a demonstrated explanation
of the remaining branch. Next compare the startup panel scan
instruction locations and its result/decision before attempting T6
selection. No normal MIDI or sound acceptance is claimed.

## T6 accepts a synthetic SCI1 echo — 2026-11-27

The pinned MAME reference used in the [receive handoff](#t6-diagnostic-sci1-receive-handoff--2026-11-26)
was rebuilt with a local RXD1 stimulus and RAM taps. With the same seven-second
panel schedule, fresh NVRAM and unchanged local firmware, send contiguous
8N1 frames AA 50 5F at cycle 101,000,000 (512 cycles per bit).
Repeat twice, change only the last byte to 5E for a negative control,
and omit all frames for a timeout control. An initial scheduler error
repeated a frame; those runs are discarded. The corrected binary SHA-256
is recorded in the ledger. SCI access observer drops are zero in all four runs.

| Observable | Cycle | Value |
| --- | ---: | --- |
| First receive buffer state | 101005076 | 0x234948 = 01 |
| Second byte stored | 101010208 | 0x23494A = 50 |
| Third byte stored | 101015328 | 0x23494B = 5F / 5E |
| Receive complete | 101015346 | 0x234948 = 81 |
| Result bytes copied | 101044190–101044222 | 0x23C8D8–DA = AA 50 5F / 5E |
| Correct reply display | 101048102–101049242 | OK |
| Altered reply display | 101048102–101049242 | NG |
| No-frame display | 103416108–103417248 | NG |

The two correct runs have identical filtered SCI, result-RAM and LCD
streams. This distinguishes data acceptance from the timeout path.
SCI0 has no RDR reads; the positive test is a synthetic SCI1 service
response, not proof of physical MIDI loopback or normal note playback.
Next, reproduce the bounded T6 receive/result controls on the project
machine and compare the first differing event. Keep the normal SCI0
enable path and first firmware-driven audio acceptance open.

## T6 diagnostic SCI1 receive handoff — 2026-11-26

Extend the [T6 timeout control](#t6-result-timeout-counter-measured--2026-11-26)
with a single synthetic A5 frame starting at nominal cycle 101,000,000,
512 cycles per bit, driven into RXD1. Use two input runs and a same-binary
no-frame execution control. Tap the existing result RAM words and
0x234948–0x234949 and 0x234A64–0x234A65, applying the same cycle filter.
The SCI1 RDR observer records A5 at cycle 101,005,004. The input dispatch
windows at 101,005,060–101,005,360 contain 44 matching records, zero drops.

| Cycle | Normalized RAM byte | Value | Reported MAME PC |
| --- | --- | --- | --- |
| 100,913,202 | 0x234948 | 00 | 0x06BB54 |
| 101,005,076 | 0x234948 | 01 | 0x00181A |
| 101,005,084 | 0x234949 | A5 | 0x001820 |
| 101,005,094 | 0x234A64 | 02 | 0x001828 |

Only the initial clear is present in the no-frame control. The two
input runs reproduce the same handoff and still expire the timeout,
at cycle 103,413,240. NG starts at 103,416,690 instead of the control's
103,416,108. The test byte therefore reaches a separate receive state
and buffer, while the measured result remains NG. SCI0 SCR stays zero.
Next, identify the receive parser's expected sequence and observe its
state transitions with a source-derived diagnostic input. Hardware
reply semantics and the normal SCI0 path remain unverified.

## T6 result timeout counter measured — 2026-11-26

The restored reference from [the result-state measurement](#t6-result-state-reads-reproduced-on-the-restored-reference--2026-11-26)
adds a word tap at 0x23C8DC using the same cycle filter and seven-second
panel schedules. Two T6 execution runs agree on 45 counter accesses
and the 99 original result-state accesses. The selection-only control
records 52 counter accesses. The three expected SCI1 transmit bytes
and the NG display are reproduced in the execution runs.

The word at 0x23C8DC receives 0014 at cycle 100,915,158, reported
PC 0x06BB82. The related state byte 0x23FFAB changes from 01 to 02 at
100,915,190. The recurring RAM path at 0x069F86 and 0x069F8A reads
and decrements the counter. At cycle 103,412,652 it reads 0001;
at 103,412,658 it writes 0000. The subsequent bit operation at
0x069F92 sets bit 6 of 0x23FFA8 at 103,412,676. The result routine
observes that flag before the NG LCD write. The counter control
never loads 0014 and never reaches zero within the measured window.

This establishes the observed timeout path without receive data.
Next, inspect the SCI1 receive handler under the service-test state,
using a single diagnostic byte and no-frame control to identify
whether the handler writes the result bytes or a separate buffer.
The timeout measurement does not establish the real reply protocol,
SCI0 enable, or firmware note handling.

## T6 result-state reads reproduced on the restored reference — 2026-11-26

Rebuild the locked MAME source archive using its verified 17-patch
chain and the local panel schedule from [T6 execution](#t6-executes-and-reports-ng-without-midi-loopback--2026-11-25).
Two fresh seven-second execution runs reproduce the three SCI1 TDR
writes and NG timestamps from the previous measurement. The selection-only
control still sends no SCI1 bytes. The rebuilt reference records dispatches
in the service routine range 0x069000–0x06DFFF and reads and writes
of aligned words 0x23FFA8–0x23FFAB between cycles 100,039,000 and
103,420,000. The two execution runs have identical filtered streams,
including 99 RAM access records. The selection-only control has 243.

The final result path reads byte 0x23FFAB as 02 three times at cycles
103,413,338, 103,413,352 and 103,413,366. The byte at 0x23FFA8 reads 40
at 103,413,382 and is cleared at 103,413,420. Byte 0x23FFAA subsequently
changes from 01 to 02 and is read as 02 at 103,413,630. The NG LCD
write follows at 103,416,108. The tap masks distinguish the two byte
lanes. These observations identify result-state processing but do not
establish the meaning or source of the status values. Next, trace
who produces these values before the result routine and whether the
SCI1 receive handler can change the outcome. Do not infer a reply
format from the result bytes alone.

## T6 documentation merge and README update — 2026-11-26

The #355 squash initially returned HTTP 502 although its exact content
was already present on main. Both missing main workflows were dispatched
and passed. The branch was subsequently updated from main and all four
checks passed on that new head, allowing the normal squash merge. The
resulting main and the subsequent #356 README simplification passed all
four checks. The local MAME archive also passes the locked 17-patch
preflight. The T6 receive or timeout branch remains the next research
question.

## T6 sends three bytes on SCI1 before NG — 2026-11-25

Repeat the [timed T6 execution](#t6-executes-and-reports-ng-without-midi-loopback--2026-11-25)
twice and the selection-only control once on the pinned MAME profile.
Record the structured SCI stream, timestamp LCD data on the CPU timeline
and log dispatch PC and CCR during cycles 100,039,130–100,110,000.
Use the same fresh NVRAM, seven-second horizon and no loopback.

The STORE read occurs at cycle 100,039,132. Both execution runs send
`AA 50 5F` via SCI1 TDR at nominal cycles 100,913,444, 100,914,608
and 100,918,222. Convert the SCI observer's nanosecond timestamps
at the configured 16 MHz rate. Both runs have zero SCI1 RDR reads
and display `NG` starting at cycle 103,416,108. The selection-only
control has no SCI1 TDR writes and no `NG`. Both execution streams
match. The SCI0 SCR remains at the observed reset value.

This identifies the SCI1 exchange before the display result. It does
not establish a reply format or the exact failure condition. Next,
follow the firmware branch between the SCI1 transmission and the
LCD result, recording any receive flag or timeout that it tests.
Use that evidence alongside the service schematic before modeling
a reply or treating T6 as an SCI0 diagnostic.

## T6 executes and reports NG without MIDI loopback — 2026-11-25

Use the [panel chord](#the-panel-chord-enters-test-mode-in-mame--2026-11-25)
in the pinned MAME control with fresh NVRAM and unchanged AN1x 1.04.
Follow the local Yamaha Service Manual, PDF pages 19–20, which specifies
PROGRAM plus to select tests and STORE to execute them. Use the panel
schematic's SF/S7 for STORE. Hold the startup chord until 4.2 seconds.
From 5.0 seconds, apply five plus presses of 100 ms at 200 ms intervals.
In the execution runs only, press STORE from 6.20 to 6.32 seconds.
Run for seven seconds with no external MIDI and no loopback.

The LCD stream reaches `06;MIDI` in all three runs. The two STORE
runs subsequently display `NG` and reproduce identical panel, LCD and
SCI0 records. The selection-only control has no `NG`. All three runs
observed only SCI0 SCR `00` at reset and zero RDR reads. The two
execution runs have no SCI0 TDR access in the structured SCI stream.
Executing this test without loopback therefore does not demonstrate
SCI0 enable. The observed result may precede serial setup or use a
different signal path.

Next, trace the T6 routine from STORE to the first failure condition.
Log the operand and compare a documented loopback stimulus only after
identifying which pin or register the firmware actually checks.

## The panel chord enters Test Mode in MAME — 2026-11-25

The local Yamaha AN1x Service Manual (PDF pages 19 and 51–52, drawings
8811454 and 8811456) specifies holding 0, minus and plus at power-on.
The panel diagram maps SW20 to SG/S4, SW21 to SG/S8 and SW22 to SF/S4.
On the DM diagram P62, P61 and P60 drive PNSA, PNSB and PNSC. IC20 and
the transistor stages select the active-low strobe. IC19 maps S1–S8
onto D8–D15 for the upper byte at `0x680000`.

Use the same pinned MAME configuration as the
[dispatcher initialization trace](#sci0-dispatcher-initialization-and-a-service-mode-control--2026-11-25).
The temporary probe records Port 6 writes and supplies the upper byte
only during panel reads. Hold the chord throughout both six-second
runs. For selectors 5 (SF) and 6 (SG) return `F7` and `77`
respectively. Return `FF` on all other selectors and in the same-binary
idle control. The early scan at reported PC `0x00EA96` visits all eight
selectors. It receives `F7` at 63,380,504 and `77` at 63,380,764.
The control receives `FF` at the same points.

The two pressed runs produce identical panel and LCD data streams.
The LCD data contains `TestModeV1.04` and `01;RAM`; the idle control
contains neither. This establishes the service entry input and its
firmware outcome in MAME. Next, release the chord after the boot scan,
select and execute T6 with timed panel events, and observe SCI0.
This run does not test the MIDI loopback or normal firmware note input.

## SCI0 dispatcher initialization and a service-mode control — 2026-11-25

The [SCI0 candidate check](#sci0-enable-candidate-check-after-the-sci1-control--2026-11-25)
located a shared dispatcher that references RAM at `0x22B80A`. Add a
temporary MAME write tap at `0x22B80A–0x22B813`, exclude
side-effect-disabled accesses, and record cycle, reported PC, address,
data and mask through cycle 96,000,000. Two six-second idle-panel runs
with fresh NVRAM and no serial stimulus produce identical streams of
41,024 writes. The first writes clear `0x22B80C` at cycle 8,262,754
(reported PC `0x000892`) and `0x22B80A` at 8,262,758 (reported PC
`0x000894`). The early writes at `0x0002BA` and `0x0002BE` link
words in the same RAM range. These observations identify initialization
and subsequent traffic. They do not identify a write enabling SCI0.

The local Yamaha AN1x Service Manual, PDF pages 19–20, describes a
power-on panel chord to enter Test Mode and a T6 MIDI loopback test using
MIDI OUT and IN. This gives the next experiment a documented trigger and
an observable outcome. First identify which panel inputs represent the
chord and confirm the LCD reaches Test Mode. Then select T6 and monitor
SCI0 SCR, TDR and RDR with a loopback control. The service test would
provide a reference for a reachable SCI0 enable path. Normal boot and
note handling remain separate.

## SCI0 enable candidate check after the SCI1 control — 2026-11-25

The [paired SCI1 F8 experiment](#yaman1x-reproduces-the-sci1-f8-overflow-path--2026-11-25)
provides a control for serial receive and ITU overflow. For SCI0, inspect
the unchanged local AN1x 1.04 using the pinned MAME H8 disassembler.
Two confirmed direct SCR writes at `0x000AD2` and `0x000C56` load zero.
The apparent `FFFFFFB0` literals at `0x02673E` and `0x02686C` are added to
ER6 before the next call. The literals alone do not establish an access
to the SCI0 MMIO range. The SCI0 interrupt vector entries 52–55 share
a call to `0x0008F8`. This is a candidate for inspecting vector dispatch
and initialization, rather than treating the vector table as proof that
the SCI0 source is enabled.

Repeat six seconds on the pinned MAME idle-panel control with fresh
NVRAM, no external MIDI and two synthetic F8 runs plus a no-frame run.
Observe all SCI0 SCR writes and RDR reads, and the candidate dispatch
PCs `000AD2`, `000C56`, `0008F8`, `02673E`, `02686C` and the
unconfirmed direct-store opcode matches `01432C`, `0183C0`, `02148E`,
`02361E`, `02415E`, `0388BA` and `058BCC`. In all three runs only
`0x000AD2` dispatches among those PCs, at cycle 362. Its write supplies
SCR `00`, and there are zero RDR reads. The three filtered streams
match. This bounded probe cannot rule out indirect or unexecuted paths.

Next, trace the common vector dispatch initialization and identify a
specific boot or service-mode condition to test before running another
SCI0 trace. Keep the external MIDI milestone open. The existing F8
trace is a reproducible control for SCI1 and does not establish the
SCI0 enable condition.

## YamAN1x reproduces the SCI1 F8 overflow path — 2026-11-25

Use main after [#349](https://github.com/RobCZart82/YamAN1x/pull/349)
with the two-cycle project control, idle panel, eight zero ADC inputs,
unchanged local AN1x 1.04 and DSP sample advancement disabled. In a
temporary probe, keep the existing 512-cycle 8N1 frame generator and
route the diagnostic frame to RXD1. Start it at cycle 91,000,000 and
run to 91,200,000 at slices of 4,096 and 1,000,000. Also run a no-frame
control. Filter the IRQ observer from cycle 91,000,000 to vectors 57
and 26 and locally log byte reads and writes at `0xFFFF66–0xFFFF67`.
The probe edits are local and the public MIDI input remains on RXD0.

Both project input reports agree apart from callback count. The
control has no observed vector-57 or vector-26 event in the filter.
The project accepts SCI1 RXI at cycle 91,005,064 with handler
`0x0016CA` and CCR `C0`. The SCI1 RDR read of `F8` at 91,005,160
matches pinned MAME, as do all four measured TIER accesses around
the F8 branch. Both request vector 26 at 91,100,208 and report
handler `0x0012AE` with CCR `C4`. The request and acceptance
observers have separate hooks. The acceptance records differ by
two cycles, 91,100,592 on the project and 91,100,594 on MAME.
Both read TSR `FD` at 91,100,624 and write `F9` at 91,100,628.

The measured project window has no SCI0 SCR write. The comparison
supports the synthetic SCI1 receiver and timer path. It does not
establish a keyboard response or the cause of SCI0 remaining off.
Next, locate candidate firmware writes enabling SCI0 SCR and work
backward to an observable branch or board input that can be tested
on both engines. Preserve the F8 path as a control.

## SCI1 F8 leads to an accepted ITU overflow interrupt in MAME — 2026-11-25

Repeat the [TIER experiment](#sci1-f8-changes-the-itu-overflow-interrupt-enable--2026-11-25)
on pinned MAME with fresh NVRAM and a six-second horizon. Keep the
same-file no-frame control. Starting at cycle 91,000,000, filter the
existing CPU IRQ observer to vector 26 and add a read-only low-lane
observer for ITU channel 0 TSR (`0xFFFF67`). Two F8 runs agree on
the captured IRQ and TSR stream. The control records no vector-26
requests or acceptances.

| Cycle | Event |
| --- | --- |
| 91,100,208 | Vector 26 requested, reported PC `0x000506`, CCR `C8` |
| 91,100,594 | CPU accepts vector 26, reported PC `0x0012AE`, CCR `C4` |
| 91,100,596 | First dispatch at handler `0x0012AE` |
| 91,100,624 | TSR reads `FD` at reported PC `0x0012BE` |
| 91,100,628 | TSR write `F9` at reported PC `0x0012C2` acknowledges overflow |

The unchanged local AN1x 1.04 vector-table entry 26 points to
`0x0012AE`. The handler dispatches the RAM increment path for
`0x234A78` and enters the common handler at `0x000140` at
cycle 91,100,670. The address follows from local instruction decode.
The two continuation windows match on all 40 dispatches from cycles
91,100,588–91,100,850, with zero drops. All runs still record only the
reset write `00` to SCI0 SCR. Next, reproduce the same F8 input on
the project through an explicit diagnostic SCI1 schedule with the
SCI0 input path unchanged. Compare the receiver, timer and IRQ
milestones before changing the emulation model.

## SCI1 F8 changes the ITU overflow interrupt enable — 2026-11-25

Repeat the [F8 branch control](#sci1-f8-selects-a-distinct-firmware-receive-branch--2026-11-25)
on the locked MAME reference with six-second runs and fresh NVRAM. Use
two identical F8 frames, one A5 frame and one no-frame control. Attach a
read and write tap to the high byte of the aligned word at `0xFFFF66`.
Record CPU cycle, reported PC and data from cycles 91,005,000–91,007,000.
Exclude side-effect-disabled accesses. Local tracing leaves the firmware
and returned data unchanged.

| Cycle | Reported PC | Access to channel 0 TIER |
| --- | --- | --- |
| 91,005,238 | `0x001756` | Read `FA` |
| 91,005,242 | `0x00175A` | Write `FA` |
| 91,005,310 | `0x005146` | Read `FA` |
| 91,005,314 | `0x00514A` | Write `FE` |

The first write leaves the already-clear overflow enable bit unchanged.
The second write sets it in the called path. Neither control records any
TIER access in this window. Both F8 runs match on the four bus records
and all 72 instruction dispatches in cycles 91,005,580–91,006,100, with
zero dispatch drops. That continuation reaches `0x0007DC` at cycle
91,006,096. All runs record only the reset write `00` to SCI0 SCR.

The measured TIER effect is conditional on the synthetic F8 input in
this profile. It does not locate an overflow IRQ request or acceptance.
Next, follow the newly enabled timer's status and first accepted vector
with a bounded observer and test whether that handler changes SCI0 SCR.

## SCI1 F8 selects a distinct firmware receive branch — 2026-11-25

Repeat the [SCI1 receive control](#sci1-receives-a-diagnostic-byte-in-the-mame-control--2026-11-25)
using one MAME binary with a selectable diagnostic byte. Start the
8N1 frame at nominal cycle 91,000,000 with 512-cycle bits. Use fresh NVRAM,
six seconds and no external MIDI for the no-frame control, one `A5` run
and two `F8` runs. The firmware's comparison at `0x001750` motivated
the second byte. This test does not assign protocol meaning to either byte.

Both byte values reach SCI1 RDR at cycle 91,005,160. At `0x001752`,
`F8` reaches the branch with CCR `C4` and falls through to `0x001756`.
`A5` reaches it with CCR `E9` and branches to `0x001762`. The local
instruction decode identifies the first F8-only instruction as a bit-2
clear at ITU channel 0 TIER (`0xFFFF66`), followed by a call to
`0x005072`. The dispatch trace confirms instruction execution.
A dedicated TIER tap is needed to measure the previous value and the
resulting IRQ behavior.

The two F8 runs match all 68 dispatches in cycles 91,005,150–91,005,580.
The A5 run records 85 and the control records 67 with no drops in any
window. All runs record one SCI0 SCR write of `00` at reset.
Next, measure the F8-only TIER access, request and handler continuation,
and follow the called routine for any observed path to SCI0 enable.

## SCI1 receives a diagnostic byte in the MAME control — 2026-11-25

Repeat the [matched startup controls](#matched-sci1-fe-caller-ram-accesses--2026-11-25)
on the locked MAME build with fresh NVRAM, six seconds and no external MIDI.
Use a temporary local timer to drive one synthetic 8N1 frame into H8 RXD1.
Start at the nominal cycle 91,000,000. Drive a low start bit, `A5` least
significant bit first and a high stop bit, each for 512 cycles at 16 MHz.
Run twice with the frame and once with the same binary and timer disabled.
This test byte has no asserted keyboard protocol meaning.

Both input runs agree on all 46 dispatch records in cycles
91,005,060–91,005,360. The control records 44. All windows have zero drops.
The AN1x 1.04 vector table maps entry 57 to `0x0016CA`. The input runs
enter that PC at cycle 91,005,068, read `A5` from SCI1 RDR
(`0xFFFFBD`) at 91,005,160 and then execute the SCI1 SSR bit-clear path.
The dispatches proceed through `0x001738` and `0x0038EC` before returning
to `0x001770`. The control has no SCI1 RDR reads. All three runs transmit
eight SCI1 bytes and record a single SCI0 SCR write of `00` at reset.

This reference experiment demonstrates the firmware's receive path for one
synthetic input. Next, verify the receive-byte handoff beyond the observed
routine and select a second input from the firmware branch conditions.
Look for an SCI0-enabling write before proposing a keyboard reply model.
Project-side SCI1 injection, actual keyboard communication, boot, MIDI
note handling and sound remain separate acceptance points.

## Matched SCI1 FE caller RAM accesses — 2026-11-25

Repeat the two-cycle project and pinned MAME idle-panel controls from
[the caller trace](#the-sci1-fe-transmit-caller-checks-two-ram-bytes--2026-11-25).
Use six seconds and fresh NVRAM for two MAME runs. Run the project to
95,000,000 cycles at slices of 4,096 and 1,000,000. Add local read-only
observers for the aligned words at `0x234940` and `0x234A62`. Capture
successful CPU data reads and writes through cycle 95,000,000 and exclude
debugger reads and instruction fetches. In MAME, log CPU cycle, reported
PC, address, data and mask. Use the project bus cycle and normalize MAME
masks `FF00`, `00FF` and `FFFF` to byte or word accesses. All 526
records match in order, cycle, operation, normalized address, width and
value across the four runs. The temporary observers and raw traces stay local.

| Target | Observed activity |
| --- | --- |
| `0x234A63` | Initialized to zero at cycle 324,744. An increment path writes 1 through 7 at reported MAME PC `0x00152A`. The first FE path reads 7 at cycle 90,576,188 and writes zero at 90,576,916. |
| `0x234940` | Initialized to zero at cycle 324,416. Two earlier intervals set it to 1 at reported PC `0x0599F8` and clear it at `0x059A28`. The first and second FE paths read zero at cycles 90,576,206 and 94,770,504. |

The MAME SCI1 summary records eight transmit bytes and zero RDR reads in
both runs. The measured send cadence and flag writes occur without an
observed SCI1 data read. This does not identify the SCI0 receiver-enable
condition. Next, trace the path from SCI1 receive vector 57 and check
whether any reachable routine writes SCI0 SCR with RE set before choosing
a keyboard reply to test.

## The SCI1 FE transmit caller checks two RAM bytes — 2026-11-25

On the controls used for [the first FE dispatch window](#first-sci1-fe-transmit-continuation--2026-11-25),
move the instruction observer to cycles 90,576,100–90,576,444. The two MAME
runs used six seconds and fresh NVRAM. Project runs used 90,600,000 cycles,
4,096- and 1,000,000-cycle slices and eight zero ADC inputs. All 56 dispatches
matched in PC, opcode, CCR and cycle across the four runs, with zero drops.

The firmware at `0x0014F8` loads the byte at `0x234A63`, increments it in
a register and compares it with 8. At `0x001502` the unsigned carry branch
falls through. The equality flag was set. It then loads the byte at
`0x234940`. At `0x00150C` the nonzero branch falls through with Z set.
These conditions are inferred from the local read-only decode and matched
CCR. This observer does not directly record the RAM data bus or its writers.
At `0x001512` the firmware loads `FE` and calls `0x00FAB0`, before
the SCI1 transmit handler writes TDR at cycle 90,576,448.

A separate MAME window before its second FE write at cycle 94,770,746
shows the same two fall-through decisions, the same CCR at those decisions
and the same call. The next probe should trace the writers of the two RAM
bytes and the scheduling entry into this path, including whether any writer
depends on received data. The transmit cadence alone cannot establish that
an SCI1 reply gates SCI0 startup.

## First SCI1 FE transmit continuation — 2026-11-25

The paired controls from [#342](https://github.com/RobCZart82/YamAN1x/pull/342)
were repeated with the same binaries and inputs. MAME ran twice for six
seconds with fresh NVRAM and `YAMANIX_BOOT_CPU_WINDOW=90576430:90576830`.
The project ran to cycle 90,600,000 at slices of 4,096 and 1,000,000, with
`--observe-startup-prefix=90576430:90576830` and
`--observe-sci1-rx-reads`. Each dispatch window records 50 instructions
with zero drops. All 50 match in PC, opcode, raw CCR and cycle across the
four runs.

The first `FE` write at SCI1 TDR (`0xFFFFBB`) completes at cycle
90,576,448. The project reads SCI1 SSR `84` at cycle 90,576,466 and the
matched MAME write changes SSR to `04` at cycle 90,576,470. The bounded
project read observer records no SCI1 RDR accesses in the window. The MAME
SCI1 summary also reports zero RDR reads for both full runs. The shared
instruction trace reaches `RTE` at `0x0001A0` and enters `0x00186A` at
90,576,628. The local AN1x 1.04 vector table maps vector 58 to that address,
and pinned MAME configures SCI1 TXI as vector 58. The handler reaches
`0x0018C6` and restores SCI1 SCR `70` at cycle 90,576,748.

This measures transmit service and continuation around the first `FE`.
The project-wide IRQ observer fills before this window, so the dispatch
PC and vector table alone do not measure the request or acceptance cycle.
The next comparison should identify the caller that schedules the recurring
`FE` byte and the state it tests between transmissions. This window
contains no receive-data test linking SCI1 to SCI0 enable.

## Matched SCI1 startup writes through 88 million cycles — 2026-11-24

The two-cycle project control and the pinned MAME idle-panel control from
[#341](https://github.com/RobCZart82/YamAN1x/pull/341) used the unchanged
AN1x 1.04 image, cold startup, zero ADC inputs, no MIDI and disabled DSP
sample advancement. The existing instrumented binaries were reused. MAME ran
twice for 12 seconds with fresh NVRAM. The project ran twice to cycle
88,000,000 with 4,096- and 1,000,000-cycle slices. Project reports matched
apart from the slice callback count. Both MAME SCI access streams matched.

Compare writes only. Convert MAME nanoseconds using the 16 MHz profile and
map each byte event to `0xFFFFB0 + 8 × channel + register`. The project
normalizes writes to byte addresses. Within the common window all 48 writes
matched in order, cycle, address, width and value, with no drops. SCI1 SCR
first became `70` at cycle 86,732,524. At `0xFFFFBB` both models wrote
the six-byte prefix `E0 00 20 E0 00 00` at cycles 87,035,718, 87,036,882,
87,040,496, 87,187,192, 87,188,356 and 87,191,984.

SCI0 SCR remained `00` in the common window. The project read SCI1 status
`84` at cycle 87,035,736, four cycles before the matched write of `04`.
The MAME generic read trace also captured status `84` at `0x0018BE`, but
the structured MAME SCI stream contains only write events in these runs.
A separate timed read observer is needed before claiming cross-model read
agreement. The shared transmit prefix does not establish a keyboard-board
response or a dependency between SCI1 and SCI0. Next, observe SCI1 status,
RDR and IRQ continuation around the first `FE` transmit and determine
which condition the firmware tests before proposing a reply model.

## Matched ADC and SCI0 startup through 112 million cycles — 2026-11-24

The [idle-panel control](#idle-panel-input-accounts-for-the-observed-tstr-branch-split--2026-11-24)
was repeated on both models with no MIDI, eight zero ADC inputs, unchanged
AN1x 1.04, and disabled DSP sample advancement. The project used merged
#340 with the local two-cycle bus control and ran for 112 million cycles
at 4,096 and 1,000,000 cycle slices. MAME used the locked 17-patch chain,
the idle panel high lane set to `FF`, fresh NVRAM, seven seconds, the
firmware-contract bridge and DMS-absent input. Both pairs repeated.

For reproduction, observe successful program-space data accesses after
the project byte/word read or write and via MAME read/write taps. Select
`0xFFFFE0–0xFFFFE9` (ADC) and `0xFFFFB0–0xFFFFB5` (SCI0), ignoring MAME
side-effect-disabled accesses. Report the first value and each subsequent
change for each operation/address/width key, with a 2,048-record cap and
separate total access/change counts. Use bus cycle on the project and CPU
cycle on MAME. Normalize MAME masks `FF00`, `00FF` and `FFFF` to the
byte/word address, width and value. The local observer edits and raw reports
stay outside the repository.

All 1,725 first-value and changed-value records through cycle 112,000,000
matched in address, value, width, operation and cycle, with zero drops.
MAME retained a further 18 records after the project cutoff. The ADC
completed the first conversion, returned status `83` at cycle 65,635,170
and read zero at `0xFFFFE6` at cycle 65,635,182. Both models proceeded to
the lower and upper ADC scans. SCI0 wrote SMR `00`, SCR `00` and BRR
`0F` at cycles 360, 366 and 372. The common trace has no subsequent value
change enabling `SCR.RE`, and both observers recorded zero status/data
register reads. These are activity and timing results for the matched
control profiles. The next useful comparison is the firmware control flow
and initialization state that gates the later receiver enable, including
SCI1 exchange where the firmware expects a response.

The [structured ledger](development-ledger.json) records trace identities
and the [#340 merge](https://github.com/RobCZart82/YamAN1x/pull/340). All
four checks passed on its exact head and main. No automatic review result
or quota error was visible before merging.

## Idle-panel input accounts for the observed TSTR branch split — 2026-11-24

Two local MAME repeats per setting used the original locked source at
`706dbb73281320c54d7c2f16262c1c3786f2be01` with the reviewed 17-patch chain,
fresh NVRAM, five seconds, no MIDI, default zero ADC, firmware-contract DSP,
DMS-absent input and no sample advancement. Two local project runs used
#339 main, the [two-cycle control](#fixed-cost-bus-startup-control--2026-11-23),
66 million cycles, eight zero ADC inputs, no MIDI and slices of 4,096 and
1,000,000 cycles. The AN1x 1.04 image was unchanged.

For local reproduction, log successful project byte reads at dispatch PCs
`00EA90` and `00EACC` over cycles 63,379,260–63,381,235. Use the probe's
dispatch PPC and enable TSTR observation to populate it. In MAME, record the
last dispatch PC through its existing instruction observer, then use a
read-only program-space tap to log the corresponding address, mask and raw
data over the same cycle range. Exclude ROM instruction fetches from the
operand comparison. In the separate MAME control, install a second tap on
aligned word `0x680000` after the logger. For accesses with mask `FF00` or
`FFFF`, OR `FF00` into the returned word to model the project idle-panel
byte. The operand logger still shows the raw value before this override at
that address. Observe dispatches over 63,380,990–63,381,320 and the IRQ/TSTR
markers in both runs. The diagnostic changes and raw traces stay local.

| Observation | Default MAME input | MAME idle-panel control | Project two-cycle control |
| --- | --- | --- | --- |
| Panel byte supplied at `0x680000`, PC `00EA90` | `00` | `FF` | `FF` |
| Stack byte read at `0x22FE6B`, PC `00EACC` | `FF` | `00` | `00` |
| CCR and next PC at branch `00EAD0` | `08`, `00EADE` | `04`, `00EAD2` | `04`, `00EAD2` |
| Third TSTR, cycles at nominal 16 MHz | 63,381,180 | 63,381,196 | 63,381,196 |
| First vector-40 handler dispatch CCR | `C4` | `E5` | `E5` |

The input change also keeps the first IRQ request at nominal cycle
65,442,104 and aligns the first handler dispatch at 65,442,120. Repeats
matched and the selected instruction windows had zero drops. This isolates
the panel-input effect on the observed branch, third TSTR and IRQ context.
The matched idle input is an experimental control. Physical panel timing,
full firmware initialization and MIDI acceptance remain open. The next
comparison can move to ADC completion and SCI0 receiver setup with matched
idle-panel inputs.

The [ledger](development-ledger.json) records trace identities and reconciles
the [#339 merge](https://github.com/RobCZart82/YamAN1x/pull/339). All four
checks passed on its head and main. No automatic review result or quota
error was visible in the merge diagnostics.

## Branch split before the third TSTR write — 2026-11-23

The project two-cycle control from #337 and the locked MAME observer from
#338 each retained 409 dispatches over nominal cycles 63,379,260–63,381,235.
Capture consecutive inclusive windows of up to 200 cycles in both models,
with the same no-MIDI, zero-ADC profiles as the previous paired measurement.
The project used 63.4 million cycles and both 4,096 and 1,000,000 cycle
slices. MAME used fresh NVRAM and four seconds per window with the
firmware-contract bridge and DMS-absent settings. Each window repeated
exactly on its own model without dropped events. Concatenate windows in
ascending order, retaining cycle, PC, opcode and raw CCR.

The first 46 records matched. At `0x00EA96` (cycle 63,379,492), both
dispatched the same instruction with raw CCR `25` in MAME and `29` in
the project. Earlier flags can therefore differ while the dispatch order
still agrees. At `0x00EAD0` (cycle 63,381,026), both dispatch the same
conditional branch. MAME has CCR `08` and takes `0x00EADE`. The project
has CCR `04` and executes `0x00EAD2`, `0x00EAD8`, and `0x00EADA`
before reaching `0x00EADE`, 16 cycles after MAME. That offset persists at
the third TSTR write.

The next evidence is the operand address and value at the preceding loads
at `0x00EACC` and `0x00EA90`. The branch outcomes are consistent with the
recorded Z flags. This observation leaves the origin of the input and
hardware timing open.

The [ledger](development-ledger.json) records trace identities and the
[#338 merge](https://github.com/RobCZart82/YamAN1x/pull/338), including both
successful targeted macOS repeats after the initial runner-capacity failures.
No automated review result or quota error was visible before merging.

## Paired dispatch windows around TSTR and IRQ — 2026-11-23

The pinned MAME research target accepts `YAMANIX_BOOT_CPU_WINDOW=FIRST:LAST`
with inclusive CPU-cycle bounds. It reports up to 128 dispatches and counts
overflow. The locked 17-patch preflight and local macOS build passed. Two
five-second repetitions per window reproduced all 16 TSTR and 23 IRQ
dispatch records without drops. Disabling the window preserved the remaining
trace. The broad 0–10,000 cycle control retained 128 records and reported
3,173 drops. Reversed endpoints failed at startup.

The run used unchanged AN1x 1.04, fresh NVRAM, no MIDI, zero default ADC
inputs, the firmware-contract DSP profile and local register bridge, the
DMS-absent input and disabled DSP sample advancement. It uses the same
nominal cycle bounds as the [project two-cycle control windows](#boot-dispatch-windows-around-tstr-and-irq--2026-11-23).
The original MAME source is locked at
`706dbb73281320c54d7c2f16262c1c3786f2be01`.

- The shared sequence from `0x00EB50` through the third TSTR write has
  matching PC, opcode and raw CCR on both sides. At `0x00EB50` MAME reports
  CPU cycle 63,381,146 and the project reports bus cycle 63,381,162. The
  16-cycle difference is already present there and persists at the write.
- Before vector 40, both dispatch `0x03C93E` with raw CCR `25`, again 16
  cycles apart. The project then enters the interrupt handler. MAME executes
  four more instructions, starting at `0x03C942` and ending at `0x03C996`,
  and dispatches the same handler `0x0015B8` with CCR `C4` at cycle
  65,442,122. The project enters with CCR `E5` at bus cycle 65,442,120.

The first handler's CCR difference is already present in the pre-entry
instruction context. The next useful comparison moves the common-PC window
earlier, between the second TSTR write and `0x00EB50`, to isolate the start of
the 16-cycle offset. Hardware timing and MIDI acceptance remain open.

The [ledger](development-ledger.json) records the report, binary and patch
identities and reconciles the [#337 merge](https://github.com/RobCZart82/YamAN1x/pull/337),
with all five checks successful on both revisions.

## Boot dispatch windows around TSTR and IRQ — 2026-11-23

The project probe accepts `--observe-startup-prefix=FIRST:LAST` to select an
inclusive CPU bus-cycle window. It retains up to 128 dispatches and reports
overflow within the selected window. The ROM-free CLI test exercises exact
endpoints, overflow, input validation and matching output across three slice
sizes. The baseline startup prefix remains available.

The local two-cycle control from [the previous comparison](#fixed-cost-bus-startup-control--2026-11-23)
ran 66 million cycles using unchanged AN1x 1.04, the same eight zero ADC inputs,
no MIDI and 4,096- and 1,000,000-cycle slices. For each window the two reports
matched apart from the callback count. The third-TSTR window retained 15
dispatches, and the first-IRQ window retained 20. Neither lost events.

- The TSTR write at project cycle 63,381,196 follows the dispatch at
  `0x00EB66`, opcode `0x7F60`, and precedes the dispatch at `0x00EB6A`.
- The vector-40 request occurred at cycle 65,442,104. Before it, the
  `0x03C93E` dispatch at cycle 65,442,100 had raw CCR `25`. The project
  first dispatched handler `0x0015B8`, opcode `0x0100`, with raw CCR `E5`
  at cycle 65,442,120. The earlier vector-read marker was 65,442,116.

The [locked MAME comparison](#mame-and-project-boot-irq-comparison--2026-11-22)
already has a handler dispatch, with raw CCR `C4`. The next comparison
needs the corresponding MAME pre-entry instruction window. The project
results apply to the diagnostic bus-cost control. Hardware timing and MIDI
acceptance remain open.

The [structured ledger](development-ledger.json) records binary and report
hashes and the exact [#336](https://github.com/RobCZart82/YamAN1x/pull/336)
merge. Its four checks passed on both revisions.

## Fixed-cost bus startup control — 2026-11-23

Two baseline runs and two bounded control runs used #335's merged source
and unchanged AN1x 1.04, with the same idle-panel profile, eight zero ADC
inputs, no MIDI, and 4,096- and 1,000,000-cycle slices. For the local control
build, replace the boot probe's `Host::access_cycles` body with `return 2;`
and remove the unused parameter names. Build separately and keep the existing
ASTCR/WCR/WCER register accesses. The build hashes and report hashes are in
the [ledger](development-ledger.json). Use a 66-million-cycle control window
to retain every IRQ event. The normal profile ran for 100 million cycles.
Both pairs matched apart from the completed callback count, with zero drops
and unchanged input bytes.

Compare with the archived [#334 MAME run](#mame-and-project-boot-irq-comparison--2026-11-22)
on the original source lock. Multiplying its nanosecond timestamps by 16 MHz
gives the following observations:

| Event | Normal project cycle | Fixed-cost control cycle | MAME nominal cycle |
| --- | ---: | ---: | ---: |
| First TSTR write | 11,925,102 | 8,262,708 | 8,262,708 |
| Second TSTR write | 92,381,419 | 63,379,314 | 63,379,314 |
| Third TSTR write | 92,384,136 | 63,381,196 | 63,381,180 |
| First IRQ request, vector 40 | 95,318,896 | 65,442,104 | 65,442,104 |

The control reproduces the first two TSTR timestamps and first IRQ request
under this conversion. It also reproduces the early prefix cycle observations
at indices 10 and 127 (38 and 482). The third TSTR observation differs by
16 cycles. The first raw IRQ-entry CCR remains different: control `E5`,
MAME `C4`. This isolates the bus-cost contribution in the observed profile.
The next comparison should capture CPU context immediately before the first
request and through the first handler instruction with the fixed-cost control.
The [project's modeled wait behavior](an1x-wait-profile.md) remains the
operational profile. Hardware timing and MIDI acceptance remain open.

The [#335 merge](https://github.com/RobCZart82/YamAN1x/pull/335) and both sets of
five successful checks are reconciled in the ledger.

## Startup instruction prefix and first timing split — 2026-11-22

The optional project `--observe-startup-prefix` and MAME
`YAMANIX_BOOT_PREFIX_TRACE=1` retain the first 128 instruction dispatches.
A synthetic project fixture asserts PC, opcode, CCR and cycles around a
committed ASTCR write, plus the fixed record count and unchanged execution
with observation disabled over three slice sizes. The boot probe and wait
profile checks, 16-patch locked-source preflight and local MAME build passed.

The local comparison used unchanged AN1x 1.04, no MIDI, zero ADC inputs and
the #334 project idle-panel and MAME firmware-contract/DMS-absent settings.
The project reached one million cycles with slices of 4,096 and 1,000,000.
Two one-second MAME runs produced the same prefix, and with the observer
disabled the remaining MAME trace matched. All 128 PC/opcode/raw-CCR
tuples matched between models.

The two local cycle observations first differ at index 10 (zero-based), PC
`0x0009F0`: MAME CPU cycle 38 and project bus cycle 39. The preceding
dispatch at `0x0009EE` loads `FF` into R0L; the write instruction at
`0x0009EC` (index 8) writes the earlier `0F` to ASTCR at `0xFFFFED`.
At index 9 both report 36. The project applies the selected three-state
ROM access after that ASTCR write. The locked original H8/3002 map omits
the external wait registers. The final prefix cycles are 482 and 639.
These are local observations with different timestamp hooks. The wait
model explains a plausible early timing split; its contribution to the
later TSTR and IRQ observations needs a controlled test. The
[documented project wait behavior](an1x-wait-profile.md) remains active.

The [structured ledger](development-ledger.json) records the patch, binary
and trace hashes and the verified [#334](https://github.com/RobCZart82/YamAN1x/pull/334)
merge. All five checks passed on its exact head and main revisions; no
automatic review result or quota error was visible before merging.

## MAME and project boot IRQ comparison — 2026-11-22

The locked MAME observer is opt-in via `YAMANIX_BOOT_IRQ_TRACE=1` with the
existing local boot harness. It records TSTR high-lane write values and masks,
peripheral requests before the DMA decision, CPU IRQ entry and the following
instruction dispatch. Counts are bounded at 8,192 with an explicit drop count.
The observer patch and locked input passed source preflight and the macOS MAME
research build.

Two seven-second MAME runs used unchanged AN1x 1.04, fresh NVRAM, no MIDI,
zero default ADC inputs, the firmware-contract DSP profile with the register
bridge, the DMS-absent input (port 9 reads `FF`), and disabled DSP sample
execution. Both retained 6,726 identical events with zero drops. With the
observer disabled, the remaining research trace was identical. The project
probe on merged #333 used its idle-panel LCD/MEG/VOP3 profile with eight zero
ADC inputs, no MIDI and 100 million cycles, with the same output at 4,096 and
1,000,000 cycle slices except for the callback count.

Both retained the same three TSTR values `FF / FB / FF`, raw CCR
`29 / 25 / 00` and recorded PCs `000B5E / 00EA26 / 00EB6A`. The MAME tap
recorded the high-byte mask `FF00` at aligned word `0xFFFF60`; the project
observer recorded byte writes to `0xFFFF60`. The first observed IRQ was
vector 40 and handler `0x0015B8` in both. The MAME observer also recorded
the first dispatch at that handler. The first MAME entry CCR was `C4`;
the project entry CCR was `C0`. TSTR timestamps already differ at the first
retained write (MAME 516,419,250 ns, project cycle 11,925,102, about 745 ms at
16 MHz). The observers sample different timebases and the peripheral
profiles are only partially matched. These observations bound the next
comparison to pre-TSTR startup and the IRQ continuation. The earliest causal
difference and hardware timing remain open. MAME recorded
SCI0 SCR `00` and no RDR reads in this window.

The [structured ledger](development-ledger.json) records hashes for local
reproduction and the exact [#333](https://github.com/RobCZart82/YamAN1x/pull/333)
merge. All five exact-head and main checks passed. No automatic review result
or quota error was visible before merging.

## Boot probe IRQ observations — 2026-11-22

The optional IRQ observer records bounded peripheral requests at their event
cycle and hardware IRQ acceptance with the selected vector, handler PC and raw
post-entry CCR. The accepted event's bus cycle is the last vector read, before
the handler fetch. The observer leaves the DMA decision unchanged and the CPU
acceptance hook runs on hardware IRQ entry. The ROM-free test checks ITU0
compare A vector 24, request timing relative to the TSTR write, handler PC,
CCR and matching execution with observation disabled across three slice sizes.

Two read-only 100-million-cycle runs on source
`c55dfdb9c5ff614c020e945e05d70cedcd9aa4cb` used unchanged AN1x 1.04,
`swap16`, the idle-panel LCD/MEG/VOP3 profile, eight zero ADC inputs and
4,096- or 1,000,000-cycle slices. Each retained 260 IRQ events with zero
drops. The first observed request was vector 40 at cycle 95,318,896.
The corresponding CPU entry reported handler `0x0015B8`, CCR `0xC0`
and last vector-read cycle 95,318,910. The three TSTR writes matched #331.
Only the completed callback count differed between the two reports.

This is one side of the [paired boot comparison](FIRST_REAPER_SOUND_PLAN.md#1-locate-the-first-firmware-divergence).
The original MAME reference is locked at
`706dbb73281320c54d7c2f16262c1c3786f2be01`. Its archived source matches the
lock, and the [active ITU contract](an1x-active-itu-contract.md) records the
vector bases. A matched MAME firmware run and observation of the handler's
continuation are still open. This profile establishes IRQ entry, with
firmware MIDI reception and audio acceptance still open.

The [#332 documentation PR](https://github.com/RobCZart82/YamAN1x/pull/332)
merged from `60d48c1` to `fd7b7d1`. Both revisions passed the platform
checks and MSan. No automatic review result or quota error was visible
before the merge. The [structured ledger](development-ledger.json) records
the exact merge and check links separately from this candidate's results.

## Updated first REAPER sound milestones — 2026-11-22

The [active plan](FIRST_REAPER_SOUND_PLAN.md) puts the remaining work in this
order:

1. Compare matched startup runs on the project machine and pinned MAME source
   at `706dbb73281320c54d7c2f16262c1c3786f2be01`. Around `0xFFFF60`,
   record interrupt requests, the vector actually accepted by the CPU and
   execution after entry. Follow the sequence through ADC and serial setup
   to SCI0 receiver enablement or the first reproducible divergence.
2. Trace an actual MIDI Note On and Note Off through SCI0 reads and the
   corresponding firmware voice-start and release actions. Include a run
   without MIDI to distinguish the response from unrelated activity.
3. Qualify the selected voice's timed DSP path with independent ROM-free
   output, timing and continuation tests.
4. Render a repeatable offline WAV with the firmware-driven note and its
   release, and compare it with the run without MIDI.
5. Use the same bounded engine in a headless VST3 and test host timing,
   instance isolation and audio callback deadlines.
6. Play, listen to, render and reopen the same MIDI clip in native Apple
   Silicon REAPER. Compare the rendered audio with the offline result.

The immediate comparison follows the repeatable TSTR writes and the earlier
SCI0 line observations. Those traces leave CPU interrupt acceptance and
firmware MIDI consumption open. Run the next comparison with a repeatable
starting state, zero dropped observations and two slice sizes. Document any
difference between the profiles that limits the comparison. Investigate the
first confirmed divergence or specify the hardware observation needed to
resolve a shared wait condition.

The first local trial may use a verified internal VOP3 output with an
explicit experimental profile. Acceptance of the factory output path
requires the MEG signal route and hardware evidence. This candidate updates
the documentation. Runtime behavior and firmware, hardware, MIDI, audio and
REAPER acceptance still require their respective tests. Candidate PR, checks,
review and merge metadata are pending in the
[structured ledger](development-ledger.json).

## Merge reconciliation — PRs #322–331

GitHub confirmed final heads and squash merge commits for #322–331. The merge
commits match main's first-parent history. Platform and MSan jobs passed on each
head and its merge commit. For #324–326 and #329, the MAME research job also
passed on both revisions. GitHub returned no review submission, review thread or
conversation comment for these PRs. The [structured ledger](development-ledger.json)
records the observed conclusions and workflow links for each revision.

The verified starting point is [#331](https://github.com/RobCZart82/YamAN1x/pull/331),
merged from `481b3adb282ff946c2279721476096966bd851bb` to
`d025f4231c37b268ea10dd0a7c8ba5b9927eec37`. Its main
[platform checks](https://github.com/RobCZart82/YamAN1x/actions/runs/45026812706)
and [MSan](https://github.com/RobCZart82/YamAN1x/actions/runs/45026812719)
passed. The TSTR results below record the observation that motivates the
next diagnostic.

## TSTR continuation recheck — 2026-11-22

Two 100-million-cycle runs on `194597f` reproduced the three byte writes
to `0xFFFF60`: `FF`, `FB`, and `FF` at cycles 11,925,102, 92,381,419,
and 92,384,136. Both traces retain the same raw CCR and completed CPU
continuations without dropped observations. Only the completed slice
callback count differed. The [development ledger](development-ledger.json)
records the reports and the pinned MAME reference. The next comparison
needs observations of IRQ delivery in this profile.

## SCI1 status read and write pairs — 2026-11-22

The two 140-million-cycle captures on `d1a6981` agree apart from the
completed callback count. Neither receive trace nor the SCI write trace
dropped events. Each of the eight SCI1 status byte reads at `0xFFFFBC`
was followed five cycles later by a byte write to that address. Reads
returned `0x80` or `0x84`, and their paired writes cleared bit 7,
retaining `0x00` or `0x04`. This matches the documented
[SCI transmit acknowledgement](h83002-sci-mmio-irq.md) in the supported
profile. The [ledger](development-ledger.json) records the measured pairs
and report hashes. No data-register read or full boot was observed.

## Late SCI0 receive probe and MAME comparison — 2026-11-22

Two local runs used the same probe binary, ROM and profile as the earlier
SCI0 diagnostic. Both reached 600 million cycles. A single `0xF8` frame at
cycle 500 million changed only the consumed input count from 0 to 10.
There were no SCI0 SSR or RDR reads over either run and no dropped reads.
The 499,900,000–500,100,000 write window retained only two SCI1 SCR writes,
both `0x70`, with no drops. It does not cover SCI0 configuration throughout
the full run.

The [historical 30-second MAME run](midi-input-milestone.md), on the pinned
source and local research patches, delivered 21 RXD0 line transitions from
a note-on and note-off file. Its corrected taps observed one SCI0 SCR write
of `0x00` and no RDR read. Both profiles delivered input to RXD0 without
an observed RDR read. They use different input and timing, so a direct
timing or hardware-equivalence claim would require a matched experiment.
No new MAME run was performed here. The next useful comparison is earlier
firmware progress or initialization before SCI0 reception is enabled.

## SCI0 MIDI receive diagnostic — 2026-11-22

On `d73408cc4ebdb528fbabd22db0d8f2c33c077b67`, two local runs reached
140 million cycles without CPU failure. The test scheduled `0xF8` at
cycle 128,000,000. Only the delivery counter differed from the control
run, rising from 0 to 10. Neither run recorded an SCI0 SSR or RDR byte
read or a combined SSR/RDR word read. The captured SCI0 byte writes were
SMR `0x00` at 475, SCR `0x00` at 483 and BRR `0x0F` at 491.
Neither the read nor the write observer dropped events.

The project profile demonstrates input line delivery to the emulated SCI0
timeline. Firmware MIDI handling, full boot and audio remain open. The
[development ledger](development-ledger.json) records the run parameters
and hashes. The original MAME source lock remains the comparison reference.
The next question is when firmware enables SCI0 reception.

## First SCI1 frame cross-check — 2026-11-22

The 4,096-cycle and 1,000,000-cycle captures both give a 512-cycle bit period
from the observed SCI1 mode and baud registers in the supported internal
asynchronous profile. Sampling the first frame at bit centers gives
`0 0 0 0 0 0 1 1 1 1`, including the start and stop levels. The data bits,
least significant first, give `0xE0`, matching the first retained TDR write.
This is evidence for the emulated frame in this profile. Firmware MIDI
handling, hardware agreement and audio remain open.

Save the following verifier and pass the directory containing the earlier
baseline and first-window JSON reports. The report hashes are in the ledger.

```python
import json
from pathlib import Path
import sys

directory = Path(sys.argv[1])
for size in (4096, 1000000):
    baseline = json.loads((directory / f"{size}.json").read_bytes())
    window = json.loads((directory / f"first-tx-window-{size}.json").read_bytes())
    trace = window["sci_tx_observations"]
    edges = [event for event in trace["events"] if event["channel"] == 1]
    start = edges[0]["cycle"]
    regs = {event["address"]: event["value"]
            for event in baseline["sci_write_observations"]["events"]
            if event["cycle"] < start}
    if trace["dropped"] or regs[0xffffb8] != 0 or regs[0xffffb9] != 15:
        raise SystemExit("Unexpected SCI1 trace or configuration")
    period = 32 * (regs[0xffffb9] + 1)
    levels = [int(next(event["level"] for event in reversed(edges)
                       if event["cycle"] <= start + slot * period + period // 2))
              for slot in range(10)]
    decoded = sum(bit << index for index, bit in enumerate(levels[1:9]))
    source = next(event for event in window["sci_write_observations"]["events"]
                  if event["address"] == 0xffffbb)
    if levels[0] != 0 or levels[-1] != 1 or decoded != source["value"] or decoded != 0xe0:
        raise SystemExit("First SCI1 frame did not match its TDR value")
    print(size, period, levels, hex(decoded))
```

## Merge reconciliation — PRs #315–321

The structured ledger records the seven merged PRs, their tested heads and
their merge commits. The recorded GitHub checks passed for all seven heads
and their corresponding main commits. This closes the stale SCI write observer
candidate entry. See [the structured ledger](development-ledger.json).

## First SCI output window — 2026-11-21

Two local runs on `ba6e7787075db82374202f167cf9392f41659536` reached
128,310,000 cycles without CPU failure. Both observed SCI output and TSTR
and captured SCI writes from cycle 127,800,000 through 128,310,000. The
4,096-cycle and 1,000,000-cycle slices produced the same traces, including
23 register writes and 14 output events with zero drops. Only the completed
callback count differed. The first retained SCI1 transmit data write was
`0xE0` to `0xFFFFBB` at cycle 127,846,279. The first observed SCI1 low
level followed at cycle 127,846,336.

The structured ledger records the profile, ROM identity, executable and
report hashes. The original MAME reference remains pinned at
`706dbb73281320c54d7c2f16262c1c3786f2be01`. This measures a bounded project
profile. Hardware equivalence, full firmware boot and audio remain open.

## SCI register write and output capture — 2026-11-21

Two read-only runs on `11d3f0e421705c1e3ad48860d4884950fe033db1` used the idle panel profile
with eight zero ADC inputs, `swap16`, all three observers, and 600 million
cycles. The 1,000,000- and 4,096-cycle slices produced identical traces.
Only the completed callback count differed. Both reached the cycle limit
without CPU failure. Both acceptance flags stayed false.

The register write trace retained 256 writes through cycle 143,205,628 and
counted 7,073 later writes beyond capacity. The output trace retained all 238
events. Use a focused write capture to study later output events. This result
applies to the bounded project profile. The existing MAME source lock remains
the reference, with no fresh comparison run for these captures.

Source, executable, input and report hashes are recorded in the
[development ledger](development-ledger.json).

## Fresh bounded SCI TX firmware evidence — 2026-11-20

Three read-only probes used exact source `746697354478a403af47f6438e7b9d3eb58b51ce`,
probe SHA-256 `a48643b6ea1fdd30afa969b96b5c73632683d4c84651ee25619b11309cc3ed0a`,
and unchanged external AN1x 1.04 image SHA-256
`4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe`.
They used `swap16`, `lcd-meg-vop3-idle-panel-experiment-16mhz`, eight explicit
zero ADC samples, the TSTR observer, 600,000,000 cycles and a 100,000,000
callback limit. SCI observation was enabled at 1,000,000- and 4,096-cycle
slices, then disabled at 1,000,000-cycle slices. All exited successfully at
the cycle limit without CPU failure. The enabled runs retained identical 238
SCI channel-1 events with zero drops, from low at cycle 127,846,336 to high at
597,556,608. Across slice sizes only `completed_slice_callbacks` differed;
with observation disabled only `sci_tx_observations` differed.

Reports remain outside Git in `/private/tmp/yaman1x-sci-probes/`.
- `scan0-1m-off.json`: SHA-256 `632bc24f0aab39f3fc06b6784a8e8d8fb59661501039f0fb60bb1b26ae604792`.
- `scan0-4096-on.json`: SHA-256 `b3d296855a8868e372f541c4b3aeadbc565bd03dedd356a26f288b97ff4ce85e`.
- `scan0-1m-on.json`: SHA-256 `c8eeb946b1290452ceb5b5856c66e5f6eecf5a944ed5abb947f453c95185ce05`.

The input image stayed unchanged. These are serial line levels under an explicit
synthetic project profile. MIDI decoding, physical UART/hardware equivalence,
firmware boot, DSP, audio and REAPER acceptance remain unestablished; both
acceptance flags remained false. The original MAME reference remains pinned at
`706dbb73281320c54d7c2f16262c1c3786f2be01`; no fresh MAME run is claimed.

## PR #314 merge and exact-main verification — 2026-11-20

PR [#314](https://github.com/RobCZart82/YamAN1x/pull/314) was squash-merged at
`2026-11-20T16:18:16Z`, from exact head
`259575202cec7bec5452e7f17a756578c205fc69` to main `ede7a1bc56a3502ad47b3e76127d0e1f83e3f870`. PR-head ROM-free Linux/macOS/Windows checks
passed in run `44199714607` (jobs `134450359393`, `134450359355`,
`134450358989`); initial-decode MSan passed in `44199714385`
(`134450358364`); MAME research passed in `44199714367`
(`134450358493`).

All five checks passed on exact main `ede7a1bc56a3502ad47b3e76127d0e1f83e3f870`: ROM-free Linux/macOS/Windows
run `44772033660` (jobs `136411908454`, `136411908397`, `136411907847`),
initial-decode MSan run `44772033696` (`136411907679`) and MAME research
run `44772033600` (`136411908644`). The Ubuntu job's extended UBSan/ASan
steps passed.

No Codex review summary/comment, GitHub review submission, inline review comment
or review thread was present. Ruleset `25910947` requires three platform checks
and resolved threads, with zero approvals. No quota failure was reported and no
bypass was used.

The bounded `--observe-sci-tx` feature records no more than 4,096 SCI output
level transitions, with per-channel first-level state, cycle/order, repeated
level suppression and an overflow count. Synthetic validation covered exact
frames/levels/cycles, 1/8/64-cycle slicing, observer-on/off execution invariance,
duplicate-option rejection and overflow. Local full CTest passed 140/140;
repository audit (702 files, 201 upstream identities) and license coverage
(232 files, five license texts) passed. The implementation required no license
choice or license-coverage manifest change.

No fresh firmware run was performed for #314. No ROM was changed or uploaded.
Next: perform a fresh read-only exact-main firmware probe with the unchanged
external image and explicit project profile, using the new observer to retain
bounded SCI line-level evidence. This does not decode MIDI or establish boot,
hardware, DSP, audio or REAPER acceptance.

## PR #313 merge and exact-main checks — 2026-11-17

PR [#313](https://github.com/RobCZart82/YamAN1x/pull/313) merged by squash at
`2026-11-17T22:27:53Z`, exact head
`5666126ddfc8ed596aaf1cf50db450d69e2c4642` to main
`cd802959f72f5400bccc3a535ed6b53f16a246b5`. PR-head ROM-free CI run
`44182647201` passed on Ubuntu `134390754168`, macOS `134390753952` and
Windows `134390753414`; initial-decode MSan run `44182647243` passed on
`134390754141`. MAME research was path-filtered. Exact-main ROM-free CI run
`44190306150` passed on Ubuntu `134417622415`, macOS `134417622466` and
Windows `134417621829`; initial-decode MSan run `44190306163` passed. Ubuntu's
extended UBSan/ASan steps passed. The macOS annotations were capacity/queue
notices only; its job passed. No Codex review or GitHub review objects were
present. Ruleset `25910947` requires three platform checks and resolved threads,
with zero approvals; no quota failure or merge bypass. Documentation and four
bounded synthetic-input diagnostics only; no runtime or sound acceptance.

## PR #312 merge and exact-main checks — 2026-11-17

PR [#312](https://github.com/RobCZart82/YamAN1x/pull/312) merged by squash at
`2026-11-17T20:27:40Z`, exact head
`32787d55ec3dffd2bd9bb8fb1cbd546db95c8955` to main
`51159e9aff95ae0a1f9d125998be3700f9e8ef7a`. PR-head ROM-free CI passed in
run `44163666367` (Linux `134323876262`, macOS `134323876971`, Windows
`134323877130`); initial-decode MSan passed in `44163666435`
(`134323872684`). MAME research was path-filtered. Exact-main ROM-free CI
`44169539149` passed on Ubuntu `134368861656`, macOS
`134368858739` and Windows `134368863183`; initial-decode MSan
`44169539196` passed (`134344615527`). The initial macOS job had no runner
or steps; only that job was retried after its enclosing workflow completed,
and it passed. No Codex review summary/comment or GitHub review submission,
inline comment or thread was present. Ruleset `25910947` requires the three
platform checks and resolved threads, with zero approvals. No quota failure or
merge bypass. MAME was path-filtered. Documentation only.

## Fresh exact-main synthetic ADC-scan diagnostic — 2026-11-17

On exact main `51159e9aff95ae0a1f9d125998be3700f9e8ef7a`, four read-only runs
used probe SHA-256
`2938008f192d91eea014d2aba0933c87fc4840a6043f8542e6eed6f04fddd2fc` and
the unchanged external AN1x image hash
`4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe`.
They used the explicit idle-panel profile, `swap16`, TSTR observer, 600M
cycles, callback limit 100M and synthetic eight-channel constants 0/1023 at
1M/4096-cycle slices. The four report SHA-256 values are recorded in
`docs/an1x-boot-probe.md`. All reached the cycle limit without CPU failure or
reported fault. Slice-size comparisons matched except for completed callback
counts. Each recorded the same three successful TSTR byte writes and left
audio/firmware acceptance false. The synthetic scan profile passes beyond the
earlier FFFF60 path to the cycle limit, but does not establish ADC hardware
semantics, timer/IRQ causality, physical hardware equivalence, complete boot,
MIDI, DSP, audio or REAPER acceptance. ROM stayed unchanged and outside Git.
The probe's focused synthetic progress/fault/limit/read-only test passed.
## PR #310 merge and exact-main checks — 2026-11-17

PR [#310](https://github.com/RobCZart82/YamAN1x/pull/310) merged by squash at
`2026-11-17T17:05:02Z`, exact head `31200e9892d9d8335a30a7558a663f7c5fa330be`
to main `bca8317ed7aac3c251bf35a1ba785cefb7c064d2`. PR-head platform checks
passed in ROM-free CI run `44126402696`; initial-decode MSan passed in
`44126403020`; MAME research was path-filtered. Exact-main Linux, macOS and
Windows checks passed in `44133021529`; initial-decode MSan passed in
`44133021404`, and Ubuntu's extended ASan/UBSan steps completed successfully.
MAME research remained path-filtered. No Codex review summary or GitHub review,
inline comment or thread was present. Ruleset `25910947` requires the three
platform checks and resolved threads, with zero approvals required. All required
checks passed; no quota error was reported and no bypass was needed.

## PR #311 merge and exact-main checks — 2026-11-17

PR [#311](https://github.com/RobCZart82/YamAN1x/pull/311) merged by squash at
`2026-11-17T18:27:56Z`, exact head
`0effafccf999faf605175180368b585874a250a6` to main
`4b2f4a5186c2801d35ddffa2007c6693067e9317`. PR-head platform checks passed in
ROM-free CI run `44142821198`; initial-decode MSan passed in `44142821229`;
MAME research was path-filtered. Exact-main Linux/macOS/Windows passed in ROM-free
CI run `44148123216` (attempt 2; jobs `134306541322`, `134306480433`,
`134306482678`); initial-decode MSan passed in run `44148123274`, job
`134268730898`. The first macOS main job had no runner assigned and no steps;
after workflow completion, that job alone was rerun successfully. MAME research
was path-filtered. No Codex summary/comment or GitHub review submission, inline
comment or thread was present. Ruleset `25910947` requires three platform checks
and resolved threads, with zero approvals. No quota failure or merge bypass.
Documentation reconciliation only; no runtime behavior or acceptance changed.

## Fresh exact-main FFFF60/TSTR firmware diagnostic — 2026-11-17

Two read-only runs on source tree `99ce57491916bde11ba81ed8ab7d962a9a704470`
used the opt-in TSTR observer, `swap16`, the explicit idle-panel experiment,
600,000,000 requested cycles, 1,000,000-cycle slices and no ADC input. Their
JSON outputs were byte-identical (SHA-256
`d50bdf1985fe165d0a1a745d534f34c7f1597b5e71da8e6b33294fe0130be1ab`). The
unchanged external ROM hash stayed
`4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe`.

Each trace recorded exactly three successful one-byte TSTR writes with no drops:
`FF` at 11,925,102 cycles (`CCR=29`), `FB` at 92,381,419 (`CCR=25`) and `FF`
at 92,384,136 (`CCR=00`); continuation state was retained and raw CCR was not
interpreted. Both later stopped at cycle 95,706,795 / PC 0x1B64 on the existing
unsupported byte write 0x23 to 0xFFFFE8. TX/clock edges and VOP3 sample passes
were zero. `firmware_boot_accepted` and `audio_accepted` remained false. This is
bounded project-profile evidence only, not timer/IRQ causality, physical hardware,
complete boot, MIDI, DSP, audio or REAPER acceptance.

## PR #303 merge verification — 2026-11-15

PR [#303](https://github.com/RobCZart82/YamAN1x/pull/303) merged by squash at
`2026-11-15T16:40:12Z`, from exact head
`aff5b966a98d1e9e94e260d85f9e60dcdd01b7b0` to main
`00ba1d437e1b2e46813027534b2400a1d50d18c6`. PR-head ROM-free CI and
initial-decode MSan passed (`43731388706`, `43731388714`). Exact-main Linux,
macOS and Windows checks passed (`43736772211`), and initial-decode MSan passed
(`43736772200`); Ubuntu's extended UBSan/ASan steps passed. MAME research was
path-filtered. Codex exact-head review completed without findings (summary
`6897529514`; manual receipt `6897544092`). GitHub review submissions, inline
comments and threads were zero. Active ruleset `25910947` required three
platform checks, zero approvals and resolved threads; no quota error or bypass.
Documentation only; no runtime behavior or acceptance changed.

## PR #302 merge verification — 2026-11-15

PR [#302](https://github.com/RobCZart82/YamAN1x/pull/302) merged by squash at
`2026-11-15T15:00:22Z`, from exact head
`7842867360082fa653f5c02801725576f314504d` to main
`268d2588b07fdf3979daae4286f3a4dc37249dbc`. Final PR-head ROM-free CI and
initial-decode MSan passed (`43723057881`, `43723057883`). Exact-main
platform CI and initial-decode MSan passed (`43727420594`, `43727420517`);
Ubuntu's extended UBSan/ASan steps passed. MAME research was path-filtered.
Codex's exact-head review found no issues (summary `6896265712`, manual
receipt `6896279575`). GitHub review submissions, inline comments and
threads were zero. Active ruleset `25910947` required three platform checks,
zero approvals and resolved threads; there was no quota error or bypass.
Documentation only; no runtime behavior or acceptance changed.

## PR #301 merge verification — 2026-11-15

PR [#301](https://github.com/RobCZart82/YamAN1x/pull/301) merged by squash at
`2026-11-15T13:00:18Z`, from exact head
`c3f715ecaf8be26d0dd798e6de9bb1906c3d52d0` to main
`7ce948d8c4fb7ee12cbfba5769047fd1e1a09aa2`. Final PR-head ROM-free CI,
initial-decode MSan and MAME research passed (`43713392460`, `43713392310`,
`43713392395`). Exact-main platform CI, initial-decode MSan and MAME research
passed (`43716702337`, `43716702419`, `43716702349`); Ubuntu's extended
UBSan/ASan steps passed. Codex's final exact-head review found no issues
(summary `6893288095`, manual receipt `6894257644`). GitHub review submissions,
inline comments and threads were zero. Active ruleset `25910947` required three
platform checks, zero approvals and resolved threads; there was no quota error
or bypass. This merge adds bounded research instrumentation, not hardware,
boot, MIDI, DSP, audio or REAPER acceptance.

## PR #300 merge verification — 2026-11-15

PR [#300](https://github.com/RobCZart82/YamAN1x/pull/300) merged by squash at
`2026-11-15T09:02:10Z`, from exact head
`8f708e34ad1dc07da6cc61cdc0aac2d08450d5a7` to main
`fe95e7ec5bb76b339f8ffcdd6cbf5b7af704b20e`. PR-head Linux, macOS and Windows
checks passed (ROM-free CI `43694265960`); initial-decode MSan passed
(`43694266017`). Exact-main platform checks passed (`43697268409`) and
initial-decode MSan passed (`43697268400`), including Ubuntu's extended
UBSan/ASan steps. MAME research was path-filtered. Codex PR-open exact-head
review completed without findings (summary `6891642147`); GitHub review
submissions, inline comments and threads were zero. Active ruleset `25910947`
requires three platform checks, zero approvals and resolved threads. No quota
error or bypass was involved. Documentation only; no runtime behavior or
acceptance changed.

## Bounded PKS caller-input instruction-context — merged in PR #301 — 2026-11-15

The merged increment adds a bounded, read-only instruction observer around the two
repeated PKS caller-input reads. It captures four 2,048-instruction windows
with PC, opcode, timestamp, raw CCR and R0–R7/ER0–ER7. Two passive nine-second
runs against the pinned MAME source and identical instrumented executable
produced identical 8,192 instruction events (SHA-256
`2938a16d4bad57c0eeffe404d26b4d01e62ef8c9aef853af9cc92aca9e3b84e5`), complete
footers, no dropped records and matching 26 non-trace manifest fields. The
MAME executable SHA-256 was
`c7f3125bebfffd3e7f26ad8a33dab3a9abadc83f94e367850c1cda4cec8dd8ae`.

The independent auditor checks the selected input address, value and byte lane
against the separate bus observer, the first CPU snapshot, static/dynamic PC
ordering, raw CCR and register snapshots at the common source writer, R1L byte
selection, timestamp order, continuation and lossless bounds. The `2349EA`
read selected `40` with raw CCR `84`, followed by `E0 00 20` source writes at
12,625, 20,125 and 27,625 ns. The `237204` read selected `00` with raw CCR `80`,
followed by `E0 00 00` at 10,375, 17,875 and 25,375 ns. CCR is retained without
interpretation. The ROM identity SHA-256 remains
`4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe` and the
image remains outside Git. The original MAME reference stays pinned at
`706dbb73281320c54d7c2f16262c1c3786f2be01`.

Validation: full Release build passed; the latest full CTest run passed 139/139;
Python passed 138/138, the focused optimized Python audit 6/6, focused CTest
passed 2/2, repository audit passed (701 files, 201 upstream identities), and
source/notice coverage passed (232 files, five license texts). A fresh raw-file
preflight verified all six pinned inputs, applied all fourteen patches, checked
seven generated headers and matched all thirteen prepared files to the local
MAME tree. One earlier full CTest attempt exposed a missing source/notice
inventory row for this new research patch; the patch was registered under the
existing reviewed MAME-patch category, no project license was selected, and the
complete rerun passed. PR #301 merged this bounded research increment. The observer does
not establish causality, semantics, hardware agreement, boot, MIDI, DSP, audio
or REAPER acceptance. The next candidate is to trace the instruction/value path preceding the observed source writes, with independent address, value, byte-lane, raw-flag, timing and continuation checks; no semantic or hardware acceptance is claimed.

## PR #304 merge verification — 2026-11-15

PR [#304](https://github.com/RobCZart82/YamAN1x/pull/304) merged by squash
at `2026-11-15T18:34:07Z` from exact head
`6e9380a6c01f2c645da7705942552fa96330f2a4` to main
`217e8e1af87276ff52d6e7008d70303d3f624440`. PR-head Linux/macOS/Windows
checks passed (ROM-free CI run `43743313289`); initial-decode MSan passed
(`43743313286`). Exact-main platform checks passed (`43747490185`) and
initial-decode MSan passed (`43747490162`), including Ubuntu extended
UBSan/ASan.

Codex exact-head review completed without findings (summary comment
`6898697415`; manual review receipt `6898711208`). GitHub review
submissions, inline comments and review threads were zero. Active ruleset
`25910947` requires three platform checks, zero approvals and resolved
threads. No quota error or bypass was involved. PR #304 adds a bounded
read-only cross-check over existing trace records; it does not establish data
meaning, causality, hardware agreement, boot, MIDI, DSP, audio or REAPER
acceptance.

The main currently has no open PR. The next candidate is a wider pre-roll
capture around the PKS caller reads, to check for a producer outside the
existing bounded event window. It remains observational and requires separate
address, value, byte-lane, raw-flag, timing and continuation checks.

## PR #299 merge verification — 2026-11-15

PR [#299](https://github.com/RobCZart82/YamAN1x/pull/299) merged by squash
at `2026-11-15T07:42:15Z`, from exact head
`26d7d6b053e449f3ac1b13869ddd1d725734050a` to main
`615b25766e2cf3b2ddc399c5a134a09c71666bb5`. PR-head Linux/macOS/Windows
checks passed (ROM-free CI `43688214713`); initial-decode MSan passed
(`43688214718`). Exact-main platform checks passed (`43691124498`) and
initial-decode MSan passed (`43691124490`), including Ubuntu's extended
UBSan/ASan steps. MAME research was path-filtered. Codex PR-open exact-head
review completed without findings (summary comment `6890810839`); GitHub
review submissions, inline comments and threads were zero. Active ruleset
`25910947` requires three platform checks, zero approvals and resolved threads.
No quota error or bypass was involved. Documentation only; no runtime behavior
or acceptance changed.

## PR #298 merge verification — 2026-11-15

PR [#298](https://github.com/RobCZart82/YamAN1x/pull/298) merged by squash
at `2026-11-15T06:22:12Z`, from exact head
`473e58b8fb6facffda6280fc18f5b7998226d623` to main
`6ef26c4e1c5a43fdd4e41f8f6f03221a53fa8e38`. PR-head Linux/macOS/Windows
checks passed (ROM-free CI `43681871059`); initial-decode MSan passed
(`43681871044`). Exact-main platform checks passed (`43685124410`) and
initial-decode MSan passed (`43685124686`), including Ubuntu's extended
UBSan/ASan steps. MAME research was path-filtered. Codex PR-open exact-head
review completed without findings (summary comment `6889845658`); GitHub
review submissions, inline comments and threads were zero. Active ruleset
`25910947` requires three platform checks, zero approvals and resolved threads.
No quota error or bypass was involved. This PR reconciled #297's merge evidence
and recorded fresh bounded read-only local diagnostics; no runtime behavior or
acceptance changed.

## PR #297 merge verification and fresh firmware observation — 2026-11-15

PR [#297](https://github.com/RobCZart82/YamAN1x/pull/297) merged by squash
at `2026-11-15T04:25:09Z`, from exact head
`f21bf5b22c757760d938149339e8401b4cbca836` to main
`a35e2756edfd4a8736081f2e51de2765d0c51d76`. PR-head Linux/macOS/Windows
checks passed (ROM-free CI `43650629970`); initial-decode MSan passed
(`43650629987`). Exact-main platform checks passed (`43676682682`) and
initial-decode MSan passed (`43676682701`), including Ubuntu's extended
UBSan/ASan steps. MAME research was path-filtered. Codex manual exact-head
review completed without findings (summary `6885513928`, receipt `6885524302`);
GitHub review objects, inline comments and threads were zero. Active ruleset
`25910947` requires the three platform checks, zero approvals and resolved
threads. No quota error or bypass was involved. Docs only; no runtime behavior
or acceptance changed.

A fresh read-only no-input probe requested 600,000,000 cycles, 1,000,000-cycle
slices and a 125,000,000-callback cap. It stopped at cycle `95,706,795`,
post-fetch PC `0x1B64`, on a rejected byte write `0x23` to `0xFFFFE8`
(`Unsupported ADC conversion or IRQ enable`). It reported CPU failure and no
TX/clock edges. Four fresh constant eight-channel scan profiles (all-zero or
all-1023, each at 4,096/1,000,000-cycle slices) reached 600,000,000 cycles
without CPU/access failure. AN0–AN3 first deadlines were
`[95707121,95707387,95707643,95707899]`. AN4–AN7 deadlines were
`[127793965,127794231,127794487,127794743]` at zero and
`[127794154,127794420,127794676,127794932]` at 1023, invariant across slice
sizes within each profile. VOP3 sample passes were `[0,0]`; callback totals
varied by slice size. Every run left `audio_accepted` and
`firmware_boot_accepted` false. ROM hash before/after was unchanged at
`4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe`, and the
image remained outside Git. Probe executable hash was
`b75b711ed425d08efa9cc837fbe9315efbeb98dbee3f928b1b09edac2f9de2ca`. MAME
source remains pinned at `706dbb73281320c54d7c2f16262c1c3786f2be01`; no new
MAME build/run. This is bounded synthetic-profile evidence only, not hardware,
full-boot, MIDI, DSP, audio or REAPER acceptance.

# Development Log

## PR #296 merge verification — 2026-11-14

PR [#296](https://github.com/RobCZart82/YamAN1x/pull/296) merged by squash at
`2026-11-14T22:15:04Z` from exact head
`09d7e18245359e553f714748219e992b0fadb133` to main
`b3614d215370b21ea6c1362c3f4d82bfa98e0720`. PR-head Linux, macOS and Windows
checks passed (ROM-free CI run `43643775433`) and initial-decode MSan passed
(run `43643775493`). Exact-main Linux, macOS and Windows checks passed
(ROM-free CI run `43647092117`); initial-decode MSan passed (`43647092060`).
The Ubuntu job completed its extended UBSan/ASan checks successfully. MAME
research was path-filtered for this documentation-only PR. Codex exact-head
review completed without findings (summary comment `6884575926`, receipt
`6884591152`). GitHub review submissions, inline review comments and threads
were zero. Active ruleset `25910947` required zero approvals and resolved
threads; no quota error or merge bypass was involved. This PR reconciles PR
#295's merge evidence and current main baseline; it adds no runtime behavior or
acceptance.

## PR #295 merge verification — 2026-11-14

PR [#295](https://github.com/RobCZart82/YamAN1x/pull/295) merged by squash at
`2026-11-14T21:15:03Z` from exact head
`a0cbae87325c82e7e9be24268ea08cc7bb876a51` to main
`8c381c28bbf8309805c0ccf505576479293142aa`. PR-head Linux, macOS and Windows
checks passed (ROM-free CI run `43638354484`) and initial-decode MSan passed
(run `43638354354`). Exact-main Linux, macOS and Windows checks passed
(ROM-free CI run `43641803770`); initial-decode MSan passed (`43641803654`).
The Ubuntu job completed its extended UBSan/ASan checks successfully. MAME
research was path-filtered for this documentation-only PR. Codex exact-head
review completed without findings (summary comment `6883838638`, receipt
`6883854401`). GitHub review submissions, inline review comments and threads
were zero. Active ruleset `25910947` required zero approvals and resolved
threads; no quota error or merge bypass was involved. This PR reconciles PR
#294's merge evidence and current main baseline; it adds no runtime behavior or
acceptance.

## PR #294 merge verification — 2026-11-14

PR [#294](https://github.com/RobCZart82/YamAN1x/pull/294) merged by squash at
`2026-11-14T19:54:57Z` from exact head
`4d4d21f254e339652c18f1f4bcd4f7d44edbaa46` to main
`1fc79543043a5b0fcce51a640e094879c2554849`. PR-head Linux, macOS and Windows
checks passed (ROM-free CI run `43631172552`) and initial-decode MSan passed
(run `43631172629`). Exact-main Linux, macOS and Windows checks passed
(ROM-free CI run `43634657685`); initial-decode MSan passed (`43634657687`).
The Ubuntu job completed its extended UBSan/ASan checks successfully. MAME
research was path-filtered for this documentation-only PR. Codex exact-head
review completed without findings (summary comment `6882850078`, receipt
`6882868957`). GitHub review submissions, inline comments and threads were
zero. Active ruleset `25910947` required zero approvals and resolved threads;
no quota error or merge bypass was involved. This PR reconciles PR #293's merge
evidence and current main baseline; it adds no runtime behavior or acceptance.

## PR #293 merge verification — 2026-11-14

PR [#293](https://github.com/RobCZart82/YamAN1x/pull/293) merged by squash at
`2026-11-14T16:13:11Z` from exact head
`7ac1bca94c653b26b60754982779ee2f7e68b73b` to main
`503c75b5b9bccb74168247bacb4c9be24a63ba62`. PR-head Linux, macOS and Windows
checks passed (ROM-free CI run `43611079865`) and initial-decode MSan passed
(run `43611079823`). Exact-main Linux, macOS and Windows checks passed
(ROM-free CI run `43614402134`); initial-decode MSan passed (`43614402029`).
The Ubuntu job completed its extended UBSan/ASan checks successfully. MAME
research was path-filtered for this documentation-only PR. Codex exact-head
review completed without findings (summary comment `6879860925`, receipt
`6879884413`). GitHub review submissions, inline comments and threads were
zero. Active ruleset `25910947` required zero approvals and resolved threads;
no quota error or merge bypass was involved. This PR reconciles PR #292's merge
evidence and current main baseline; it adds no runtime behavior or acceptance.

## PR #292 merge verification — 2026-11-14

PR [#292](https://github.com/RobCZart82/YamAN1x/pull/292) merged by squash at
`2026-11-14T14:52:58Z` from exact head
`7ae2fccee343257a67acb7541d30f191d2f925fe` to main
`6039cc3833c35a278517e4541ed3d84fb527bb2b`. PR-head Linux, macOS and Windows
checks passed (ROM-free CI run `43603781411`) and initial-decode MSan passed
(run `43603781407`). Exact-main Linux, macOS and Windows checks passed
(ROM-free CI run `43607171460`); initial-decode MSan passed (`43607171485`).
The Ubuntu job completed its extended UBSan/ASan checks successfully. MAME
research was path-filtered for this documentation-only PR. Codex exact-head
review completed without findings (summary comment `6878585874`, receipt
`6878605101`). GitHub review submissions, inline comments and threads were
zero. Active ruleset `25910947` required zero approvals and resolved threads;
no quota error or merge bypass was involved. This PR reconciles PR #291's merge
evidence and the current main baseline; it adds no runtime behavior or
acceptance.


## PR #291 merge verification — 2026-11-14

PR [#291](https://github.com/RobCZart82/YamAN1x/pull/291) merged by squash at
`2026-11-14T13:41:50Z` from exact head
`58d3ed1851ff56cdb98aa0996cc73e5efeeba57d` to main
`c89ff8829903ce98ec401ecf99ee677298a41b45`. PR-head Linux, macOS and Windows
checks passed (ROM-free CI run `43598744476`) and initial-decode MSan passed
(run `43598744479`). Exact-main Linux, macOS and Windows checks passed
(ROM-free CI run `43601058839`); initial-decode MSan passed (`43601058793`).
All main platform jobs, including the extended Ubuntu UBSan/ASan checks,
passed. MAME research was path-filtered for this documentation-only PR.
Codex exact-head review completed without findings (summary comment `6877817999`,
receipt `6877830886`). GitHub review submissions and threads were zero. Active
ruleset `25910947` required zero approvals and resolved threads; no quota error
or merge bypass was involved. This PR reconciles PR #290's merge evidence and
the current main baseline; it adds no runtime behavior or acceptance.

## PR #290 merge verification — 2026-11-14

PR [#290](https://github.com/RobCZart82/YamAN1x/pull/290) merged by squash at
`2026-11-14T12:33:00Z` from exact head
`f9d2d50ee1cb098e1058234157a31dc405aaf975` to main
`540dbc7729e7102349150cd0cc7f1142ebec792d`. PR-head Linux, macOS and Windows
checks passed (ROM-free CI run `43591748905`) and initial-decode MSan passed
(run `43591748978`). Exact-main Linux, macOS and Windows checks passed
(ROM-free CI run `43595379141`); initial-decode MSan passed (`43595379179`).
All main platform jobs, including the extended Ubuntu UBSan/ASan checks,
passed. MAME research was path-filtered for this documentation-only PR.
Codex exact-head review completed without findings (summary comment `6876815402`,
receipt `6876830710`). GitHub review submissions and threads were zero. Active
ruleset `25910947` required zero approvals and resolved threads; no quota error
or merge bypass was involved. This PR reconciles PR #289's merge evidence and
the current main baseline; it adds no runtime behavior or acceptance.

## PR #289 merge verification — 2026-11-14

PR [#289](https://github.com/RobCZart82/YamAN1x/pull/289) merged by squash at
`2026-11-14T11:19:16Z` from exact head
`569f237c6efb0d4d9c6f63cf70756de47b8bc343` to main
`ff04d57710c8e3a6925c93601254460b799ca20b`. PR-head Linux, macOS and Windows
checks passed (ROM-free CI run `43585389110`) and initial-decode MSan passed
(run `43585389139`). The exact-main Linux, macOS and Windows checks passed
(ROM-free CI run `43589458644`); initial-decode MSan passed (`43589458623`).
The exact-main arithmetic UBSan and reset/peripheral/reentry ASan+UBSan steps
also passed. MAME research was path-filtered for this documentation-only PR.
Codex exact-head review completed without findings (review comment `6875921191`,
summary `6875904421`). GitHub review submissions and threads were zero. Active
ruleset `25910947` required zero approvals and resolved threads; no quota error
or merge bypass was involved. This PR reconciles #288's merge evidence and the
current main baseline; it adds no runtime behavior or acceptance.

## Fresh bounded local firmware observation — 2026-11-14

On main `32234b24a113de57f7d3704114caa9f527eaae8a`, the read-only AN1x 1.04
probe requested 20,000,000 cycles, a 1,000,000-cycle slice and a 10,000,000
callback ceiling using the explicit all-zero eight-channel scan and
`lcd-meg-vop3-idle-panel-experiment-16mhz` profile. It stopped at the cycle
limit after 3,184,647 callbacks, with no CPU failure or access fault. Final
peripheral cycle was 20,000,000, PC 247044; MEG controls/status reads 5/1;
VOP3 writes [11557,516], reads [448,0], sample passes [0,0]; GPIO writes 6329;
ADC sample counts were all zero. `audio_accepted` and `firmware_boot_accepted`
were false. ROM SHA-256 before/after was
`4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe`; the ROM
was unchanged and outside Git. The pinned MAME source was not rebuilt or run.
This bounded synthetic-profile progress is not complete boot, hardware, MIDI,
audio or REAPER acceptance.

## PR #288 merge verification — 2026-11-14

PR [#288](https://github.com/RobCZart82/YamAN1x/pull/288) merged by squash at
`2026-11-14T09:39:10Z` from exact head
`7e17723c5fd224811f983cffa6ef71859053b7e2` to main
`32234b24a113de57f7d3704114caa9f527eaae8a`. PR-head Linux, macOS, Windows,
MSan and MAME research checks passed (runs `43578348154`, `43578348184`,
`43578348149`); exact-main checks passed (runs `43581562463`, `43581562524`,
`43581562384`). Codex exact-head review completed without findings (comment
`6874898918`); the earlier P2 patch-hunk finding was fixed and its thread
resolved. Active ruleset `25910947` required zero approvals and resolved
threads. No quota error was reported and no merge bypass was used. The bounded
observer and timing audit do not establish causality, data meaning, hardware
agreement, full boot, MIDI, DSP samples, audio or REAPER acceptance.

This English document no longer mixes Hungarian passages into its text. The original Hungarian-language passages are preserved in the [Hungarian notes archive](HUNGARIAN_NOTES_HUN.md).

## PR #287 merge verification — 2026-11-14

PR [#287](https://github.com/RobCZart82/YamAN1x/pull/287) merged by squash at
`2026-11-14T06:39:15Z` from exact head
`6ebf0262c056d2fecaf68216c419c3a0a2f3ee42` to main
`dd988f6c9aa2fc147b9f0022f188202f722aa844`. ROM-free CI and initial-decode
MSan passed on the PR head (`43563617346`, `43563617365`) and exact main
(`43567393627`, `43567393625`). MAME research was path-filtered for this
documentation-only change. Codex exact-head review completed without findings
(issue comment `6872683772`); GitHub review submissions, inline comments and
threads were zero. Active ruleset `25910947` required zero approvals and
resolved threads. No quota error was reported and no merge bypass was used.

## PKS caller-input timing windows — local candidate — 2026-11-14

Two fresh nine-second passive/default-input probes recorded six `39AC`
source-buffer byte writes. The `2349EA` read (`4000/FF00`, selected byte `40`,
post-fetch PC `002A08`) preceded the first three writes by 12,625/20,125/27,625
ns; values were `E0 00 20`. The `237204` read (`FF00/00FF`, selected byte `00`,
post-fetch PC `001FD8`) preceded the next writes by 10,375/17,875/25,375 ns;
values were `E0 00 00`. CCR remains raw evidence only. The two manifests match
on 26 non-trace fields. These timing windows do not prove causality or data
meaning and do not establish hardware, boot, MIDI, DSP, audio or REAPER
acceptance. ROM unchanged/outside Git; pinned MAME source
`706dbb73281320c54d7c2f16262c1c3786f2be01`. This remains a local candidate,
not merged work.

## PR #286 merge verification — 2026-11-14

PR [#286](https://github.com/RobCZart82/YamAN1x/pull/286) merged by squash at
`2026-11-14T04:59:45Z` from exact head
`e4275149ab59aa16ef248dd093a57619374b913c` to main
`23a9ebd14cdd94f5caa0d2c7c2d8e50b264cf793`. PR-head Linux, macOS, Windows,
MSan and MAME research jobs `132327910312`, `132327910121`, `132327910358`,
`132327911265` and `132327910017` passed. Exact-main jobs `132339274917`,
`132339274797`, `132339274953`, `132339274742` and `132339274608` passed.
Codex review completed without findings on the exact PR head (comment
`6871541719`); GitHub review objects and inline review comments were zero.
Active ruleset `25910947` required zero approvals and resolved threads. No
quota error was observed and no merge bypass was used. The change raises only
the bounded firmware-probe ceilings and adds no hardware/audio acceptance.

## PR #285 merge verification — 2026-11-14

PR [#285](https://github.com/RobCZart82/YamAN1x/pull/285) merged by squash at
`2026-11-14T02:49:42Z` from exact head
`34555e7dac8ed50170900b1fdd122d4507e1a6da` to main
`266345d257d1098df137ffc253a197fa7a874822`. PR-head Linux, macOS, Windows
and MSan jobs `132294248573`, `132294248680`, `132294248311` and `132294248304`
passed. Exact-main jobs `132305010072`, `132305009831`, `132305010191` and
`132305010038` passed. MAME research was path-filtered on both revisions; the
PR changed documentation only. Codex review completed without findings on the
exact PR head (comment `6869999662`); GitHub review objects and threads were
zero. Active ruleset `25910947` required zero approvals and resolved threads.
No quota error was observed and no merge bypass was used. This PR reconciled
the #284 merge evidence and changed no runtime behavior or hardware/audio
acceptance.

## PR #284 merge verification — 2026-11-14

PR [#284](https://github.com/RobCZart82/YamAN1x/pull/284) merged by squash at
`2026-11-14T01:29:44Z` from exact head
`685a822901038c23168ce48e6f6de6ae0c0072d9` to main
`bc5626b983b246d8f12ce78c162001471e274075`. PR-head Linux, macOS, Windows
and MSan jobs `132268621677`, `132268622285`, `132268622070` and `132268621268`
passed. Exact-main jobs `132281035972`, `132281035835`, `132281035535` and
`132281036016` passed. MAME research was path-filtered on both revisions; the
PR changed documentation only. Codex review completed without findings on the
exact PR head (comment `6868780442`); GitHub review objects and threads were
zero. Active ruleset `25910947` required zero approvals and resolved threads.
No quota error was observed and no merge bypass was used. The PR reconciled
#283's merge evidence and language-separated current-main summaries; it changed
no runtime behavior or hardware/audio acceptance.

## PR #283 merge verification — 2026-11-13

PR [#283](https://github.com/RobCZart82/YamAN1x/pull/283) merged by squash at `2026-11-13T23:45:12Z` from exact head
`3e0e96da1370cafc96cc5ba1c59d3bfd3fdab764` to main `2ff9f71c61ef8159a6bb815e76e3cd287b183635`. The PR-head Linux, macOS, Windows and MSan check runs
`132228693693`, `132228693209`, `132228693598` and `132228692316` passed.
The exact-main runs `132243187258`, `132243186841`, `132243187504` and
`132243187197` passed. MAME research was path-filtered on both revisions; the
PR changed documentation only. Codex review completed without findings on the
exact PR head (comment `6867237322`); GitHub review objects and threads were
zero. The active ruleset `25910947` required zero approvals and resolved review
threads. No quota error was observed and no merge bypass was used. The PR
reconciled #282's language-separated documentation records and changed no
runtime behavior or hardware/audio acceptance.

## PR #282 merge verification — 2026-11-13

PR [#282](https://github.com/RobCZart82/YamAN1x/pull/282) merged at
2026-11-13T22:27:37Z by squash from exact head
`d87d70c00b732e7161a720ec7104f3bc06eb9c07` to main
`e718062c9989bca1d0cf4447df9b4c83ed5324b5`. All five PR-head checks passed
(jobs `132196541298`, `132196541229`, `132196541079`, `132196395753`,
`132196540771`); all five exact-main checks passed (`132209724108`,
`132209724497`, `132209724505`, `132209723644`, `132209723823`).

Codex review on earlier head `a8216d5c69c3fc820ad907840dd52e63c93bddc0`
reported P2 finding `4569089709` about missing digest values and command
blocks separated from the Mac handoff. The final head restores the labeled
hashes and keeps the language-neutral command blocks with the Hungarian
explanation. The review thread was resolved. No second exact-head Codex review
summary was observed. Ruleset `25910947` required zero approvals and resolved
threads; no quota error was observed and no merge bypass was used. This PR
only separates English and Hungarian documentation and adds no runtime or
hardware/audio acceptance.

## PR #281 merge verification — 2026-11-13

PR [#281](https://github.com/RobCZart82/YamAN1x/pull/281) merged at
2026-11-13T20:55:09Z from exact head
`d6a7b8b02d675b2d4c9b8d9ae87052686cb33974` to main
`5cc1eba0cadc9abab98457ac824604419ff0f84f`. All five PR-head checks and all
five exact-main checks passed (job IDs are recorded in the structured ledger).
The Codex review result was absent; GitHub review objects and threads were
absent as well. The active ruleset `25910947` required zero approvals and
resolved threads. No quota error was observed and no merge bypass was used.

## PR #280 merge verification — 2026-11-13

PR [#280](https://github.com/RobCZart82/YamAN1x/pull/280) merged at
2026-11-13T19:02:41Z from exact head
`8eb0eaaac1b7390a43f323f09ba0adfee792e436` to main
`284c0f1a273b6212272b80458eba7b6417e4dfee`. Linux, macOS, Windows, MSan
and MAME research checks passed on the PR head (jobs `132081161291`,
`132081161363`, `132081160837`, `132081161511`, `132081161303`) and exact main
(jobs `132102887643`, `132102887232`, `132102887927`, `132102887298`,
`132102887771`). Codex's exact-head review completed without findings (issue
comment `6861430543`); GitHub review objects and threads were zero. Active
ruleset `25910947` required zero approvals and resolved threads; no quota error
or bypass was involved.

The bounded probe accepts an explicit constant input for all eight ADC channels
and has a 250,000,000-cycle / 50,000,000-callback finite ceiling. Four fresh
read-only runs reached that ceiling with no bus fault, `audio_accepted:false`
and VOP3 sample passes `[0,0]`. AN0–AN3 and AN4–AN7 scan start deadlines were
stable across slice sizes. The six-vector 100-million-cycle sweep found that
only AN3 changed the trace among the tested zero, maximum and one-hot values.
This is synthetic firmware progress only, not hardware agreement, complete
boot, MIDI, audio or REAPER acceptance. The ROM SHA remains unchanged and
outside Git; no new MAME build/run was made.

## Bounded firmware probe — merged in PR #286 — 2026-11-14

PR #286 raises only the explicit boot probe's finite ceilings to 600,000,000
cycles and 125,000,000 callbacks; the slice ceiling remains 1,000,000 and
fail-stop classifications stay unchanged. Four fresh read-only AN1x 1.04 runs
(AN3=0/1023 by 4,096/1,000,000-cycle slices) all reached the cycle cap without
access faults. First conversion was at cycle `95,706,795`; AN0–AN3 scanning
began at `95,707,121`, with subsequent deadlines `[95707387,95707643,95707899]`;
AN4–AN7 scanning began at `127,793,965`, with subsequent deadlines
`[127794231,127794487,127794743]`. These deadlines matched across all four
runs. Final PC was `62010` for AN3=0 and `1896` for AN3=1023. Callback totals
ranged from `94,217,090` to `94,511,131` and varied by slice size. Every run
reported VOP3 sample passes `[0,0]`, `audio_accepted:false` and
`firmware_boot_accepted:false`. This remains a constrained synthetic probe, not
physical control agreement, complete boot, MIDI, audio or REAPER acceptance.
The ROM SHA-256 `4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe`
is unchanged and outside Git. MAME remains pinned at
`706dbb73281320c54d7c2f16262c1c3786f2be01`; no new local build/run was made.
## PR #279 merge verification — 2026-11-13

PR [#279](https://github.com/RobCZart82/YamAN1x/pull/279) merged at
2026-11-13T17:34:43Z from exact head
`bcdb21bada7c02912ebf8966fdadd99f08a25be5` to main
`40d7847ad23c05a1c11a52659dfbc4181dc0ebe2`. Linux, macOS, Windows, MSan and
MAME research checks passed on the PR head (jobs `132026604026`, `132026603408`,
`132026604067`, `132026603850`, `132026603857`) and on exact main
`40d7847` (jobs `132053535173`, `132053535251`, `132053534783`,
`132053535103`, `132053534152`). Codex's exact-head code review completed
without findings (issue comment `6859252684`); GitHub reviews and review threads
were zero. Active ruleset `25910947` requires zero approvals and resolved
threads; no quota error or bypass was involved.

The bounded probe now accepts the explicit eight-channel constant scan profile
and uses its AN3 entry for the preceding single conversion. Four read-only
100-million-cycle runs showed equal scan callback deadlines/counts across slice
sizes; AN3=0 versus 1023 changed the final CPU/GPIO trace, while VOP3 sample
passes remained zero. This is synthetic firmware progress only, not hardware,
boot, MIDI, audio or REAPER acceptance. ROM hash
`4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe` is
unchanged and outside Git; the MAME source remains pinned at
`706dbb73281320c54d7c2f16262c1c3786f2be01` with no new build/run.

## PR #278 merge verification — 2026-11-13

PR [#278](https://github.com/RobCZart82/YamAN1x/pull/278) merged on
2026-11-13T15:54:46Z from exact head
`78d035be01399bcd70367598dc8c849106f1aa4b` to main
`a778dd36d56795e4043e6d42f8e6031914499dbb`. Its exact-head Linux, macOS,
Windows and MSan checks passed (runs `43451298146` and `43451297798`). MAME
research was path-filtered because the documentation-only change did not touch
its watched files. All four corresponding checks passed on exact main
`a778dd3` (runs `43457354086` and `43457353783`). Codex review completed
without findings (comment `6857190154`); GitHub review objects, inline comments
and threads: zero. Active ruleset `25910947` requires the three platform checks,
zero approvals and resolved threads. No quota error was reported; no bypass was
used. PR #278 reconciled #277's merge record and added no runtime behavior.

## PR #277 merge verification — 2026-11-13

PR [#277](https://github.com/RobCZart82/YamAN1x/pull/277) merged on
2026-11-12T20:21:06Z from exact head
`6fa64ebcb2bfbb5cb72920c251117319d2819ed4` to main
`fce5f65ce5e43c36ceb7eb67a13f9f2040dbcb5a`. Its exact-head Linux, macOS,
Windows and MSan checks passed (workflow runs `43259845185` and
`43259845433`). MAME research was not run: this documentation-only change did
not match that workflow's `research/**`, `src/**`, tool or workflow path filters.
The exact-main Linux, macOS, Windows and MSan checks also passed (runs
`43299437756` and `43299436402`). The active ruleset requires all three platform
checks, zero approving reviews and resolved review threads. Codex's exact-head
review completed without findings (comment `6829550926`); GitHub recorded zero
review objects, inline comments and review threads. No quota error was reported
and no merge bypass was used. This PR only reconciles the #276 merge evidence
in the documentation and ledger; it adds no runtime behavior or acceptance.

PR [#274](https://github.com/RobCZart82/YamAN1x/pull/274) merged on
2026-11-11 at 21:56:03 UTC (22:56:03 Europe/Budapest), from final head
`329a7bf626e251c39a3273eef69dad24ad3e161e` to main
`d9f9ffb04e5dee587efebf33b6cf6bfc17b95f94`. The final-head platform CI,
MSan and MAME research workflows passed (runs `43102583960`, `43102583923`,
`43102583907`). The exact-main runs also passed:
[Linux/macOS/Windows](https://github.com/RobCZart82/YamAN1x/actions/runs/43107390172),
[MSan](https://github.com/RobCZart82/YamAN1x/actions/runs/43107390248) and
[MAME research](https://github.com/RobCZart82/YamAN1x/actions/runs/43107390414).
[Codex review](https://github.com/RobCZart82/YamAN1x/pull/274#issuecomment-6806170735)
completed without findings on that final head; the earlier result-read finding
was addressed and its review thread is resolved.

Corrected all nine RobCZ82 repository links to RobCZart82. Updated the current
roadmap inventory to 138 CTest groups, 127 Python cases and 14 targeted
source-context cases; the research patch count remains 13. Reconciled the
ledger runtime baseline and moved #274's completed record into merged entries.
The #275 preparation record is dated and does not declare an active candidate
status that would become stale after this documentation change merges.
Earlier preparation and validation notes below are historical records;
their pending-CI/review wording describes the state before final verification.

Read-only validation of main `d9f9ffb`: fresh Windows Release build and
137/137 runnable CTest groups passed (52.33 s); Python wrapper excluded and
run separately. Python: 126/127 passed, one WinError 1314 symlink privilege
error. Targeted source-context tests under Python -O: 14/14 passed. Source
and notice audits passed (688 files/201 upstream identities;
231 covered files/five licence texts). These counts do not imply legal or
binary-distribution clearance. No new firmware run, hardware/MIDI/audio/REAPER
acceptance or local sanitizer run was performed. This correction changes docs
only; its own PR checks remain separate from the verified #274 checks above.
Documentation correction checks passed: UTF-8, local Markdown file targets,
ledger uniqueness and merge ancestry (267 entries), current inventory, source
and notice audits, and git diff --check. No runtime source or tests changed.

## PR #274 — Keep optional AN3 result reads fail-closed — 2026-11-11

The first code head received a Codex review finding on commit
`2e2dcc08a24ac9aee9c59a9f0e9b995481d5a2d29` (comment
`4542789621`, thread `PRRT_kwDOVYYWIs62V_vy`). The bounded probe's sink always
had an `adc_an3_sample` method, so compile-time detection exposed ADDRD result
reads even when no `--adc-an3` value was configured. Added the optional
`adc_an3_enabled()` sink predicate and gate aligned word plus high/low byte
result reads on it. Sinks without this predicate retain their prior callback
mapping behavior.

Synthetic CPU programs now prove that the no-input profile fails at the exact
`FFFFE6` word read and `FFFFE6`/`FFFFE7` byte reads, while an explicit AN3
sample still permits a result-word read after conversion. The targeted probe
CTest passed; full Release build and 138/138 CTest groups passed; the Python
suite passed 127/127; `git diff --check` passed. The MAME and MSan research
workflows and all three platform jobs for the previous exact PR head completed
successfully. Corrective-head checks and review are pending; the old finding
has been fixed in this candidate but its GitHub thread remains to be answered
and resolved after push. No quota error was reported. No new MAME build/run or
ROM access was performed for this source correction.

## PR #273 merge and explicit AN3 boot-probe input — 2026-11-11

PR [#273](https://github.com/RobCZart82/YamAN1x/pull/273) merged by squash from
checked head `37d1fd8e6a75b7a22dffeecc4004aece45e76dfe` to
`f8efa6bb8c7fb349cd75ca3ad713038754687d68`. Its Linux/macOS/Windows/MSan
checks and the four exact-main checks passed. The Codex review summary on the
PR head completed without findings (comment `6804342900`); there were no
GitHub review objects or threads, no quota evidence, and no bypass.

The following candidate is open as [PR #274](https://github.com/RobCZart82/YamAN1x/pull/274)
and adds explicit `--adc-an3=0..1023` support to the bounded firmware probe.
Its final-head CI and review are pending. No option preserves the previous strict failure. A
synthetic program tests 0 and 1023, rejects malformed/duplicate options,
checks exactly one sample callback and checks that its cycle is invariant
across CPU slice partitions. Release build, 138/138 CTest groups, 127/127
Python tests and the repository audit (688 files, 201 upstream identities)
passed.

Fresh read-only AN1x 1.04 diagnostics with constant inputs 0 and 1023, and
4,096/1,000,000-cycle slices, all sampled once at cycle 95,706,795 and reached
the same later unsupported byte write at FFFFE8, PC 1B84, cycle 95,707,121.
The four non-slice reports matched. This does not show an input-dependent
firmware result or establish full boot, hardware agreement, MIDI, sound or
REAPER. ROM SHA-256 remained
`4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe`; the ROM
was unchanged and outside the repository. No MAME build/run was made for this
probe-only change; the pinned source remains
`706dbb73281320c54d7c2f16262c1c3786f2be01`.

## #264 merged — 2026-11-09

The new bounded read-only observer captured 1,928 events at word bases 237202, 237204 and 2349E8 over two identical nine-second passive/default-input runs. Both traces were byte-identical (SHA-256 `8acf5f8c23ce9a912be8fa0a25323be342ab3f37084d3fbed012a18b5133172e`); no events were dropped. The instrumented MAME binary was `0a7115cb99760c3644affe2a8f22a4491a180a824ab21b1d2b18d700174c1768`, baseline binary `6269f609a41a7e9e7202d2be9d3edc03f8744b48219fac0c9ebdfe1fea0746ff`, both built from locked source `706dbb73281320c54d7c2f16262c1c3786f2be01`. Baseline metadata was identical on 26 non-trace fields. The local AN1x 1.04 ROM hash stayed `4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe`; it remains outside the repository and unchanged. This does not prove ADC/PKS semantics, hardware agreement, full boot, MIDI or audio; VOP3 samples stayed zero.

The first full CTest run exposed the new research patch missing from the existing source-attribution inventory. Added the patch entry under that existing reviewed-patch category (no new license choice); after the correction, all 137/137 CTest groups passed in 52.09 seconds. The trace target, all 109 Python tests, repository audit and source-attribution audit pass. Source-attribution coverage is not legal clearance or binary-distribution approval.

PR [#264](https://github.com/RobCZart82/yaman1x/pull/264) merged by squash at `a2f52d020ebc6d70e7ade57d9b78a920a9e2af4c` on 2026-11-09T17:35:18Z from verified head `1092df38cb5278e3db50ef29ac6c99fa621c85ce`. PR-head checks passed (ROM-free CI `42652447163`, MSan `42652447223`, MAME research `42652447044`); merge-commit checks passed (ROM-free CI `42666087454`, MSan `42666087385`, MAME research `42666087403`). Codex's review summary completed without findings on the exact head; there were no GitHub review objects or threads and no quota issue was reported. Ruleset required zero approvals and resolved threads. Two macOS hosted-runner acquisition attempts failed with capacity annotations; after each workflow completed, only the failed job was retried, and the third attempt passed. Merge used the verified head without bypass.

## #263 merged — 2026-11-09

Squash merge `7802b8b310529562604857e8ee7fcab977401f20` from head `5c18c959e11a09cc0ce7623929e17fec358af773`, 2026-11-09T15:03:12Z. PR-head ROM-free CI run `42634717942` and initial-decode MSan run `42634718124` succeeded; merge-commit ROM-free CI `42640712610` and MSan `42640713034` succeeded (three platform jobs plus MSan). Active ruleset requires zero approvals and resolved review threads. The Codex review summary comment reports a completed review without findings on the exact PR head. No GitHub review objects or threads were recorded. No quota issue was reported. Merge used the verified head without bypass.

## #260 merged — 2026-11-08

Merge `c9801acf0d204f361f1e959a7701bd11e84371f0`; PR head
`f0ab206c26e0895b49b8d8ca1d5ed2cc2ba9dc83`. All four PR-head checks passed:
platform/sanitizer run `42501098168` and initial-decode MSan run
`42501098190`. No review, comment, review-thread or quota result was recorded.
The active ruleset requires zero approvals and resolved threads; the merge
completed with no unresolved thread reported. Squash merge used the verified
head without bypass. Main CI passed on the merge SHA: ROM-free CI run
`42503526701` (Linux, macOS, Windows, ASan/UBSan) and initial-decode MSan run
`42503526582`.

## PKS control and ramp RAM reads — merged in #262, 2026-11-09

A local MAME binary with read-only taps was built using the explicit macOS OSD target (`OSD=mac`); SDL3 was not required. Two identical nine-second passive/default-input runs at the locked source commit `706dbb73281320c54d7c2f16262c1c3786f2be01` produced byte-identical traces, each 65,370 lines. The unchanged AN1x 1.04 ROM SHA-256 was `4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe`; the diagnostic binary SHA-256 was `bd762ab222095721ea0843e7a765b8c844bcf47cc13bc182fcaffcf7d050aa88`.

The taps observed 956 reads across aligned word bases `237202` and `237204` (478 each), nine writes across those bases, and 480 reads plus 483 writes at `2349E8`. Reads at `2349E8` returned zero in this profile. At base `237204`, the low-byte read lane (`mask=00ff`) is consistent with the static disassembly `mov.b @h'237205,r2l` at `001fd2`, with the callback reporting `pc=001fd8`. Callback PC is the H8 CPU's reported post-fetch PC, not an instruction-start address. These are RAM address/lane observations only; they do not establish what the bytes mean or whether they are ADC/PKS inputs.

Both run metadata objects matched. The profile used passive DSP, no DMS board, no MIDI input and no DSP sample execution. VOP3 samples stayed at zero and complete boot remained false. The tap callbacks log address/data/mask/PC and do not modify read data. This is limited evidence from one profile and horizon; no alternate-input or hardware comparison was run. It does not establish ADC arithmetic, PKS behavior, hardware agreement or audio. Next: capture bounded CPU context or instruction-fetch history around these operand accesses and their preceding writes to follow value provenance.

PR [#262](https://github.com/RobCZart82/yaman1x/pull/262) merged at `1cdeb8f7aa629aa969beae9cce55c9292502522a` from head `53c91d5855aded332c4bd457acd766e143eb800f` on 2026-11-09T06:17:57Z. All four PR-head checks passed (ROM-free CI `42520377872`, initial-decode MSan `42520377977`); all four required main checks passed on the merge commit (ROM-free CI `42572182568`, MSan `42572182585`). The active ruleset required zero approvals and resolved review threads. No reviews, comments or threads were recorded; no automatic-review outcome or quota evidence is claimed. Squash merge used the verified head without bypass.

## PKS writer caller sites — merged in #261, 2026-11-08

PR #261 merged at `9c89f291a630c86b959c3e173cfabbae1b54164d`, from head `f3ce99d10fe34f33e668cfad3c2a62d3c03cba84`. Four PR-head checks passed (runs `42512461512`, `42512461563`); all four required main checks passed (runs `42515701366`, `42515701585`). Active ruleset required zero approvals and resolved threads; no reviews, comments or threads were recorded. No automatic-review outcome or quota evidence is claimed. Squash merge used the verified head without bypass.

## Local PKS writer-caller trace inputs — 2026-11-08

The original MAME source commit remained
`706dbb73281320c54d7c2f16262c1c3786f2be01`; the 1.04 ROM SHA-256 stayed
`4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe`. The
repeat binary SHA-256 was `9bec05eb72cf23c2af560caa317ced45a406d439eafaeb51a7387b1c0fcc3b37`;
the earlier run used `182d16627ad317db929cac7de9a1f174abeadee3a355c6295f399a4a34eeb265`.
VOP3 samples remained zero. Boot was incomplete, no MIDI was supplied, and
no reply was injected. The read-only research result is evidence about this
single passive/default-input profile only.

## #259 merged — 2026-11-08

Merge 68e654d5a0b31d459f0714bd33884db989123fde. All four checks passed on
5c1f7e4ceb424d781bb515377739f00f44c25add. No automatic review result or
quota evidence was recorded. Available reviews/reactions were empty;
rules required zero approvals. Manual review checked documentation against
paired local observations and the passing repository audit. No review
threads. Squash merge used the verified head without bypass. Main CI passed on the merge SHA: ROM-free CI run 42493905522 and initial-decode MSan run 42493905532 (three platform jobs plus MSan).

## PKS caller source chain — merged in #259, 2026-11-08

Twelve read-only probes connected the earlier caller's memory reads to
preceding writes and verified the writer's register context. All baseline
JSON bytes remained identical; same-input logs matched across slices.
See [combined source-chain observations](pks-payload-path.md). The ADC
calculation remains unproven. Next: trace R0L before the FA92 write context.
Boot, MIDI and audio remain unaccepted.

## Local caller-source write follow-up — 2026-11-08

Four additional read-only probes observed byte writes to 22D9EF and
word writes overlapping it at 22D9EE. Baseline JSON remained byte-identical
and same-input logs matched across slices. Each of the eight AN2 and six
AN6 reads at last fetch 57AEA matched the latest preceding byte write,
whose last fetch was FA94. Startup overlapping word writes were tracked
separately. This links the local source to a new writer, not ADC arithmetic.
ROM hash stayed 4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe.
Next: inspect the register context and callers at FA94; publish the combined
investigation after establishing the input boundary. No runtime changes.

## Local investigation pending publication — 2026-11-08

Four read-only AN2/AN6 fixed-horizon probes expanded caller observation to
57000–57D4F. Each baseline JSON remained byte-identical and same-input logs
matched across slices. At last fetch 57AEA, byte reads from 22D9EF reproduced
the eight AN2 and six AN6 outgoing bytes in order. This identifies another
upstream memory source, not ADC arithmetic or a complete causal chain.
ROM SHA-256 remained 4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe.
Next: trace writes to 22D9EF before publishing the combined investigation.
No new PR or runtime change; boot, MIDI and audio remain unaccepted.

## #258 merged — 2026-11-08

Merge 5f6a4d762578810c3a248d35f27786d1be5a76ec. All four checks passed on
e8c6e47bb5f79b504d6d7500ae70774ce608cc46. Automatic review completed on
that head without findings (issue comment 6721573704). No review threads.
Squash merge used the verified head without bypass. All four applicable main checks passed before further work.

## Earlier PKS entry predecessor — merged in #258, 2026-11-08

Eight read-only probes identified an earlier path carrying the same source
byte at fourteen paired observations. Baseline JSON stayed identical;
same-input logs matched across slices. See [predecessor observations](pks-payload-path.md).
No ADC-data source was established in this bounded window. Next: follow
the value before that path. Boot, MIDI and audio remain unaccepted.

## #257 merged — 2026-11-08

Merge debf38bc40b18462ac6c8ed494cb781aac190bfb. All four checks passed on
62fa1f45c7d0b899e8fc16ac90dc097923e986e3. Automatic review completed on
that head without findings (issue comment 6720799162). No review threads.
Squash merge used the verified head without bypass. All four applicable main checks passed before further work.

## PKS source operand identified — merged in #257, 2026-11-08

Four read-only probes verified the R1L-to-R4L byte transfer and found the
same values already present at the earlier entry boundary. Baseline JSON
remained identical and same-input logs matched across slices. See
[source operand observations](pks-payload-path.md). Next: trace the callers
that provide R1L. ADC arithmetic, boot, MIDI and audio remain unaccepted.

## #256 merged — 2026-11-08

Merge 7e41abd31e8cf5c6ae16a5c910930dcab8d05b4a. All four checks passed on
e9c4a5e62415440b97b1b6f7e6ec0b490294f26f. Automatic review completed on
that head without findings (issue comment 6720071043). No review threads.
Squash merge used the verified head without bypass. All four applicable main checks passed before further work.

## PKS value-setting interval — merged in #256, 2026-11-08

Four read-only probes narrowed the observed register-value change before
source-byte writes. All baseline JSON bytes remained identical and
same-input logs matched across slices. See [transition observations](pks-payload-path.md).
The source operand and ADC arithmetic remain open. Next: trace that operand
back to ADC intermediates. Boot, MIDI and audio remain unaccepted.

## #255 merged — 2026-11-08

Merge 4b7c754567e01f797d1f95f363e0f747b178769b. All four checks passed on
ca9cfd5b0d4bbb9e21d3f435b565a54b08071307. Automatic review completed on
that head without findings (issue comment 6719351081). No review threads.
Squash merge used the verified head without bypass. All four applicable main checks passed before further work.

## PKS source-write register context — merged in #255, 2026-11-08

Eight read-only probes identified the destination and byte value in CPU
snapshots at the source writes. All previous JSON bytes remained identical;
same-input logs matched across slices. See [register observations](pks-payload-path.md).
The ADC-to-payload arithmetic is still open. Next: trace the register value
into this write context. Boot, MIDI and audio remain unaccepted.

## #254 merged — 2026-11-08

Merge 6794224c9d7f9000a25dcf1b51d93a523e2a3705. All four checks passed on
cdc4ddabf990b1a53c67962d151b390f986756c8. Automatic review completed on
that head without findings (issue comment 6718642881). No review threads.
Squash merge used the verified head without bypass. All four applicable main checks passed before further work.

## Earlier PKS staging source — merged in #254, 2026-11-08

Eight read-only probes identified an earlier mutable source region feeding
the staging bytes. Baseline JSON remained identical and same-input logs
matched across slices. See [source observations](pks-payload-path.md).
The observed copy path still does not prove the ADC-to-payload calculation.
Next: follow its input reads and callers. Boot, MIDI and audio remain open.

## #253 merged — 2026-11-08

Merge 8ee84ea636c7cd2acb1f98d4c45d92f3147556ce. All four checks passed on
7ce820162888699fcef540bff8055bd16698d428. Automatic review completed on
that head without findings (issue comment 6717964731). No review threads.
Squash merge used the verified head without bypass. All four applicable main checks passed before further work.

## PKS staging data path — merged in #253, 2026-11-08

Eight read-only probes linked observed staging-byte writes and producer
reads to the previously verified transmit-buffer path. All baseline JSON
bytes stayed unchanged and same-input logs matched across slices. See
[staging observations](pks-payload-path.md).
The ADC-to-staging calculation is still open; no protocol or audio
acceptance is implied. Next: trace data inputs to the staging-write path.

## #252 merged — 2026-11-08

Merge 86e60b5c35a6a1b4d46c683398faded41bf8d8d9. All four checks passed on
00461c6cd9f93d377ec6f0d8e7a9dd9b26df623c. Automatic review completed on
that head without findings (issue comment 6717296450). No review threads.
Squash merge used the verified head without bypass. All four applicable main checks passed before further work.

## Distinct PKS enqueue paths — merged in #252, 2026-11-08

Four read-only probes reproduced distinct predecessor fetches for the D0
and E0 bytes before the common buffer writer. Baseline JSON remained
identical and same-input logs matched across slices. See
[bounded payload path observations](pks-payload-path.md) for addresses,
method and limits. Next: connect producer input reads to ADC intermediates.
Full boot, MIDI and audio remain unaccepted.

## #251 merged — 2026-11-08

Merge 0643ac56075ca0c518b8ba2f4f7c93d42036b322. All four checks passed on
ab66ffddcaf9ee9ad80924ad7fd57a7f9e5ac700. Automatic review completed on
that head without findings (issue comment 6716419524). No review threads.
Squash merge used the verified head without bypass. All four applicable main checks passed before further work.

## PKS buffer writer — merged in #251, 2026-11-08

Four read-only probes extended the previous AN2/AN6 traces with byte-write
observation for 2360CC–2360D3 and overlapping word-write observation for
2360CA–2360D4. The fixed horizon and both slice sizes were unchanged.
Every baseline JSON remained byte-identical; same-input logs matched.

All eight observed outgoing AN2 bytes and all six AN6 bytes had a preceding
matching byte write at the same RAM address, with last instruction-word
fetch FAC6. Each was then read at last fetch 18B0 and written to TDR1 five
cycles later. Earlier word writes zeroed the observed region during startup
(last fetch 9ADEA); these were initialization, not payload-byte writes.

This identifies a common enqueue/write site for the observed bytes, not
the higher-level payload generator. Last-fetch addresses remain distinct
from asserted instruction-start PCs. The bounded region and short horizon
do not establish queue capacity, wraparound or complete producer semantics.
Next: identify callers of the FAC6 path and follow their input values;
outgoing bytes still provide no basis for inventing a PKS reply.

ROM hash stayed
4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe.
Original MAME reference remains
706dbb73281320c54d7c2f16262c1c3786f2be01. No ROM contents are included.
VOP3 samples remain zero; full boot, MIDI and audio stay unaccepted.

## #250 merged — 2026-11-08

Merge 0d4c2e7d55348d7554874f44952dda888b7c7c1e. All four checks passed on
bdea2765f84774c59569f6cd418a474db2643325. Automatic review completed on
that head without findings (issue comment 6715696698). No review threads.
Squash merge used the verified head without bypass. All four applicable main checks passed before further work.

## ADC RAM intermediates and transmit reads — merged in #250, 2026-11-08

Four read-only probes added bounded write observers for last-fetch range
1B00–1DFF and byte-read observers for 1880–18B2 to the previous AN2/AN6
profiles. Each used 130 million requested cycles and both slice sizes.
All previous JSON outputs stayed byte-identical; same-input logs matched
across slices. Last-fetch addresses are not instruction-start PCs.

In the AN2-only case, nine writes each stored 03FF at 2349FA (last fetch
1BF0) and 234A0A (1D2A). In the AN6-only case, nine writes stored 03FF at
234A02 (1C98), and eight at 234A12 (1DBC). Both cases also stored 03FF once
at 234910 (1B7E). These observations locate intermediates; they do not
prove every dependency from ADC value to encoded payload.

The transmit path read consecutive bytes starting at RAM 2360CC with last
fetch 18B0. AN2-only reads through 2360D3 were D0 7F E0 00 20 E0 00 00;
AN6-only reads through 2360D1 were E0 3E 5F E0 7E 7F. Each read occurred
five CPU cycles before the corresponding TDR1 write and matched its byte.
This identifies a transmit-buffer source for every observed outgoing byte,
not the complete producer/consumer or wraparound semantics of that buffer.
Next: observe writes to this buffer and trace payload producers before
introducing any behavioral PKS reply.

ROM hash stayed
4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe.
Original MAME source remains locked at
706dbb73281320c54d7c2f16262c1c3786f2be01. No ROM contents are included.
VOP3 sample counters remain zero; full boot, MIDI and audio stay unaccepted.

## #249 merged — 2026-11-08

Merge 575d79e56fd13630ee38e6ad076e6d967347d508. All four checks passed on
6a289c00a02f6fa2606a31c352e430aeaf38355a. Automatic review completed on
that head without findings (issue comment 6714928975). No review threads.
Squash merge used the verified head without bypass. All four applicable main checks passed before further work.

## ADC read-site trace — merged in #249, 2026-11-08

Four read-only probes repeated the AN2-only/AN6-only high-scan cases with
initial single AN3=1023, the fixed 130-million-cycle horizon and both slice
sizes. Temporary observers logged ADC data reads and the last instruction
word fetch address before each read and TDR1 byte write. Every previous
case JSON remained byte-identical; same-input new logs also matched across
slices. These are last-fetch addresses, not asserted instruction-start PCs.

Reads of the shared result word FFFFE4 distinguish the two profiles:

| Last fetch | AN2-only value | AN6-only value | Reads per run |
| --- | --- | --- | --- |
| 1BF4 | FFC0 | 0000 | 10 |
| 1C9C | 0000 | FFC0 | 10 |
| 1D2E | FFC0 | 0000 | 10 |
| 1DC0 | 0000 | FFC0 | 9 |

FFC0 is the model's left-aligned ten-bit maximum (1023 shifted by six).
The same address is reused across lower/upper scan banks; its value alone
cannot identify a channel without bank/time context. Every observed TDR1
byte write had last fetch 18B2. This localizes read and output sites; it
does not yet establish the transformations or meanings of the D0/E0 data.
Next, follow RAM intermediates from these read sites into the common
transmit path. No PKS response should be inferred from outgoing traffic.
ROM hash remained
4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe;
no ROM bytes or instruction contents are included. Original MAME source
remains locked at 706dbb73281320c54d7c2f16262c1c3786f2be01.
VOP3 sample counters remain zero; boot, MIDI and audio are unaccepted.

## #248 merged — 2026-11-08 Europe/Budapest

Merge ad640fc29a5584d7243582ff13e0ebcaa3506541. All four checks passed on
81742d8558338711b010f01151682e1046ddd8ea. Automatic review completed on
that head without findings (issue comment 6714153713). No review threads.
Squash merge used the verified head without bypass. All four applicable main checks passed before further work.

## Isolated scan-channel dependence — merged in #248, 2026-11-07

Twenty read-only local 1.04 probes isolated the ADC scan inputs at the
same 130-million-cycle horizon. Each case used 4,096/1,000,000-cycle slices.
The first eight cases held the initial single AN3 conversion at 1023,
then drove just one scan channel to 1023 and the other seven to zero.
AN2 produced D0 7F E0 00 20 E0 00 00. AN6 produced
E0 3E 5F E0 7E 7F. Selecting AN0, AN1, AN3, AN4, AN5 or AN7 produced
the zero-input prefix E0 00 20 E0 00 00 within this horizon.

Two control cases set the initial single AN3 conversion to zero: an AN2-only
high scan still produced D0 7F E0 00 20 E0 00 00; an all-zero scan produced
E0 00 20 E0 00 00. Thus the observed D0 addition survives removal of the
initial high AN3 sample. This isolates scan-channel dependence in the
experimental model, not physical knob wiring or protocol semantics.

All runs reached the cycle limit without an access fault. Same-input logs
matched byte for byte across slices; all reported JSON fields matched
except callback counts. Independent 8N1 decoding checked 512-cycle spacing,
start/stop levels and agreement with TDR writes. No RDR1 byte reads were
observed or PKS input supplied; VOP3 sample counters stayed zero. ROM hash
remained 4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe.
Original MAME source remains locked at
706dbb73281320c54d7c2f16262c1c3786f2be01. Next: trace firmware reads of
AN2 and AN6 through payload construction before implementing responses.
Full boot, hardware fidelity, MIDI, audio and REAPER remain unaccepted.

## #247 merged — 2026-11-07

Merge 27e90c860b94ea9b14797455d2a40fddce3947ef. All four checks passed on
da71ebfa021d1b1c3e1b67fe1c6b20a3c3bf62e1. Automatic review completed on
that head without findings (issue comment 6713319571). No review threads.
Squash merge used the verified head without bypass. All four applicable main checks passed before further work.

## Intermediate ADC inputs and PKS traffic — merged in #247, 2026-11-07

Eight additional read-only local probes used uniform synthetic ADC values
256, 511, 512 and 768, each with 4,096 and 1,000,000-cycle slices at the
same 130-million-cycle horizon. All reached the requested horizon without
an access fault. Same-input logs were byte-identical; reported JSON state
matched except completed_slice_callbacks. Independent 8N1 decoding checked
512-cycle bit spacing, start/stop levels and equality with TDR byte writes.

| Uniform ADC input | SCI1 transmitted bytes by the horizon |
| --- | --- |
| 256 | E0 00 30 E0 00 20 |
| 511 | D0 36 |
| 512 | D0 37 |
| 768 | D0 71 E0 1E 4F E0 3E 5F |

No RDR1 byte reads were observed, no PKS reply was injected, and VOP3
sample counters stayed zero. The one-count change 511 to 512 reproducibly
changes the second D0 byte 36 to 37. This narrows an input-dependent
behavior; it does not identify the protocol, the originating ADC channel,
or a firmware scaling formula. Uniform values vary all channels together;
shorter byte sequences at this fixed horizon do not imply a missing frame.
Next, isolate ADC channels and trace the source of the D0 payload before
implementing any response. Full boot, hardware calibration, MIDI and audio
remain unaccepted. Runtime source is unchanged; the reference remains
original MAME 706dbb73281320c54d7c2f16262c1c3786f2be01.

## #246 merged — 2026-11-07

Merge c5c430a5bfff51610efa08dbe866a031a4a6eee6. All four checks passed on
b51903ae8c9d0f93a484ee5dc0dba661fa65de12. Automatic code review completed
on that head without findings (issue comment 6712490992). No review threads.
Squash merge used the verified head without bypass. All four applicable main checks passed before further work.

## PKS transmit frames — merged in #246, 2026-11-07

Four read-only local 1.04 probes repeated the 130-million-cycle profile
with synthetic ADC 0/1023 and slices 4,096/1,000,000. A temporary SCI1 TX
callback observer and RDR1 byte-read observer left every baseline JSON byte
unchanged. Same-input trace logs matched byte for byte across slices.
Each decoded frame had a low start, eight LSB-first data bits and a high
stop, spaced 512 CPU cycles per bit (31,250 bit/s under the experimental
16 MHz clock). Callback samples include repeated levels, not just edges.

Zero-input frame start cycles: 127846336, 127851456, 127856576,
128288512, 128293632, 128298752; bytes E0 00 20 E0 00 00.
High-input starts: 127803104, 127808224, 127846976, 127852096,
127857216, 128251072, 128256192, 128261312;
bytes D0 7F E0 3E 5F E0 7E 7F. All frames passed independent start,
stop, bit-spacing and LSB-first decoding checks. No observed RDR1 byte
reads occurred. No PKS input was supplied. This does not establish a
physical PKS response, full boot, or exhaustive receive-access coverage.

ROM SHA-256 before/after:
4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe.
Both VOP3 sample counters remained zero. Source reference remains original
MAME commit 706dbb73281320c54d7c2f16262c1c3786f2be01 and the checked-in
source lock; no new hardware comparison was performed. The earlier MAME
zero-input TDR prefix agrees, but is not a wire-timing reference.
Next: explain the ADC-dependent outgoing data from firmware execution
before designing any PKS response. MIDI, audio and REAPER remain open.

## #245 merged — 2026-11-07

Merge f8968eca69749f3e15470e131b5a48f511a12342. All four checks passed on
8495e6b4c7c8b559ee1f2ed1265b5d816ab7a4a4. Automatic code review completed
on that head with no findings (issue comment 6711839799). No open review
threads. Squash merge used the verified head. All four applicable main checks passed before further work.

## First PKS enable and transmit-register writes — merged in #245, 2026-11-07

Four read-only 1.04 probes requested the same 130-million-cycle horizon.
The added write observer preserved each previous JSON byte for byte.
For each synthetic ADC value, both slice sizes produced identical SCI logs.
SCI1 SCR first became 70 at cycle 127,762,748 with zero ADC input, and
127,704,707 with 1023 input. SCI0 SCR remained 00 at the endpoint.

The zero-input SCI1 TDR prefix was E0 00 20 E0 00 00, with writes at cycles
127,846,279; 127,847,946; 127,851,151; 128,288,457; 128,290,124; 128,293,326.
It matches the byte prefix in the earlier MAME research observations.
The high-input prefix was D0 7F E0 3E 5F E0 7E 7F. These are CPU register
writes, not decoded wire frames or evidence of a PKS response. Both runs
had SCI1 receive/transmit enabled and SCI0 disabled at the endpoint.
The ROM hash was unchanged. VOP3 sample counters stayed zero.

Next, observe actual serial frames and receive-register access under the
same fixed-cycle profile. Establish the cause of the varying transmit data
before introducing a behavioral PKS response. The locked MAME source
remains 706dbb73281320c54d7c2f16262c1c3786f2be01.
Boot, MIDI reception and audio acceptance remain open.

## #244 merged — 2026-11-07

Merge cb25bb144601d645096d771e3e4370c94d4010a4. All four checks passed on
7e01d15d4632cc17490ee35e4a375c98e3caf326. No automated review result or quota
error was recorded on this PR. Available diagnostics showed completed CI;
rules required zero approving reviews. Manual review checked fixed-cycle
JSON comparisons and callback accounting. No open review threads.
Squash merge used the verified head. All four applicable main checks passed before further work.

## Fixed-cycle readiness and callback accounting — merged in #244, 2026-11-07

Four read-only probes requested 130 million cycles with the same synthetic
ADC inputs and two slice sizes. Each same-input pair matched every reported
JSON field except completed_slice_callbacks. Zero input ended at cycle
130,000,002, PC 0xE2A; 1023 input ended at 130,000,003, PC 0x15DC.
SCI1 SCR was 70, SCI0 SCR was 00 and ADCSR was B7 in all snapshots.
The ROM hash was unchanged and VOP3 sample counters remained zero.

H8ExecutionRunner counts update/full/partial calls, including update(start)
at every run invocation. Its fail-stop callback limit therefore includes
partition overhead. The 4,096-cycle low/high probes used 19,557,981 and
19,556,979 callbacks; the million-cycle probes used 19,494,892 and
19,493,891. Equal callback budgets are not equal execution horizons.
The earlier differing budget-limit endpoints alone do not establish a
machine-state divergence. These probes compare reported fields, not every
internal memory byte. Next, trace the first PKS-port enable and transmit
sequence at fixed cycle milestones. Firmware boot, MIDI and audio stay open.

## #243 merged — 2026-11-07

Merge bbcc5f2853acf10c5c71a1dc23724ce8c16f6ed4. All four checks passed on
c06a32a1c5023ae8c8243e6308b5e0604dc645b4. No automated review result or
quota error was recorded on this PR. Available workflow diagnostics showed
the two completed CI workflows; rules required zero approving reviews.
Manual review matched all four JSON records and endpoint register logs.
No open review threads. Squash merge used the verified head.
All four applicable main checks passed before further work.

## PKS serial port enabled after upper ADC integration — merged in #243, 2026-11-07

Four read-only 1.04 swap16 probes on main bf6cf09 passed the upper ADC
request with synthetic inputs 0 and 1023 and 4,096/1,000,000-cycle slices.
All stopped at the 20-million execution callback limit without an access
fault. End cycles were 132,771,393 and 133,175,867 for zero input, and
132,778,347 and 133,182,221 for 1023 input. These budget-limited endpoints
differ across slices and are recorded separately.

All four endpoint snapshots had SCI1 SCR=70, SCI0 SCR=00 and SSR=84 on
both ports. The locked H8 SCI model interprets 70 as receive/transmit and
receive-interrupt enabled on the PKS port. This does not establish a PKS
reply or MIDI reception. The ADC remained B3. Both VOP3 sample counters
stayed zero and the local ROM hash was unchanged. Next, observe the first
SCI1 enable and PKS transmit sequence at fixed cycle milestones, while
investigating callback-budget accounting across run partitions.
Firmware boot, hardware ADC calibration, MIDI and audio remain open.

## #242 merged — 2026-11-07

Merge bf6cf09850b02c9db471212c7b05a5fbad3306de. All five checks passed on final head
039703b329682cb71f3771aa81c640bb2bd23b8a. Automated review failed on
808c48d with an explicit usage-limit comment (6708523029). No completed
automatic review is claimed. Manual inspection compared the runtime diff
with pinned ADC restart behavior and reviewed the independent bus test and
documentation. No open review threads; rules required zero approving reviews.
Squash merge used the verified head. All five main checks passed before further work.

## Upper ADC scan on the AN1x bus — merged in #242, 2026-11-07

The explicit ADC sink now receives the observed 0x37 restart at channel
4 after lower-bank ADST clear. The new start replaces the old deadline
with a 266-cycle deadline. Upper channels reuse ADDRA–ADDRD and commit
every 256 cycles. Same-bank control writes apply ADF write-zero behavior.
Bank changes without the supported ADST transition reject explicitly.

Independent bus tests verify lower-to-upper and upper-to-lower starts,
callback channel/time, retained results and four result lanes across
1,035 time partitions. Both focused ADC tests passed. The reference is
locked H8_ADC_3337 at MAME 706dbb73281320c54d7c2f16262c1c3786f2be01.
Next, repeat the extended local firmware probes with explicit inputs.
Physical ADC behavior, boot, MIDI and audio acceptance remain open.

## #241 merged — 2026-11-07

Merge 1d3b81657a98d9137a35a1b978e748dfd51b14bd. All five checks passed on
06ef3d413c3e2dd5daf1def69f601315010d4473. Automatic code review completed on
that head with no findings (issue comment 6707618728). No open review threads.
Squash merge used the verified head. All five main checks passed before further work.

## Standalone upper ADC scan restart — merged in #241, 2026-11-07

The slow scan model can restart on AN4 after ADST has been cleared.
The new rising edge replaces the pending sample and deadline with the
original first-conversion delay of 266 cycles. AN4–AN7 commit to ADDRA–ADDRD,
preserving previous register values until each new conversion completes.
Subsequent deadlines remain 256 cycles apart. The model retains or clears
ADF according to the written bit. The reference is locked H8_ADC_3337
at MAME 706dbb73281320c54d7c2f16262c1c3786f2be01.

Independent tests check upper scan callbacks, register indices, control
bits and four exact deadlines across 1,035 time partitions, followed by
a restart into the lower bank. The existing lower scan and bus tests
also pass. Next, connect the 0x37 request to the bus callback and repeat
the local firmware diagnostics. Hardware, boot and audio acceptance remain open.

## #240 merged — 2026-11-07

Merge 52d963fe5cd72af911793311eb493ae3e48ab5cd. All four checks passed on
ac315e667a60c39ab1544639035f2ec35d6633e0. Automatic code review completed on
that head with no findings (issue comment 6706807740). No open review threads.
Squash merge used the verified head. All four applicable main checks passed before further work.

## Upper ADC scan request after ADST clear — merged in #240, 2026-11-07

Four read-only 1.04 probes on main c013f56 passed ADCSR=0x13 and reached
ADCSR=0x37 at PC 0x1B38. The synthetic zero-input runs stopped at cycle
127,793,965; the 1023-input runs stopped at 127,794,154. Each pair used
4,096- and 1,000,000-cycle slices and matched its cycle and PC. The
requested cap was 200 million cycles with 20 million callbacks.
The local ROM hash was unchanged and both VOP3 sample counters stayed zero.

The locked H8_ADC_3337 mode_update selects start channel 4 and end channel
7 for 0x37, with repeat and slow conversion timing. Its adcsr_w starts a
new conversion when ADST rises after the preceding 0x13 write. The current
bounded bus accepts only the lower scan and rejects this request. Next,
extend the explicit scan model to AN4–AN7 and verify the new start edge,
result-register mapping and deadlines against the original source.
Physical input calibration, firmware boot, MIDI and audio remain open.

## #239 merged — 2026-11-07

Merge c013f563a459d6681b8394e31672bce3e172cd15. All five checks passed on
a9d1dbb738998fd9b036638511e69f4049582618. Codex automatic code review
completed on that head with no findings, recorded in issue comment 6705892779.
No open review threads. Squash merge used the verified head.
All five main checks passed before the next firmware diagnostic.

## Clear ADST during the slow scan — merged in #239, 2026-11-07

Four traced read-only probes identified ADCSR value 0x13 at cycle
127,793,034, PC 0x1AAC. Each JSON matched its earlier uninstrumented
extended-run baseline byte for byte. The ROM hash was unchanged.

In locked MAME 706dbb73281320c54d7c2f16262c1c3786f2be01,
h8_adc_device::adcsr_w updates ADST and ADF but does not cancel an active
REPEAT mode on this write. timeout continues scheduling channel samples.
The bounded model now retains that deadline after 0x13, exposes ADST clear
and applies the original ADF write-zero behavior. A new start edge while
the scan remains active is a separate unsupported profile.

The bus test checks register readback, unchanged deadline, the following
sample callback and result lane over 1,035 time partitions. Both focused
ADC tests passed. Next, rerun the extended firmware diagnostic. Physical
ADC behavior, firmware boot, MIDI reception and audio remain open.

## #238 merged — 2026-11-07

Merge dbadc1fc5b5c22abc09708e09cfd7de3dd6d047a. All four applicable checks passed on
f1f17694a56d291e0a838716547a63063a5c1e39. GitHub reported no conflicts or review
threads and required zero approving reviews. No automated review result or
quota error was recorded. The verified SHA was used for the squash merge.
All four applicable main checks passed before further development.

## Extended firmware ADC boundary — merged in #238, 2026-11-07

A temporary diagnostic checkout raised only the local requested cycle cap
to 200 million. The callback cap remained 20 million. Four read-only 1.04
swap16 probes used synthetic ADC values 0 and 1023 and slices of 4,096
and 1,000,000 cycles. All stopped at cycle 127,793,034, PC 0x1AAC, on a
byte write to ADCSR at 0xFFFFE8, with unsupported active ADC scan control.
The ROM hash was unchanged and VOP3 sample counters remained zero.

The earlier 100-million-cycle snapshots remain endpoint observations.
A first attempt to snapshot a failed bus hid the execution result behind
an observer error. Guarding the temporary observer on bus failure exposed
the boundary above. No failed-bus register snapshot is claimed. Next,
trace the requested ADCSR value and verify its original H8_ADC_3337
semantics at pinned MAME commit 706dbb73281320c54d7c2f16262c1c3786f2be01.
Firmware boot, MIDI readiness and audio remain open.

## Serial readiness at the cycle limit — merged in #237, 2026-11-07

On main 3e0dbeb, four read-only 1.04 probes repeated the synthetic low/high
ADC experiments with 4,096- and 1,000,000-cycle slices. All reached the
100-million-cycle limit. Side-effect-suppressed SCI snapshots at the end
matched across all four runs. SCI0 and SCI1 had SMR=00, BRR=0F, SCR=00
and SSR=84. SCR=00 leaves both transmit and receive disabled in the pinned
H8 SCI reference. This is an endpoint observation.

The same snapshots read TSTR=FF, channel 3 TCR=85 and ADCSR=B3. The
ADC scan is active with ADF latched. The local ROM hash was unchanged.
Both VOP3 sample counters remained zero. Next, trace control flow after
ADC setup toward serial initialization and compare readiness at later
bounded milestones. Firmware boot, MIDI reception and audio remain open.

## #236 merged — 2026-11-06

Merge 3e0dbeb8f7c502666c972cf53d8eae8fa1dbc4da. All four applicable checks passed on
c5c27fdfa2d4493c24d1ca47c9173b898c169344. GitHub reported no conflicts or review
threads and required zero approving reviews. No automated review result or
quota error was recorded. The verified SHA was used for the squash merge.
All four applicable main checks passed before further development.

## Firmware reaches the cycle limit with the ADC scan — merged in #236, 2026-11-06

Four read-only 1.04 swap16 diagnostics on main a0ba565 passed the 0x33
ADC start. The temporary idle-panel probe supplied either 0 or 1023 to
every ADC channel, with 4,096- and 1,000,000-cycle slices for each value.
All reached the requested 100-million-cycle limit without an access fault.
For each value, both slice sizes ended at the same PC and peripheral cycle.
The low profile ended at PC 0x3C736, cycle 100,000,001. The high profile
ended at PC 0x3C50E, cycle 100,000,002. These are synthetic inputs.

The trace showed AN0 sampled at 95,707,121, AN1 at 95,707,387 and the
remaining samples every 256 cycles in AN0–AN3 order, consistent with the
locked H8_ADC_3337 reference. The ROM hash was unchanged. Both VOP3 sample
counts stayed at zero. Next, identify the two end-of-run firmware paths
and which initialization or MIDI readiness milestones they have reached.
Firmware boot, physical ADC behavior and audio remain unverified.

## #235 merged — 2026-11-06

Merge a0ba5650b0d84afe58964365fe3ad81ff46f7355. All five checks passed on
6cf7259a2a43fd895cbb1b5ca82652ef3890e713. GitHub reported no conflicts or review
threads and required zero approving reviews. No automated review result or
quota error was recorded. The verified SHA was used for the squash merge.
All five main checks passed before further development.

## Slow ADC scan on the AN1x bus — merged in #235, 2026-11-06

An explicit scan callback supplies each AN0–AN3 sample at the machine
deadline. The 0x33 profile exposes aligned ADDR words and byte lanes,
preserves the prior AN3 result until its first scan commit, and updates
ADF at each completed sweep. Reset cancels pending scan events.

The bus test covers 1,035 time partitions with independent sample values,
lane expectations and exact deadlines. The pinned H8_ADC_3337 model below
defines the timing. A fresh firmware probe with explicit scan inputs is
the next step. Board calibration, boot and audio acceptance remain open.

## #234 merged — 2026-11-06

Merge ea172cf428ce4b35c699279aa657f0cac18e4359. All five checks passed on
dd9a48420734ba69be1ff7b7727cbb356e400617. GitHub reported no conflicts or review
threads and required zero approving reviews. No automated review result or
quota error was recorded. The verified SHA was used for the squash merge.
All five main checks passed before further development.

## Standalone slow AN0–AN3 scan — merged in #234, 2026-11-06

The bounded 0x33 scan samples AN0 at start, commits after 266 cycles
and then commits each successive channel every 256 cycles. The caller
supplies a 10-bit sample for the next channel at each deadline. ADDR
words retain their last committed values. AN3 completion sets ADF and
wraps to AN0 while ADST stays set. ADF can be cleared independently.
This subset uses the locked H8_ADC_3337 reference below.

The independent test checks two sweeps across 2,059 time partitions,
including result packing, ADF timing, reset and invalid event rejection.
Next, integrate the scan into the bus and timeline with explicit sample
inputs. Firmware boot, physical ADC behavior and audio remain open.

## #233 merged — 2026-11-06

Merge c11f45a36299ce90d7f1ee9ad0983b6f9979bae9. All four applicable checks passed on
05657b2f7f4c94ebf22f1bb0d5be029d481f44d4. GitHub reported no conflicts or review
threads and required zero approving reviews. No automated review result or
quota error was recorded. The verified SHA was used for the squash merge.
All four applicable main checks passed before further development.

## Firmware A/D scan request — merged in #233, 2026-11-06

All four read-only firmware probes wrote ADCSR 0x33 at 0xFFFFE8,
cycle 95,707,121, PC 0x1B84. Each traced diagnostic JSON was identical
to its earlier baseline. The probes covered synthetic AN3 values 0 and
1023 and 4,096- and 1,000,000-cycle slices. The local ROM hash was unchanged.

The locked original H8_ADC_3337 at MAME commit
`706dbb73281320c54d7c2f16262c1c3786f2be01` interprets 0x33 as a
software-started, repeating slow scan of AN0 through AN3 with ADIE clear.
It samples AN0 on start and commits after 266 cycles. Subsequent channels
commit every 256 cycles and the following channel is sampled at each commit.
The first ADF assertion is 1,034 cycles after start, when AN3 commits.
ADST remains set and the scan wraps to AN0. Each later sweep takes 1,024
cycles. These are original-model timings. Next, test this scan in isolation
with explicit synthetic values, then consider bus integration. Board analog
behavior, firmware boot, audio and REAPER acceptance remain open.

## #232 merged — 2026-11-06

Merge d6a0751da9ddab9a39b77455587669f1a0679e7f. All five checks passed on
c86b1d34beb6786e34bfa4e08f3f9a476cf3567a. GitHub reported no conflicts or review
threads and required zero approving reviews. No automated review result or
quota error was recorded. The verified SHA was used for the squash merge.
All five main checks passed before further development.

## Aligned ADDRD word read — merged in #232, 2026-11-06

The explicit AN3 profile now composes the aligned word at 0xFFFFE6 from
the two existing result bytes, in big-endian order. The locked original
H83002 map and ADC source define the byte lanes and 10-bit packing.
Tests check the value before and after conversion, the 24-bit alias,
alignment, nearby addresses, read-only behavior and idle-profile guards.

Four local read-only 1.04 probes with synthetic samples 0 and 1023 and
4,096- and 1,000,000-cycle slices passed the word read. All stopped at
cycle 95,707,121, PC 0x1B84, on a byte write to 0xFFFFE8 with unsupported
ADC control mode. The ROM hash was unchanged and both VOP3 sample counters
remained zero. Next, trace the new control value. Physical AN3 input,
firmware boot, audio and REAPER acceptance remain open.

## #231 merged — 2026-11-06

Merge c94aa251152a5ac854ccaae478508404e9db812d. All four applicable checks passed on
e8cb4618f16fc63e5e3d2b3eb9d01d6988f89a06. GitHub reported no conflicts or review
threads and required zero approving reviews. No automated review result or
quota error was recorded. The verified SHA was used for the squash merge.
All four applicable main checks passed before further development.

## AN3 board input and ADDRD word boundary — merged in #231, 2026-11-06

Yamaha DM/DMS drawing 8811454 connects IC1 pin 83 (P73/AN3) to H8A15
through R22 (10 kΩ), with C20 (0.01 µF) from the input to DGA. This
identifies an RC-filtered address line. Its voltage at the actual sample
instant depends on bus history and remains unmeasured.

A temporary probe in a separate checkout supplied explicit 10-bit values
0 and 1023. For each value, the read-only 1.04 swap16 diagnostic ran with
4,096- and 1,000,000-cycle slices. All four runs sampled at cycle
95,706,795 and reached cycle 95,707,083, PC 0x1B6E. Each then stopped on
a 16-bit ADDRD read at 0xFFFFE6. The two sample values probe continuation
only. Both VOP3 sample counters remained zero, and the ROM hash was unchanged.

The original H83002 map at locked commit
`706dbb73281320c54d7c2f16262c1c3786f2be01` maps ADDR as eight bytes.
Its original `addr8_r` packs the two ADDRD bytes as result bits 15–6.
Next, test an aligned ADDRD word composed from those two lanes and rerun
the bounded diagnostic. Board voltage and timing, firmware boot, audio
and REAPER acceptance remain open.

## #230 merged — 2026-11-06

Merge 7740d0154b3c6ebe68ef601fdcb1509efb1abdb8. All five checks passed on
73717eb68d39390ff7ee6b5bb8eb58302c7826d0. GitHub reported no conflicts or review
threads and required zero approving reviews. No automated review result or
quota error was recorded. The verified SHA was used for the squash merge.
All five main checks passed before further development.

## AN3 conversion on the machine timeline — merged in #230, 2026-11-06

A sink can supply a 10-bit AN3 sample through the optional
`adc_an3_sample(cycle)` callback. The bus samples on the ADCSR start
write at FFFFE8, schedules the pinned 266-cycle completion and exposes the
result at FFFFE6–FFFFE7. CPU deadline queries see that event. SCI and ITU
run before ADC on ties under project policy. Default sinks keep the idle
ADC profile. Other result channels, ADCR, word accesses and ADC IRQ stay
outside this profile.

Synthetic tests verify the callback cycle, result lanes, aliases, flag
clearing, reset, strict addresses and continuation over 268 bus and 321
CPU partitions. The original H8_ADC_3337 reference remains pinned below.
Next, trace the board AN3 input and choose an explicit diagnostic source
before running the local firmware again. Physical calibration, firmware
boot, audio and REAPER acceptance remain open.

## #229 merged — 2026-11-06

Merge 15082c08dda331d572d83bc5a7707fa60da537a1. All five checks passed on
6a9bee24725b00dfbdad8825917dad818ffb7853. GitHub reported no conflicts or review
threads and required zero approving reviews. No automated review result or
quota error was recorded. The verified SHA was used for the squash merge.
All five main checks passed before further development.

## Standalone slow AN3 conversion — merged in #229, 2026-11-06

The standalone model accepts the observed single AN3 start with an explicit
10-bit sample. It commits the latched sample after 266 cycles, sets ADF,
clears ADST and exposes both ADDRD byte lanes. A repeated start while busy
does not sample again. ADF uses the original write-zero behavior. Reset
clears the result and cancels a pending conversion. IRQ enable, fast
conversion, scan and abort during a conversion are outside this profile.

The ROM-free test checks all 1,024 result values and 268 time partitions
against independently calculated byte values, status and deadlines. The
reference is the locked H8_ADC_3337 source documented below. The next step
is MMIO and machine-timeline integration with an explicit analog input.
Board analog values, firmware boot, audio and REAPER acceptance remain open.

## #228 merged — 2026-11-06

Merge 393b132bc4035cda031fbbeda8ab682e0c7ed065. All four applicable checks passed on
e2f61de1ea8248e655f9f4e4b1162ebe36f67be5. GitHub reported no conflicts or review
threads and required zero approving reviews. No automated review result or
quota error was recorded. The verified SHA was used for the squash merge.
All four applicable main checks passed before further development.

## Firmware A/D start boundary — merged in #228, 2026-11-06

A temporary write trace in a separate checkout recorded ADCSR value 0x23
at 0xFFFFE8, cycle 95,706,795, PC 0x1B64. Both 4,096- and 1,000,000-cycle
slices produced the same write value, and each diagnostic JSON matched its
uninstrumented baseline byte for byte. The local 1.04 ROM was opened
read-only and its hash was unchanged.

The locked MAME commit `706dbb73281320c54d7c2f16262c1c3786f2be01`
maps ADDR bytes at FFFFE0–FFFFE7, ADCSR at FFFFE8 and ADCR at FFFFE9,
using H8_ADC_3337 with interrupt vector 60. The ADC source SHA-256 is
`68577b708cac2233a31c1dfa5a4e83162a0db295d6d92805002f29ad4334be19`.

In that source, 0x23 starts a software-triggered single conversion on
AN3 with the slow clock and the interrupt disabled. The conversion
samples at start, then after 266 CPU cycles commits the result to ADDRD,
sets ADF and clears ADST. The register exposes the 10-bit result in bits
15–6. ADCSR preserves ADF only when the old flag and the written bit are
both set. These are original-model semantics. Board analog values and
physical timing remain open. The next step is a bounded single-conversion
ADC test using explicit synthetic input and independently checked result
bytes, status and deadline. Firmware boot, audio and REAPER remain open.

## #227 merged — 2026-11-06

Merge a3d365c4737ddbb43771d69b5c2e9f3395ecef1a. All five checks passed on
2b5a6c81deae56a6911f48efdefe6a2e30b9cec9. GitHub reported no conflicts or review
threads and required zero approving reviews. No automated review result or
quota error was recorded. The verified SHA was used for the squash merge.
All five main checks passed before further development.

## Idle panel byte diagnostic — merged in #227, 2026-11-06

Yamaha DM drawing 8811454 shows IC6's second decoder enabled by H8CS3,
with RD and A19 on its select inputs. At 0x680000 in H8 area 3, A19 is
high and a read asserts RD low. The decoder selects PNLCS from 2Y2.
PNLCS enables IC19, which buffers the pulled-up S1–S8 inputs onto D8–D15.
The even byte selects that upper lane. The pinned original MAME driver
at `706dbb73281320c54d7c2f16262c1c3786f2be01` only maps ROM and NVRAM,
so it supplies no panel read value.

The explicit idle panel experiment returns FF for the observed byte
read at 0x680000, representing all switches released. It preserves the
previous profiles' strict boundary and leaves writes, words and nearby
addresses unmapped. Synthetic CPU tests check the value, 24-bit alias,
access width, adjacent addresses and continuation across three slice sizes.

With the 1.04 swap16 ROM opened read-only, both 4,096- and 1,000,000-cycle
slices passed the panel read and stopped at cycle 95,706,795, PC 0x1B64,
on a byte write to 0xFFFFE8 (unsupported ADC conversion or IRQ enable).
Both VOP3 sample-pass counters stayed at zero. The ROM hash was unchanged.
Next, characterize the ADC request. Panel scanning, hardware timing,
firmware boot, audio and REAPER acceptance remain open.

## #226 merged — 2026-11-06

Merge a6a294fa43266335e324fc502e73725cf92bac23. All five checks passed on
bfc73f303c9a2bbb0c82ad7b05ea39eaf5dd9b49. GitHub reported no conflicts or review
threads and required zero approving reviews. No automated review result or
quota error was recorded. The verified SHA was used for the squash merge.
All five main checks passed before further development.

## ITU input B without PKSCLK transitions — merged in #226, 2026-11-06

The AN1x research bus accepts the observed zero-based channel 3 input B
selection with automatic clear disabled. TSTR retains its start bit while
the channel has no internal deadline or clock ticks. The count and latched
flags remain accessible. Switching back to an internal clock resumes from
the TCR write cycle. The locked original MAME dispatch harness verifies
65,536 external-clock cases without input transitions. The bus test adds
65 time partitions covering the address alias, mixed channel progress,
flag retention, restart, restored internal deadline and reset.

The read-only 1.04 swap16 firmware diagnostic used the LCD/MEG/VOP3 level
experiment and 4,096- and 1,000,000-cycle slices. Both passed the earlier
FFFF60 write and stopped at cycle 92,381,680, PC 0xEA98, on an unmapped
byte read at 0x680000. Both recorded VOP3 register writes of 11,557 and 516
and zero VOP3 sample passes. The ROM hash was unchanged. The next step is
to identify the 0x680000 read from board and source evidence. PKSCLK
hardware timing, firmware boot, audio and REAPER acceptance remain open.

## #225 merged — 2026-11-06

Merge 944df7d3b66f9cdef24fa5b9336ab9e2aeaefdda. All four applicable checks passed on
fac7f85da6f625d42915c89ead1e4bcf412a080b. GitHub reported no conflicts or review
threads and required zero approving reviews. No automated review result or
quota error was recorded. The verified SHA was used for the squash merge.
All four applicable main checks passed before further development.

## PKSCLK board path — merged in #225, 2026-11-06

The Yamaha AN1x Service Manual DM/DMS drawing 8811454 routes PKSCLK
from H8 IC1 PA1/TCLKB and IC21 SK (pin 11) through L29 to DM CN6 pin 5.
KBS drawing 8811457 continues from KBS CN1 pin 5 to the HD63B05V0F PKS
IC1 CK/D5 pin 19. CL1 is a separate 8 MHz resonator on XTAL pins 24 and
25. These connections establish the signal path. Serial clock direction
and edge timing require separate evidence.

The locked original MAME driver at commit
`706dbb73281320c54d7c2f16262c1c3786f2be01` disables the PKS CPU and marks
its firmware undumped. Its 8 MHz setting describes the PKS CPU oscillator.
The next step is an explicitly bounded no-edge profile for channel 3 input
B, followed by the same two local boot slices. That diagnostic can show
what the H8 firmware does without PKS clock transitions. Physical clock
timing, PKS protocol, firmware boot and audio acceptance remain open.

## #224 merged — 2026-11-06

Merge 38b3cbfbdcc0280997ef41bc01a2ff868f641a1f. All four applicable checks passed
on 911852d385af52ed19b4dc1efaacdba915b6b035. GitHub reported no conflicts or
review threads and required zero approving reviews. No automated review result
or quota error was recorded. The verified SHA was used for the squash merge.
All four applicable main checks passed before further development.

## ITU external clock B reference — merged in #224, 2026-11-06

The [Hitachi HD6413002 hardware manual](https://www.renesas.com/en/document/mah/microcomputer-h83002-hd6413002-hardware-manual?r=1052021)
Figure 1-3 identifies FP-100A pin 96 as TCLKB/TEND1/TP1/PA1. The Yamaha AN1x
Service Manual identifies IC1 pin 96 as PA1. The DM/DMS circuit drawing
8811454 shows that pin on PKSCLK, with a 10 kΩ pull-up to +5D through R11.
The drawing identifies the signal path. Its transition timing remains open.

The dispatch harness ran 65,536 external-clock cases against unchanged
counter and scheduler methods from the locked original MAME source. With
internal time advancing and no external input, the reference cancels the old
internal deadline, preserves the count, flags and clock anchor, and emits no
interrupt. This is evidence for a bounded no-edge profile.

## #223 merged — 2026-11-06

Merge 2a96101e1adedb09bea49a61662f9273d444666d. All four applicable checks passed
on 60c6082c27f175cfc000381f3ba1a893173c5483. No automated review result or quota
error was recorded. Manual review checked the documentation and ledger against
both local diagnostic outputs. GitHub reported no conflict or open review
threads and the ruleset required zero approving reviews. The verified SHA was
used for the squash merge. All four applicable main checks passed before external-clock work.

## Local firmware diagnostic after ITU IRQ integration — 2026-11-06

The #222 merge (32c5eee) passed all five main checks. Its local 1.04 probe used
the swap16 view and the LCD/MEG/VOP3 level experiment with a 100-million-cycle
limit and 20-million-callback limit. Both 4,096-cycle and 1,000,000-cycle slices
stopped at peripheral cycle 11,925,102, PC 0xB60, on a byte write to FFFF60.
The error is now Unsupported active ITU clock or clear mode. A temporary local
diagnostic reproduced both baseline JSON results byte for byte and identified
zero-based channel 3, clock selector 5 and clear selector 0. The locked H8H
TCR method maps that combination to external input B without automatic clear.
The local firmware hash was unchanged after the probes.

Both runs report no DSP sample passes and leave firmware boot and audio
acceptance open. Next, verify the pinned reference behavior and board evidence
for channel 3 external clock B before extending the bounded profile. The
reference counter and deadline methods skip internal scheduling for external
clock types. That behavior does not establish the physical input waveform.

## #222 merged — 2026-11-06

Merge 32c5eee199c65411217274e7d675b0e3d62ce3ee. All five checks passed on
c332b4a4ef038d99508f311da5650ef52b6f4534. No automated review result or quota
error was recorded. Manual inspection covered timeline order, the DMA gate and
event budget. GitHub reported no conflict or open review threads. The ruleset
required zero approving reviews. Squash merge used the verified SHA.
All five main checks passed before the local firmware diagnostic.

## Active ITU interrupt delivery — candidate, 2026-11-06

Enabled ITU events now enter the shared bus timeline and CPU deadline query.
At a tie the existing SCI input and SCI events run first, followed by one ITU
timestamp in channel and compare/overflow order. This ordering is project
policy. The shared event limit counts each ITU timestamp once. Each vector
offers the existing DMA callback its absolute cycle before publication to the
H8 interrupt controller. A consumed event still latches the timer status.
Timer reset clears the timer state and the existing controller reset clears
pending interrupts.

Tests verify five vectors at exact cycles, polling flags, DMA consumption, event
budget exhaustion, and a synthetic CPU waking from SLEEP to execute the timer
handler across 221 split points. The pinned MAME dispatch harness remains the
counter and vector reference. This bounded internal-clock profile still needs a
fresh local firmware diagnostic and hardware acceptance.

Baseline #221 (aec0396) is merged and all five main checks passed.
Local validation passed 134 CTest groups, the rebuilt TIER/IRQ target,
targeted ASan/UBSan, the locked MAME dispatch cases and both audits.
Remote CI and automated review are pending.

## #221 merged — 2026-11-06

Merge aec03964267ff94eb17dbd78a6646168436444f0. All five checks passed on
8cad9cfccef94cdf9b027585b0e58116a8659bf7. No automated review result or quota
error was recorded. Manual inspection covered the start, stop, polling guard
and reset. GitHub reported no conflict or open review threads. The ruleset
required zero approving reviews. Squash merge used the verified SHA.
All five main checks passed before further development.

## Active ITU polling profile — candidate, 2026-11-06

Byte accesses at FFFF60 expose TSTR with an E0 reset value and full written-byte
readback. The low five bits start and stop individual scheduler channels at the
current bus cycle. Internal clock and free/A/B-clear modes are supported with
interrupt enables clear. Starting with IRQ enabled, enabling IRQ while running,
and applying unsupported active clock/clear modes fail closed. Bus time advances
active counters and polling flags. Supported reset stops the timers and clears
their counters and flags.

Tests cover all 256 start masks, exact start/stop and wrap boundaries, compare
and overflow flags, active reconfiguration, reset, and 129 split CPU runs with
a synthetic TSTR write. The pinned source contract verifies original TSTR and
channel-enable methods. This is a bounded polling profile. CPU IRQ delivery
and the local firmware diagnostic at FFFF60 remain subsequent steps.

Baseline #220 (a6a8643) is merged and all five main checks passed.
Local validation passed all 134 CTest groups, the rebuilt TSNC/TSTR target,
targeted ASan/UBSan, the pinned source contract and both audits.
Remote CI and automated review are pending.

## #220 merged — 2026-11-06

Merge a6a86432ff4328416ca95fadb822a822b2c7fad4. All five checks passed on
823bad70db52313dcb9c41e94170f6b709274af5. No automated review result or quota
error was recorded. Inspection of counter addresses, byte lanes, reset and
tests found no actionable issue. GitHub reported no conflict and no open
review threads. Zero approving reviews were required. The squash merge used the
verified SHA. All five main checks passed before further development.

## Stopped ITU counter MMIO — candidate, 2026-11-05

The bus now maps all five stopped TCNT words and their big-endian byte lanes to
the scheduler's counter state. Writes settle the scheduler at the current bus
cycle. Stopped counters retain their values as time advances and clear to zero
on supported peripheral reset. Odd word accesses reject before mutation.

The bus tests check all 327,680 TCNT word values across the five addresses,
both byte lanes, address aliases, channel isolation, reset and continuation
across 129 CPU slice splits. The existing TGR checks remain in place. The pinned
MAME contract verifies the original TCNT methods and the counter reference
checks 131,072 original update_counter comparisons. This step is bounded to
stopped channels. Timer start and CPU interrupt delivery are subsequent steps.

Baseline #219 (bf58ebc) is merged and all five main checks passed.
Local checks passed: 134 CTest groups, a separate rerun of the final expanded
TGR/TCNT test, targeted ASan/UBSan, the pinned MAME references and both audits.
Remote CI and automated review are pending.

## #219 merged — 2026-11-05

Merge bf58ebc1ed5ca0c3220d2170f11ecc91d4a29411. All five checks passed on
25a4059b892132c7672fdac405b8df7ea8724767. No automated review result or quota
error was recorded. Inspection of register mapping, byte lanes and reset found
no actionable issue. Review threads were empty and GitHub reported no conflict.
The ruleset required zero approving reviews. Squash merge used the verified SHA.
All five main checks passed before further development.

## Stopped ITU compare and interrupt registers — candidate, 2026-11-05

The stopped ITU scheduler now owns the values behind the ten TGR words and five
TIER/TSR pairs. Bus accesses retain their established address and width rules,
including big-endian byte writes to TGR, normalized reserved bits, and reset
values. Writes settle the stopped scheduler at the current bus cycle. TSTR,
active counter MMIO, and CPU interrupt delivery remain later integration steps.

Existing tests cover all 655,360 TGR word values and both byte lanes, all
TIER/TSR byte values at all five channels, reset, address aliases, invalid word
accesses, and split CPU execution. The pinned MAME source contract covers the
original TGR and TIER/TSR methods. This is a bounded source-compatible profile.
Baseline #218 (4e9c91f) is merged with all five main checks green.
Local validation passed 134/134 CTest groups (62.34s), targeted ASan/UBSan,
the pinned MAME references, and both repository audits. Remote CI and review
are pending.

## #218 merged — 2026-11-05

Merge 4e9c91f84352a429a2a68e8f67187d9f3226f3f9. All five checks passed on
277906615f7ece1373d0928b61aaac09ee5ab7f5. No automated review result or quota
error was recorded. Inspection of the bus mapping, reset and stopped-state
tests found no actionable issue. No open review threads or conflicts. The
ruleset required zero approving reviews. Squash merge used the verified SHA.
All five main checks passed before further development.

## Stopped ITU TCR bus integration — candidate, 2026-11-05

Writes to the five byte-mapped TCR registers configure the corresponding stopped
scheduler channel at the current bus cycle when the locked source profile is
supported. All register encodings retain the existing bit-7-normalized readback.
Unsupported encodings expose no runnable profile. Cold and supported peripheral
reset reapply the internal free-running profile at the current epoch. TSTR,
active counter MMIO, and CPU interrupt delivery remain separate acceptance gates.

The bus test checks all 256 values at each of the five TCR addresses, including
24-bit aliases, channel isolation, reset, and the absence of events while stopped.
The existing CPU continuation checks and locked original TCR differential remain
in place. This is a bounded source-compatible profile. Hardware acceptance and
the firmware rerun at FFFF60 remain open.

Baseline #217 (d06b064) is merged with all five main checks green.
Local validation: 134/134 CTest groups (63.48s), targeted ASan/UBSan, all 256
original TCR encodings, repository audit and notice audit passed.
Candidate CI and automated review are pending.

## #217 merged — 2026-11-05

Merge d06b064eda188296e7f87bc99aa4d415b5890394. All five checks passed on
d7bac7b43f49e0e4ef08c57a6835c1ceda1b3515. No automated review result or quota
error was recorded. Manual inspection of the decoder and original reference
harness found no actionable issue. No open review threads or conflict. The
ruleset required zero approving reviews. Squash merge used the checked SHA.
All five main checks passed before further development.

TCR candidate validation134/134 CTest PASS(57.30s),103 Python PASS,strict
ASan/UBSan target PASS,256 original-method cases PASS. Audit673 files,
notice229 files/5 texts,diff-check PASS. CI sanitizer selection53 groups.

## ITU TCR source-profile decoder — candidate,2026-11-05

Pure decode_itu_control maps96 supported internal-clock/no-external-clear TCR
values to divider,phase and free/A/B clear mode. All256 encodings are checked.
The locked H8H source compares raw count_type0..3 against enum DIV_2=6,
therefore phase stays zero even with edge-selection bits. This source behavior
is explicit and awaits hardware validation. Other encodings return empty.
Original unchanged tcr_update differential passes all256 encodings under
ASan/UBSan. Its exact method hash is pinned in the checker,whole-file identity
and archive lock verified. Counter integration probes cover all96 accepted
profiles. Bus/MMIO writes and CPU IRQ routing remain next acceptance gates.
Candidate134 CTest/103 Python. Own remote CI/review pending.
Merged baseline #216,189df0e,all five main checks PASS.

## #216 merge reconciled — 2026-11-05

GitHub confirms merge189df0efc99baf128631e4472a77fec349bd9226 at18:19:25Z.
Exact PR head a52cecc71b18e87b0e40b150eb884e8cb9abbe1d has five successful
checks and completed automated review without findings,comment6665151486.
Review threads empty. Fresh main pulled. Three main checks successful,Ubuntu
and research checks running. Next development waits for completion.

## Selectable-mode validation — 2026-11-05

133/133 Release CTest PASS(54.51s),103 Python PASS,targeted strict ASan/UBSan
PASS. Original reference2048 mixed streams,10240 single-channel and131072
A/B auto-clear values/flags PASS under ASan/UBSan. Audit670 files,notice229
files/5 texts,diff-check PASS. Linux sanitizer selection52 groups.
Own remote CI and automatic review pending.

## Selectable per-channel ITU clear mode — candidate,2026-11-05

The shared scheduler now accepts independent free-running,A-clear and B-clear
channel modes through guarded settled-time writes. Default A-clear and the
existing0/1 source API are preserved. Mode switches settle the old configuration
and retain count,flags,enables and phase. Snapshot clear_index2 means free run.
Independent65536 free-running cases,2304 transitions,65 switch partitions and
an exact mixed-mode vector/time fixture PASS under targeted ASan/UBSan.
Original locked methods pass2048 mixed-channel streams,10240 single-channel
and131072 existing auto-clear value/flag cases. [Contract](h8-itu-clear-mode.md).
The candidate defines133 CTest/103 Python cases. Own CI/review pending.
Merged baseline:#215,2dfbc0eb73c2f20aa961684cff6e2b1c06bf2131,all five main
checks successful. Next supported TCR/MMIO decoding and CPU IRQ routing.

## #215 merged — 2026-11-05

Merge2dfbc0eb73c2f20aa961684cff6e2b1c06bf2131,exact head
6929aac9c7a577302b02b0d3a69d32ca01c99a82. All five CI checks successful.
Automatic review result absent and quota error unconfirmed. Primary agent
inspected scheduler/tests/reference and diff without actionable findings.
Live rules require zero approving reviews;review threads empty,mergeable clean.
Merged using expected SHA and normal squash endpoint. Fresh main fetched.
Main CI pending before any next development.

## Scheduler publication recovered — 2026-11-05

A subsequent normal push succeeded. Candidate branch now available remotely.
The two earlier commit_refs_rules rejections remain historical observations.
Remote CI and automatic review await PR creation.

## Scheduler publication failure — 2026-11-05

Two normal pushes of the candidate branch were rejected by GitHub with
fatal error in commit_refs_rules. No open PR exists. Local tested commit
c35abb6 remains available. Publication waits for remote recovery. The exact
cause is unconfirmed. Default branch ruleset remains active.

## Scheduler candidate validation — 2026-11-05

Release build and132/132 CTest PASS(92.31s),103 Python PASS,targeted strict
ASan/UBSan PASS. Original-method differential2048 five-channel streams and10240
single-channel cases PASS. Source audit668 files,notice229 files/5 texts and
diff-check PASS. CI sanitizer selection51 groups. Remote CI/review pending.

## Shared five-channel ITU scheduler — candidate,2026-11-05

H8ItuChannelScheduler merges five bounded channel owners by absolute deadline.
A shared edge consumes one budget unit with at most15 vector callbacks.
Equal timestamps use channel order then A/B/overflow as explicit project policy.
Callback time and scheduler epoch agree. Budget/callback/reentry failures stop
all future dispatch. Reconfiguration occurs at settled time.
33 split points,simultaneous vectors,stop/reconfigure and auto-clear recurrence
are checked independently. Locked original MAME methods pass2048 five-channel
stream comparisons plus10240 existing value/flag/vector/time comparisons under
ASan/UBSan. [Contract](h8-itu-channel-scheduler.md).
CPU IRQ delivery,mixed-mode MMIO and fresh firmware diagnostics remain next.
Remote CI and automatic review pending. Merged baseline is7b792ca (#214),with
all four applicable main checks successful. The candidate defines132 CTest
and103 Python cases. The previous reset-fix evidence below remains historical.

## Dispatch candidate validation — 2026-11-04

131/131 CTest PASS(54.12s),103 Python PASS,strict targeted ASan/UBSan PASS;
10240 unchanged original dispatch comparisons PASS under ASan/UBSan.
Audit665 files,notice229 files/5 texts,diff-check PASS;CI sanitizer50 groups.
No ROM accessed. Own remote CI/review pending;not merged.

## Bounded ITU dispatch — candidate,2026-11-04

H8ItuBoundedDispatch owns one supported channel and emits exact-time A/B/overflow
vectors for channels0–4. Timestamp budget bounds work;simultaneous events use one
budget unit and at most three callbacks. Reentry,callback failure or exhausted
budget permanently stops the owner. Mutations occur only at its settled time.
Independent vector/time fixtures,129 split points,reconfiguration and fail-stop
controls;10240 original MAME dispatch/vector/time/count/flag comparisons PASS
under ASan/UBSan. Three unchanged methods extracted from the locked archive only
into a private temporary harness. CPU interrupt-controller delivery,MMIO start,
firmware boot and audio acceptance remain open. Next selected bus/CPU integration.
Own remote CI/review pending;candidate is separate from merged baseline.

Merged baseline:#211,f00587194b70ba3a7489da9a486f9ac6cba65ce2,130 CTest/103 Python;
all five PR and main checks PASS. Automatic review completed without findings
on3c2c51af1d89da2df5c98d5310383d826e212214;see development ledger evidence.
Older candidate sections below are historical records,not current open PRs.

## #211 merged — 2026-11-04

Mergef00587194b70ba3a7489da9a486f9ac6cba65ce2;tested head
3c2c51af1d89da2df5c98d5310383d826e212214. Five checks passed
(runs41908190943/41908191069/41908191372). Automatic code review completed
without findings on that head at2026-11-04T20:37:38.555561Z,
https://github.com/RobCZart82/yaman1x/pull/211#issuecomment-6641489795.
No unresolved threads/conflict. Fresh main pulled;all five main checks PASS.
User explicitly reactivated the20-minute sequential heartbeat after prior
capacity recovery. Next bounded exact-time dispatch before CPU/MMIO integration.

## Pure ITU next-event deadline — candidate #211,2026-11-04

Validation:130/130 CTest PASS (58.89s),103 Python PASS;extended final
deadline test rebuilt and targeted Release/strict ASan/UBSan PASS,including
invalid snapshot checks. Strict compiler PASS;original unchanged recalc_event
131072 deadline comparisons PASS under ASan/UBSan. Audit661 files,notice229
files/5 texts,diff-check PASS;CI sanitizer49 groups. No ROM accessed.
Own remote CI/review pending.

New next_itu_event computes the next enabled A/B/overflow event from supported
free-running/auto-clear snapshots without advancing or mutating state. Equal
edge distances combine event bits. Disabled/no reachable enabled event returns
empty;already latched status does not suppress recurring events. Absolute
phase/divider boundaries are used;unrepresentable future time throws without
mutation. Unsupported snapshot clock/cycle values reject. No IRQ dispatch,
CPU scheduler or MMIO integration added.
2048 independent tick searches plus pure/simultaneous/recurring/time-overflow
controls.131072 deadline comparisons with unchanged locked recalc_event PASS
under ASan/UBSan,explicit current time and no CPU callback delivery. Original
source only in private temporary harness. Next bounded dispatch and precise
vector/time/reconfiguration tests before bus start. No ROM/boot/audio acceptance.
Own remote CI/review pending.

## Internal-clock ITU auto-clear events — candidate #210,2026-11-04

Validation:129/129 CTest PASS (53.47s),103 Python PASS;targeted strict
ASan/UBSan and -Wall -Wextra -Werror PASS. Locked unchanged update_counter
131072 auto-clear value/flag comparisons PASS under ASan/UBSan.
Audit657 files,notice229 files/5 texts,diff-check PASS;CI sanitizer48 groups.
No ROM accessed. Own remote CI/review pending.

New H8ItuAutoClear composes the existing counter/status for A/B-selected auto-
clear. Cycle is selected TGR+1 in32 bits;comparison target is wrapped16-bit
TGR+1. Tick distances capture A/B matches and overflow with IRQ disabled,
including starts beyond clear boundary and TGRFFFF. Mutations settle old time;
invalid configuration/index/time preserves state. No external clear/capture,
deadline,IRQ delivery or MMIO start. Existing free-running component unchanged.
1048576 independent initial/cycle/target tick cases,4128 A/B-source/phase/splits,
polling/reconfigure/FFFF/uint64 tests.131072 comparisons with locked unchanged
update_counter pass for values/flags,IER0;original source only in temporary
private harness. Initial fixture assumed immediate clear after lowering threshold
below current count;fixed to check continued count until full wrap,then explicit
counter rewrite for the immediate-clear test. No implementation workaround.
Next bounded deadlines/IRQ dispatch and selected MMIO integration;no firmware
boot or audio acceptance. Original MAME reference unchanged. Own CI/review pending.

## #209 merged — 2026-11-04

Merge8ffbef03db22f7bd573ce1e20c485fa1230fb2b0;tested head
96a198bd5e26313a436f8ec10dcdb44da004193f. Five checks passed
(runs41840927476/41840927537/41840927394). Automatic code review completed
without findings on that head at2026-11-04T13:46:14.035182Z,
https://github.com/RobCZart82/yaman1x/pull/209#issuecomment-6632244771.
No unresolved threads/conflict. Fresh main pulled;all five main checks PASS.
Next internal-clock auto-clear event boundaries with independent/original
checks;bounded deadlines/IRQ/MMIO remain separate.

## Free-running ITU counter events — candidate #209,2026-11-04

Validation:128/128 CTest PASS (51.34s),103 Python PASS;targeted counter/event
strict ASan/UBSan and -Wall -Wextra -Werror PASS. Original unchanged counter
method131072 free-running value/flag comparisons PASS under ASan/UBSan.
Audit653 files,notice229 files/5 texts,diff-check PASS;CI sanitizer47 groups.
No ROM accessed. Own remote CI/review pending.

New H8ItuFreeRunning composes the monotonic counter and H8H latch for the
restricted cycle65536 internal-clock profile. Absolute tick-distance crossings
set compareA/B and overflow flags even when interrupts are disabled. TGRFFFF
compares at wrapped target0. Polling reads settle elapsed time;count/compare/
enable/status changes settle old state first. Invalid configuration/index/time
rejects without mutation. No IRQ callbacks,deadlines,auto-clear,capture or MMIO.
Independent per-tick oracle covers262144 initial/target cases;2064 divider/phase/
split cases,disabled polling/clear/reenable/stop and uint64 limits tested.
A locked unchanged original update_counter harness compares131072 free-running
value/flag cases with two TGRs and IER0. No original code saved in repository.
Counter exposes pure elapsed_ticks to share overflow-safe time conversion.
Next:auto-clear event semantics/boundaries if needed,then bounded deadlines and
IRQ dispatch before bus start. Firmware still stopsFFFF60;no boot/audio proof.
Own CI/review pending.

## #208 merged — 2026-11-04

Merge96df5e102387f1490253e821f127a44049743dee;tested head
6b638f8a711c0c6fa90f6b254f08d2521c111de6. Five checks passed
(runs41829048600/41829048580/41829048565). Automatic code review completed
without findings on that head at2026-11-04T12:26:09.848108Z,
https://github.com/RobCZart82/yaman1x/pull/208#issuecomment-6630531673.
No unresolved threads/conflict. Fresh main pulled;all five main checks PASS.
Next counter-to-status compare/overflow event detection,boundary/polling tests
and original reference;IRQ/deadline/MMIO integration remains separate.

## Isolated H8H ITU status latch — candidate #208,2026-11-04

Validation:127/127 CTest PASS (53.18s),103 Python PASS;targeted strict
ASan/UBSan and -Wall -Wextra -Werror PASS. Original3 unchanged methods
compared over524288 injected event/enable/clear states under ASan/UBSan.
Audit649 files,notice229 files/5 texts,diff-check PASS;CI sanitizer46 groups.
No ROM accessed. Own remote CI/review pending.

New H8ItuStatus explicitly latches compareA/compareB/overflow events independent
of enables. Read status/enables normalize reserved bitsF8;status write zero
clears and one preserves. pending() reports only flags&enables eligibility,
not interrupt-controller pending state or callback delivery. Reset clears low
flags/enables and exposes normalizedF8:component reset policy,not whole original
raw-register/hardware reset equivalence. Invalid event bits reject unchanged.
524288 independent event/enable/clear cases plus cumulative disabled-latch,
reenable/reset/invalid controls PASS. Another524288 comparisons use three
unchanged original H8H methods in a temporary ASan/UBSan harness. Original ISR
events are supplied explicitly;this does not prove counter compare detection,
polling-driven event generation,deadline or IRQ delivery. Next:counter-to-status
event detection with independent boundary/polling tests,then deadlines/dispatch
before MMIO start. No ROM,firmware or audio acceptance. Own CI/review pending.

## #207 merged — 2026-11-04

Merge04bb10ae8e31c1b681196eee923bbf12b4f7e388;tested head
3315d2899e5f2d9ff11ca5046ab0e3e3f817c51c. Five checks passed
(runs41818785929/41818785669/41818785632). Automatic code review completed
without findings on that head at2026-11-04T11:08:47.838803Z,
https://github.com/RobCZart82/yaman1x/pull/207#issuecomment-6629084169.
No unresolved threads/conflict. Fresh main pulled;all five main checks PASS.
Next isolated compare/overflow flags and H8H status-clear/enable behavior
with disabled-IRQ polling tests;no MMIO start until deadlines/integration ready.

## Isolated internal-clock ITU counter — candidate #207,2026-11-04

Validation:126/126 CTest PASS (53.47s),103 Python PASS;targeted strict
ASan/UBSan and -Wall -Wextra -Werror PASS. Original unchanged method131072
value comparisons PASS under ASan/UBSan. Audit645 files,notice229 files/
5 texts,diff-check PASS;CI sanitizer45 groups. No ROM accessed.
Own remote CI/review pending.

New H8ItuCounter owns monotonic absolute time,count,enable,divider/phase and
explicit cycle1..65536. It settles old time before enable/count/config changes;
invalid profile/time rejects without mutation. Disabled time does not accumulate
later catch-up. Internal shifts0..3,zero/half phase,wrap and starts beyond new
clear boundary supported. No flags,IRQ,deadlines,MMIO or firmware start enabled.
Independent per-tick oracle covers2097152 initial-count/profile cases;258 splits,
stop/restart/reconfigure,invalid retention and uint64 time extremes tested.
Tick quotient avoids now+phase overflow;counter arithmetic avoids count+delta
overflow. These large-time extensions are independently checked,not claimed
original-method comparisons at overflowing source arithmetic.
131072 value comparisons with the unchanged locked update_counter PASS under
ASan/UBSan in a temporary harness. TGR count0/IER0 deliberately excludes flag/
IRQ behavior;cycle and clock configured directly. Original source never copied
into repository. Next:compare/overflow flags and disabled-IRQ polling tests,
then bounded deadlines/dispatch before bus integration. No ROM/audio acceptance.
Own CI/review pending.

## #206 merged — 2026-11-04

Merge84930a1b98b88bb28300dd6f40f0ac09dc8360b6;tested head
5722afdd6b8d159501aef8f47146d4898f249be0. Five checks passed
(runs41811877899/41811878274/41811877793). Automatic code review completed
without findings on that head at2026-11-04T10:07:10.889187Z,
https://github.com/RobCZart82/yaman1x/pull/206#issuecomment-6628054317.
No unresolved threads/conflict. Merge call timed out,but live PR confirmed
closed/merged with the above SHA;no duplicate merge requested. Fresh main
pulled;main checks pending. Next isolated internal-clock ITU counter before
flags/IRQ/deadline/MMIO integration.

## Active ITU source contract — candidate #206,2026-11-04

Validation:locked archive identity check PASS (3 files/19 methods);103 Python
tests PASS,including3 new extraction/negative tests and optimized-mode targeted
PASS. Audit641 files,notice229 files/5 texts,diff-check PASS. Initial checker
used a nonexistent lock key upstream_commit;corrected to the existing commit
key before manifest generation and final checks. No motor/runtime change;
CTest runtime suite not rerun. No ROM accessed. Own CI/review pending.

Three locked original files/19 exact method identities checked through the
private verified archive snapshot. TSTR settles counters before enable changes;
compare flags may change with IRQ disabled;absolute divider/phase time,clear/
wrap boundaries,TGRFFFF u16 comparison and reset-after-children order require
independent tests. No active timer behavior enabled. Next:isolated monotonic
internal-clock counter,then flags/IRQ/deadlines,before MMIO/firmware acceptance.
[Contract and gates](an1x-active-itu-contract.md). Own CI/review pending.

## #205 merged — 2026-11-04

Merge2191a82ce0a7d98b9b25e1a82c7f7f9c4a43d3a1;tested head
ea23632073847f523cc0efe313ac1b834ddc7aad. Five checks passed
(runs41801773189/41801773168/41801773266). Automatic code review completed
without findings on that head at2026-11-04T08:46:35.513939Z,
https://github.com/RobCZart82/yaman1x/pull/205#issuecomment-6626566493.
No unresolved threads/conflict. Fresh main pulled;all five main checks PASS.
Next:pin active ITU TSTR/counter/flag/IRQ/time behavior from original source
before enabling the firmware stopFFFF60. No boot or audio acceptance.

## Firmware level-read experiment — candidate #205,2026-11-04

Validation:125/125 CTest PASS (52.68s),100 Python PASS. Extended sink/CLI
Release and strict ASan/UBSan PASS;strict compiler PASS. Audit637 files,
notice229 files/5 texts,diff-check PASS. Read-only real-ROM probes at both
slices agree on actual stop,counters and clockless profile;hash unchanged.
Existing MAME reference and native bridge unchanged. Own CI/review pending.

New explicit lcd-meg-vop3-level-experiment-16mhz profile configures the native
sink and host adapter for experimental_an1x_level;MEG zero stubs and upload
contract remain explicit. Older register-only profile still rejects22. No sample
advancement. Sink cold reconstruction preserves selected policy while clearing
state;subset reset retains levels. Synthetic CLI checks three slices,selected
read counters,old-profile rejection and invalid index;native sink verifies
-256=>C000,subset retention and policy-preserving cold reset.

Read-only unchanged1.04 ROM,swap16,100M cycles/20M callbacks,4096/1000000 slices:
identical stop at cycle11925102,PC2912(0xB60),data_writeFFFF60 byte,
Unmapped AN1x byte write. Native writes[11557,516],reads[448,0],samples[0,0];
MEG controls5/status_reads1,GPIO6316,TX/clock0. Completed-slice cycles
11923456/11000000,callbacks2000165/1839738 exclude the failed slice as designed.
ROM SHA4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe
unchanged before/after. Both-chip callbacks do not prove full upload acceptance;
448 read callbacks do not alone prove scan ordering or the specialC000 branch.
No complete boot,MIDI or audio acceptance. The next blocker is the ITU TSTR
start path atFFFF60:active timer counter/flag/IRQ/time behavior needs original
reference and independent tests before enabling it. Do not treat the old
stopped-ITU storage profile as an active timer implementation.
Pinned original MAME/bridge unchanged. Own CI/review pending.

## #204 merged — 2026-11-04

Mergef0e159f5c1c76956f078e8c32e24a8e058c6b669;tested head
3ca993d9153495146c0d613eed855e06e4923a23. Five checks passed
(runs41792234321/41792234331/41792234326). Automatic code review completed
without findings on that head at2026-11-04T07:28:03.224613Z,
https://github.com/RobCZart82/yaman1x/pull/204#issuecomment-6625187784.
No unresolved threads/conflict. Fresh main pulled;main CI pending.
Next:separately named sink/probe level-read experiment with zero samples.

## Explicit experimental native level readback — candidate #204,2026-11-04

Validation:clean Release full build,125/125 CTest PASS (97.59s),100 Python
PASS. New level and extended native-failure groups strict ASan/UBSan PASS;
-Wall -Wextra -Werror PASS. CI sanitizer44 groups,audit636 files,notice229
files/5 texts,diff-check PASS. Independent131072 signed-input/chip cases,
32 valid channel/chip values and496 invalid indices. No ROM accessed.
Own CI/review pending.

A shared Vop3LevelReadPolicy keeps default reject and separately names
experimental_an1x_level. Native owner chooses ABI profile1 once at construction;
invalid policy or configuration failure rejects/destructs safely. Host adapter
allows22 only with explicit policy and backend capability confirmation. Reg21
remains separate. No unknown read fallback,no clock advance or firmware profile
change. Default adapter rejects22 even on an experimental backend.
Independent integer oracle checks131072 signed-input/chip cases,all16 channels
on both chips,and496 invalid selected indices. Bad index poisons the adapter,
backend read counters remain unchanged. Strict configuration/mask/enum controls
and native configuration-failure destruction are tested. Existing timing tests
cover fractional evolution and target/aim discrepancy;physical conversion is
still experimental. Next:separately named bounded firmware experiment without
sample advancement,then distinct clock/upload/timing work. Original bridge and
pinned MAME reference unchanged;no ROM accessed or boot/audio acceptance.
Own remote CI/review pending.

## #203 merged — 2026-11-04

Merge0a8af1d63d58de5bbe9e0fd29055063118402081;tested head
0dfe222721a27e7804211e1bf41a15426b7a014b. Four required checks passed
(runs41782923319/41782923279);research build not triggered for docs-only.
No automatic review result recorded;no unresolved threads/conflict.
Fresh main pulled;main checks pending. Next:explicit native/host experimental
reg22 policy and independent signed-level/index tests;default stays strict.

## Reg22 readback contract — candidate #203,2026-11-04

Validation:clean temporary Release build of existing bridge/adapter/native
checks;five selected CTest groups PASS (including normal/optimized VOP3 timing),
three EG-consumer audit unit tests PASS. Audit633 files,notice229 files/5 texts,
diff-check PASS. Previous /tmp build had been cleaned;new build used rather
than claiming prior binaries ran. Runtime unchanged;full suite not rerun for
this documentation-only change. No ROM accessed. Own remote CI/review pending.

Earlier firmware-consumer evidence is reconciled with the current strict native
stop. SELECT0..15,signed level and64 scaling are supported by prior analysis;
physical rounding/saturation/EG timing remain unverified. Historical installed-
DMS trace and current headless sink are distinct profiles. Snapshot PC54678
and historical bus-next-PC54676 are different observation fields,not proof of
instruction mismatch. Existing ABI2 profile1 is a labelled model experiment;
strict adapter22 remains rejected. Next:explicit opt-in read policy with native
profile selection and independent index/value tests,then separate firmware
experiment;sample advancement remains another gated step. No runtime change.
[Contract and evidence](vop3-readback-contract.md). Own CI/review pending.

## #202 merged — 2026-11-03

Merge127435b0d5bcb53934fdff6ee0582b924175493d;tested head
bde252f5f4e10663a306175caecf755644d39af6. Five checks passed
(runs41719234355/41719234464/41719234362). No automatic review result
recorded;no unresolved review threads/conflict. Fresh main pulled.
Main CI pending. Next investigate440044/reg22 selected-index/readback/time
evidence;do not silently return zero or call the experimental model hardware proof.

## Native VOP3 firmware-probe profile — candidate #202,2026-11-03

Validation:124/124 CTest PASS;100 Python PASS. Final CLI targeted Release and
strict ASan/UBSan PASS after metrics-unavailable reporting refinement;strict
-Wall -Wextra -Werror PASS. Both real-ROM probes repeated on final binary
with identical stop/counters and unchanged hash. Audit632 files,notice229 files/
5 texts,diff-check PASS. No upstream/MAME code changed;no ROM data uploaded.

New explicit lcd-meg-vop3-register-experiment-16mhz profile combines LCD16MHz,
original MEG zero-read stubs and experimental firmware upload control with the
native register-only dual VOP3 sink. Older profiles remain strict at VOP3.
JSON names the profile and reports per-chip writes/reads/sample_passes plus
audio_accepted=false;metrics availability is explicit (null counters if a native
handle failed),preserving the original execution-stop diagnosis;firmware_boot_accepted remains false. No DSP sample is
advanced;the model48kHz assumption is not silently applied to the CPU clock.
Synthetic CLI tests cover both chips,upload command,three slices,old-profile
rejection and unsupported read/byte faults,with unchanged input hashes.

Read-only local1.04 ROM (SHA2564f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe)
with swap16,100M cycles/20M callback cap and4096/1000000 slices yields identical
physical stop:cycle11260853,PC345720(0x54678),data_read440044 word,
error Unimplemented VOP3 register read. Native writes[10236,0],reads[0,0],
sample_passes[0,0],MEG controls5/status_reads1,GPIO6316,TX/clock0.
Completed-slice cycles11259904/11000000 and callbacks1886465/1839738 differ by
slice boundary as designed;they exclude work committed in the failed slice.
ROM SHA unchanged before/after. Counts show accepted core callbacks,not all
register semantics implemented or hardware-equivalent DSP program acceptance.
The next blocker is reg22 readback evidence/selected-index/timing semantics;
no zero fallback or undocumented ready response added. Existing bridge has an
experimental EG-readback path,but this profile deliberately keeps it disabled.
Pinned original MAME source lock unchanged;this is project integration,not new
original-method code. No boot,MIDI or audio acceptance. Own CI/review pending.

## #201 merged — 2026-11-03

Merge91f0e7cf05efd054aee5e454940b77d0a17beb61;tested head
dfd6ba01a51dce0e335b0fb2f66fa331c82045a9. All five PR checks passed
(runs41706757086/41706757211/41706757071). No automatic review result
recorded;no unresolved review threads or conflict. Fresh main pulled.
Main checks pending;next bounded firmware profile must explicitly label
MEG zero-read stubs and experimental upload control,not hardware acceptance.

## VOP3 CPU word-bus integration — candidate #201,2026-11-03

Validation:124/124 full CTest PASS;100 Python PASS. After the new test
fixture was extended with wait/reentry cases,it was rebuilt and passed again
in Release and strict ASan/UBSan;strict compiler PASS. Initial fixture edit
placed a loop after a const token and failed compilation;fixed before these
results,no stale-binary pass counted. Audit631 files,notice229 files/5 texts,
diff-check PASS. CI sanitizer selects43 groups. No ROM accessed.

Explicit optional sink hooks route only full-word data access in canonical
440000..4400FF and480000..4800FF windows after CPU24-bit normalization.
Byte/instruction accesses and sinks without opt-in stay strict. Odd addresses
and unsupported reads reject through the existing adapter. Pure wait query
uses external area2 only for selected VOP3 words;32 ASTCR/WCER/WCR combinations
are checked independently. No permissive MMIO fallback added.
An1xVop3ResearchSink composes LCD/MEG with privately owned native dual VOP3,
sharing the monotonic sink epoch and fail-stop policy. Upload status defaults
to reject;the pre-existing firmware-contract experiment requires explicit choice.
Subset bus reset retains external chips;explicit stopped-owner cold_reset
reconstructs both chips and the LCD/MEG epoch. No samples are advanced.
1024 independent coefficient/address/value cases,aliases,counters,read/width/
opt-in rejection,swallowed reentry,reset/rewind and129 synthetic CPU run cuts
check the integration. A MOV.W executed by CPU writes a verified BE coefficient.
No firmware CLI profile change,ROM access,boot/MIDI/audio acceptance or physical
clock/status proof. Existing pinned original MAME source lock is unchanged;
this step composes existing project adapters,not a new upstream-method port.
Next:explicit bounded firmware-probe profile with separate assumption labels.
Own remote CI/review pending.

## #200 merged — 2026-11-03

Merge97e4cf6cf504aec3116510284d2042548bbfa91b;exact tested head
bcdaec33f8d8704b55e68db994044049c99e4bfb. All five PR checks successful,
no unresolved review threads or conflict. No automatic review result recorded;
no successful-review claim. Fresh main pulled. Main CI pending;next step is
explicit CPU word-bus routing to native VOP3 sink.

## Native VOP3 register backend — historical candidate #200,2026-11-03

Validation: full122/122 CTest PASS (63.57s),then added fault group123
individually PASS;100 Python PASS. Both new groups strict ASan/UBSan PASS;
-Wall -Wextra -Werror compilation PASS. Audit628 files,notice229 files/5
texts,diff-check PASS;CI sanitizer selects42 groups. Native/source bridge
unchanged. No ROM opened or modified. Own remote CI/review pending.

A noncopyable/nonmovable RAII owner connects the existing ABI2 bridge to the
standalone full-word host adapter. Both chips belong to one private handle;
no raw handle escapes. Internal bridge error -3 destroys the handle and later
calls fail closed. Invalid arguments/masks preserve native state. Construction
checks ABI2 and allocation. Backend must outlive its referencing host adapter.
1024 independent coefficient/address/value cases check fixed BE snapshot offsets,
exact write/read counters,strict read rejection,two-chip and owner isolation;
32 reconstruction epochs check fresh state and unrelated-owner preservation.
A separate fault-injected ABI fixture verifies ABI/allocation rejection,four
internal-error paths,exact destruction and no callbacks after failure. It does
not simulate a real DSP fault. No samples are advanced,so sample counters remain zero. No clock,CPU bus,
firmware boot,MIDI,table ROM or audio acceptance is added. Control status remains
only the explicitly selected firmware-contract experiment from #199.
The pinned original MAME reference in research/mame-source-lock.json is unchanged;
this integration reuses the existing project bridge,not a new original-MAME
method implementation or physical YSS236 proof. Next: explicit CPU word-bus/sink
routing and bounded firmware diagnostics. Local/remote validation recorded in
DEVELOPMENT_LOG; own PR CI and automatic review pending.

## Hosszabb boot-diagnosztika — 2026-11-03

## Historical development snapshots

Earlier candidate descriptions below record their preparation-time state;
merged status is tracked in development-ledger.json and the current summary.

## H8-COVERAGE-CCR-2026-10-28

## H8-REGISTER-MOV-2026-10-28

## H8-SMALL-ARITHMETIC-2026-10-28

## H8-UNARY-2026-10-28

## H8-TRAPA-2026-10-28

## H8-EXTERNAL-IRQ-2026-10-28

## H8-SCI-CPU-RECEIVE-2026-10-28

## H8-BUS-CYCLE-TIME-2026-10-28

## H8-SCI-CPU-TX-2026-10-28

## H8-SCI-CPU-DUPLEX-2026-10-28

## H8-SCI-CPU-FER-2026-10-28

## H8-SCI-CPU-PARITY-2026-10-28

## H8-SCI-CPU-OVERRUN-2026-10-28

## H8-ABSOLUTE-MEMORY-2026-10-28

## H8-ABSOLUTE32-MEMORY-2026-10-28

## DOC-CLOSE-ABSOLUTE-MEMORY-2026-10-28

## H8-LONG-ABSOLUTE-MEMORY-2026-10-29

## #200 main infrastructure retry — 2026-11-03

Research run41700030181/job126140567756 was not acquired by hosted runner
after multiple attempts;annotations explicitly report macOS arm64 capacity.
After containing workflow completed,requested only that cancelled job retry.
Retry job126151506376 succeeded;Ubuntu also passed without restart.
All five main checks now successful. No code failure established.

## #210 macOS capacity retries — 2026-11-04

Both platform macOS job126658587970(run41854292121) and research job
126658578105(run41854290293) were not acquired by hosted runners;annotations
explicitly report arm64 capacity. After each containing workflow completed,
requested only its cancelled job retry. Results pending;three other exact-head
checks passed. Automatic review result not recorded. No code failure established.

## #210 second platform macOS capacity retry — 2026-11-04

Job126680596924 again was not acquired;annotations confirm hosted arm64
capacity. Containing platform workflow completed before requesting only this
cancelled job retry. Research job126680629483 remains queued and was not
restarted. No code failure or automatic review result recorded.

## #210 persistent external runner blocker — 2026-11-04

Platform job126702161088 again not acquired;annotations confirm hosted macOS
arm64 capacity. This is the third confirmed platform acquisition failure;
no further retry requested. Research job126708964536 currently queued,untouched.
Ubuntu/Windows/MSan passed;automatic review result absent. PR210 remains open
and unmerged. Stop recurring automation per user persistent-blocker instruction;
resume requires checking current remote state after capacity recovers.

## #210 merge reconciled — 2026-11-04

User reported all PRs merged;live GitHub confirms no open PRs and #210 merged
at2026-11-04T19:40:14Z,commitf37ed085c5f37e09cc84056e91d26eae1946ec3f.
All five checks on PR head4e82f082c8b1870487bd1eabc999d4f5897fadce now
successful. No automatic review result recorded. Prior runner-capacity blocker
has recovered;historical retry records retained. Fresh main pulled. Four main
checks passed;Ubuntu still running. Next bounded deadlines/IRQ dispatch waits
for that result. Previous recurring automation remains deleted,not recreated.

## #301 exact-head verification — 2026-11-15

PR #301 is open at exact candidate head `f5c923e087330339b525eb9f0e2b4ce793682e9a`,
base `fe95e7ec5bb76b339f8ffcdd6cbf5b7af704b20e`; it is not merged. The three
required platform checks passed in ROM-free CI run `43710125929`, initial-decode
MSan passed in `43706480061`, and the pinned-source MAME research build passed
in `43706479984`. Codex's PR-open exact-head review completed without findings
(summary comment `6893288095` (initial PR-open review), with manual-request receipt `6894010721` confirming no findings on the updated exact head). GitHub review submissions, inline review comments
and review threads were zero. Active ruleset `25910947` requires three platform
checks, zero approvals and resolved review threads; no quota error was reported
and no merge bypass was used. Mergeability is reported as `MERGEABLE`. Candidate
records are updated separately from merged entries; no further development starts
before this PR is merged and exact-main required checks pass.
