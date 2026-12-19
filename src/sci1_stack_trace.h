#pragma once
#include <array>
#include <cstdint>

namespace yamanix {
struct Sci1StackTrace {
    struct Lane {
        std::uint64_t count = 0, cycle = 0;
        unsigned value = 0, mask = 0, pc = 0, ccr = 0;
    };
    std::array<Lane, 4> lanes{};
    void write(unsigned address, unsigned data, unsigned mask, unsigned pc,
               unsigned ccr, std::uint64_t cycle) {
        if (address != 0x2301aa && address != 0x2301ac) return;
        const unsigned offset = address - 0x2301aa;
        if (cycle >= (offset ? 76547550u : 76547548u)) return;
        for (unsigned i = 0; i < 2; ++i) {
            unsigned shift = i ? 0 : 8;
            if (mask & (255u << shift)) {
                auto &lane = lanes[offset + i];
                lane = {lane.count + 1, cycle, (data >> shift) & 255, mask, pc, ccr};
            }
        }
    }
};
}
