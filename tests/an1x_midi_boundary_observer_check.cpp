#include "an1x_midi_boundary_observer.h"
#include <cstdio>

int main() {
    using Observer = yamanix::An1xMidiBoundaryObserver;
    Observer o;
    int failures = 0;
    auto check = [&](bool ok, const char *description) {
        if (!ok) { std::fprintf(stderr, "%s\n", description); ++failures; }
    };
    constexpr auto first = Observer::first, last = Observer::last;
    const Observer::Cpu cpu{0x123456, 0x1234, 0xa5};
    check(!o.wants(true,0xffffb2,1,first-1) && !o.wants(true,0xffffb2,1,last+1), "window");
    check(o.wants(true,0xffffb2,1,first) && !o.wants(true,0xffffb3,1,first), "SCR lane");
    check(o.wants(false,0xffffb4,2,first) && !o.wants(false,0xffffbc,1,first)
          && !o.wants(false,0xffffb5,2,first), "read address and alignment");
    o.observe(true,0xffffb2,1,0x10,first,cpu);
    o.observe(false,0xffffb4,2,0xc412,first+1,cpu);
    auto events = o.events();
    check(events.size()==3 && o.event_group(0)==0 && o.event_group(1)==1 && o.event_group(2)==2, "groups");
    check(events[0].data==0x1000 && events[0].mask==0xff00 && events[0].ccr==0xa5, "SCR data");
    check(events[1].data==0xc400 && events[1].mask==0xff00 &&
          events[2].data==0x0012 && events[2].mask==0x00ff, "status and receive lanes");
    check(o.pending() && !events[0].continuation, "pending");
    o.dispatch(0x456789,0x9876,0x21,first+4);
    check(!o.pending() && events[2].continuation && events[2].continuation->pc==0x456789 &&
          events[2].continuation->opcode==0x9876 && events[2].continuation->ccr==0x21 &&
          events[2].continuation->cycle==first+4, "following dispatch");
    for (unsigned i=0;i<12;++i) o.observe(true,0xffffb2,1,i,first+10+i,cpu);
    check(!o.wants(true,0xffffb2,1,last) && o.wants(false,0xffffb5,1,last), "independent quota");
    return failures ? 1 : 0;
}
