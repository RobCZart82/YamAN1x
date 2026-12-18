#pragma once
#include "an1x_init_write_observer.h"

namespace yamanix {
// Bound each group independently so polling cannot hide later observations.
class An1xResultReadObserver {
public:
    static constexpr uint64_t first_cycle = An1xInitWriteObserver::first_cycle;
    static constexpr std::size_t per_group = 8, capacity = 3 * per_group;
    using Cpu = An1xInitWriteObserver::Cpu;
    using Event = An1xInitWriteObserver::Event;
    using Continuation = An1xInitWriteObserver::Continuation;

    static int group(uint32_t address) {
        if (address >= 0xffffe0 && address <= 0xffffe6 && !(address & 1)) return 0;
        if (address == 0xffffb2 || address == 0xffffba) return 1;
        if (address == 0xffffb4 || address == 0xffffbc) return 2;
        return -1;
    }
    bool wants(uint32_t raw, unsigned width, uint64_t cycle) const {
        const auto address = (raw & 0xffffff) & ~uint32_t(1);
        const int g = group(address);
        return (width == 1 || width == 2) && (width != 2 || !(raw & 1)) &&
            cycle >= first_cycle && g >= 0 && counts_[g] < per_group;
    }
    void read(uint32_t raw, unsigned width, uint16_t value, uint64_t cycle, Cpu cpu) {
        if (!wants(raw, width, cycle)) return;
        const auto address = (raw & 0xffffff) & ~uint32_t(1);
        const uint16_t mask = width == 2 ? 0xffff : (raw & 1 ? 0x00ff : 0xff00);
        const uint16_t data = width == 2 ? value : uint16_t((value & 0xff) << (raw & 1 ? 0 : 8));
        events_[count_++] = {address, uint16_t(data & mask), mask, cpu.pc & 0xffffff, cpu.ccr, cycle, {}};
        ++counts_[group(address)];
        ++pending_;
    }
    void dispatch(uint32_t pc, uint16_t opcode, uint8_t ccr, uint64_t cycle) {
        for (std::size_t i = count_ - pending_; i < count_; ++i)
            events_[i].continuation = Continuation{pc & 0xffffff, opcode, ccr, cycle};
        pending_ = 0;
    }
    bool pending() const { return pending_ != 0; }
    std::span<const Event> events() const { return {events_.data(), count_}; }
    std::size_t count(unsigned group_index) const { return counts_[group_index]; }
private:
    std::array<Event, capacity> events_{};
    std::array<std::size_t, 3> counts_{};
    std::size_t count_ = 0, pending_ = 0;
};
}
