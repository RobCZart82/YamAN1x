// YamANIx headless DSP integration check. No Yamaha firmware or microcode embedded.
#include "vop3.h"
#include "sample_clock.h"
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <memory>

static void upload(Vop3& chip) {
    // Synthetic serial loopback with one pass of pipeline latency.
    const uint16_t program[2][5] = {{0, 0, 1 << 7, 0, 0}, {0, 0, 0, 0, 1 | 1 << 6}};
    for (int step = 0; step < 2; ++step) {
        chip.write(vop3::SELECT, step);
        for (int word = 0; word < 5; ++word)
            chip.write(vop3::PROGRAM - word, program[step][word]);
    }
}

static bool check_clocked_output() {
    auto signal = std::make_unique<Vop3>();
    auto silent = std::make_unique<Vop3>();
    upload(*signal);
    upload(*silent);
    yamanix::SampleClock clock(48000);
    constexpr std::array inputs{0.25, -0.5, 0.0, 0.0};
    constexpr std::array expected{0.0, 0.25, -0.5, 0.0};
    size_t sample = 0;
    bool matched = true;
    auto tick = [&] {
        signal->core.in[0][0] = inputs.at(sample) * Vop3::WORD;
        signal->run();
        silent->run();
        matched &= signal->core.out[0] / Vop3::WORD == expected.at(sample);
        matched &= std::all_of(signal->core.out + 1, std::end(signal->core.out),
                               [](double value) { return value == 0.0; });
        matched &= std::all_of(std::begin(silent->core.out), std::end(silent->core.out),
                               [](double value) { return value == 0.0; });
        ++sample;
    };
    for (const auto time : {20833, 20834, 41667, 62499, 62500, 62500, 83334})
        clock.advance(time, inputs.size(), tick);
    return matched && sample == inputs.size();
}

static bool check_coefficient_load(bool interpret) {
    auto chip = std::make_unique<Vop3>();
    chip->core.interpret = interpret;
    // Synthetic class-1 constant load into R2, with the adder disabled.
    chip->write(vop3::SELECT, 0);
    chip->write(vop3::PROGRAM - 1, 2);
    chip->write(vop3::PROGRAM - 3, 3 << 6);
    chip->write(vop3::PROGRAM - 4, 1 << 14);
    for (int coefficient : {256, -512, 0}) {
        chip->write(vop3::COEF, static_cast<uint16_t>(coefficient));
        chip->run();
        if (chip->core.r[2] != coefficient / 256.0)
            return false;
    }
    return interpret || !yss236_core::jit_target || chip->core.m_jit != nullptr;
}

int main() {
    auto reference = std::make_unique<Vop3>();
    auto compiled = std::make_unique<Vop3>();
    reference->core.interpret = true;
    upload(*reference);
    upload(*compiled);
    double previous = 0;
    bool jit_seen = false;
    constexpr int samples = 4096;
    for (int sample = 0; sample < samples; ++sample) {
        const double input = ((sample % 257) - 128) / 256.0;
        for (Vop3* chip : {reference.get(), compiled.get()}) {
            chip->core.in[0][0] = input * Vop3::WORD;
            chip->run();
        }
        const double actual = reference->core.out[0] / Vop3::WORD;
        const double native = compiled->core.out[0] / Vop3::WORD;
        if (!std::isfinite(actual) || actual != previous || native != actual) {
            std::fprintf(stderr, "Serial I/O mismatch at sample %d: expected %.17g, interpreter %.17g, default %.17g\n",
                         sample, previous, actual, native);
            return 1;
        }
        jit_seen |= compiled->core.m_jit != nullptr;
        previous = input;
    }
    if (yss236_core::jit_target && !jit_seen) {
        std::fprintf(stderr, "JIT supported but never activated\n");
        return 1;
    }
    std::printf("YamANIx: %d serial samples verified; pipeline latency 1 pass; mode %s.\n",
                samples, jit_seen ? "interpreter + JIT" : "interpreter only (JIT unavailable)");
    if (!check_coefficient_load(true) || !check_coefficient_load(false)) {
        std::fputs("Class-1 coefficient load mismatch\n", stderr);
        return 1;
    }
    if (!check_clocked_output()) {
        std::fputs("Clocked serial output or silent control mismatch\n", stderr);
        return 1;
    }
    std::puts("Clocked serial slot 0: 0, +0.25, -0.5, 0. Other slots and silent control: zero.");
    std::puts("Synthetic DSP integration only: AN1x CPU firmware is not executing.");
    return 0;
}
