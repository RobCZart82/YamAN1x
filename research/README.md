# MAME Research Instructions

## SCI1 E5 origin

Add `--observe-sci1-e5-origin` to the matched MAME and native runs with
`--observe-sci1-source-writer --observe-sci1-source-origin --observe-sci1-writer-input`.
Use `tools/compare_sci1_e5_origin.py` with the trace, manifest, both native
reports and the unchanged local `--rom`. The comparison checks the last
observed E5 value change, the two word reads, flags and branch continuation.
The instruction extensions are decoded from the hash-checked local image.
The observer records value changes, so a later write of the same value is
not excluded. ROM and raw captures stay local.

## SCI1 source writer context

Run the matched MAME and native controls with
`--observe-sci1-source-writer --observe-sci1-source-origin --observe-sci1-writer-input`.
Use `tools/compare_sci1_source_writer.py` with the trace, manifest and both
native reports. The bounded window captures every dispatch between cycles
76,549,268 and 76,549,282. The comparison checks the E5-to-R0 move, byte mask,
ER4 address, flags, write cycle and continuation. ROM and raw captures stay local.

## SCI1 source-byte origin

Add `--observe-sci1-source-origin --observe-sci1-writer-input` to the matched
MAME run and both fixed two-cycle native runs. Compare the trace, manifest and
two native reports with `tools/compare_sci1_source_origin.py`. The comparison
checks the count and last write to 0x2298FF, its lane, exposed PC, flags and
cycle, then links the read to the bounded SCI1 writer and continuation. A zero
write is distinct from initial zero NVRAM. Raw captures and ROM stay local.

## SCI1 writer input

Run `tools/run_h8_probe.py` with `--observe-sci1-writer-input` and the
matched firmware-contract, idle-panel, zero-ADC, no-MIDI profile. Use the same
experimental VOP3 bridge without its sample clock. Run the native probe with
`--observe-sci1-writer-input`, the fixed two-cycle control, and slice sizes
4,096 and 1,000,000. `tools/compare_sci1_writer_input.py` compares the trace,
manifest and both native reports. It checks the source read, destination write,
registers, flags, cycles and continuation. Raw captures and the ROM stay local.

## SCI1 operand origin

Add `--observe-sci1-operand-origin` to the matched
`--observe-sci1-caller-condition` run. The observer counts writes to
0x2301D1 before the selected read and records the last writer's value,
lane, exposed PC, flags and cycle. It does not record every write.
Use `tools/compare_sci1_operand_origin.py` with the trace, manifest and
both native reports. The unchanged ROM and raw captures stay local.

## Bounded SCI1 caller condition

For matched idle-panel, zero-ADC, no-MIDI runs, add
`--boot-cpu-window 86732000:86732524 --observe-sci1-caller-condition`
to `tools/run_h8_probe.py`. Use the shared experimental VOP3 bridge and
the fixed two-cycle native control with `--observe-sci1-caller-condition`.
Compare the trace, manifest and both native reports with
`tools/compare_sci1_caller_condition.py`. It checks the selected byte read,
registers, flags, CPU cycles and continuation. The local ROM and captures stay
outside the repository. The matched branch does not validate SCI0 or audio.

## SCI1 caller comparison

Use `--boot-cpu-window 86732000:86732524` and
`--observe-init-writes --init-write-window 86732000:86732524` for the
matched MAME run. In the native probe use
`--observe-startup-prefix=86731940:86732584` and
`--observe-init-writes=86732000:86732524`. Compare the trace, manifest and
both native reports with `tools/compare_sci1_setup.py --caller-window`.
The ordered caller path is checked along with the SCI1 write and dispatches.
It does not establish SCI0 enablement.

## Reachable SCI1 setup control

For the bounded SCI1 setup comparison, add
`--boot-cpu-window 86732400:86732700` and
`--observe-init-writes --init-write-window 86732400:86732700` to the
matched MAME run. In the native probe use
`--observe-startup-prefix=86732340:86732760` and
`--observe-init-writes=86732400:86732700`. The wider native bus window
allows selection by CPU cycle, as used by MAME. Compare with
`tools/compare_sci1_setup.py` using the trace, manifest and both native
reports. The control confirms an SCI1 write and its surrounding dispatches.
It does not establish a path to SCI0 receive enablement.

## Bounded SCI0 reset comparison

The optional `--observe-init-writes --init-write-window 300:550` on
`tools/run_h8_probe.py` captures selected initialization writes in the
inclusive cycle window. The native probe accepts
`--observe-init-writes=300:550`. Keep the local ROM unchanged and use the
same idle panel, zero ADC, no MIDI and experimental VOP3 bridge in both
runs. Native comparisons use `--fixed-two-cycle-bus-control`,
`--adc-scan=0,0,0,0,0,0,0,0` and the idle-panel profile.

Use `tools/compare_sci0_reset.py` with `--mame-trace`, `--mame-manifest`
and repeated `--native-report` arguments. The comparator checks the
manifest, reset positive control, selected writes and dispatch context.
It does not establish the later receive-enable decision or hardware audio.

## Matched MIDI boundary control

The opt-in `--midi-control note-on-90-3c-64 --observe-midi-boundary`
schedules 30 RXD0 line levels at 16 MHz, starting at cycle 160,000,256.
The MAME timer records exact emulated event times and reads SCR/SSR with side
effects disabled. It cannot be combined with `--midi-file`. The native probe
uses three decimal `--midi-byte=CYCLE:BYTE` arguments at cycles 160000256,
160005376 and 160010496 with byte values 144, 60 and 100. Add
`--observe-midi-boundary` to capture up to eight SCI0 SCR writes, status reads
and receive reads each within cycles 160000000–176000000.

Compare fresh local captures with `tools/compare_midi_boundary.py`, supplying
`--mame-trace`, `--mame-manifest` and both `--native-report` paths. The
comparator verifies input schedule and profile, compares input-state samples
and independently checks access address, lane, value, PC, CCR, time and next
dispatch. An empty access window is reported as such. All files and ROMs stay
local. This synthetic control does not validate physical MIDI or audio.

This directory contains the reproducible, pinned-source MAME investigation used
by the YamAN1x project. The research target is separate from the plugin core. It
uses local Yamaha firmware as a read-only input; ROM images, captures and
compiled research artifacts are not repository content.

The detailed build commands, patch-chain description, run profiles and historical
experiment notes are currently maintained in Hungarian in
[README_HUN.md](README_HUN.md). The English project status and technical
acceptance limits are in [the main status](../docs/STATUS.md) and
[the first REAPER sound plan](../docs/FIRST_REAPER_SOUND_PLAN.md).

## Matched idle-panel timer comparison

The opt-in `--panel-profile idle-experiment` returns `FF` for the panel
high-byte read at `0x680000`. It models the project's all-released input for
comparison only. The default `unmapped` profile is unchanged. The service
profile remains available separately. No physical panel behavior is validated.

For a bounded local capture, use the pinned research build and the same local
VOP3 bridge used by the native probe. Keep the firmware and output outside the
repository. Enable the IRQ observer when launching the MAME runner.

```sh
YAMANIX_BOOT_IRQ_TRACE=1 python3 tools/run_h8_probe.py \
  --mame /path/to/yamanix --rom /path/to/local-firmware.bin \
  --work /path/to/local/mame-run --seconds 7 \
  --dsp-profile firmware-contract --dms-board absent \
  --panel-profile idle-experiment --bridge /path/to/local/bridge \
  --eg-readback an1x-level-experiment
```

Compare that run with two native reports made at different slice sizes using
`lcd-meg-vop3-idle-panel-experiment-16mhz`, `swap16`,
`--adc-scan=0,0,0,0,0,0,0,0`, `--observe-tstr`, `--observe-irq`,
`--observe-sci-writes` and both receive-read observers. Use the same local
firmware and a 100,000,000-cycle budget. Keep the reports local.

```sh
python3 tools/compare_timer_preroll.py --mame-run /path/to/local/mame-run \
  --native-report /path/to/local/slice-4096.json \
  --native-report /path/to/local/slice-1000000.json
```

For a narrower dispatch comparison, add `--mame-window` with the trace of a
separate run using `YAMANIX_BOOT_CPU_WINDOW=FIRST:LAST`, `--native-window`
with the native `--observe-startup-prefix=FIRST:LAST` report, and
`--anchor-pc` with a common observed PC. The two windows may use different
absolute cycle ranges. The comparison reports differences, not acceptance.
The shared VOP3 model and experimental inputs do not validate physical
hardware, audio or a complete boot.

### SCI1 stack store replay

Use disposable copies of the #501 matched setup. After applying the locked
MAME patches change only first and last in src/sci1_source_writer_trace.h
and the injected src/mame/yamaha/yamanix_sci1_source_writer_trace.h from
76549268 and 76549282 to 76547472 and 76547482. Rebuild both probes.
Keep the #501 inputs and enable the source writer, source origin, writer
input and E5 origin observers together. Use MAME --boot-cpu-window
76547472:76547482 for six seconds and native swap16 fixed two-cycle runs
for 90000000 cycles with slices 4096 and 1000000. Run
`python3 tools/compare_stack_store.py MAME_DIR LOCAL_ROM REPORT4096 REPORT1000000`.
Record slice sizes externally because the reports omit them. Keep all raw
inputs and captures local. This comparison covers only the selected store.

### SCI1 return replay

Repeat the stack store replay above with both header bounds and the boot
window set to 76549244:76549268 instead. Use the same four observers.
Run `python3 tools/compare_sci1_return.py MAME_DIR LOCAL_ROM REPORT4096 REPORT1000000`.
The eight dispatches cover RTS through the first instruction at the branch
target. The return address is observed at dispatch, without a stack read trace.

### SCI1 selector replay

Repeat the SCI1 return replay with the two disposable headers set to
capacity 1024 and bounds 76547540 through 76549268. Set the MAME boot
window to 76547540:76549268. Keep the four observers and input profiles.
Run `python3 tools/compare_sci1_er0.py MAME_DIR LOCAL_ROM REPORT4096 REPORT1000000`.
All 276 dispatches are compared. Independent instruction checks focus on
the final selector load, the path preserving ER0 and the caller branch.

### Selector call replay

In a disposable checkout copy the standalone project observer
`research/selector_calls/sci1_source_writer_trace.h` over
`src/sci1_source_writer_trace.h`. Copy the same header over the injected
`yamanix_sci1_source_writer_trace.h`
in a disposable prepared MAME tree. Rebuild both probes. Use the stack store
replay settings with MAME boot window 76549136:76549268. The separate selector
observer covers cycles 0 through 89999999. The initial 1024-record trial lost
261172 records and was discarded. The 270000-record replay lost none.
Run `python3 tools/compare_selector_calls.py MAME_DIR LOCAL_ROM REPORT4096 REPORT1000000`.
Columns give predecessor, decimal R0L, first dispatch after BEQ and count.
RTE obscures the initiating call. A handler PC does not prove a branch target.
Both probes share the filter, so agreement alone cannot establish completeness
outside its selected events. All captures stay local.

### Selector 8 replay

Repeat the SCI1 selector replay with capacity 1024 in the original window
observer. Set both header bounds and the MAME boot window to
76520806:76522850. Add `--observe-sci-writes=76520806:76522850` to both
native runs. Keep the four existing observers. Run
`python3 tools/compare_selector_eight.py MAME_DIR LOCAL_ROM REPORT4096 REPORT1000000`.
The native reports omit SCI window bounds, so retain the invocation locally.
The reference uses 16 MHz timestamps and rejects dropped SCI records.

### Selector return replay

Use the selector call replay procedure with the replacement header from
`research/selector_returns/` in both disposable builds. Keep the four
observers, set the MAME boot window to 76520806:76522850 and add
`--observe-sci-writes=5000000:89999999` to each native run. Retain the
invocation locally since the report omits the SCI bounds. Run
`python3 tools/compare_selector_returns.py MAME_DIR REPORT4096 REPORT1000000`.
The observer assumes non-nested calls ending at 0x03C900. The comparator
checks five events per call against the prior census and the 16 MHz SCI
timeline. Intermediate instructions and physical stack reads are outside scope.

### Interrupted selector replay

Repeat the selector call replay with the standalone observer from
`research/selector_irq/` in both disposable builds and the MAME boot
window 72110386:72110500. The observer separately samples eight intervals
anchored to the exceptional cycles from #505. Retain the four observers.
Run `python3 tools/compare_selector_irq.py MAME_DIR LOCAL_ROM REPORT4096 REPORT1000000`.
Use the final RTE restoring the original context. Intermediate returns can
resume a different context. No physical stack bus timing is inferred.
