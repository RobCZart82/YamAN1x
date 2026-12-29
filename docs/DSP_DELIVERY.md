# Reproduce the chip 0 delivery experiment

Use a fresh clone with Git, CMake 3.20+, a C++20 compiler and Python 3.9+.
The Python tool uses the standard library. Run the commands from the clone
root. Use a separate, disposable worktree for instrumentation so that the
normal build and the reviewed vendor snapshot stay clean. The patch targets
the sources at the commit that introduced this guide. If a later revision
changes those sources, check out that original commit for the baseline.

## Build without firmware

```sh
python3 -m unittest discover -s tests -p test_dsp_delivery.py
git worktree add --detach ../delivery-lab HEAD
git -C ../delivery-lab apply --check research/dsp-delivery.patch
git -C ../delivery-lab apply research/dsp-delivery.patch
cmake -S ../delivery-lab -B ../delivery-lab/build -DCMAKE_BUILD_TYPE=Release
cmake --build ../delivery-lab/build --config Release --target yamanix_an1x_boot_probe
```

Keep the library beside the probe. Never commit the patched worktree.
Run repository integrity checks in the clean clone.

## Capture privately

Supply your own unchanged AN1x 1.04 firmware. Replace the example path
with its local filename. Choose a new private output directory outside
both trees. On multi-configuration generators the executable may be
under build/Release and on Windows it ends in .exe.

```sh
python3 -m tools.dsp_delivery run ../delivery-lab/build/yamanix_an1x_boot_probe "/path/to/firmware.bin" ../delivery-results
python3 -m tools.dsp_delivery verify ../delivery-results
```

The first command runs and verifies all twelve cases. The second repeats
verification without opening the ROM. Existing directories are refused
during capture. After a failure keep partial results separate and use
a fresh output directory. Keep the ROM, identity hashes, JSON and logs
private. Compare the ROM SHA-256 in identity.json locally across machines.
The executable digest identifies the local build and may differ by platform.

## Interpret the results

The base profile clears the seed environment variable. The seed profile
sets YAMAN1X_SEED_127 for the child process to inject 127 at 0x2297ED
in emulated memory only. Each profile runs idle and RXD1 note 60 at
velocities 0 and 100 with slices of 4096 and 1000000 cycles. The probe
uses swap16, 16 MHz, the fixed two-cycle bus, zero ADC and experimental
48 kHz clock. It stops at 95200000 cycles. The chip 0 interpreter
takes over for passes 285000 through 285600.

W records bridge writes and O records nonzero output slots. P records
operands, I records t1 issues, L records r76 deliveries and T records
t1 deliveries. Verification checks the #529 baseline including per-chip
write counts, the MIDI schedule, selected register sources, flags, values,
delivery times and identical logs across slice sizes. A mismatch after a
model change calls for inspecting the first difference before updating
any expectation. Six matched pairs with [10, 0] mean ten nonzero slot
observations through pass 285000 and none later. This does not establish
a playable note, hardware equivalence or independent MAME DSP validation.
