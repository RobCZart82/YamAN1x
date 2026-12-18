#include "an1x_init_read_observer.h"
#include <cstdio>

using Observer = yamanix::An1xInitReadObserver;
static unsigned failures;
static void check(bool ok, const char* message) {
    if (!ok && ++failures < 12) std::fprintf(stderr, "%s\n", message);
}

int main() {
    Observer observer;
    constexpr auto first = Observer::first_cycle;
    check(!observer.wants(0xffffe8, 1, first-1), "Before IRQ boundary excluded");
    check(observer.wants(0xffffe8, 1, first), "Boundary included");
    check(!observer.wants(0xffffea, 1, first), "Outside ADC excluded");
    check(!observer.wants(0xffffb6, 1, first), "Outside SCI excluded");
    check(!observer.wants(0xffffb1, 2, first), "Odd word excluded");
    check(!observer.wants(0xffffe8, 3, first), "Invalid width excluded");
    check(observer.wants(0x12ffffb9, 1, first), "24-bit alias accepted");
    observer.read(0xffffe8, 1, 0x23, first, {0x1b62, 0x7ee8, 0x21});
    observer.read(0xffffb9, 1, 0x42, first+2, {0x123456, 0, 0x80});
    observer.read(0xffffba, 2, 0x70a5, first+4, {0x102, 0, 0x04});
    const auto events = observer.events();
    check(events.size() == 3 && observer.pending(), "Reads await dispatch");
    check(events[0].address == 0xffffe8 && events[0].mask == 0xff00 &&
          events[0].data == 0x2300 && events[0].pc == 0x1b62 &&
          events[0].ccr == 0x21 && events[0].cycle == first, "High byte, PC, flags and time");
    check(events[1].address == 0xffffb8 && events[1].mask == 0x00ff &&
          events[1].data == 0x42 && events[1].pc == 0x123456, "Low byte lane");
    check(events[2].address == 0xffffba && events[2].mask == 0xffff &&
          events[2].data == 0x70a5, "Word data");
    observer.dispatch(0x10001234, 0xf901, 0x20, first+6);
    check(!observer.pending(), "Dispatch resolves pending reads");
    for (const auto& event : observer.events())
        check(event.continuation && event.continuation->pc == 0x1234 &&
              event.continuation->opcode == 0xf901 && event.continuation->ccr == 0x20 &&
              event.continuation->cycle == first+6, "Following dispatch context");
    for (unsigned i = 0; i < 20; ++i)
        observer.read(0xffffe0, 1, i, first+10+i, {0, 0, 0});
    check(observer.count(0) == 16 && observer.count(1) == 2 &&
          !observer.wants(0xffffe8, 1, first+100) && observer.wants(0xffffb0, 1, first+100),
          "Independent device quotas");
    for (unsigned i = 0; i < 20; ++i)
        observer.read(0xffffb0, 1, i, first+40+i, {0, 0, 0});
    check(observer.events().size() == 32 && !observer.events().back().continuation,
          "Capture bounded; unobserved continuation stays absent");
    return failures ? 1 : 0;
}
