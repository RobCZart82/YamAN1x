#include "sci1_operand_origin_trace.h"
#include <cstdlib>

int main() {
    using Trace = yamanix::Sci1OperandOriginTrace;
    Trace trace;
    constexpr auto a = Trace::address & ~1u;
    constexpr auto t = Trace::read_cycle;
    trace.write(a - 2, 0x1234, 0xffff, 0x1234, 0x04, 1);
    trace.write(a, 0x1200, 0xff00, 0x1234, 0x04, 2);
    trace.write(a, 0x0033, 0x00ff, 0x123456, 0x84, 3);
    trace.write(a, 0x5678, 0xffff, 0x234567, 0x04, t);
    trace.write(a, 0x0099, 0x00ff, 0, 0, t + 1);
    trace.read(a, 0x0078, 0x00ff, t - 1);
    trace.read(a, 0x5678, 0xffff, t);
    trace.write(a, 0x0099, 0x00ff, 0, 0, t);
    const auto& last = trace.last_write();
    const auto& read = trace.selected_read();
    if (trace.writes() != 2 || trace.reads() != 1 || !last || !read ||
        last->value() != 0x78 || last->mask != 0xffff || last->pc != 0x234567 ||
        last->ccr != 4 || last->cycle != t || read->value() != 0x78 || read->cycle != t)
        return EXIT_FAILURE;
    Trace fresh;
    fresh.read(a, 0, 0xff, t);
    if (fresh.writes() || fresh.last_write() || fresh.reads() != 1 ||
        !fresh.selected_read() || fresh.selected_read()->value() != 0) return EXIT_FAILURE;
    return EXIT_SUCCESS;
}
