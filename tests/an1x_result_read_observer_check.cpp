#include "an1x_result_read_observer.h"
#include <cstdio>

using Observer = yamanix::An1xResultReadObserver;
static unsigned failures;
static void check(bool ok, const char* message) {
    if (!ok && ++failures < 12) std::fprintf(stderr, "%s\n", message);
}

int main() {
    Observer observer;
    constexpr auto first = Observer::first_cycle;
    check(!observer.wants(0xffffe6, 2, first-1), "Before IRQ boundary excluded");
    check(observer.wants(0xffffe6, 2, first), "Boundary included");
    check(!observer.wants(0xffffe8, 1, first), "ADC control excluded");
    check(!observer.wants(0xffffb1, 2, first), "Odd word excluded");
    check(!observer.wants(0xffffe6, 3, first), "Invalid width excluded");
    check(observer.wants(0x12ffffbd, 1, first), "24-bit alias accepted");
    observer.read(0xffffe6, 2, 0xab80, first, {0x1b6c, 0x1110, 0x21});
    observer.read(0xffffba, 1, 0x70, first+2, {0xf134, 0, 0x24});
    observer.read(0xffffbd, 1, 0x42, first+4, {0x18be, 0, 0xc0});
    const auto events = observer.events();
    check(events.size() == 3 && observer.pending(), "Reads await dispatch");
    check(events[0].address == 0xffffe6 && events[0].mask == 0xffff &&
          events[0].data == 0xab80 && events[0].pc == 0x1b6c &&
          events[0].ccr == 0x21 && events[0].cycle == first, "Word, PC, flags and time");
    check(events[1].address == 0xffffba && events[1].mask == 0xff00 &&
          events[1].data == 0x7000, "High byte lane");
    check(events[2].address == 0xffffbc && events[2].mask == 0x00ff &&
          events[2].data == 0x42, "Low byte lane");
    observer.dispatch(0x10001234, 0xf901, 0x20, first+6);
    check(!observer.pending(), "Dispatch resolves pending reads");
    for (const auto& event : observer.events())
        check(event.continuation && event.continuation->pc == 0x1234 &&
              event.continuation->opcode == 0xf901 && event.continuation->ccr == 0x20 &&
              event.continuation->cycle == first+6, "Following dispatch context");
    for (unsigned i = 0; i < 12; ++i) observer.read(0xffffe0, 2, i, first+10+i, {0, 0, 0});
    check(observer.count(0) == 8 && observer.count(1) == 1 && observer.count(2) == 1 &&
          !observer.wants(0xffffe6, 2, first+30) && observer.wants(0xffffba, 1, first+30),
          "Independent group quotas");
    for (unsigned i = 0; i < 12; ++i) {
        observer.read(0xffffba, 1, i, first+40+i, {0, 0, 0});
        observer.read(0xffffbc, 1, i, first+40+i, {0, 0, 0});
    }
    check(observer.events().size() == 24 && !observer.events().back().continuation,
          "Capture bounded; unobserved continuation stays absent");
    return failures ? 1 : 0;
}
