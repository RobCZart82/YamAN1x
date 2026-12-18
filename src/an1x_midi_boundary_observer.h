#pragma once
#include "an1x_init_write_observer.h"

namespace yamanix {
// Bounded SCI0 control writes, status reads and receive reads around the
// synthetic MIDI stimulus. Each byte lane has an independent quota.
class An1xMidiBoundaryObserver {
public:
    using Cpu = An1xInitWriteObserver::Cpu;
    using Event = An1xInitWriteObserver::Event;
    static constexpr uint64_t first = 160000000, last = 176000000;
    static constexpr std::size_t per_group = 8;
    static int group(bool write, uint32_t address, uint16_t mask) {
        if (write && address == 0xffffb2 && (mask & 0xff00)) return 0;
        if (!write && address == 0xffffb4 && (mask & 0xff00)) return 1;
        if (!write && address == 0xffffb4 && (mask & 0x00ff)) return 2;
        return -1;
    }
    bool wants(bool write, uint32_t raw, unsigned width, uint64_t cycle) const {
        if ((width != 1 && width != 2) || (width == 2 && (raw & 1)) ||
                cycle < first || cycle > last) return false;
        const auto address = (raw & 0xffffff) & ~uint32_t(1);
        const uint16_t mask = width == 2 ? 0xffff : (raw & 1 ? 0x00ff : 0xff00);
        for (int g = 0; g < 3; ++g)
            if (group(write, address, mask & (g == 2 ? 0x00ff : 0xff00)) == g &&
                    counts_[g] < per_group) return true;
        return false;
    }
    void observe(bool write, uint32_t raw, unsigned width, uint16_t value, uint64_t cycle, Cpu cpu) {
        if (!wants(write, raw, width, cycle)) return;
        const auto address = (raw & 0xffffff) & ~uint32_t(1);
        const uint16_t mask = width == 2 ? 0xffff : (raw & 1 ? 0x00ff : 0xff00);
        const uint16_t data = width == 2 ? value : uint16_t((value & 0xff) << (raw & 1 ? 0 : 8));
        for (const uint16_t lane : {uint16_t(0xff00), uint16_t(0x00ff)}) {
            const int g = group(write, address, mask & lane);
            if (g < 0 || counts_[g] == per_group) continue;
            const uint16_t selected = mask & lane;
            events_[count_++] = {address, uint16_t(data & selected), selected,
                                 cpu.pc & 0xffffff, cpu.ccr, cycle, {}};
            groups_[count_ - 1] = unsigned(g);
            ++counts_[g];
            ++pending_;
        }
    }
    void dispatch(uint32_t pc, uint16_t opcode, uint8_t ccr, uint64_t cycle) {
        for (std::size_t i = count_ - pending_; i < count_; ++i)
            events_[i].continuation = An1xInitWriteObserver::Continuation{pc & 0xffffff, opcode, ccr, cycle};
        pending_ = 0;
    }
    bool pending() const { return pending_ != 0; }
    std::span<const Event> events() const { return {events_.data(), count_}; }
    unsigned event_group(std::size_t index) const { return groups_[index]; }
private:
    std::array<Event, 3 * per_group> events_{};
    std::array<unsigned, 3 * per_group> groups_{};
    std::array<std::size_t, 3> counts_{};
    std::size_t count_ = 0, pending_ = 0;
};
}
