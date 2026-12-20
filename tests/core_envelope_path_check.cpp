#include "yss236_core.h"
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
    return core->out[0] != 0 || core->out[9] != 0;
}
