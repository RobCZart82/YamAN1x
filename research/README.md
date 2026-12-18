# MAME Research Instructions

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
