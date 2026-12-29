#include "vop3.h"
#include <memory>

// Synthetic routing only. Read one step before delivery and again on delivery
// across a 32-step slot boundary, then repeat with different signed inputs.
int main() {
    auto core = std::make_unique<yss236_core>();
    struct Route { int step, cell, input, output; double value; };
    constexpr Route routes[] = {{61,13,1,2,9.25}, {221,1,6,7,-8.5}, {253,8,7,8,54.75}};
    for (auto r : routes) {
        core->prog[r.step][2] = 0x6000 | (r.cell << 7);
        core->prog[r.step+2][4] = 0x40 | r.cell;
        core->prog[r.step+3][4] = 0x40 | r.cell;
        core->in[3][r.input] = r.value;
    }
    // Slot 7 doubles as the early read for the third route. Disable
    // that early read so it cannot hide the second route's delivery.
    core->prog[255][4] = 8;
    core->decode_all();
    core->pass();
    if (core->out[1] != 0 || core->out[6] != 0) return 1;
    for (auto r : routes) {
        if (core->m[r.cell] != r.value || core->out[r.output] != r.value) return 2;
        core->in[3][r.input] = -r.value;
    }
    core->pass();
    if (core->out[1] != 9.25 || core->out[6] != -8.5) return 3;
    for (auto r : routes)
        if (core->m[r.cell] != -r.value || core->out[r.output] != -r.value) return 4;
    if (core->out[0] != 0 || core->out[9] != 0) return 5;

    // A separate synthetic program reads the previous pass's EG7 at
    // step 8, doubles it and compares the result with zero.
    auto dsp = std::make_unique<yss236_core>();
    dsp->prog[253][2] = 0x6400; // EG7 to cell 8
    dsp->prog[8][1] = 79;
    dsp->prog[8][2] = 1; // update compare flag
    dsp->prog[8][3] = 0x11c0; // cell operand, no addend, scale by two
    dsp->prog[8][4] = 0xc008;
    for (int step : {10, 11}) {
        dsp->prog[step][1] = step == 10 ? 82 : 83;
        dsp->prog[step][3] = 0xc0; // copy register with no addend
        dsp->prog[step][4] = 0xc000 | (79 << 7);
    }
    dsp->prog[16][1] = 0x8000;
    dsp->prog[16][3] = 0x6d; // only positive results execute step 17
    dsp->prog[16][4] = 18 << 8;
    dsp->prog[17][4] = 0x48; // output cell 8
    dsp->decode_all();
    struct Sample { double input, early, delivered, output; };
    for (auto s : {Sample{3,0,0,0}, Sample{-5,0,6,3}, Sample{7,6,-10,0},
                   Sample{0,-10,14,7}, Sample{0,14,0,0}}) {
        dsp->out[0] = 0;
        dsp->in[3][7] = s.input;
        dsp->pass();
        if (dsp->m[8] != s.input || dsp->r[82] != s.early) return 6;
        if (dsp->r[79] != s.delivered || dsp->r[83] != s.delivered) return 7;
        if (dsp->out[0] != s.output) return 8;
    }

    // Two writes to r88 arrive on consecutive steps. Capture the old
    // and replacement values through signed quarter-scale products.
    auto reuse = std::make_unique<yss236_core>();
    for (int step : {14, 15}) {
        reuse->prog[step][1] = 88;
        reuse->prog[step][3] = 0xc0;
        reuse->prog[step][4] = 0xc000 | ((step == 14 ? 79 : 83) << 7);
    }
    for (int step : {17, 18}) {
        reuse->coef[step] = step == 17 ? 0x2000 : 0xe000;
        reuse->prog[step][2] = 0xc000 | ((step == 17 ? 3 : 27) << 7);
        reuse->prog[step][3] = 0xc0;
        reuse->prog[step][4] = 0x8000 | (88 << 7);
    }
    reuse->prog[20][4] = 0x43;
    reuse->prog[32][4] = 0x5b;
    reuse->decode_all();
    reuse->r[79] = -12;
    reuse->r[83] = 20;
    reuse->pass();
    if (reuse->r[88] != 20 || reuse->out[0] != -3 || reuse->out[1] != -5) return 9;
    reuse->r[79] = 16;
    reuse->pass();
    if (reuse->out[0] != 4 || reuse->out[1] != -5) return 10;

    // Synthetic end-of-pass products. The second delivery lands at
    // step zero of the next pass, before either output is sampled.
    auto chip = std::make_unique<Vop3>();
    auto &tail = chip->core;
    for (int step : {507, 509}) {
        tail.prog[step][2] = 0xc000 | ((step == 507 ? 3 : 27) << 7);
        tail.prog[step][3] = 0x10c0; // double, no addend
        tail.prog[step][4] = 0x8000 | ((step == 507 ? 77 : 79) << 7);
    }
    tail.prog[4][4] = 0x43;
    tail.prog[70][4] = 0x5b;
    tail.decode_all();
    tail.r[77] = 8;
    tail.r[79] = -12;
    chip->write(0, 0x8000 | 507);
    chip->write(0x0b, 0x2000);
    chip->write(0x0b, 0);
    chip->write(0x0b, 0xe000);
    if (chip->select != (0x8000 | 510) || tail.coef[508] != 0) return 11;
    tail.pass();
    if (tail.out[0] || tail.out[2] || tail.m[3] != 4 || tail.m[27] != 0) return 12;
    chip->write(0, 507);
    chip->write(0x0b, 0);
    tail.r[79] = 0;
    tail.pass();
    if (tail.out[0] != 4 || tail.out[2] != 6 || tail.m[3] != 0) return 13;
    tail.pass();
    if (tail.out[0] || tail.out[2] || tail.m[27] != 0) return 14;
    // Distinguish the last delivered value from a later pending write.
    auto path = std::make_unique<yss236_core>();
    struct Producer { int step, dst, src; };
    for (auto op : {Producer{502,77,92}, Producer{504,79,94}, Producer{505,77,95}}) {
        path->prog[op.step][1] = op.dst;
        path->prog[op.step][3] = 0xc0;
        path->prog[op.step][4] = 0x8000 | (op.src << 7);
        path->coef[op.step] = 0x4000;
    }
    for (int step : {507, 509}) {
        path->prog[step][2] = 0xc000 | ((step == 507 ? 3 : 27) << 7);
        path->prog[step][3] = 0x10c0;
        path->prog[step][4] = 0x8000 | ((step == 507 ? 77 : 79) << 7);
        path->coef[step] = 0x4000;
    }
    path->prog[4][4] = 0x43;
    path->prog[70][4] = 0x5b;
    path->decode_all();
    path->r[92] = 14;
    path->r[94] = -18;
    path->r[95] = 22;
    path->pass();
    if (path->r[77] != 11 || path->r[79] != -9) return 15;
    if (path->m[3] != 7 || path->m[27] != 0) return 16;
    path->coef[502] = path->coef[504] = 0;
    path->pass();
    if (path->out[0] != 7 || path->out[2] != -9 || path->m[3] != 0) return 17;
    path->pass();
    if (path->out[0] || path->out[2] || path->r[77] != 11) return 18;
    // Separate signed coefficient gains from both banks of t registers.
    // The same low selector bits must not redirect a coefficient read.
    auto gains = std::make_unique<yss236_core>();
    for (int selector = 0; selector < 4; ++selector) {
        const int step = 502 + selector;
        gains->prog[step][1] = 60 + selector;
        gains->prog[step][3] = 0xc0 | (selector << 3) | 3;
        gains->prog[step][4] = 0x8000 | (92 << 7);
        gains->coef[step] = 0xe000;
    }
    gains->decode_all();
    gains->r[92] = 16;
    gains->t[3] = 0.5;
    gains->t[11] = -0.125;
    gains->pass();
    if (gains->r[60] != -4 || gains->r[61] != -4) return 19;
    if (gains->r[62] != 8 || gains->r[63] != -2) return 20;
    gains->t[3] = 0;
    gains->coef[502] = 0;
    gains->pass();
    if (gains->r[60] || gains->r[61] != -4 || gains->r[62] || gains->r[63] != -2) return 21;
    // Step 494 writes -16 from m[2], scaled to -16/128 in t1.
    // Read one step before delivery and again on the delivery step.
    auto delivery = std::make_unique<yss236_core>();
    delivery->prog[494][1] = 0x1100;
    delivery->prog[494][3] = 0x1c0;
    delivery->prog[494][4] = 0x8002;
    delivery->coef[494] = 0x8000;
    for (int step : {496, 497}) {
        delivery->prog[step][1] = 90 + (step - 496);
        delivery->prog[step][3] = 0xd1;
        delivery->prog[step][4] = 0x8000 | (76 << 7);
    }
    delivery->decode_all();
    delivery->m[2] = 16;
    delivery->r[76] = 32;
    delivery->t[1] = 0.25;
    delivery->pass();
    if (delivery->r[90] != 8 || delivery->r[91] != -4) return 22;
    delivery->m[2] = 0;
    delivery->pass();
    if (delivery->r[90] != -4 || delivery->r[91] != 0) return 23;
    return 0;
}
