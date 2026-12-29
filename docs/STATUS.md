## Portable DSP diagnostics — candidate, 2026-12-29

#529 merged at 1e64ecb. Use the [capture guide](DSP_DELIVERY.md) to
repeat the twelve runs before tracing m[2] and the accumulator at 494,
then r66 at 457 and r68 at 486. REAPER sound remains unverified.

## Last writes to r76 and t1 — merged (#529), 2026-12-29

#528 merged at e92cf62. The zero reads of r76 at steps 466 and 499
came from different writes (457 and 486). Step 494 supplied zero to
t1 for both 502 and 504. Next trace m[2] and the accumulator entering
494, then r66 at 457 and r68 at 486. Hardware and REAPER sound remain unverified.

## Gain selection and register inputs — merged (#528), 2026-12-29

#527 merged at 3263d98. Steps 502 and 504 both used t1, which stayed
zero. Steps 466 and 499 both read zero from r76. Only velocity 100
produced a nonzero t5 gain at step 466. Next trace t1 deliveries and
the last r76 write before each read separately. No hardware or REAPER
sound acceptance.

## Last register deliveries before output — merged (#527), 2026-12-29

#526 merged at e0e5f09. In both NVRAM profiles, steps 502 and 504
supplied zero to r77 and r79 before the final products. Both the
multiplier gains and the r92/r94 inputs were zero. Next identify the
gain sources at those steps and the last writes supplying r92/r94.
No hardware or REAPER sound acceptance.

## MIDI response with two NVRAM inputs — merged (#526), 2026-12-29

#525 merged at eba6d05. With synthetic 127 at 2297ED, velocity 100
changed chip 0 coefficient 507 from 32767 to 430. Both chips remained
silent for the 600 passes after input began. Next trace r77 and r79
at steps 507 and 509 back to their last producers under both inputs.
Keep defaults unchanged. Hardware and REAPER sound remain unverified.

## Matched idle NVRAM controls — merged (#525), 2026-12-29

#524 merged at 726e849. The instrumented MAME research build reproduced
both local results at 23841A, including write cycles. The synthetic 127
input is not a factory setting. Next trace DSP writes and output for both
inputs with idle, velocity zero and velocity 100. Keep defaults unchanged.
Hardware fidelity and audible REAPER output remain unverified.

## Persistent byte and coefficient value — merged (#524), 2026-12-29

#523 merged at 2deb9e8. With zero-filled memory the firmware read and
wrote back zero at 2297ED. A local idle control starting that byte at
127 retained it and wrote 32767 to 23841A instead of zero. Next compare
the same two initial images on pinned MAME, then trace the resulting DSP
writes through MIDI input with idle and zero-velocity controls. Keep the
default unchanged. Factory state, hardware fidelity and sound remain open.

## Data accesses before coefficient clears — merged (#523), 2026-12-28

After #522 (e01286e), pair `--observe-data-window=6145236:6145668`
with `--observe-startup-prefix=6145200:6145668` on the same local run.
Compare reads and writes around 2297ED across both slice sizes, then
check reset versus saved NVRAM with original MAME. No new firmware
capture, audio acceptance or change to initial values.

## Indexed copy before DSP coefficient clears — merged (#522), 2026-12-22

#521 merged at 56283a0. Four checks passed on PR and main. Codex
reported no findings. In all three native profiles, the copy at 045452
replaced 127 at 2298D5 with zero from 2297ED. The first observed read
of 2297ED already returned zero. Next trace the transformation between
cycles 6145236 and 6145668 and compare reset and saved-state inputs
with original MAME before changing defaults. Audio and hardware remain unverified.

## RAM writes before coefficient clears — merged (#521), 2026-12-21

#520 merged at ae89538. Four checks passed on PR and main. Codex
reported no findings. In all three experimental profiles, firmware
replaced 127 at 2298D5 with zero before the first coefficient clears.
Both source words also received explicit zeros. Next trace the source
of the byte store at 045452 and compare it with the initialization at
057350. Check the link to 04B81E independently. No audio or hardware
acceptance.

## Coefficient sources — merged (#520), 2026-12-20

#519 merged at 7cca49e. All four checks passed on PR and main.
Codex reported no findings. The first clears read RAM words 238416
and 23841A. The velocity 100 update followed a zero byte at 2298D5
and a taken branch to 04C17E. Next trace the last writers of those
three locations from reset, distinguishing unwritten memory from
explicit zeros. The silent DSP register inputs remain a separate
question. No audio or hardware acceptance.

## Explicit coefficient clears — merged (#519), 2026-12-20

#518 merged at 438f7ae. Four checks passed on PR and main. Codex
reported no findings. Firmware wrote 32767 to chip 0 coefficients
507 and 509 before clearing both. Velocity 100 also rewrote zero
to 507. Next trace the value sources at write PCs 0565BE and 0564BE
and compare their caller state with the earlier 056068 writes.
Investigate zero register inputs separately. No audio or hardware claim.

## Final output products — merged (#518), 2026-12-20

#517 merged at a955773. Four checks passed on PR and main. Codex
reported no findings. In the experimental RXD1 profile, both the
coefficients and register inputs of the final products for cells
3 and 27 were zero. Next trace chip 0 SELECT and COEF writes from
reset for steps 507 and 509, including auto-increment and later
updates. Check upstream register inputs separately. No audio or
hardware acceptance.

## Register reuse and output cells — merged (#517), 2026-12-20

#516 merged at a7db9f5. Four checks passed on PR and main. Codex
reported no findings. In the experimental RXD1 profile, changed r79
values reached three products and r83 reached two addends. The DSP
overwrote the changed r88 value before reading it. All writes to the
five serial source cells matched both controls. Next trace the final
producers of cells 3 and 27 before output, including pass boundaries,
and check their operands and write selectors. Audio remains unverified.

## Envelope arithmetic — merged (#516), 2026-12-20

#515 merged at 9213ad9. All four checks passed on PR and main.
Codex reported no findings. In the experimental 48 kHz RXD1 profile,
velocity 100 changed the accumulator on pass 285158 and register
writes from pass 285159. All 2670 serial writes per profile were
zero. Next trace reads of registers 79, 83 and 88 before overwrite
and follow their products towards the serial output cells. Neither
audible output nor hardware fidelity has been established.

## Envelope delivery and silent writes — merged (#515), 2026-12-20

#514 merged at 8dbc577. Four checks passed on PR and main. Codex
reported no findings. In the experimental 48 kHz RXD1 profile, chip 0
received three changed envelope values in DSP memory from pass 285158.
All six serial writes per pass were zero on passes 285156–285180.
Chip 1 issued no serial writes. Next trace the first arithmetic reads
of those cells before reuse and compare accumulator and register results
against both controls over a longer interval. No audio or hardware claim.

## Clocked RXD1 envelope response — merged (#514), 2026-12-20

#513 merged at d885214. All four checks passed on PR and main.
Codex completed without findings. At the experimental 48 kHz rate,
velocity 100 moved chip 0 envelopes 6 and 1 on pass 285158. Neither
chip showed a nonzero output peak on passes 285090–285180. Next
follow these envelope inputs through the uploaded program to its
output writes, retaining idle and zero velocity controls. Physical
routing, clock rate and audible output remain unverified.

## RXD1 velocity and VOP3 writes — merged (#513), 2026-12-20

#512 merged at 0f95740. Four checks passed on PR and main. Codex
completed without findings. The firmware copied the note into RAM.
Only velocity 100 wrote to 0x440056 in the observed interval. Both
native slices matched pinned MAME. Next trace the selected VOP3
channels and register effects through the first sample-clock boundary
with idle and zero velocity controls. RXD0 remains the default.
Neither audible output nor physical MIDI routing is verified.

## RXD1 interrupt replay — merged (#512), 2026-12-20

#511 merged at bf3d16b. All four checks passed on PR and main.
Codex completed without findings. Both native slices match pinned MAME
from before input through all three vector 57 returns in the sampled
window. Next follow the isolated Note On into the firmware buffer and
first VOP3 writes against idle and zero velocity. Keep RXD0 as default.
Hardware routing and audio remain unverified.

## MIDI line replay — merged (#511), 2026-12-20

#510 merged at 815e8a8. All five checks passed on PR and main.
Codex completed without findings. Both native slices match the sampled
MAME dispatches for idle, RXD0 and RXD1 (61, 61 and 51 respectively).
Only RXD1 yielded the three SCI1 data reads. Next compare interrupt
request and acceptance directly, pre-input CPU state and return from
the handler. Keep RXD0 as default pending physical confirmation.
No sound or hardware acceptance.

## Isolated RXD1 probe — merged (#510), 2026-12-20

#509 merged at c124fac. All four checks passed on PR and main.
Codex completed without findings. Only RXD1 produced three vector 57
acceptances and RDR reads of 90 3C 64 in six native runs. The first
handler dispatch was at 95,005,128. Keep RXD0 as default. Next replay
the same idle and two line profiles in instrumented pinned MAME through
the first difference. Earlier synthetic SCI1 results are separate.
No board wiring or audio acceptance.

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

## SCI1 E5 origin — candidate, 2026-12-19

PR #499 merged as `ccf181dafe18883f53b0fd302480d4cc801a4d4f`; all three
exact-main workflows passed. Both native slices match pinned MAME on the last
observed E5 change. The long load at 0x09A694 reads 00000001 from
0x2301AA/0x2301AC, leaving E5=0000 and R5=0001. BEQ at 0x03C748
continues to 0x03C79E. [Measurement](DEVELOPMENT_LOG.md#sci1-e5-origin--2026-12-19-candidate).

Candidate checks and review remain to be verified. Next trace the earlier
writes or initial state of the two stack words. Full boot, SCI0 enablement,
MIDI acceptance, physical timing and REAPER audio remain unverified.
Keep the ROM local.

## SCI1 source writer context — candidate, 2026-12-19

PR #498 merged as `f2c74a6a15673007fa2107f79daedec7e1ce3794`; all three
exact-main workflows passed. Both native slices match five MAME dispatches,
registers and flags. MOV.W E5,R0 and AND.B #7F,R0L precede the store of
00 to 0x2298FF at 0x03C7A2, cycle 76,549,276. The jump continues at
0x03C8F8. [Measurement](DEVELOPMENT_LOG.md#sci1-source-writer-context--2026-12-19-candidate).

Candidate checks and review remain to be verified. The preceding E5 producer,
SCI0 enablement, full boot, MIDI acceptance, physical timing and REAPER audio
remain unverified.

## SCI1 source-byte origin — candidate, 2026-12-19

PR #497 merged as `72912a5d3357cb804fd0244da18f272bf71b904e`; all three
exact-main workflows passed. Both native slices match one write of 00 to
0x2298FF at cycle 76,549,276, exposed PC 0x03C7A4 and CCR 04, followed by
the selected read of 00 at cycle 86,732,206.
[Measurement](DEVELOPMENT_LOG.md#sci1-source-byte-origin--2026-12-19-candidate).

Candidate checks and review remain to be verified. The writing instruction and
its inputs, SCI0 enablement, full boot, MIDI acceptance, physical timing and
REAPER audio remain unverified.

PR #496 merged as `77d089eaa5ad5fd2d74b6fb3ec6a0fa7ccd62496`; all three
exact-main workflows passed. Both native slices match pinned MAME on four
dispatches, 16 register words and two bus accesses. The read from 0x2298FF
returns 00 at cycle 86,732,206. The store to 0x2301D1 follows at cycle
86,732,212, and execution continues at 0x00CE34.
[Measurement](DEVELOPMENT_LOG.md#sci1-writer-input-and-continuation--2026-12-19-candidate).

Candidate checks and review remain to be verified. The source byte's earlier
origin, SCI0 enablement, full boot, MIDI acceptance, physical timing and
REAPER audio remain unverified.

## SCI1 operand origin — candidate, 2026-12-19

PR #495 merged as `c4fe94ffc25af3a64ed60a086208d2cc3d50fc5c`; all three
exact-main workflows passed. Both native slices match the MAME write count
(3,813), last write of 00 at exposed PC 0x00CE34 and cycle 86,732,212,
and the read of 00 at cycle 86,732,226.
[Measurement](DEVELOPMENT_LOG.md#sci1-caller-operand-origin--2026-12-19-candidate).

The candidate's checks and review remain to be verified. The last writer's
input, SCI0 enablement, full boot, MIDI acceptance and REAPER audio remain
unverified.

## SCI1 caller condition — candidate, 2026-12-19

PR #494 merged as `8c47989b05e5f021e24bce2d711f63d5292dd946`; all
three exact-main workflows passed. Both native slice sizes match pinned MAME
on five dispatches, all register words and the 0x2301D1 byte read. The
read returns 00; the comparison sets Z and continues at 0x00CE56.
[Measurement](DEVELOPMENT_LOG.md#sci1-caller-condition-and-operand--2026-12-19-candidate).

The candidate's checks and review remain to be verified. No SCI0 enablement,
full boot, MIDI acceptance, physical timing or REAPER audio is established.

# Development status

## SCI1 caller path — candidate, 2026-12-18

PR #493 merged as `2a30ca03874399632786ea67f92b8768d0a99f6d`; all three
exact-main workflows passed. The candidate matches 85 CPU dispatches and one
SCI1 SCR=70 write at cycle 86,732,524 in both native slice sizes against
pinned MAME. The observed path reaches 0x00F124 and 0x00F7B4 through
0x061B12, 0x09AC54 and 0x061B16. No drops or selected differences occurred.
[Measured comparison](DEVELOPMENT_LOG.md#sci1-caller-path-before-setup--2026-12-18-candidate).

Candidate checks and review remain to be verified. The fixed two-cycle
control, idle panel and shared experimental DSP are research assumptions.
SCI0 enablement, full boot, MIDI acceptance, physical timing and REAPER audio
remain unverified.

## SCI0 reset comparison — candidate, 2026-12-18

PR #491 merged at `198745c08d0d0a66cb03512c0c98435b92c2e4fe`; all
three exact-main workflows passed. Both native slice sizes match six selected
configuration writes in cycles 300–550 with pinned MAME. The SCI0 SCR reset
write is 00 at cycle 366, exposed PC 0x000AD4 and CCR C4. The captured
dispatch context also matches. No receive-enable decision was established.
[Measured comparison](DEVELOPMENT_LOG.md#sci0-reset-write-and-dispatch-context--2026-12-18-candidate).

The candidate's CI and review remain to be checked. The fixed two-cycle
control, idle panel and shared experimental DSP are research assumptions.
Full boot, MIDI acceptance, physical timing and REAPER audio remain unverified.

PR #489 merged at `e235eebab004687bcd2adef6d3f438b79d7fd1df`; all three
main workflows passed. The candidate compares eight ADC result reads, eight
SCI status reads and eight SCI receive reads after the first timer IRQ.
Both native slice sizes match pinned MAME on address, lane, data, exposed PC,
raw CCR, CPU time and following dispatch.
See the [development log](DEVELOPMENT_LOG.md#adc-results-and-sci-statusreceive-reads--2026-12-18-candidate).

The receive observations used no MIDI stimulus. The fixed two-cycle control
and shared experimental DSP do not validate physical hardware, full boot or
REAPER audio. The next comparison needs matched ordered MIDI inputs.

PR #483 merged to main as `a358538ae009ceda963518144b3f3dcbbaf36c7f` on
2026-12-18. Its exact-head platform checks and initial-decode MSan passed, as
did the required platform checks and MSan on the merge commit. The previous
#482 milestone added an ordered three-byte input schedule to the native probe;
its synthetic 140/140 CTest result verifies only that scheduler.

The first bounded timer/IRQ pre-roll captures are recorded in the development
log. They are not an equivalent firmware comparison: the project profile uses
an all-released panel and the experimental VOP3 contract, while the pinned
MAME run used its unmapped panel value and passive DSP profile. Do not interpret
their different TSTR/IRQ timelines as a firmware defect. The next step is to
align those profiles and bound IRQ observations so both captures can finish
with zero drops. No firmware acceptance, hardware behavior, accepted MIDI or
sound is established.

Codex review did not complete for #482 or #483. The PR #483 comment explicitly
reports the account code-review usage limit; GitHub recorded no submitted
reviews or review threads. The active ruleset requires three platform checks,
zero approvals and resolved review threads; no ruleset bypass was used. This is
a review limitation, not a clean review.

The earlier clocked normal-boot probe left both chips silent and first differed
at read `0x440044`. This is recorded evidence, not the current milestone;
compare the new ordered SCI input and timer/ADC/SCI continuation first.
[Clocked comparison](DEVELOPMENT_LOG.md#clocked-velocity-comparison).

PR #480 merged as `3a59ad2`. The local native VOP3 probe now has an opt-in,
assumed 48 kHz sample clock. Its focused tests passed on the PR and the
required main checks passed. This does not establish clocked MAME readback
agreement or audio output. The matched-input comparison remains open.

Codex review could not run because the account had reached its code review
usage limit; no GitHub review or review thread was submitted. The main ruleset
requires zero approvals and resolved review threads. The additional MAME
research workflow on the merge commit was cancelled before any job step; its
cause is unknown and it is not a required check.

Velocity 100 produces 51 VOP3 accesses before either control. [Velocity comparison](DEVELOPMENT_LOG.md#velocity-branch-and-first-vop3-accesses).

SCI1 preserves byte order and the firmware copies 90 3C 64 to 0x23FB0A. No audio verified. [Order test](DEVELOPMENT_LOG.md#ordered-sci1-input-and-note-on-bytes).

All three A5 reads reach the caller with A5 in R1L. [Buffer evidence](DEVELOPMENT_LOG.md#a5-buffer-to-caller).

A5 and F8 diverge at 0x1752. [Input comparison](DEVELOPMENT_LOG.md#vector-57-input-decision).

Vectors 28 and 40 account for the timing gaps. [Interrupt evidence](DEVELOPMENT_LOG.md#interrupts-inside-serial-loop-gaps).

Neither later writer ran. [Timing evidence](DEVELOPMENT_LOG.md#later-flag-writers-and-branch-timing).

Both engines copy zero to 0x23F7B8 and skip the call on all 499 observed passes. [Evidence](DEVELOPMENT_LOG.md#serial-loop-flag-provenance).

Startup returns to a loop that sets SCI1 receive enable. A zero flag skips a separate call on the first pass. [Caller trace](DEVELOPMENT_LOG.md#startup-return-and-serial-loop).

The 56 indirect byte stores in the two startup windows target RAM. SCI1 receive is enabled by a direct write and SCI0 stays disabled. [Comparison](DEVELOPMENT_LOG.md#serial-initialization-store-targets).

The apparent SCI0 store at 0x0183C0 is a call displacement on the decoded path. SCI0 receive remains disabled. [Branch evidence](DEVELOPMENT_LOG.md#sci0-short-store-candidate-at-0x0183c0).

A5 allows immediate interrupt service. With F8, vectors 26 and 30 wait together and 26 runs first. [Timing comparison](DEVELOPMENT_LOG.md#interrupt-eligibility-before-fe).

The first post-input FE write tracks vector 30 acceptance. SCI0 stays disabled. [Comparison](DEVELOPMENT_LOG.md#vector-30-and-the-next-fe-write).

All 17 observed ITU2 deadlines match. The 18-cycle difference came from sampling the CPU clock in the callback. [Timing evidence](DEVELOPMENT_LOG.md#itu2-deadlines-and-cpu-time).

The A5 buffer read reaches its caller, while the F8 state read feeds an ITU2 compare-register update. Both continuation windows match pinned MAME. [Development log](DEVELOPMENT_LOG.md#matched-a5-and-f8-ram-consumers).

Both models match the observed A5 buffer writes and F8 timer-related state writes, plus their first subsequent reads. [Development log](DEVELOPMENT_LOG.md#matched-a5-and-f8-ram-accesses).

Both models reproduce the first SCI1 handler split for A5 and F8 at 0x001752. The two paths reach different RAM-store sites. [Development log](DEVELOPMENT_LOG.md#matched-a5-and-f8-receive-handler-branches).

Both models accept synthetic A5 and F8 triplets on SCI1 in normal boot. The subsequent FE timing changes and SCI0 stays disabled. [Development log](DEVELOPMENT_LOG.md#matched-sci1-input-after-normal-boot-fe).

Both models match all 34 SCI1 transmit-register writes through 13 nominal seconds at either AN3 extreme. The stream ends in a repeating sequence of 28 FE bytes. [Development log](DEVELOPMENT_LOG.md#matched-normal-boot-sci1-fe-train).

Neither normal-boot model accessed SCI0 for reads through 13 nominal seconds at either AN3 extreme. The three reset writes were the only SCI0 writes observed. [Development log](DEVELOPMENT_LOG.md#normal-boot-sci0-polling-control).

The local firmware maps SCI0 vectors 52–55 to shared exception stubs. The bounded normal-boot captures agree on 66 SCI1 transmit-handler entries and show no dispatch to the SCI0 stubs. [Development log](DEVELOPMENT_LOG.md#normal-boot-sci-vector-control).

Both normal-boot models received the same MIDI Note On bit schedule on RXD0. SCI0 SCR stayed clear and neither firmware run read RDR. [Development log](DEVELOPMENT_LOG.md#matched-normal-boot-midi-input).

The no-note normal-boot control matched all three SCI0 setup writes through 13 nominal seconds. Both engines observed zero receive-register reads. [Development log](DEVELOPMENT_LOG.md#normal-boot-sci0-no-note-control).

The T7 coefficient write updates step 0x1A, which was already selected. Slot 0 then holds a constant value through the local capture. Normal MIDI receive remains the next acceptance step. [Development log](DEVELOPMENT_LOG.md#matched-t7-coefficient-state-and-slot-0).

The T7 write to 0x440016 causes the measured chip 0 slot 0 change in the local table-loaded profile. Suppressing that write restores the altered-reply samples. [Development log](DEVELOPMENT_LOG.md#isolated-t7-vop3-write).

With the local table loaded, chip 0 serial slot 0 first differs on pass 723, the first sample edge after the T7 writes. The other slots match. [Development log](DEVELOPMENT_LOG.md#matched-t7-serial-slot-comparison).

Local table preload produces chip-0 serial activity before the T7 command. Both reply controls show the same aggregate counts and peak. [Development log](DEVELOPMENT_LOG.md#local-table-preload-and-t7-serial-output-control).

The clocked T7 probe executed 27,000 passes per chip and observed zero serial output. [Development log](DEVELOPMENT_LOG.md#clocked-t7-serial-output-control).

Both engines matched the T7 output command dispatch timing. The altered SCI1 reply does not reach either store. [Development log](DEVELOPMENT_LOG.md#matched-t7-output-command-timing).

The matched T6 profile accepts the synthetic SCI1 echo and enters T7. Changing the last byte gives NG in both engines. [Development log](DEVELOPMENT_LOG.md#matched-t6-sci1-reply-acceptance).

The matched service profile reaches T6 in both engines and produces NG only after STORE. The SCI writes match through the result. [Development log](DEVELOPMENT_LOG.md#matched-service-mode-entry-and-t6-execution).

The DMS presence input changed the firmware flag and SCI1 timing in MAME. SCI0 stayed disabled in both eight-second controls. [Development log](DEVELOPMENT_LOG.md#dms-presence-control-and-the-sci0-gate).

The SCI0-looking literals are ER6-relative offsets in a routine with an observed NVRAM stack frame. The corrected literal sites did not execute in the bounded runs. [Development log](DEVELOPMENT_LOG.md#sci0-looking-literals-in-a-firmware-stack-frame).

The direct SCI0 SCR encoding check narrows the next probe to indirect writer paths. The reset-time six-write control matches pinned MAME. [Development log](DEVELOPMENT_LOG.md#direct-sci0-writer-encoding-check).

Pinned MAME recorded the ITU1 overflow acknowledgement on both FE paths. The next comparison returns to SCI0 control writers. [Development log](DEVELOPMENT_LOG.md#itu1-status-acknowledgement-on-the-sci1-fe-path).

ITU1 overflow invokes the firmware handler that sends the second SCI1 FE. Both engines match the sampled handler entry. [Development log](DEVELOPMENT_LOG.md#itu-channel-1-overflow-before-the-second-sci1-fe).

Pinned MAME observed the SCI1 FE counter advance through 1–7 and reset on the send path. The second FE saw the inhibit byte clear in both profiles. [Development log](DEVELOPMENT_LOG.md#sci1-fe-counter-and-inhibit-byte-producers).

Both engines reproduced the caller and transmit-handler path for the second SCI1 FE. [Development log](DEVELOPMENT_LOG.md#matched-firmware-path-for-the-second-sci1-fe).

AN3 changes the timing of the first SCI1 messages. The bytes are identical and both native traces match MAME. [Development log](DEVELOPMENT_LOG.md#matched-sci1-timing-across-an3-inputs).

The secondary AN3 byte at 0x23C987 was cleared in both profiles, with no reads in the 13-second MAME capture. [Development log](DEVELOPMENT_LOG.md#matched-clearing-of-the-secondary-an3-startup-byte).

Both engines reproduced the later AN3 flag decision. High AN3 reaches a store to 0x23C987 before the two paths rejoin. [Development log](DEVELOPMENT_LOG.md#matched-later-an3-flag-decision).

The MAME capture confirms that the AN3 startup flag changes the branch at 0x0275F2. The native traces match both continuations. [Development log](DEVELOPMENT_LOG.md#matched-branch-after-the-an3-startup-flag-read).

Both engines reproduced the AN3-dependent branch after reading ADDRD. The low-input path reaches a store to 0x23CBAF. [Development log](DEVELOPMENT_LOG.md#matched-an3-result-and-threshold-branch).

Changing only AN3 reproduced two distinct firmware paths in both engines. SCI0 SCR stayed at zero in the 13-second MAME captures. [Development log](DEVELOPMENT_LOG.md#matched-an3-dependent-startup-transition).

The matched-panel startup firmware consumed synthetic SCI1 A5 and F8 triplets, with no SCI0 enable in the observed continuation. [Development log](DEVELOPMENT_LOG.md#synthetic-sci1-replies-with-matched-idle-panel).

The matched experimental profile aligns all 730 observed SCI writes from six to eight nominal seconds. SCI0 has no writes or receive reads in that interval. [Development log](DEVELOPMENT_LOG.md#matched-sci-activity-from-six-to-eight-seconds).

Both sampled dispatch windows around and after the first SCI1 0xFE write match at CPU-cycle precision. [Development log](DEVELOPMENT_LOG.md#matched-dispatch-after-first-sci1-fe).

All seven observed SCI1 transmit-register writes match in value and timing through the six-second startup sample. SCI0 receive remains disabled in that window. [Development log](DEVELOPMENT_LOG.md#matched-first-seven-sci1-transmit-writes).

The matched idle-panel control aligns the first SCI1 enable. ADC channels 0 and 1 align, while channel 2 differs by two observed cycles. [Development log](DEVELOPMENT_LOG.md#matched-panel-control-through-adc-and-sci1).

A local zero-byte idle panel control restored both the panel-read and first timer-handler dispatch windows. Continue to ADC and SCI1 with this matched control. [Development log](DEVELOPMENT_LOG.md#matched-idle-panel-control).

At the first differing panel read, both engines selected row 0. The project's idle model returned 0xFF and the default MAME mapping returned 0x00. [Development log](DEVELOPMENT_LOG.md#startup-idle-panel-readback).

The pre-IRQ traces first differ in the adjacent sampled windows after the read at 0x00EA90. Next, compare its panel selector and returned byte with matched idle inputs. [Development log](DEVELOPMENT_LOG.md#startup-panel-read-before-timer-interrupt).

The first timer IRQ request and its three preceding TSTR writes matched in time. CPU execution already differed before the request. [Development log](DEVELOPMENT_LOG.md#first-startup-timer-irq).

The first six SCI configuration writes match pinned MAME. The first later SCI1 enable occurs earlier in the project. Next, compare ADC and IRQ landmarks leading to that enable. [Development log](DEVELOPMENT_LOG.md#startup-sci-configuration-and-enable).

CPU dispatch timestamps matched all 30 records in the 8,400,000 window. The previous 20-cycle discrepancy came from comparing bus time with CPU time. [Development log](DEVELOPMENT_LOG.md#matched-cpu-dispatch-time-after-multiply).

The 20-cycle discrepancy after MULXU.W affects one recorded dispatch in the 8,400,000 window. The following dispatch is aligned again. Next, verify the dispatch clock with a ROM-free multiply sequence. [Development log](DEVELOPMENT_LOG.md#startup-multiply-dispatch-timestamp).

With the matched experimental upload contract and local timing controls, both engines reached the first TSTR write at the same reset-relative time. The 8,400,000 sample still differs. [Development log](DEVELOPMENT_LOG.md#matched-first-tstr-write).

Enabling the same experimental VOP3 upload contract in pinned MAME restored all 31 dispatch matches in cycles 7,468,200–7,468,399. Continue with the matched contract profile. [Development log](DEVELOPMENT_LOG.md#matched-vop3-upload-contract).

The same 0x440002 VOP3 word read returned 0x8000 in the project and 0x0000 in pinned MAME. The firmware took different branches. Next, isolate the readback behavior with a local control. [Development log](DEVELOPMENT_LOG.md#startup-vop3-readback-divergence).

With the local timing controls, both engines reached 0x0567B8 at cycle 7,468,288 with different CCR values. Next, compare the preceding word read and branch continuation. [Development log](DEVELOPMENT_LOG.md#startup-word-read-flags).

The local two-cycle VOP3 control restores the match in cycles 7,468,000–7,468,199. The 7,500,000 window still differs. Next, narrow the later gap. [Development log](DEVELOPMENT_LOG.md#two-cycle-vop3-word-control).

Both engines wrote 0x0001 to 0x440002, with a three-cycle project cost and a two-cycle pinned MAME cost. Next, measure a temporary two-cycle VOP3 control. [Development log](DEVELOPMENT_LOG.md#startup-vop3-word-write-cost).

With the local two-cycle MEG control, both engines dispatched 0x0565F0 at cycle 7,468,094. The next dispatch differed by one cycle. Compare the word write's address, value and cycle cost. [Development log](DEVELOPMENT_LOG.md#startup-word-write-boundary).

The local two-cycle MEG control removes the sampled startup difference at 0x00D9F0. Samples match through 7,000,199 cycles and differ in the window beginning at 7,900,000. Next, narrow that interval. [Development log](DEVELOPMENT_LOG.md#two-cycle-meg-window-control).

The startup byte write to 0x400007 cost three project cycles and two in pinned MAME. Next, try a local two-cycle MEG window control and compare the startup continuation. [Development log](DEVELOPMENT_LOG.md#startup-meg-byte-write-timing).

The refined startup captures show a one-cycle difference at 0x00D9F0 after both engines dispatch 0x00D9EE at the same cycle. Next, measure its data access and timing in both engines. [Development log](DEVELOPMENT_LOG.md#startup-timing-difference-at-0x00d9f0).

Sampled startup windows matched at 6.5 million cycles and differed at 6.6 million cycles. [Development log](DEVELOPMENT_LOG.md#startup-timing-gap-bracket--2026-12-03).

The two-cycle control and pinned MAME exited the early startup loop at the same cycle. The first TSTR timing gap develops later. [2026-12-02](DEVELOPMENT_LOG.md#early-startup-loop-exit--2026-12-02).

The 43 dispatches aligned to the first TSTR write matched pinned MAME. The absolute timing difference accumulated before that window. [2026-12-01](DEVELOPMENT_LOG.md#first-tstr-relative-timing--2026-12-01).

The two-cycle control and pinned MAME startup trace agree through cycle 4800. Next, bracket the early loop exit and first timer start. [2026-12-01](DEVELOPMENT_LOG.md#startup-loop-timing-comparison--2026-12-01).

The two-cycle ROM and NVRAM control matched the first 367 dispatch addresses, opcodes, flags and cycles against pinned MAME. [2026-12-01](DEVELOPMENT_LOG.md#two-cycle-startup-prefix-comparison--2026-12-01).

The instruction before 0x000A4A writes NVRAM. With two-cycle NVRAM timing added to the ROM control, index 53 and the last captured dispatch matched the MAME cycle values. [2026-12-01](DEVELOPMENT_LOG.md#normal-startup-nvram-wait-control--2026-12-01).

The two-cycle ROM control moved the first MAME timing difference from index 10 to 53 and matched the first IRQ flags. Later timing still differed. Next, inspect the access preceding 0x000A4A. [2026-11-30](DEVELOPMENT_LOG.md#normal-startup-rom-wait-control--2026-11-30).

The fresh MAME comparison matched addresses, opcodes and flags for the first 128 instructions. Timing first differed at 0x0009F0. Next, isolate the effect of ROM wait timing. [2026-11-30](DEVELOPMENT_LOG.md#fresh-normal-startup-mame-comparison--2026-11-30).

The F8 probe acknowledged both timer interrupts while SCI0 control stayed zero. Next, compare the normal startup state and the first divergence against the pinned MAME runtime. [2026-11-30](DEVELOPMENT_LOG.md#normal-boot-f8-timer-acknowledgment--2026-11-30).

The F8 stimulus led to two accepted vector-26 timer interrupts. Next, compare the state after the timer handler with SCI0 initialization. [2026-11-30](DEVELOPMENT_LOG.md#normal-boot-f8-timer-interrupt--2026-11-30).

In normal boot, SCI1 byte A5 reached RAM while F8 took the timer interrupt-control branch. Next, trace the interrupt request and firmware continuation after F8. [2026-11-30](DEVELOPMENT_LOG.md#normal-boot-sci1-first-byte-dispatch--2026-11-30).

The normal-boot firmware read both synthetic SCI1 byte sequences. It made no SCI0 control write in the observed window. Next, follow the received SCI1 bytes into the firmware dispatch branch. [2026-11-30](DEVELOPMENT_LOG.md#normal-boot-sci1-receive-control--2026-11-30).

The firmware continued after the first SCI1 message and sent the second with no reply. Next, trace normal-boot SCI1 reception with synthetic input and a no-input control. [2026-11-30](DEVELOPMENT_LOG.md#normal-boot-sci1-send-continuation--2026-11-30).

Both AN3 settings produced the same instruction trace around the first SCI1 transmission. Next, trace the continuation after transmit and locate any actual receive wait. [2026-11-30](DEVELOPMENT_LOG.md#normal-boot-sci1-send-site--2026-11-30).

In normal boot, AN3 changed the timing of the second SCI1 transmission. Both transmitted byte sequences stayed the same and no receive-data read occurred. Next, trace the firmware branch that sends the SCI1 startup sequence. [2026-11-30](DEVELOPMENT_LOG.md#normal-boot-sci1-transmit-timing--2026-11-30).

The SCI0 reset write traces to firmware address 0x000AD2. Next, identify the startup state that reaches a receive-enable write. [2026-11-30](DEVELOPMENT_LOG.md#normal-boot-sci0-firmware-sites--2026-11-30).

The only SCI0 control write set zero, leaving MIDI receive disabled in the observed boot. Next, identify the firmware branch that leads to receive enable. [2026-11-30](DEVELOPMENT_LOG.md#normal-boot-sci0-control-writes--2026-11-30).

A synthetic high AN3 input cleared Battery Low, with no SCI0 receive reads through 300 million cycles. Next, trace SCI0 enable in windows without capture overflow. [2026-11-30](DEVELOPMENT_LOG.md#normal-boot-an3-control--2026-11-30).

The normal boot probe ended at Battery Low. The MIDI status byte reached the SCI0 input timeline, with no observed firmware receive-register read. Next, compare the warning condition and SCI0 enable with the pinned MAME reference. [2026-11-30](DEVELOPMENT_LOG.md#normal-boot-sci0-receive-boundary--2026-11-30).

The bounded T7 trace captured two MEG writes before the known VOP3 pair. The two CPU slice sizes agreed, and the altered SCI1 reply produced none of these writes. [Development log](DEVELOPMENT_LOG.md#t7-post-reply-host-writes--2026-11-30).

The T7 index source is written by DSP step 0x00. A ROM-free control agrees across interpreter and JIT. [Development log](DEVELOPMENT_LOG.md#t7-register-producer-control--2026-11-30).

The T7 index remains constant with the sample clock running from reset. [2026-11-30](DEVELOPMENT_LOG.md#t7-reset-clock-and-index-operand--2026-11-30).

The local-table T7 emits constant samples. Observed index writes at step 0x04 all queued 7. [2026-11-29](DEVELOPMENT_LOG.md#t7-constant-table-index--2026-11-29).

Known synthetic table values produced nonzero serial output on T7. Next, check the local table image and numeric scaling. [2026-11-29](DEVELOPMENT_LOG.md#t7-table-address-and-stimulus-control--2026-11-29).

T7 delay RAM reads, the resulting products, and both observed serial outputs were zero. [2026-11-29](DEVELOPMENT_LOG.md#t7-delay-ram-capture--2026-11-29).

The T7 coefficient change is isolated in the VOP3 register snapshot. The decoded route leads from cell 1 through cell 2 to serial slots 0 and 2. [2026-11-29](DEVELOPMENT_LOG.md#t7-coefficient-state-and-serial-route--2026-11-29).

The bounded T7 clock run executed 33,000 passes per chip with zero serial output. [2026-11-29](DEVELOPMENT_LOG.md#t7-late-sample-clock--2026-11-29).

The standalone VOP3 serial control produced the expected signed samples and silence. Next, measure the firmware T7 path with an explicit sample clock. [Development log](DEVELOPMENT_LOG.md#clocked-vop3-serial-output-control--2026-11-29).

The standalone VOP3 timing check now distinguishes writes before and at a sample edge. Next, verify the serial output route with known samples. [Development log](DEVELOPMENT_LOG.md#vop3-sample-edge-ordering--2026-11-29).

Pinned MAME reproduces the two T7 VOP3 writes and the altered-reply control. [2026-11-29](DEVELOPMENT_LOG.md#paired-t7-register-writes--2026-11-29).

T7 produces two measured word writes to the first VOP3. The register-only service profile reports zero sample passes. [2026-11-29](DEVELOPMENT_LOG.md#project-t7-vop3-write-boundary--2026-11-29).

A correct T6 echo advances the project to the T7 output test. [2026-11-28](DEVELOPMENT_LOG.md#project-t6-echo-and-t7-transition--2026-11-28).

The project reaches T6, sends AA 50 5F on SCI1 and shows NG without a reply. [2026-11-28](DEVELOPMENT_LOG.md#project-t6-request-and-timeout--2026-11-28).

The service probe now continues through the direct upper ADC scan to the cycle bound. [2026-11-28](DEVELOPMENT_LOG.md#direct-upper-adc-scan-in-service-mode--2026-11-28).

The corrected service panel mapping reaches partial Test Mode text before a byte write to `0xFFFFE8` stops the probe. [2026-11-28](DEVELOPMENT_LOG.md#service-panel-p6-mapping--2026-11-28).

The matched held control reproduced the different panel scan order and matched 55 dispatches from selector 5. Next, compare raw P6 writes and selector mapping. [2026-11-28](DEVELOPMENT_LOG.md#matched-held-panel-input--2026-11-28).

Held-chord control: the project and pinned MAME agree on the selector-5 value and the next six dispatches through EAA6. The project still shows Welcome. The next comparison needs the same held waveform in both emulators and the downstream decision state. [Development log](DEVELOPMENT_LOG.md#held-panel-chord-control--2026-11-27).

For a Hungarian summary, see [STATUS_HUN.md](STATUS_HUN.md). The original Hungarian notes are available in the [separate archive](HUNGARIAN_NOTES_HUN.md).

## Current evidence and next step — 2026-11-27

The [bounded panel scan/context comparison](DEVELOPMENT_LOG.md#project-and-pinned-mame-panel-scan-contexts--2026-11-27) now records the selector, returned value, cycle and nearby CPU context in both implementations. Under the same reset-relative chord schedule, the first project scan is at cycle 92,381,680, versus 63,025,100 in the pinned-source MAME run. Both reach the `EA90` / `6A28` scan instruction, but they sample opposite sides of the 4.2-second chord release: the project sees `FF`, while MAME sees `F7`. Extending the project chord through its measured bound still leaves the LCD at Welcome, so scan delay alone does not explain the later service-mode decision. The #362 SF/SG reference is 354,392 cycles later than the new locked-source repeats; its MAME binary identity is missing, so that discrepancy remains unresolved.

Next, compare the complete scan-decision instruction context using a matched panel waveform and release schedule in both implementations. Keep the first-difference claim bounded to measured events; do not change the machine model unless a behavioral mismatch is isolated. The firmware image remains local and unchanged. No normal MIDI or sound acceptance is claimed.

The [T6 echo control](DEVELOPMENT_LOG.md#t6-accepts-a-synthetic-sci1-echo--2026-11-27) yields OK for AA 50 5F and NG for an altered reply or no input on pinned MAME. Next, reproduce the bounded controls on the project machine. Normal MIDI remains unverified.

The [T6 diagnostic receive trace](DEVELOPMENT_LOG.md#t6-diagnostic-sci1-receive-handoff--2026-11-26) observes the received byte in a separate RAM buffer. Next, identify the receive parser sequence and compare state transitions.

The [T6 timeout trace](DEVELOPMENT_LOG.md#t6-result-timeout-counter-measured--2026-11-26) measures the 20-count timer expiring and setting the result flag before NG. Next, observe a diagnostic byte in the service-state SCI1 receive path.

The [T6 result-state trace](DEVELOPMENT_LOG.md#t6-result-state-reads-reproduced-on-the-restored-reference--2026-11-26) reproduces the previous serial and LCD timings and identifies measured RAM result bytes. Next, locate their producers.

The [T6 serial trace](DEVELOPMENT_LOG.md#t6-sends-three-bytes-on-sci1-before-ng--2026-11-25) records three SCI1 transmit bytes before NG. Next, locate the receive or timeout condition checked after transmission.

The [T6 control](DEVELOPMENT_LOG.md#t6-executes-and-reports-ng-without-midi-loopback--2026-11-25) reaches and executes the MIDI test. It reports NG without loopback while SCI0 SCR remains at reset value. Next, trace the first failure condition.

The [service panel control](DEVELOPMENT_LOG.md#the-panel-chord-enters-test-mode-in-mame--2026-11-25) reproduces Test Mode entry on pinned MAME. Next, release the boot chord and use timed panel events to select and execute T6.

The [dispatcher initialization trace](DEVELOPMENT_LOG.md#sci0-dispatcher-initialization-and-a-service-mode-control--2026-11-25) reproduces the startup RAM writes. The next experiment is to reproduce the documented power-on Test Mode and use T6 to locate a reachable SCI0 enable path.

The [SCI0 candidate check](DEVELOPMENT_LOG.md#sci0-enable-candidate-check-after-the-sci1-control--2026-11-25) confirms the two decoded direct writes clear SCR and that the SCI0 vectors share a dispatch routine. Next, trace how that routine is initialized and identify a boot or service-mode condition to test.

The [project SCI1 F8 comparison](DEVELOPMENT_LOG.md#yaman1x-reproduces-the-sci1-f8-overflow-path--2026-11-25) reproduces the receive, timer and overflow acknowledgement landmarks. Next, find candidate writes that enable SCI0 SCR and trace their prerequisites.

The [F8 overflow trace](DEVELOPMENT_LOG.md#sci1-f8-leads-to-an-accepted-itu-overflow-interrupt-in-mame--2026-11-25) measures vector 26 request, acceptance and TSR acknowledgement. SCI0 stays disabled. Next, reproduce the receive stimulus and timer milestones on the project using a diagnostic SCI1 schedule.

The [SCI1 F8 TIER measurement](DEVELOPMENT_LOG.md#sci1-f8-changes-the-itu-overflow-interrupt-enable--2026-11-25) shows the first write leaves bit 2 clear and the called path sets it. Next, follow the timer status and accepted vector and check for SCI0 enable.

The [SCI1 F8 control](DEVELOPMENT_LOG.md#sci1-f8-selects-a-distinct-firmware-receive-branch--2026-11-25) reaches a distinct receive branch and calls a routine after an ITU TIER bit-clear instruction. The next probe should measure the register effect and follow that routine.

The [SCI1 receive control](DEVELOPMENT_LOG.md#sci1-receives-a-diagnostic-byte-in-the-mame-control--2026-11-25) delivers one diagnostic byte to firmware through vector 57. SCI0 remains disabled. Next, follow the received byte beyond the first firmware handoff.

The [SCI1 caller RAM comparison](DEVELOPMENT_LOG.md#matched-sci1-fe-caller-ram-accesses--2026-11-25) matches 526 accesses and directly measures the two send conditions. Next, trace SCI1 receive vector 57 and look for a path that enables SCI0.

The [SCI1 FE caller trace](DEVELOPMENT_LOG.md#the-sci1-fe-transmit-caller-checks-two-ram-bytes--2026-11-25) identifies two RAM checks before the firmware queues the byte. Next, identify the writers and any receive dependency.

The [first SCI1 FE continuation](DEVELOPMENT_LOG.md#first-sci1-fe-transmit-continuation--2026-11-25) matches 50 instruction dispatches across both controls. The next comparison follows the caller that schedules recurring FE transmissions and checks which state it tests between them.

The [SCI1 comparison](DEVELOPMENT_LOG.md#matched-sci1-startup-writes-through-88-million-cycles--2026-11-24) matches all 48 startup serial writes through cycle 88 million, including the initial six SCI1 transmit bytes. The next probe should identify the firmware condition around the first SCI1 `FE` transmit with a timed read and interrupt trace.

The [ADC and SCI0 comparison](DEVELOPMENT_LOG.md#matched-adc-and-sci0-startup-through-112-million-cycles--2026-11-24) matches all 1,725 observed value transitions through cycle 112 million. SCI0 remains disabled in the observed window. The later firmware receiver-enable condition is the next comparison.

The [idle-panel control](DEVELOPMENT_LOG.md#idle-panel-input-accounts-for-the-observed-tstr-branch-split--2026-11-24) reproduces the project branch, third TSTR cycle and first IRQ handler CCR on MAME. The next matched-input comparison can focus on ADC completion and SCI0 receiver setup.

The [trace](DEVELOPMENT_LOG.md#branch-split-before-the-third-tstr-write--2026-11-23) locates the persistent 16-cycle offset at the branch at `0x00EAD0`. The two models enter the branch with different CCR values. The next probe should compare the address and value of the preceding data read.

The two [dispatch windows](DEVELOPMENT_LOG.md#paired-dispatch-windows-around-tstr-and-irq--2026-11-23) show the 16-cycle offset already present before the third TSTR write and the four additional MAME instructions before IRQ entry.

The local two-cycle control now captures the project dispatches around the
third TSTR write and the first vector-40 interrupt. The [boot windows](DEVELOPMENT_LOG.md#boot-dispatch-windows-around-tstr-and-irq--2026-11-23)
provide the project-side instruction sequence for the next MAME comparison.

The fixed-cost control reproduces the first two TSTR timestamps and the first
IRQ request under the 16 MHz reference conversion. The third TSTR timestamp
and entry CCR still differ. See the [control result](DEVELOPMENT_LOG.md#fixed-cost-bus-startup-control--2026-11-23).

Both models execute the same first 128 PC/opcode/CCR tuples. Their cycle
observations separate immediately after the firmware configures ASTCR.
The [prefix comparison](DEVELOPMENT_LOG.md#startup-instruction-prefix-and-first-timing-split--2026-11-22)
narrows the next controlled experiment to the external bus wait profile.

The current comparison covers the same three TSTR writes and first IRQ vector
40 on the pinned MAME and project profiles. Their first recorded TSTR
timestamps and first entry CCR differ. See the
[paired observations](DEVELOPMENT_LOG.md#mame-and-project-boot-irq-comparison--2026-11-22)
for the limits and the next pre-TSTR/IRQ-continuation comparison.

Earlier planning snapshot:

The boot-probe IRQ observer candidate records the first accepted IRQ in the
bounded project firmware run. See the [IRQ observation record](DEVELOPMENT_LOG.md#boot-probe-irq-observations--2026-11-22)
for the request and handler details. The matched MAME run remains open.

The planning baseline is [PR #331 on main](https://github.com/RobCZart82/YamAN1x/commit/d025f4231c37b268ea10dd0a7c8ba5b9927eec37).
The exact merge commit passed [ROM-free CI on Linux, macOS and Windows](https://github.com/RobCZart82/YamAN1x/actions/runs/45026812706)
and [initial-decode MSan](https://github.com/RobCZart82/YamAN1x/actions/runs/45026812719).

- The [active ITU profile](an1x-active-itu-contract.md) connects its supported
  internal timers to machine scheduling and CPU interrupt delivery. The
  [TSTR recheck](DEVELOPMENT_LOG.md#tstr-continuation-recheck--2026-11-22)
  reproduced three writes to `0xFFFF60` and the corresponding CPU continuations.
  Interrupt delivery and acceptance in that firmware run remain unobserved.
- The [SCI0 probes](DEVELOPMENT_LOG.md#late-sci0-receive-probe-and-mame-comparison--2026-11-22)
  observed receive-line activity, and the [SCI1 probe](DEVELOPMENT_LOG.md#sci1-status-read-and-write-pairs--2026-11-22)
  observed transmit acknowledgements. Firmware consumption of a MIDI Note On
  and Note Off at SCI0 remains open.
- The existing DSP experiments expose register observations and timed stepping
  in separate profiles. Firmware-driven PCM, a shared offline and real-time
  engine, a VST3 build and REAPER playback still need their own evidence.

The next development step is a paired boot comparison on the project machine
and on the pinned original MAME source
`706dbb73281320c54d7c2f16262c1c3786f2be01`. Observe interrupt requests and CPU
acceptance around the TSTR boundary, then follow ADC and SCI initialization.
Use the first reproducible difference to choose a focused fix, or document the
specific missing input if both runs stop at the same condition. See the
[active first-sound plan](FIRST_REAPER_SOUND_PLAN.md#active-development-plan)
and [roadmap](ROADMAP.md#path-to-the-first-reaper-sound).

All entries below are historical, including those headed “Current” or
“Next.” See the [development log](DEVELOPMENT_LOG.md) and
[structured ledger](development-ledger.json) for measurements and merge records.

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

## Current verified main — PR #314 — 2026-11-20

PR [#314](https://github.com/RobCZart82/YamAN1x/pull/314) was squash-merged at
`2026-11-20T16:18:16Z`, from exact PR head
`259575202cec7bec5452e7f17a756578c205fc69` to main
`ede7a1bc56a3502ad47b3e76127d0e1f83e3f870`. All five PR-head checks passed: ROM-free Ubuntu, macOS and Windows
(run `44199714607`; jobs `134450359393`, `134450359355`, `134450358989`),
initial-decode MSan (run `44199714385`, job `134450358364`) and MAME research
(run `44199714367`, job `134450358493`).

On exact merge commit `ede7a1bc56a3502ad47b3e76127d0e1f83e3f870`, all five checks also passed: ROM-free Ubuntu,
macOS and Windows (run `44772033660`; jobs `136411908454`, `136411908397`,
`136411907847`), initial-decode MSan (run `44772033696`, job
`136411907679`) and MAME research (run `44772033600`, job
`136411908644`). The Ubuntu ROM-free job's extended UBSan and ASan steps
passed. No required check remains pending or failed.

No Codex review summary/comment, GitHub review submission, inline review comment
or review thread was present. Active ruleset `25910947` requires the three
platform checks and resolved review threads, with zero approvals required. No
quota failure was reported and no merge bypass was used.

PR #314 adds an opt-in, fixed-capacity SCI output-level observer to the bounded
firmware probe. It records at most 4,096 transitions with channel, first level,
cycle/order and overflow count; repeated same-level callbacks are suppressed.
This is line-level evidence only, not MIDI decoding or physical UART validation.
The PR-head local CTest suite passed 140/140; repository audit and license
coverage passed. No fresh firmware run was performed for this candidate, and no
ROM was modified or uploaded.

Next: use the observer in a fresh, read-only local firmware probe on exact main
with the unchanged external image and an explicit project profile. Preserve
bounded traces and slice-size/observer-on-off checks; do not treat line levels
as decoded MIDI or as boot, hardware, DSP, audio or REAPER acceptance.

## Fresh synthetic ADC-scan firmware diagnostic — 2026-11-17

Four read-only runs used exact main source
`51159e9aff95ae0a1f9d125998be3700f9e8ef7a`, probe binary SHA-256
`2938008f192d91eea014d2aba0933c87fc4840a6043f8542e6eed6f04fddd2fc`, and
the unchanged external AN1x 1.04 image (SHA-256
`4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe`).
They used `swap16`, the explicit
`lcd-meg-vop3-idle-panel-experiment-16mhz` project profile, the opt-in TSTR
observer, 600,000,000 requested cycles and a 100,000,000 callback limit. Each
of two explicit synthetic eight-channel constant scans (all 0, then all 1023)
was run with 1,000,000-cycle and 4,096-cycle slices. The four JSON reports are
outside the repository under `/private/tmp/yaman1x-pr313-probes/`; their
SHA-256 values are respectively `d63e69664372f17cce95c204119a163767a78b5ea2e62c0a133dff896d6a9c8b`
(0 / 1,000,000), `c7d730912c4f94d8321e0c49087416f16bca31c098176c1c775ae01d5a69a812`
(0 / 4,096), `7ad2aebe8c201ece4b6e91510c8761d05364b5286957bfe799e41201636b695c`
(1023 / 1,000,000) and `02fa28532909535e22c5b7453e621d23d11a55edda6177797fde1a14fecabaff`
(1023 / 4,096).

All reports reached the cycle limit without CPU failure or a reported fault,
and retained the same three successful one-byte TSTR writes with no dropped
events: `0xFF` at cycle 11,925,102 (raw CCR `0x29`), `0xFB` at 92,381,419
(`0x25`) and `0xFF` at 92,384,136 (`0x00`). The observer trace and all
other report fields were invariant between slice sizes within each input
profile; only `completed_slice_callbacks` changed with batching. The per-channel scan sample counts for the zero profile were
`[339077,336933,334600,332833,159762,158697,157565,156655]`; for 1023 they
were `[339199,337046,334672,332892,159723,158628,157459,156568]`. The first
sample cycles were `[95707121,95707387,95707643,95707899,127793965,127794231,127794487,127794743]`
and `[95707121,95707387,95707643,95707899,127794154,127794420,127794676,127794932]`,
respectively.

The project reported zero clock edges, zero VOP3 sample passes, and left
`audio_accepted:false` and `firmware_boot_accepted:false`. These explicit
synthetic scan profiles provide bounded project-profile evidence that this
execution proceeds beyond the earlier FFFF60 path to the requested cycle limit.
They do not validate ADC hardware semantics, timer/IRQ causality, physical
hardware equivalence, complete boot, MIDI, DSP, audio or REAPER acceptance.
The ROM remained unchanged and outside Git. This is a partial profile, not full
hardware acceptance.

## PR #308 — bounded FFFF60 TSTR trace — merged

A fixed-capacity, opt-in observer records only successful byte writes to
`0xFFFF60`; it retains address, width, value, bus cycle, raw CCR, pre-dispatch
PC/PPC/state and the first completed dispatch continuation. Synthetic tests
check exact values, addresses, raw flags, cycles, continuation, slice-size
invariance, unchanged outputs with the observer disabled/enabled, and the
64-event limit/overflow counter. The pinned-source cross-check uses MAME
`706dbb73281320c54d7c2f16262c1c3786f2be01`: the selected upstream
`h83002.cpp` and `h8_timer16.cpp` file hashes and `h8_timer16_device::tstr_w`
method hash remain recorded in `research/h83002-active-itu-contract.json`.
The upstream map assigns TSTR at the H8 address-space base plus `0xFF60`; the
writer stores the byte and forwards each bit to its timer channel's
`set_enable`. This verifies the reference map/writer contract, not project
IRQ causality or timer equivalence.

Two fresh runs used the unchanged external AN1x 1.04 ROM, explicit
`lcd-meg-vop3-idle-panel-experiment-16mhz`, no ADC input, 600,000,000 requested
cycles, 1,000,000-cycle slices and the observer. Both stopped at cycle
`95,706,795` / PC `0x1B64` on the existing unsupported `0x23` byte write to
`0xFFFFE8`, with no TX or clock edges. The three observed TSTR writes were
identical in both runs and their JSON trace SHA-256 was
`005288d52f2ffa89b8b94428150e4191973e259db7e5021f579c74c46ae73c35`:
`0xFF` at cycle `11,925,102` (raw CCR `0x29`), `0xFB` at `92,381,419`
(raw CCR `0x25`), and `0xFF` at `92,384,136` (raw CCR `0x00`). All were
one-byte writes to `0xFFFF60`, with a recorded following CPU dispatch and no
dropped events. Raw CCR values are left uninterpreted. ROM SHA-256 before and
after was `4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe`.
The CPU still stopped at the later unsupported ADC/IRQ boundary; this is not a
successful full boot, timer/IRQ validation, hardware-equivalence, MIDI, DSP,
audio or REAPER acceptance.

Merge verification: this exact main is `5d64c1e5717490b935f4c65d716f5421fee5031c`. PR-head ROM-free CI
run `43945292893`, initial-decode MSan run `43945292933` and MAME research
run `43945292892` all passed. The exact-main platform checks passed in
`43952611646` (attempt 2), MSan in `43952611673`, and MAME research in
`43952611677` (attempt 2); Ubuntu's extended ASan/UBSan steps passed. The
first main attempt's macOS and MAME jobs were canceled with no runner assigned
and no steps; both completed successfully on attempt 2.

Codex reviewed the exact PR head without findings (summary `6927307633`,
receipt `6927714031`). The older P2 finding on superseded head
`265ed418faf9c088eb4f17fa08539cba922382f7` was addressed; its thread is
resolved and outdated. GitHub records two review submissions, two inline
comments and one resolved/outdated thread. Ruleset `25910947` was satisfied:
three required platform checks, zero approvals and resolved threads; no quota
error or merge bypass.

## Latest code baseline — PR #304 — 2026-11-15

PR [#304](https://github.com/RobCZart82/YamAN1x/pull/304) merged by squash
at `2026-11-15T18:34:07Z`, from exact head
`6e9380a6c01f2c645da7705942552fa96330f2a4` to main
`217e8e1af87276ff52d6e7008d70303d3f624440`. Exact PR-head Linux, macOS
and Windows checks passed in ROM-free CI run `43743313289`; initial-decode
MSan passed in `43743313286`. Exact-main Linux, macOS and Windows checks
passed in run `43747490185`; initial-decode MSan passed in
`43747490162`. The main Ubuntu extended UBSan/ASan steps passed.

Codex's exact-head review completed without findings on
`6e9380a6c01f2c645da7705942552fa96330f2a4` (summary comment `6898697415`;
manual review receipt `6898711208`). GitHub review submissions, inline
review comments and review threads were zero. Active ruleset `25910947`
requires three platform status checks, zero approvals and resolved review
threads; no quota error was reported and no merge bypass was used. PR #304
adds a bounded read-only cross-check over existing trace records; it does not
establish data meaning, causality, hardware agreement, boot, MIDI, DSP, audio
or REAPER acceptance.

## PKS caller-input instruction windows — merged in PR #301 — 2026-11-15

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
complete rerun passed. PR [#301](https://github.com/RobCZart82/YamAN1x/pull/301) merged by squash
from exact head `c3f715ecaf8be26d0dd798e6de9bb1906c3d52d0` to main
`7ce948d8c4fb7ee12cbfba5769047fd1e1a09aa2`. Its final PR-head platform,
MSan and MAME checks passed in runs `43713392460`, `43713392310` and
`43713392395`. Exact-main checks passed in runs `43716702337`,
`43716702419` and `43716702349`; the Ubuntu extended UBSan/ASan steps
passed. Codex's final exact-head review found no issues (summary
`6893288095`, manual receipt `6894257644`). GitHub review submissions,
inline comments and review threads were zero. Ruleset `25910947` required
three platform checks, zero approvals and resolved threads; no quota error or
bypass was involved. The instrumentation remains bounded research evidence:
it does not establish causality, semantics, hardware agreement, boot, MIDI,
DSP, audio or REAPER acceptance.

## PKS input-word prior-write cross-check — merged in PR #304 — 2026-11-15

The merged audit checks each observed caller read against the latest earlier
captured operand-context write to the same aligned word that covers the selected
byte lane. It compares the byte value and event ordering. A full-word write or
a write to the selected byte lane can qualify; an opposite-lane write cannot.
When the bounded capture contains no qualifying prior write, the result says
`no preceding write observed`; it does not claim that no write exists outside
the capture. Synthetic checks cover high and low byte selection, full-word
writes, mismatched values, wrong addresses, opposite lanes and later writes.

This increment reuses existing read-only trace records and adds no observer or
MAME patch. Focused instruction-audit tests pass 11/11 normally and under
Python `-O`; the complete Python suite passes 143/143 and repository audit
passes (701 files, 201 upstream identities). No new MAME build or run was made
for this increment. The pinned source remains
`706dbb73281320c54d7c2f16262c1c3786f2be01`; ROM remains unchanged and
outside Git. This bounded cross-check does not establish data meaning,
causality, hardware agreement, boot, MIDI, DSP, audio or REAPER acceptance.
## Wider PKS caller-read pre-roll — merged in PR #306 — 2026-11-15

A fresh read-only capture on the pinned MAME source now retains 65,536 H8
instruction snapshots before and 2,048 after each of the four observed caller
reads. Two nine-second runs used the same instrumented executable
(`8e87662234394eb9e8ebb69b870412e8e9be4e4e169a7512a34132ae305becc2`) and
external AN1x 1.04 image. Each produced 270,336 instruction snapshots, four
complete windows, no drops and 328,749 trace lines. The raw trace SHA-256 was
`482566f32ac2509db8dc0e06cef63fd77d71dcb8e4710730cfd16ba0ff5b9645` in both
runs; the independent canonical instruction-event digest was
`56087248c4027da217d9dc84f7db9f83f7fc5451a35a453e67022c7c79e82c70`. The
26 non-trace manifest fields also matched. The exact source remains pinned at
`706dbb73281320c54d7c2f16262c1c3786f2be01`.

The wider window includes the previously observed selected-lane writes before
both caller reads. At `2349EA`, byte `40` (`4000/FF00`, raw CCR `84`) follows a
matching captured write 36,875 ns earlier. At `237204`, byte `00`
(`FF00/00FF`, raw CCR `80`) follows a matching write 7,340,375 ns earlier.
For both, the CPU snapshot at the write PC/time agrees with the independent
operand-context CCR and ER0–ER7 record; the raw flags remain uninterpreted.
These are bounded MAME observations, not proof of data meaning, causal
semantics, hardware agreement, boot, MIDI, DSP, audio or REAPER acceptance.
The ROM SHA-256 remained
`4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe`; the image
remains unchanged and outside Git.


Local validation: the pinned-source preparation applied 14 patches, verified
13 prepared files and all helper headers; the full macOS MAME target built.
The full Release build and CTest run passed 139/139; Python passed 146/146,
the focused optimized audit 14/14, repository audit 701/201, source/notice
coverage 232/5, and `git diff --check` passed. No ROM file was modified or
added to Git.

## Earlier bounded firmware observation — 2026-11-15

The project-owned read-only boot probe was run against the unchanged main source
and an unchanged external AN1x 1.04 image. A no-input run requested 600,000,000
cycles, a 1,000,000-cycle slice and a 125,000,000-callback ceiling, but stopped
at peripheral cycle `95,706,795`, post-fetch PC `0x1B64`, on an unsupported
one-byte write of `0x23` to `0xFFFFE8` (`Unsupported ADC conversion or IRQ
enable`). It reported `cpu_failed:true`, no TX or clock edges, and
`audio_accepted:false` / `firmware_boot_accepted:false`.

Four fresh runs with an explicit constant eight-channel scan input (all zero or
all 1023) and 4,096- or 1,000,000-cycle slices each reached the requested
600,000,000-cycle horizon without CPU failure or access fault. AN0–AN3 first
scan deadlines were `[95707121,95707387,95707643,95707899]` for both input
profiles and both slice sizes. AN4–AN7 deadlines were
`[127793965,127794231,127794487,127794743]` at input zero and
`[127794154,127794420,127794676,127794932]` at input 1023; each profile was
repeatable across slice sizes. VOP3 sample passes remained `[0,0]` in all four
runs. Callback totals varied with slice size, as expected for this accounting.
No run set `audio_accepted` or `firmware_boot_accepted` true.

The ROM SHA-256 before and after remained
`4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe`; the image
stayed unchanged and outside Git. The diagnostic executable SHA-256 was
`b75b711ed425d08efa9cc837fbe9315efbeb98dbee3f928b1b09edac2f9de2ca`. The
pinned MAME source remains `706dbb73281320c54d7c2f16262c1c3786f2be01`; no new
MAME build or run was made. These are bounded results under synthetic input
profiles only, not hardware agreement, complete boot, MIDI, DSP, audio or
REAPER acceptance.

## PKS caller-input timing windows — earlier local baseline, widened in #306 — 2026-11-14

A bounded read-only observer now records the statically identified aligned
word `2349EA` in addition to the previously observed bases. Two fresh
nine-second passive/default-input probes on the pinned MAME source each
captured six `39AC` source-buffer writes. The `2349EA` read at post-fetch PC
`002A08` returned `4000/FF00` (`40` in the selected high byte) and preceded
the first three writes by 12,625, 20,125 and 27,625 ns; their byte values were
`E0 00 20`. The `237204` aligned-word read at post-fetch PC `001FD8` returned
`FF00/00FF` (selected low byte `00`) and preceded the next writes by 10,375,
17,875 and 25,375 ns; their values were `E0 00 00`. CCR snapshots are retained
as raw evidence without interpretation. Both run manifests matched on 26
non-trace fields. These timing windows do not establish causality, data meaning,
hardware agreement, complete boot, MIDI, DSP samples, audio or REAPER
acceptance. The ROM was unchanged and outside Git. The pre-roll candidate that followed
these observations was merged in PR #306; the current next step is the bounded
FFFF60 TSTR observation described above.

## Verified runtime baseline — 2026-11-12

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

The AN3 option remains explicit (`--adc-an3=0..1023`). The merged bus checks
`adc_an3_enabled()` before exposing ADDRD word/high/low result reads. Synthetic
programs cover strict no-input failures, configured result reads, both input
bounds, malformed/duplicate options and split-independent sample timing.
The source inventory is **139 CTest groups and 138 Python cases**.

The 2026-11-12 audit of this exact main passed a fresh Windows Release build
and 137/137 runnable CTest groups (52.33 s), with the Python wrapper excluded
and checked separately. Python passed 126/127 cases; the symlink case errored
with Windows WinError 1314 (privilege unavailable). All 14 source-context tests
also passed under Python -O. Source and notice audits passed (688 files,
201 upstream identities; 231 covered files/five licence texts). Local
sanitizers and new firmware/hardware/MIDI/audio/REAPER checks were not run.
The following firmware observations were recorded during #274 development,
not repeated in this documentation correction.

The fresh read-only AN1x 1.04 run used the explicit idle-panel profile, swap16
view, 100,000,000-cycle limit and 20,000,000-callback limit. Constant inputs 0
and 1023, each run with 4,096- and 1,000,000-cycle slices, each produced one
sample at cycle `95,706,795` and stopped at the same later byte write to
`FFFFE8`, width 1, post-fetch PC `1B84`, peripheral cycle `95,707,121`, with
`Unsupported ADC control mode`. The non-slice metrics matched across all four
runs: VOP3 writes `[12208,1167]`, reads `[449,1]`, GPIO writes `12945`, MEG
controls `5`, source-status reads `1`, and no DSP sample passes. Thus the chosen
value was delivered to the converter and execution continued through its
266-cycle deadline; this diagnostic does not show that the input changes a
firmware-visible result. The preceding no-input run stopped at `FFFFE8`, PC
`1B64`, cycle `95,706,795`; a level-only profile stopped at panel read
`680000`, PC `EA98`, cycle `92,381,680`. This increment does not accept full
boot, hardware, MIDI, audio or REAPER behavior. The ROM SHA-256 remains
`4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe`; it is
unchanged and outside the repository. No new MAME build or run was made; the
locked reference remains `706dbb73281320c54d7c2f16262c1c3786f2be01`.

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

PR #286 raises the explicit boot probe's finite ceilings to 600,000,000
cycles and 125,000,000 callbacks; the slice ceiling remains 1,000,000. Four
fresh read-only AN1x 1.04 runs (AN3=0/1023 by 4,096/1,000,000-cycle slices)
all reached the cycle limit with no access fault. The first AN3 conversion was
at cycle `95,706,795`; AN0–AN3 scanning began at `95,707,121` with subsequent
first deadlines `[95707387,95707643,95707899]`, and AN4–AN7 began at
`127,793,965` with subsequent deadlines `[127794231,127794487,127794743]`.
These deadlines matched across all four runs. Final PC was `62010` for AN3=0
and `1896` for AN3=1023. Callback totals ranged from `94,217,090` to
`94,511,131` and varied by slice size. Each run reported VOP3 sample passes
`[0,0]`, `audio_accepted:false`, and `firmware_boot_accepted:false`. The probe
remains bounded and fail-stop. This does not establish physical control
agreement, complete boot, MIDI, audio or REAPER acceptance. ROM SHA-256
`4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe` is
unchanged and outside Git; the pinned MAME source remains
`706dbb73281320c54d7c2f16262c1c3786f2be01`, with no new build/run.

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

## PKS source-writer register cross-check — candidate — 2026-11-11

This candidate adds an independent check of the saved source-writer R1L
snapshot against the byte lane written at CPU-reported post-fetch PC `0039AC`.
All six matching writes in the existing bounded nine-second passive trace pass.
The trace SHA-256 is
`58d4c5008a95d85989eb8a66b8fbd3d400538564f9353bc6481aacd4439ac079`; the MAME
source remains pinned at `706dbb73281320c54d7c2f16262c1c3786f2be01`.

Validation: source-context tests 14/14 normally and under Python `-O`; full
Python suite 127/127; the existing MAME trace passes the updated independent
audit. No C++ or CMake source changed, and no new MAME run was made. The ROM
remains unchanged and outside the repository. This is only a captured
register-to-bus value check: it does not establish instruction-start PC,
upstream arithmetic, PKS meaning, hardware agreement, full boot, MIDI or audio.
Remote checks and exact-head review remain the PR gates.

PR [#272](https://github.com/RobCZart82/YamAN1x/pull/272) merged from exact
head `69a38a8a9d255afb967e9be55589c4ac2e1310f2` as current main
`d37a305779b1c2ea53e014ac2eaefd3c67c9b63b` on 2026-11-11T17:53:47Z UTC.
All four PR-head and all four merge-commit checks passed. MAME was path-filtered.
No review, thread, comment, automated-review result or quota error was recorded;
ruleset `25910947` required zero approvals and resolved threads, with no bypass.
The ROM was unchanged and outside the repository.

## PKS source-byte CPU context — merged in #267 — 2026-11-10

PR [#267](https://github.com/RobCZart82/YamAN1x/pull/267) merged by squash as
`dae0d64db4d463d119ee7be1c452c90a8487513d` from verified PR head
`411524cd9797db6e0aa7b9f3d0b14340eb50b52c`, based on
`b04ff5e8ed1d8537c51b8a9ad0d03cf11494d36a`. The bounded, read-only MAME
observer, independent parser/auditor, tests and evidence are now on main.

Two nine-second passive/default-input runs produced identical 43-event source
context traces (SHA-256
`012b91ce66f3b3fdef937ef374f405d6004a53fc7703059d1e75c3bcecbe2d76`) with
no drops. The prior 1,928-line PKS context trace also matched. Six observed
source-read/payload-write pairs matched byte value, destination, R0L/ER4 and
250 ns of MAME virtual time. CCR is recorded without assigning flag meaning.
The local AN1x 1.04 ROM SHA-256 remains
`4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe`;
it was not modified or added to the repository.

All five checks passed on the exact PR head: Linux, macOS, Windows, initial-decode
MSan and MAME research (check-run IDs `129967758579`, `129967758860`,
`129967758798`, `129967758081`, `129967758518`). Codex review completed
without findings on that exact head (comment `6772060805`). GitHub recorded
zero review objects and zero review threads; no quota issue was reported. The
active ruleset requires zero approvals and resolved threads. All five checks
also passed on the merge commit (IDs `129989103239`, `129989103935`,
`129989103739`, `129989105616`, `129989104714`). Squash merge used the
verified head without bypass.

This evidence is limited to one passive profile and does not establish PKS or
ADC semantics, hardware agreement, complete boot, MIDI acceptance or audio.
Next: trace the preceding writes and instruction context around the bounded
source/payload observations, retaining independent address/value/flag/time and
continuation checks. Do not infer a protocol or add HLE replies from observation
alone. Full reset, firmware/MIDI, DSP fidelity, audio, VST3/AU and REAPER
acceptance remain open. M0 is partial; M1 is prepared but unaccepted.

## Audit corrections and next work — 2026-11-10

Recorded preparation baseline: [#265](https://github.com/RobCZart82/YamAN1x/pull/265),
`5421585951258f430ea13fd40207bdabd23ed654` (documentation reconciliation),
following the #264 read-only PKS-context research code. That baseline had
137 CTest groups/109 Python cases. This source tree adds four Python regressions:
**137 CTest groups/113 Python cases**. Exact merge/remote-check status of this
correction is tracked on [PR #266](https://github.com/RobCZart82/YamAN1x/pull/266); no self-referential merge SHA is predicted.

The corrections reject stale standalone ADC scan restarts without mutation,
validate complete successful PKS probe manifests before comparison, and reconcile
the development records and twelve-patch source inventory. ADC guard tests also
run in the Linux ASan/UBSan group. Release build and 136/136 locally runnable CTest groups pass (51.54s). Python:
112/113 pass; one established Windows symlink privilege case is blocked. All ten
PKS audit tests also pass under Python -O. Source/notice/link/ledger checks pass.
Local sanitizers were not run; this change adds the ADC target to Linux sanitizer CI.
Own remote checks and merge status are recorded on the correction PR.
No firmware/hardware/MIDI/audio acceptance is added by these synthetic checks.

Active internal-clock ITU scheduler/MMIO/CPU IRQ delivery was completed in
#215–222; bounded ADC conversion/scan/restart integration followed in #229–242.
These are supported source profiles, not complete peripheral/hardware coverage.
Next research step: follow the preceding writes/instruction context of the PKS
operand RAM snapshots from #264, with independent address/value/flag/time checks.
Do not infer the PKS protocol or introduce HLE replies from observations alone.
Full reset, firmware boot/MIDI, DSP clock/table/EG fidelity, audio, VST3/AU and
REAPER acceptance remain open. M0 is partial; M1 is prepared but unaccepted.
Older dated candidate/pending entries preserve their preparation-time observations;
they do not override this summary.

## PKS operand CPU context — merged in #264

A bounded, read-only MAME observer now captures the post-fetch PC, virtual time, CCR and ER0–ER7 when firmware reads/writes the three previously observed aligned RAM word bases `237202`, `237204` and `2349E8`. The observer has a 4,096-event cap, reports overflow, filters all other addresses and does not change bus values. It was built against the pinned MAME source `706dbb73281320c54d7c2f16262c1c3786f2be01`; instrumented binary SHA-256 `0a7115cb99760c3644affe2a8f22a4491a180a824ab21b1d2b18d700174c1768`. The matching uninstrumented build hash is `6269f609a41a7e9e7202d2be9d3edc03f8744b48219fac0c9ebdfe1fea0746ff`.

Two nine-second passive/default-input runs produced byte-identical context traces (1,928 events; SHA-256 `8acf5f8c23ce9a912be8fa0a25323be342ab3f37084d3fbed012a18b5133172e` each). Per run, `2349E8` had 480 reads/483 writes, `237202` had 478 reads/4 writes, and `237204` had 478 reads/5 writes. All events fit within the cap without drops. The baseline and instrumented `run.json` matched on all 26 non-trace fields; only command path, binary hash and trace-line count were excluded. ROM identity remained AN1x 1.04 SHA-256 `4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe`; no ROM contents were changed or added to the repository.

This is limited repeatability evidence for one nine-second passive profile. The callback PC remains the CPU-reported post-fetch PC, not an instruction-start PC. The run does not establish operand meaning, ADC arithmetic, PKS behavior, complete boot, MIDI acceptance, hardware agreement or sound. VOP3 samples remained zero. Next: use these bounded snapshots to follow the preceding value writes and their instruction context, retaining independent value/address/flag/timing and continuation checks.

## Main #264 — current, verified baseline

PR [#264](https://github.com/RobCZart82/yaman1x/pull/264) merged by squash at `a2f52d020ebc6d70e7ade57d9b78a920a9e2af4c` on 2026-11-09T17:35:18Z from verified head `1092df38cb5278e3db50ef29ac6c99fa621c85ce`. PR-head checks passed (ROM-free CI `42652447163`, MSan `42652447223`, MAME research `42652447044`); merge-commit checks passed (ROM-free CI `42666087454`, MSan `42666087385`, MAME research `42666087403`). Codex review summary completed without findings on the exact head; no GitHub review objects or threads were present, and no quota issue was reported. The active ruleset required zero approvals and resolved review threads. Two macOS hosted-runner acquisition attempts failed with explicit hosted-capacity annotations; after each workflow completed, only the failed job was retried, and the third attempt passed. Squash merge used the verified head without bypass.

## PKS control and ramp RAM reads — merged in #262, 2026-11-09

A local MAME binary with read-only taps was built using the explicit macOS OSD target (`OSD=mac`); SDL3 was not required. Two identical nine-second passive/default-input runs at the locked source commit `706dbb73281320c54d7c2f16262c1c3786f2be01` produced byte-identical traces, each 65,370 lines. The unchanged AN1x 1.04 ROM SHA-256 was `4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe`; the diagnostic binary SHA-256 was `bd762ab222095721ea0843e7a765b8c844bcf47cc13bc182fcaffcf7d050aa88`.

The taps observed 956 reads across aligned word bases `237202` and `237204` (478 each), nine writes across those bases, and 480 reads plus 483 writes at `2349E8`. Reads at `2349E8` returned zero in this profile. At base `237204`, the low-byte read lane (`mask=00ff`) is consistent with the static disassembly `mov.b @h'237205,r2l` at `001fd2`, with the callback reporting `pc=001fd8`. Callback PC is the H8 CPU's reported post-fetch PC, not an instruction-start address. These are RAM address/lane observations only; they do not establish what the bytes mean or whether they are ADC/PKS inputs.

Both run metadata objects matched. The profile used passive DSP, no DMS board, no MIDI input and no DSP sample execution. VOP3 samples stayed at zero and complete boot remained false. The tap callbacks log address/data/mask/PC and do not modify read data. This is limited evidence from one profile and horizon; no alternate-input or hardware comparison was run. It does not establish ADC arithmetic, PKS behavior, hardware agreement or audio. Next: capture bounded CPU context or instruction-fetch history around these operand accesses and their preceding writes to follow value provenance.

PR [#262](https://github.com/RobCZart82/yaman1x/pull/262) merged at `1cdeb8f7aa629aa969beae9cce55c9292502522a` from head `53c91d5855aded332c4bd457acd766e143eb800f` on 2026-11-09T06:17:57Z. All four PR-head checks passed (ROM-free CI `42520377872`, initial-decode MSan `42520377977`); all four required main checks passed on the merge commit (ROM-free CI `42572182568`, MSan `42572182585`). The active ruleset required zero approvals and resolved review threads. No reviews, comments or threads were recorded; no automatic-review outcome or quota evidence is claimed. Squash merge used the verified head without bypass.

## PKS writer caller sites — merged in #261, 2026-11-08

PR [#261](https://github.com/RobCZart82/yaman1x/pull/261) merged at `9c89f291a630c86b959c3e173cfabbae1b54164d` from head `f3ce99d10fe34f33e668cfad3c2a62d3c03cba84`. Its four PR-head checks passed (ROM-free CI run `42512461512`, initial-decode MSan run `42512461563`); all four required checks passed on the merge commit (ROM-free CI `42515701366`, MSan `42515701585`). The active repository ruleset required zero approvals and resolved review threads. No review, comment or thread was recorded; no automatic-review result or quota evidence is claimed. The merge used squash without bypass.

## PKS direct RAM source — merged in #260, 2026-11-08

The immediate RAM source for six observed bytes at `22D9EF` is `234ACC+ER0`,
copied through R0L; the source buffer was written from R1L by the routine at
last fetch `0039A4`. This is a passive/default-input observation, not an ADC
or PKS interpretation. See [bounded source path observations](pks-payload-path.md).

## PKS caller source chain — merged in #259, 2026-11-08

Twelve read-only probes connected earlier caller reads to writes and verified
the writer register context. See [combined source-chain observations](pks-payload-path.md).
The ADC calculation remains unproven. Boot, MIDI and audio remain unaccepted.

## Earlier PKS entry predecessor — merged in #258, 2026-11-08

Eight read-only probes identified an earlier path carrying the same source
byte at fourteen paired observations. Baseline JSON stayed identical;
same-input logs matched across slices. See [predecessor observations](pks-payload-path.md).
No ADC-data source was established in this bounded window. Next: follow
the value before that path. Boot, MIDI and audio remain unaccepted.

## PKS source operand identified — merged in #257, 2026-11-08

Four read-only probes verified the R1L-to-R4L byte transfer and found the
same values already present at the earlier entry boundary. Baseline JSON
remained identical and same-input logs matched across slices. See
[source operand observations](pks-payload-path.md). Next: trace the callers
that provide R1L. ADC arithmetic, boot, MIDI and audio remain unaccepted.

## PKS value-setting interval — merged in #256, 2026-11-08

Four read-only probes narrowed the observed register-value change before
source-byte writes. All baseline JSON bytes remained identical and
same-input logs matched across slices. See [transition observations](pks-payload-path.md).
The source operand and ADC arithmetic remain open. Next: trace that operand
back to ADC intermediates. Boot, MIDI and audio remain unaccepted.

## PKS source-write register context — merged in #255, 2026-11-08

Eight read-only probes identified the destination and byte value in CPU
snapshots at the source writes. All previous JSON bytes remained identical;
same-input logs matched across slices. See [register observations](pks-payload-path.md).
The ADC-to-payload arithmetic is still open. Next: trace the register value
into this write context. Boot, MIDI and audio remain unaccepted.

## Earlier PKS staging source — merged in #254, 2026-11-08

Eight read-only probes identified an earlier mutable source region feeding
the staging bytes. Baseline JSON remained identical and same-input logs
matched across slices. See [source observations](pks-payload-path.md).
The observed copy path still does not prove the ADC-to-payload calculation.
Next: follow its input reads and callers. Boot, MIDI and audio remain open.

## PKS staging data path — merged in #253, 2026-11-08

Eight read-only probes linked observed staging-byte writes and producer
reads to the previously verified transmit-buffer path. All baseline JSON
bytes stayed unchanged and same-input logs matched across slices. See
[staging observations](pks-payload-path.md).
The ADC-to-staging calculation is still open; no protocol or audio
acceptance is implied. Next: trace data inputs to the staging-write path.

## Distinct PKS enqueue paths — merged in #252, 2026-11-08

Four read-only probes reproduced distinct predecessor fetches for the D0
and E0 bytes before the common buffer writer. Baseline JSON remained
identical and same-input logs matched across slices. See
[bounded payload path observations](pks-payload-path.md) for addresses,
method and limits. Next: connect producer input reads to ADC intermediates.
Full boot, MIDI and audio remain unaccepted.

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

## Slow ADC scan on the AN1x bus — merged in #235, 2026-11-06

An explicit scan callback supplies each AN0–AN3 sample at the machine
deadline. The 0x33 profile exposes aligned ADDR words and byte lanes,
preserves the prior AN3 result until its first scan commit, and updates
ADF at each completed sweep. Reset cancels pending scan events.

The bus test covers 1,035 time partitions with independent sample values,
lane expectations and exact deadlines. The pinned H8_ADC_3337 model below
defines the timing. A fresh firmware probe with explicit scan inputs is
the next step. Board calibration, boot and audio acceptance remain open.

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
Candidate CI and automated review are pending.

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

## Current verified status — 2026-11-05

Latest verified merged fix: [#213](https://github.com/RobCZart82/yaman1x/pull/213),
`d60e6eb9907d0a9c89938e1677d68e54b319da74`, merged 2026-11-05T09:09:33Z (10:09:33 Europe/Budapest).
Tested PR head: `a421a261a6647e759dac7d5132567d82f2de32fc`.
The suite defines **131 CTest groups and 103 Python cases**.
[Linux/macOS/Windows and Linux sanitizers PASS](https://github.com/RobCZart82/yaman1x/actions/runs/41996686134),
[MSan PASS](https://github.com/RobCZart82/yaman1x/actions/runs/41996686447),
[MAME research PASS](https://github.com/RobCZart82/yaman1x/actions/runs/41996686368).
These results belong to #213's final PR head. Automated review completed without
findings on source commit `95b7edb0feaa97be23d1105fe59b6f259596e640`; only PR-link
documentation changed afterwards (three files). No final-head review is claimed. The actual macOS runner is15; the required check retains its old name.

Bounded shared SYSCR modes, absolute machine time, supported subset reset,
LCD/MEG/native register-only VOP3 research adapters, and standalone ITU counter,
flags, deadlines and exact-time vector dispatch are implemented. The full
hardware RESET line and boot remain unaccepted. Next: selected active ITU
scheduler/MMIO integration and actual CPU IRQ delivery, then fresh local
firmware diagnostics at the documented FFFF60 timer-start boundary.
PKS/MIDI, DSP clock/table/EG fidelity, audio rendering, VST3/AU and REAPER
acceptance remain open. M0 is partial; M1 is prepared but unaccepted.

Merged fix: complete external research-sink cold reset through LCD
or MEG base references, with safe base ownership/destruction. Local regression
reproduced retained MEG/VOP3 state before the fix and passes after it. Own
Release build and 130/130 locally runnable CTest groups PASS (53.85s). Python:
102/103 PASS, one symlink case blocked by Windows privilege (WinError1314).
Source/notice audits and document links PASS. Local sanitizers not run; own
remote platform/UBSan/ASan/UBSan, MSan and MAME checks passed. No active engine
candidate is recorded. This documentation reconciliation changes no runtime code.
Machine subset reset still retains external chips; explicit sink cold reset
must be called with the machine stopped. No Yamaha data is needed.

## Historical preparation and closure records

The following dated candidate/pending statements preserve the original observations.
The current summary above supersedes their former active-task wording.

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

## Pure ITU next-event deadline — candidate,2026-11-04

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

## Internal-clock ITU auto-clear events — candidate,2026-11-04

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

## Free-running ITU counter events — candidate,2026-11-04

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

## Isolated H8H ITU status latch — candidate,2026-11-04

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

## Isolated internal-clock ITU counter — candidate,2026-11-04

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

## Active ITU source contract — candidate,2026-11-04

Three locked original files/19 exact method identities checked through the
private verified archive snapshot. TSTR settles counters before enable changes;
compare flags may change with IRQ disabled;absolute divider/phase time,clear/
wrap boundaries,TGRFFFF u16 comparison and reset-after-children order require
independent tests. No active timer behavior enabled. Next:isolated monotonic
internal-clock counter,then flags/IRQ/deadlines,before MMIO/firmware acceptance.
[Contract and gates](an1x-active-itu-contract.md). Own CI/review pending.

## Firmware level-read experiment — candidate,2026-11-04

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

## Explicit experimental native level readback — candidate,2026-11-04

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

## Reg22 readback contract — candidate,2026-11-04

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

## Native VOP3 firmware-probe profile — candidate,2026-11-03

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

## VOP3 CPU word-bus integration — candidate,2026-11-03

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

## Native VOP3 register backend — candidate,2026-11-03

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

## Current verified status — 2026-11-03

Latest merged change:[#210](https://github.com/RobCZart82/yaman1x/pull/210),
`f37ed085c5f37e09cc84056e91d26eae1946ec3f`.
The merged baseline has **129 CTest groups and 103 Python tests**. All five
PR-head/main checks now passed after hosted macOS capacity recovered.
No automatic review result recorded for210. No open PR at next-step start.
Candidate adds pure next enabled ITU event deadline,test group130.
IRQ dispatch/CPU/MMIO integration remains open;firmware still stopsFFFF60.
[Deadline contract](h8-itu-event-deadline.md).

Merged #158 reconciles the audit documentation. #159–164 pin reset input,child
configuration,queued RESET and scheduler time contracts from the fixed MAME
reference. #165 adds a tested standalone absolute/reset-relative time policy.
Merged #166 connects the absolute clock to research-machine execution and cold
reconstruction,with split-run/input/wire tests and ten ASan/UBSan CI groups.
Merged #167 adds a CPU-only deferred reset request between run calls:
completed bus-cycle debt is retained and repaid before reset vector fetches.
This project-owned policy is not a physical RESET line or machine reset API.

CPU/bus cold reconstruction and component reset tests exist;whole-machine warm
reset and complete firmware boot are **not accepted**. The machine clock stays
monotonic within each cold epoch;CPU debt and queued input remain owned by their
existing components. Hardware reset ordering and assertion/release integration
remain open. Firmware MIDI/PKS acceptance,DSP/table/EG/audio routing,offline
reference sound,realtime rendering,VST3 and REAPER acceptance remain open.
No AN1x audio,VST3,AU or GUI is currently delivered. No project-wide release
license has been selected. ROMs remain local and unchanged.

Merged #168 resets supported bus peripherals without rewinding absolute time or
pending RX. #169 coordinates CPU/bus subset reset at debt-free stopped boundaries,
with separate reset count/relative time and fail-stop reentry handling.
Merged #170 adds boot diagnostics;#171–173 add constrained ABWCR,ASTCR and
programmed WCR/WCER profiles with checked2..6-cycle access costs. Physical
reset/WAIT/pin-mode limitations remain documented. Merged #186 introduced disabled ITU interrupt enables and empty status flags
on five stopped channels;active timer events/IRQs remain unsupported.
The separate source-stub candidate profile reaches VOP3 word write440002 at
cycle10832302. Existing observational/default profiles remain strict on MEG reads.
No physical MEG readiness,complete boot,audio or effects acceptance follows.
Next inspect VOP3 host integration;MEG status needs independent specification/capture.
See [source-stub experiment](meg-source-status-experiment.md).
One PR at a time;candidate validation and CI/review are separate gates.

## Historical status snapshots

The following entries preserve their original dates and candidate counts.
The current summary above supersedes their pending/active wording.

Recorded: 2026-10-31. Product: YamAN1x. Repository: `yaman1x`. First public research snapshot: 2026-10-26.

The repository contains a ROM-free C++/Python development foundation.
No VST3, AU, GUI or AN1x audio output is available yet.

Merged research evidence:[#145](https://github.com/RobCZart82/yaman1x/pull/145),
`e470f406c2d65eccda70e0c6381db1f826b2810b`;five CI jobs PASS on head
`90f8aea04fdddce17de60fe706b690b3b5f62c3b`. No recorded automated review result.
[Pinned method contract](h83002-warm-reset-contract.md):five files/six methods;91 Python tests.
Merged #147 CPU reset tests:89 CTest/91 Python PASS locally,four CI jobs PASS.
Merged #148 GPIO retention tests;four exact-head CI jobs PASS.
Merged #149 SCI reset tests:four CI jobs and exact-head code review PASS.
Merged #150 IRQ reset tests:four CI jobs and exact-head code review PASS.
Merged #151 post-reset TX tests:four CI jobs and exact-head code review PASS.
Merged #152 post-reset RX tests at8b2930234de7b0b512f8ecdb9f04414782f14a53.
All four exact-head CI jobs PASS;automated review failed due to usage limit,not completed.
Merged #153 documentation and original hardware illustration.
Current candidate:framework reset traversal identities and ordering limits;94 Python tests PASS.
Targeted ASan/UBSan PASS;no whole-machine warm reset API added.
#146 documentation merged at41a1c1cea0b777653ede9e470ec5e6e7797b2ff2;all four CI jobs PASS.
Engine implementation baseline remains #143.

Verified engine baseline:[#143](https://github.com/RobCZart82/yaman1x/pull/143),
`301eec75c72028b8f377ee4e099fce0b1df4de5e`;tested head `d2da27c15c8ebf8c083f35bb4a2cef18eba4d8c4`.
88 CTest/87 Python;[platform/UBSan](https://github.com/RobCZart82/yaman1x/actions/runs/41127313949),
[MSan](https://github.com/RobCZart82/yaman1x/actions/runs/41127314006),
[MAME](https://github.com/RobCZart82/yaman1x/actions/runs/41127313987):all five jobs PASS.
Actual macOS runner15;historical required check name macos-14 retained for ruleset compatibility.
No recorded automated review result at inspection;none claimed.
[Cold research lifecycle](an1x-research-lifecycle.md) owns stable CPU/bus epochs,immutable ROM and
explicit NVRAM preserve/clear.401 cut-point restarts match fresh CPU/TX histories;
full256KiB NVRAM retains across8 epochs;invalid replacement preserves old epoch.
Failed/reentrant recovery and epoch-relative copied RX schedules tested;targeted ASan/UBSan PASS.
Not hardware warm reset. Research candidate above verifies method identities only. Next:verify warm-reset
retention/publication matrix and reset ordering/time/input semantics before adding
an in-place reset API;test active SCI,IRQ pins,GPIO latches,RAM and pending events.
Generated CPU bodies unchanged:562 methods,264 selected/0 missing/135 excluded rows.
Complete machine,LCD/DSP/MEG,physical timing,firmware/MIDI/PKS/audio/REAPER remain open.

M0 partial;M1 prepared but unaccepted. One PR at a time.

## Historical component evidence — current state is above

The following dated increments retain their preparation-time counts, open tasks
and pending-CI notes. They are not current blockers; completed later work is
summarized above and in the closure ledger.

### SCI MMIO/IRQ adapter — historical #39 increment

The [H83002 SCI MMIO/IRQ adapter](h83002-sci-mmio-irq.md), PR #39, connects both asynchronous channels to the standalone interrupt controller. Byte/word lane, DMA priority, debugger side effects, reset and isolation tests pass locally; the historical SCI-MMIO increment added one group. CPU scheduling and firmware integration remain open. See the dated entry in the [development plan](FIRST_REAPER_SOUND_PLAN.md).

## Observed and tested

- Standalone H8 digital ports, internal IRQ arbitration and IRQ register/pin
  adapters are tested. SCI now has one shared asynchronous TX/RX owner,
  integer-cycle scheduling, an SSR latch and compatibility facades. Synthetic
  byte/format, error, timing, partitioning and isolation tests pass. SCI MMIO and IRQ routing are implemented as a standalone adapter;
  Synthetic CPU/SCI integration is implemented; the full AN1x machine map/scheduler remains open.
- The fourteen-patch MAME research target has a pinned source identity and a
  separate ROM-free macOS arm64 build/registration CI. This is distinct from
  local Yamaha-firmware execution and from the future embedded H8 port.

- Synthetic DSP serial loopback: interpreter/JIT equality, 4096 input samples.
- Two-chip native register replay agrees with independent Python reconstruction.
- LCD bus wiring and the separate MAME H8 research harness execute the unchanged
  local 1.04 firmware far enough to load both complete VOP3 programs, using an
  explicitly experimental upload-control status contract.
- A service-schematic-derived P92 input enables the DMS panel's detection;
  the firmware itself sets its RAM presence flag.
- The firmware's 0x22 reads are selected-channel signed levels, distinct from
  the VOP3 core's encoded 0x21 completion status. A 64x readback profile is
  experimental; rounding, saturation and physical level mapping are unverified.
- The integer sample clock and actual VOP3 execution agree across different
  call partitions; the synthetic timing probe runs 2400 samples per chip.
- The timed 5-second firmware trace now passes the live bridge audit: all 25,310
  bus events parse, and the loaded DSP state agrees with independent Python
  reconstruction. Each chip produced 28 complete 16-channel EG scans; all
  values were zero, so the separate channel-14 `0xC000` firmware comparison
  still fails under the experimental profile. That timed audit run sent no
  MIDI note and rendered no audio.
- The service manual pin table identifies H8 RXD0 as MIDI IN and RXD1 as
  keyboard data. An opt-in MAME patch wires its MIDI input image to SCI0/RXD0.
  A generated note-on/off MIDI file produced 21 RXD0 line transitions in a
  30-second MAME run with corrected byte-lane taps. SCI0 receive-data register reads remained zero;
  the only observed SCR write was `0x00` (receiver disabled). This confirms the
  serial pin route, not UART byte reception, firmware event handling or sound.

## Material limitations

- Direct, side-effect-suppressed SCI snapshots now independently observe both
  H8 serial devices. Paired 12-second passive and DSP-experiment runs first show
  SCI1 SCR=0x70 at six seconds, with 30 TDR writes and no RDR reads. SCI0 remains
  disabled at all recorded instants. This motivates PKS protocol research;
  a causal link to MIDI startup has not been established. See
  [serial-state observations](sci-state-milestone.md).

- The H8 harness remains register-only by default. A separate, opt-in research
  patch now advances both VOP3 models from MAME simulation time at the core's
  assumed 48 kHz rate before DSP MMIO. It compiled and ran against the local
  firmware for 1 and 5 MAME seconds, advancing both chips 48,799 and 240,799
  samples respectively. The 799-sample excess is MAME's frame-granularity
  overshoot; the AN1x clock remains unverified. This is not a complete boot.
- Upload acknowledgements, their latency and other status bits are experimental.
- Upstream `Vop3::run()` continues towards aim after crossing target, while its
  description says the segment stops at target. The synthetic reproduction
  gives 0x7FBF after 50 ms instead of the target's 0x2000. This is a
  code/description discrepancy; physical hardware behavior remains unverified.
- The library's 48 kHz model is not verification of the AN1x clock. Table-ROM
  index scaling, inter-chip audio, MEG effects and MIDI/PKS handling remain
  incomplete. A 128 KiB AN1x VOP3 mask-ROM image is present in the downloaded
  VOP3 research archive and its shipped-voice tables match the main firmware's
  table copy; this does not establish that both board ROMs match or verify
  address scaling; see [AN1x clock and table-ROM findings](an1x-clock-and-table-rom.md).
  The original PKS ROM is still unavailable in the checked
  sources.

Original downloaded inputs remain external. The vendored VOP3 header has one
reviewed, reversible first-decode initialization fix (#22); provenance records
both its original identity and the exact local edit. Other recorded upstream
files retain their locked contents. The EG target-hold discrepancy is unchanged.
Older reports in this repository are historical observations, not claims that
all device responses or the complete synthesizer are hardware validated.

## Repository validation

The ROM-free CMake/CTest suite also passes in GitHub Actions on Linux x64,
macOS Apple Silicon and Windows x64. These builds do not validate AN1x audio,
hardware timing or DAW/plugin-host behavior.

The merged #57 CMake suite has **39 CTest groups**, including the Python unittest
group, license coverage, provenance and normal/optimized ABI checks. The audit
of the earlier #37 baseline passed all 22 groups and 56 Python cases locally on macOS arm64;
the merged bridge-auditor regression fix adds four Python cases in the same CTest group.
That historical #39 increment contained 60 Python cases; current discovery has 84.
Default checks use no Yamaha data. Two upstream ROM-dependent tests remain
excluded, without substituting successful results for missing fixtures.

Fresh scope and evidence: [repository audit](REPOSITORY_AUDIT_2026-10-28.md).

## Current scheduling increment

The [bounded cycle dispatcher](cycle-dispatcher.md) provides monotonic, resumable event processing with explicit budgets and callback-failure handling. It is now combined with merged SCI integration PR #39. At this increment the historical Python count was 60; current counts are in the summary above. A two-channel SCI event owner is now implemented; CPU integration and hardware-validated tie ordering remain open.

## SCI event-owner increment

The [two-channel SCI cycle timeline](sci-cycle-timeline.md) combines immutable timestamped RX input and both UART clocks with explicit budgets. Whole/partitioned/resumed traces match for 256 dual-channel duplex patterns. Wire-before-clock and SCI0-before-SCI1 tie ordering is a software convention. CPU instruction/bus integration remains open.

## CPU host-boundary preparation

The [H8 host-services report](h8-host-services-boundary.md) records reviewed token references across 30 candidate sources and four verified generated outputs. Two independent regenerations match byte-for-byte. Word-address alignment and execution-budget carry are documented requirements for the future host adapter. This is source evidence, not compiler/linker closure; no new CPU execution is claimed. At #42, the historical suite contained 25 CTest groups and 68 Python cases.

## H8H bus-access increment

The [standalone bus helpers](h8h-bus-access.md) preserve two-cycle pre-access charging, separate instruction/data paths and aligned word access. Local comparison against five original pinned MAME method bodies: 200,000 mixed operations, zero differences. Native tests cover all 65,536 word values and failure/isolation contracts. At #43, the historical suite contained 26 CTest groups and 72 Python cases. No full CPU or Yamaha firmware execution is established.

## H8 execution-budget increment

The [execution budget](h8-execution-budget.md) isolates inter-slice debt and peripheral-deadline arithmetic. Original-method comparison: 200,000 synthetic no-event slices plus 200,000 deadline calculations, zero differences. Native bus/budget tests cover 1,000 partition histories and boundary/error/isolation cases. At #44, the historical suite contained 27 CTest groups and 74 Python cases. Actual full/partial opcode execution and complete CPU/peripheral scheduling remain open.

## H8 execution-order historical candidate — 2026-10-28

The [runner](h8-execution-runner.md) composes initial update, carry, peripheral catch-up and full/partial callbacks. A fail-stop callback bound detects nonprogress. Original-method comparison across 200,000 eventful synthetic slices has zero differences. Actual generated handlers, CPU state, IRQ entry and firmware/audio acceptance remain open; M0 stays partial.

## First generated H8 instructions — historical #47 candidate

The [limited execution profile](h8-first-instructions.md) executes real generated reset, NOP, MOV.B immediate and BRA rel8 handlers with owned CPU register/prefetch/substate storage. Other opcodes fail explicitly; IRQ/DMA/trace/retry/standby are disabled. Original H8H decoder/handlers and execute_run agree across 200,000 synthetic slices and 899,400 instruction reads, with a detected negative control. This is first opcode execution, not a complete CPU or firmware boot. M0 remains partial. Next: memory instructions, conditional branches, IRQ entry and CPU/SCI ordering.

## H8H byte memory and rel8 conditions — historical #48 candidate

The [expanded profile](h8-memory-branches.md) executes all rel8 conditions, MOV.L immediate32 and indirect byte loads/stores through full ER registers. Both generated selections are locked and retained with notices. Original-reference comparison: 200,000 mixed slices, zero differences in full state, instruction/data trace and memory. Word/long operations, arithmetic coverage, IRQ entry and real CPU/SCI scheduling remain open; M0 is partial and firmware/audio acceptance unchanged.

## H8H word/long memory — historical #49 candidate

The [word/long extension](h8-word-long-memory.md) adds MOV.W immediate, indirect word/long data accesses and the original 0100 prefix state. All 56 selected full/partial bodies match locked generated outputs. Original-code comparison: 200,000 slices, zero differences in diagnostic state, memory and ordered instruction/byte/word traces. Arithmetic coverage, IRQ entry and CPU/SCI integration remain open. The #48 automated review was still running at merge; it is not counted as completed evidence.

## H8H arithmetic and comparison — historical #50 candidate

The [arithmetic extension](h8-arithmetic-flags.md) executes selected ADD/SUB/CMP forms at 8/16/32 bits. A fixed-profile unsigned helper preserves H/N/Z/V/C, including half-carry at bits 4/12/28. Independent mathematical controls and original-code comparison agree, and CMP leaves registers unchanged. Register-wide/carry-input arithmetic, logical/shift operations, stack/IRQ and CPU/SCI integration remain open; M0 is partial and firmware/audio acceptance unchanged.

## Carry/register/logic — 2026-10-28 candidate

The [carry/register/logic extension](h8-carry-register-logic.md) retains 124 generated methods, adding sticky-Z carry byte arithmetic, wide register arithmetic, logic and immediate CCR storage. Over one million carry cases and 20,000 multi-byte programs agree with independent math; original-code comparison has zero differences across 200,000 slices. LDC stores I/CCR but does not implement IRQ input/entry. Wide register logic, shift/bit/stack and IRQ/SCI integration remain open.

## Wide register logic — historical #52 preparation snapshot

The [word/long register logic](h8-wide-register-logic.md) adds OR/XOR/AND and the original 01f0 prefix, with strict internal-state guards. 138 generated full/partial methods are retained. All 65536 extensions are checked; original-code comparison across 200000 slices has zero differences. M0 remains partial; shift/bit/stack/IRQ and CPU/SCI integration remain open.

## Single-bit shifts and rotates — historical #53 preparation snapshot

The [shift/rotate extension](h8-shift-rotate.md) adds all eight single-bit operations at byte/word/long width (186 retained generated methods). Independent bit-lane and signed-range controls, partial/debt and original-code comparisons pass. Two-bit forms, bit operations, stack/IRQ and CPU/SCI integration remain open; M0 is partial.

## Register bit operations — historical #54 preparation snapshot

The [register-bit extension](h8-register-bit-operations.md) retains 222 generated methods, adding byte register bit modification/test and carry boolean/load/store forms. Independent controls and 200000 original-code slices agree. Two-bit shifts are H8S/2000 forms, absent in the pinned H8H decoder, so they are excluded from this CPU profile. Memory bit forms, stack/control flow, IRQ and CPU/SCI integration remain open; M0 stays partial.

## Indirect memory bit operations — historical #55 preparation snapshot

The [indirect byte bit extension](h8-memory-bit-operations.md) retains 262 generated methods, original 7c/7d prefixes and 18 memory bit groups. Tests cover flags, addresses, rejected extensions, exact read/prefetch/write order, failures and partitioned execution. M0 remains partial; absolute forms, stack/control flow and IRQ/SCI integration remain open.

## Absolute memory bit operations — historical #56 preparation snapshot

The [absolute byte bit extension](h8-absolute-bit-operations.md) retains 302 generated methods, original 7e/7f prefixes and 18 abs8 bit groups. All short addresses, guarded extensions, flags and ordered bus effects are checked. M0 remains partial; stack/control flow and IRQ/SCI integration remain open.

## Stack and control flow — historical #57 preparation snapshot

The [stack/control extension](h8-stack-control-flow.md) completes the normal fixed-profile H8H instruction families: pre/post MOV at all widths, all JMP/JSR forms, BSR rel8/16, all rel16 branches and RTS. Synthetic RTE frame restore is implemented; IRQ/TRAPA entry is separate and unsupported. 366 generated methods retained. M0 remains partial; full CPU and CPU/SCI integration remain open.

## Repository review — 2026-10-28

Audit baseline #58 (`863d21abcde448d746b3b44c39a1eb61be455a15`): fresh local macOS arm64 Release 39/39 CTest and 84/84 Python PASS; original-code comparison 200000 slices with zero differences; four focused CPU ASan/UBSan groups PASS. Source/notice/link/ledger checks pass. No reproducible engine regression found in the exercised scope. [Full audit and remaining coverage limits](REPOSITORY_AUDIT_2026-10-28.md).

## Coverage / CCR candidate

[Coverage inventory and CCR](h8-coverage-and-ccr.md): 181 selected encoding rows, 83 missing and 135 excluded; 376 full/partial handlers. Candidate suite 40 CTest groups / 87 Python cases; IRQ/filter/firmware acceptance still open.

## Register-transfer candidate

[MOV register family](h8-register-transfers.md): 382 selected full/partial methods, coverage rows 184 selected / 80 missing / 135 excluded. Local candidate suite 41/41 CTest and 87 Python PASS; native sanitizer and 200000 original-reference slices PASS. IRQ and firmware acceptance unchanged.

#60 closure: 376 handlers / 40 CTest groups / 87 Python cases; final head e8dee6975054c4143abe36b3b8731b7cea510cf4 passed all five CI jobs. #61 is the current register-MOV candidate (382 handlers / 41 groups), rebased on the merged main; its own CI is pending.

## Small-arithmetic candidate

[INC/DEC and ADDS/SUBS](h8-small-arithmetic.md): 414 full/partial methods; encoding rows 200 selected / 64 missing / 135 excluded. Local candidate suite 42 CTest groups / 87 Python cases; reference/sanitizer checks recorded in component document. CPU IRQ and firmware remain open.

#61 closure: register MOV merged as 9cedcdf92d0330103fbeac24932c5c13e3924b3a after all five CI jobs succeeded. #62 small arithmetic is now the next candidate, rebased onto main; own final-head CI pending. Earlier pending descriptions are historical.

## Unary/extension candidate

[NOT/NEG/EXTU/EXTS](h8-unary-extension.md): 434 full/partial handlers; encoding rows 210 selected / 54 missing / 135 excluded. Local stacked candidate 43/43 CTest, 87 Python, native sanitizer and reachable original-reference checks PASS. Parent merges and final CI required.

#62 closed: merged f0b37f3e10e02248b8c9d0f52b3a555ae944c8d5 after all five CI jobs passed. #63 unary/extension is the next candidate, rebased onto main with flat-dispatch Windows portability preserved. Earlier pending descriptions are historical.

## Synchronous TRAPA candidate

[Fixed reset-SYSCR trap entry](h8-trapa-entry.md): 436 handlers, 211 selected / 53 missing / 135 excluded encoding rows; 44/44 local CTest groups, 87 Python, native sanitizer and original-reference checks PASS. Stacked PC follows pinned m_NPC behavior and is not hardware-validated. External IRQ/NMI and mutable SYSCR are not yet integrated.

#63 merged as dfa7af9bc21c8fe2b91367ad88b91bd7a56ba498 with five successful checks. #64 TRAPA is next, rebased onto main with the Windows flat-dispatch fix; #65/#66 remain dependent candidates. Earlier pending paragraphs are historical.

## External IRQ/NMI candidate

[Fixed reset-SYSCR entry](h8-external-irq.md) binds an optional controller to the CPU, preserving noirq prefetch boundaries and original entry/acknowledgement order. 438 selected methods; instruction counts remain 211/53/135. Dedicated ROM-free IRQ/NMI, stack-fault and partition checks plus 200000 original-method reference slices. Still a stacked candidate after #64; full CPU/peripheral scheduling and firmware/audio acceptance remain open.

## CPU/SCI receive composition candidate

[Interrupt-driven receive fixture](h8-sci-cpu-receive.md) tests both channels/all bytes and 1602 execution splits through RXI, CPU ISR, RAM storage, RDRF clear and RTE. No production machine bus or general timed MMIO write support is claimed. Follows #65; ROM boot and audio remain open.

## Bus cycle time candidate

#66 receive composition merged as 817e9ce91db22c770291fe2acf666f86f29e1896 with four successful CI checks. [Absolute bus completion timestamps](h8-bus-cycle-time.md) are the next candidate; optional host observation includes slice overrun/debt. CPU-driven UART writes still need explicit deadline rescheduling. No firmware/audio acceptance.

## CPU SCI TX candidate

[CPU-configured transmit](h8-sci-cpu-transmit.md), after #68: optional next_bus_event publishes newly created MMIO deadlines into both runner and handler boundaries. Synthetic BRR=0 TX checks both channels/all bytes and all 1602 split positions. Full firmware, concurrent I/O and audio remain open.

## CPU SCI duplex candidate

#69 merged as 298b8465aee4e74cfe7ec8e1459402b21f2ce9aa after all five CI jobs succeeded. [Overlapping TX/RX checks](h8-sci-cpu-duplex.md) cover all four channel pairings, independent wire/data/IRQ checks and 3604 execution splits. This is an integration-test increment; firmware boot/audio and receive-error matrices remain open.

## CPU framing-error candidate

#70 duplex tests merged as 860815eb62afb2d9b55e1e2cc8318a85967d4d04 with four successful checks. [ERI/FER and valid-frame recovery](h8-sci-cpu-framing.md) add CPU status capture/clear/RTE evidence and subsequent RXI reception. Fixed synthetic UART profile only; parity/overrun and firmware/audio remain open.

## CPU SCI parity candidate

#71 framing/recovery merged as 8e9c431f1a0629cc20db136c50c56eba81854202 with four successful checks. [Parity status/IRQ checks](h8-sci-cpu-parity.md) cover SMR0x20/0x30, good/bad input, CPU RXI/ERI acknowledgement and transmitted parity. Source-profile polarity is explicitly distinguished from physical hardware validation. Overrun, full CPU/firmware and audio remain open.

## CPU SCI overrun candidate

[Unread RDR and pending IRQ checks](h8-sci-cpu-overrun.md) verify ORER/RDRF and first-byte preservation across masked CPU time, then ERI and latched RXI service after unmasking. Synthetic fixed-profile evidence; depends on #72. Firmware/audio and combined-error/repeated-overrun coverage remain open.

## Absolute memory candidate

#73 overrun tests merged as 8446d10b65c698b5fbc749279f696d69c100e5fc with four successful checks. [Abs8 byte/abs16 byte-word MOV](h8-absolute-memory.md) adds six original groups (450 methods); encoding rows217 selected/47 missing/135 excluded. Abs32/displacements and full firmware/audio acceptance remain open.

## Absolute32 memory candidate

#74 merged as 758ad981253f8d3b5c72915f2fe5b60df560de97 with five successful checks. [Byte/word abs32 MOV](h8-absolute32-memory.md) adds four original groups (458 methods),221 selected/43 missing/135 excluded encoding rows. Full32-bit bus arguments and24-bit host mapping are checked separately. Long-width/displacement forms and firmware/audio remain open.

## Long absolute memory candidate — 2026-10-29

[Abs16/abs32 MOV.L](h8-long-absolute-memory.md) adds four original groups and a four-word instruction buffer. Candidate counts:466 methods,225 selected/39 missing/135 excluded encoding rows. At this historical preparation point the baseline was #75; the current merged baseline is recorded at the top of this document.
