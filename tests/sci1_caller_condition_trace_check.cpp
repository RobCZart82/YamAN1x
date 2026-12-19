#include "sci1_caller_condition_trace.h"
#include <array>
#include <cstdlib>

int main() {
    yamanix::Sci1CallerConditionTrace trace;
    std::array<std::uint16_t, 16> regs{};
    trace.observe(0xce3a, 0x6e69, 4, 86732219, regs.data());
    trace.observe(0xce44, 0x0000, 0, 86732220, regs.data());
    trace.read(0x2301d0, 1, 86732226);
    trace.read(0x2301d1, 1, 86732227);
    if (trace.count() || trace.read_count()) return EXIT_FAILURE;
    for (std::size_t i = 0; i <= trace.capacity; ++i) {
        regs[1] = static_cast<std::uint16_t>(i);
        trace.observe(0xce3a, 0x6e69, 4, 86732220, regs.data());
        trace.read(0x2301d1, 0, 86732226);
    }
    if (trace.count() != trace.capacity || trace.read_count() != trace.capacity || trace.dropped() != 2 ||
        trace.event(3).registers[1] != 3 || trace.read_event(0).address != 0x2301d1 ||
        trace.read_event(0).cycle != 86732226) return EXIT_FAILURE;
    return EXIT_SUCCESS;
}
