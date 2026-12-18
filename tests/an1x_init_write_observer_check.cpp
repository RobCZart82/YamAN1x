#include "an1x_init_write_observer.h"
#include <cstdio>

using Observer = yamanix::An1xInitWriteObserver;
static unsigned failures;
static void check(bool ok, const char* message) {
    if (!ok && ++failures < 12) std::fprintf(stderr, "%s\n", message);
}

int main() {
    Observer window(300, 550);
    check(window.first() == 300 && window.last() == 550, "Explicit window metadata");
    check(!window.wants(0xffffb2, 1, 299) && window.wants(0xffffb2, 1, 300) &&
          window.wants(0xffffb2, 1, 550) && !window.wants(0xffffb2, 1, 551),
          "Both explicit cycle endpoints are inclusive");
    window.write(0xffffb2, 1, 0, 366, {0xad4, 0xf80f, 0xc4});
    window.dispatch(0xad4, 0xf80f, 0xc4, 366);
    check(window.events().size() == 1 && window.events()[0].address == 0xffffb2 &&
          window.events()[0].data == 0 && window.events()[0].mask == 0xff00 &&
          window.events()[0].ccr == 0xc4 && window.events()[0].cycle == 366 &&
          window.events()[0].continuation && window.events()[0].continuation->opcode == 0xf80f,
          "Early SCI0 reset retains address, value, flags, time and dispatch");
    Observer observer;
    constexpr auto first = Observer::first_cycle;
    check(!observer.wants(0xffffe8, 1, first-1), "Before IRQ boundary excluded");
    check(observer.wants(0xffffe8, 1, first), "Boundary is inclusive");
    check(!observer.wants(0xffffe9, 1, first), "ADC low lane excluded");
    check(!observer.wants(0xffffb3, 1, first), "SCI TDR excluded");
    check(!observer.wants(0xffffbc, 1, first), "SCI RDR excluded");
    check(!observer.wants(0xffffe8, 3, first), "Invalid width excluded");
    check(observer.wants(0x12ffffb9, 1, first), "24-bit address alias and low lane");
    check(observer.wants(0xffffba, 2, first), "Full word retains both lanes");

    observer.write(0xffffe8, 1, 0x23, first, {0x1b62, 0x7ee8, 0x21});
    observer.write(0xffffb9, 1, 0x42, first+2, {0x123456, 0, 0x80});
    observer.write(0xffffba, 2, 0x70a5, first+4, {0x102, 0, 0x04});
    check(observer.pending() && observer.events().size() == 3, "Writes await dispatch");
    const auto events = observer.events();
    check(events[0].address == 0xffffe8 && events[0].mask == 0xff00 &&
          events[0].data == 0x2300 && events[0].pc == 0x1b62 &&
          events[0].ccr == 0x21 && events[0].cycle == first, "High byte, PC, flags and time");
    check(events[1].address == 0xffffb8 && events[1].mask == 0x00ff &&
          events[1].data == 0x42 && events[1].pc == 0x123456, "Low byte lane");
    check(events[2].address == 0xffffba && events[2].mask == 0xffff &&
          events[2].data == 0x70a5, "Word data and mask");
    observer.dispatch(0x10001234, 0xf901, 0x20, first+6);
    check(!observer.pending(), "Dispatch resolves all pending writes");
    for (const auto& event : observer.events())
        check(event.continuation && event.continuation->pc == 0x1234 &&
              event.continuation->opcode == 0xf901 && event.continuation->ccr == 0x20 &&
              event.continuation->cycle == first+6, "Following dispatch context");
    for (std::size_t i = 3; i < Observer::capacity+4; ++i)
        observer.write(0xffffb0, 1, uint16_t(i), first+10+i, {0, 0, 0});
    check(observer.events().size() == Observer::capacity && !observer.wants(0xffffb0, 1, first+100),
          "Capture stops exactly at capacity");
    check(!observer.events().back().continuation, "Unobserved continuation stays absent");
    return failures ? 1 : 0;
}
