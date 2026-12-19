#include "sci1_e5_origin_trace.h"
#include <array>
#include <cstdlib>

int main() {
    using Trace = yamanix::Sci1E5OriginTrace;
    Trace trace;
    std::array<std::uint16_t, 16> regs{};
    regs[13] = 0x8001;
    trace.dispatch(0x100, 0x1234, 1, 10, regs.data());
    if (trace.before() || trace.after() || trace.reached()) return EXIT_FAILURE;
    regs[13] = 0x0042;
    trace.dispatch(0x106, 0x5678, 2, 20, regs.data());
    if (!trace.before() || !trace.after() || trace.before()->registers[13] != 0x8001 ||
        trace.after()->registers[13] != 0x0042 || trace.before()->pc != 0x100) return EXIT_FAILURE;
    regs[0] = 0x3333;
    trace.dispatch(0x108, 0xaaaa, 4, Trace::target_cycle - 2, regs.data());
    trace.dispatch(0x10a, 0xbbbb, 4, Trace::target_cycle, regs.data());
    regs[13] = 0;
    trace.dispatch(0x10c, 0xcccc, 0, Trace::target_cycle + 2, regs.data());
    if (!trace.reached() || trace.target()->pc != 0x10a || trace.predecessor()->pc != 0x108 ||
        trace.target()->registers[13] != 0x0042 || trace.before()->pc != 0x100) return EXIT_FAILURE;
    trace.read(0x2301aa, 1, 0xffff, 76547548);
    trace.read(0x2301ac, 2, 0xffff, 76547550);
    trace.read(0x2301ae, 3, 0xffff, 76547550);
    trace.read(0x2301aa, 3, 0xffff, 76547551);
    trace.read(0x2301aa, 3, 0xffff, 76547550);
    if (trace.read_count() != 2 || trace.dropped() != 1 || trace.read_at(1).value != 2)
        return EXIT_FAILURE;
    Trace no_change;
    no_change.dispatch(0, 0, 0, Trace::target_cycle, regs.data());
    if (!no_change.reached() || no_change.before() || no_change.predecessor()) return EXIT_FAILURE;
    return EXIT_SUCCESS;
}
