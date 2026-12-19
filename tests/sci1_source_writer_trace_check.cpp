#include "sci1_source_writer_trace.h"
#include <array>
#include <cstdlib>

int main() {
    using Trace = yamanix::Sci1SourceWriterTrace;
    Trace trace;
    std::array<std::uint16_t, 16> regs{};
    regs[4] = 0x98ff; regs[12] = 0x22; regs[13] = 0x81;
    trace.dispatch(0x03c79e, 0x0dd0, 4, Trace::first - 1, regs.data());
    trace.dispatch(0x03c79e, 0x0dd0, 4, Trace::first, regs.data());
    regs[13] = 0;
    for (unsigned i = 1; i < Trace::capacity; ++i)
        trace.dispatch(0x03c7a2, 0x68c8, 4, Trace::last, regs.data());
    trace.dispatch(0x03c79c, 0x5e09, 4, Trace::last, regs.data());
    trace.dispatch(0x03c8f8, 0x5e09, 4, Trace::last + 1, regs.data());
    if (trace.count() != Trace::capacity || trace.dropped() != 1) return EXIT_FAILURE;
    const auto &first = trace.event(0);
    if (first.pc != 0x03c79e || first.opcode != 0x0dd0 || first.ccr != 4 ||
        first.cycle != Trace::first || first.registers[4] != 0x98ff ||
        first.registers[12] != 0x22 || first.registers[13] != 0x81)
        return EXIT_FAILURE;
    if (trace.event(1).registers[13] != 0) return EXIT_FAILURE;
    Trace alternate;
    alternate.dispatch(0x03c79c, 0x1234, 0, Trace::first, regs.data());
    if (alternate.count() != 1 || alternate.event(0).pc != 0x03c79c) return EXIT_FAILURE;
    return EXIT_SUCCESS;
}
