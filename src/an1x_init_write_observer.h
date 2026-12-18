#pragma once
#include <array>
#include <cstddef>
#include <cstdint>
#include <optional>
#include <span>

namespace yamanix {
// Bounded research capture of ADC and SCI configuration writes after the
// measured first timer IRQ. No device state is read or changed by this observer.
class An1xInitWriteObserver {
public:
    static constexpr uint64_t first_cycle = 65442118;
    static constexpr std::size_t capacity = 32;
    explicit An1xInitWriteObserver(uint64_t first = first_cycle, uint64_t last = UINT64_MAX)
        : first_(first), last_(last) {}
    uint64_t first() const { return first_; }
    uint64_t last() const { return last_; }
    struct Cpu { uint32_t pc; uint16_t opcode; uint8_t ccr; };
    struct Continuation { uint32_t pc; uint16_t opcode; uint8_t ccr; uint64_t cycle; };
    struct Event {
        uint32_t address;
        uint16_t data, mask;
        uint32_t pc;
        uint8_t ccr;
        uint64_t cycle;
        std::optional<Continuation> continuation;
    };

    static bool selected(uint32_t address, uint16_t mask) {
        return mask && (address == 0xffffb0 || address == 0xffffb8 ||
            ((address == 0xffffb2 || address == 0xffffba || address == 0xffffe8) && (mask & 0xff00)));
    }
    bool wants(uint32_t raw, unsigned width, uint64_t cycle) const {
        const auto address = (raw & 0xffffff) & ~uint32_t(1);
        const uint16_t mask = width == 2 ? 0xffff : (raw & 1 ? 0x00ff : 0xff00);
        return (width == 1 || width == 2) && cycle >= first_ && cycle <= last_ &&
            count_ < capacity && selected(address, mask);
    }
    void write(uint32_t raw, unsigned width, uint16_t value, uint64_t cycle, Cpu cpu) {
        if (!wants(raw, width, cycle)) return;
        const auto address = (raw & 0xffffff) & ~uint32_t(1);
        const uint16_t mask = width == 2 ? 0xffff : (raw & 1 ? 0x00ff : 0xff00);
        const uint16_t data = width == 2 ? value : uint16_t((value & 0xff) << (raw & 1 ? 0 : 8));
        events_[count_++] = {address, uint16_t(data & mask), mask, cpu.pc & 0xffffff, cpu.ccr, cycle, {}};
        ++pending_;
    }
    void dispatch(uint32_t pc, uint16_t opcode, uint8_t ccr, uint64_t cycle) {
        for (std::size_t i = count_ - pending_; i < count_; ++i)
            events_[i].continuation = Continuation{pc & 0xffffff, opcode, ccr, cycle};
        pending_ = 0;
    }
    bool pending() const { return pending_ != 0; }
    std::span<const Event> events() const { return {events_.data(), count_}; }
private:
    uint64_t first_, last_;
    std::array<Event, capacity> events_{};
    std::size_t count_ = 0, pending_ = 0;
};
}
