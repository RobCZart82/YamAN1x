#include "sci1_stack_trace.h"
int main() {
    yamanix::Sci1StackTrace t;
    t.write(0x2301a8, 0xffff, 0xffff, 0, 0, 1);
    t.write(0x2301aa, 0x8123, 0xffff, 10, 8, 76547547);
    t.write(0x2301aa, 0, 0xffff, 12, 4, 76547548);
    t.write(0x2301ac, 0x3456, 0xffff, 14, 0, 76547548);
    t.write(0x2301ac, 0xaa00, 0xff00, 16, 8, 76547549);
    t.write(0x2301ac, 0, 0xff, 18, 4, 76547550);
    const auto &l = t.lanes;
    return l[0].count != 1 || l[0].value != 0x81 || l[1].value != 0x23 ||
           l[1].pc != 10 || l[1].ccr != 8 || l[2].count != 2 || l[2].mask != 0xff00 ||
           l[2].cycle != 76547549 || l[2].value != 0xaa || l[3].value != 0x56;
}
