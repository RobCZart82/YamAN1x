#include "sci1_writer_input_trace.h"
#include <array>
#include <cstdlib>

int main() {
    using T = yamanix::Sci1WriterInputTrace;
    T trace;
    std::array<std::uint16_t, 16> regs{};
    regs[0] = 0x1234;
    trace.dispatch(0xce2a, 0x6a28, 4, T::first - 1, regs.data());
    trace.dispatch(0xce2b, 0x6a28, 4, T::first, regs.data());
    trace.dispatch(0xce2a, 0x6a28, 4, T::first, regs.data());
    trace.access(false, T::source - 1, 0x1234, 0xff00, 0, 0, T::first);
    trace.access(true, T::source - 1, 0x1234, 0xff, 0, 0, T::first);
    trace.access(false, T::source - 1, 0x1234, 0xff, 0x100ce30, 4, T::first + 1);
    trace.access(true, T::destination - 1, 0xabcd, 0xffff, 0xce34, 0x84, T::last);
    trace.access(true, T::destination - 1, 0, 0xff, 0, 0, T::last + 1);
    if (trace.dispatch_count() != 1 || trace.access_count() != 2 || trace.dropped() ||
        trace.dispatch_at(0).registers[0] != 0x1234 || trace.access_at(0).write ||
        trace.access_at(0).address != T::source || trace.access_at(0).pc != 0xce30 ||
        trace.access_at(0).value != 0x34 || !trace.access_at(1).write ||
        trace.access_at(1).address != T::destination || trace.access_at(1).mask != 0xffff ||
        trace.access_at(1).value != 0xcd || trace.access_at(1).ccr != 0x84) return EXIT_FAILURE;
    for (std::size_t i = 1; i <= T::capacity; ++i)
        trace.dispatch(0xce30, 0x6ee8, 4, T::last, regs.data());
    for (std::size_t i = 2; i <= T::capacity; ++i)
        trace.access(false, T::source - 1, 0, 0xff, 0, 0, T::first);
    return trace.dispatch_count() == T::capacity && trace.access_count() == T::capacity &&
           trace.dropped() == 2 ? EXIT_SUCCESS : EXIT_FAILURE;
}
