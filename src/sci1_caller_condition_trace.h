// Bounded research snapshots of the observed SCI1 caller condition.
#pragma once
#include <array>
#include <cstddef>
#include <cstdint>

namespace yamanix {
class Sci1CallerConditionTrace {
public:
    static constexpr std::size_t capacity = 16;
    struct Read { std::uint32_t address; std::uint8_t value; std::uint64_t cycle; };
    struct Event {
        std::uint32_t pc;
        std::uint16_t opcode;
        std::uint8_t ccr;
        std::uint64_t cycle;
        std::array<std::uint16_t, 16> registers;
    };
    static constexpr bool selected(std::uint32_t pc) {
        return pc == 0x00ce3a || pc == 0x00ce3e || pc == 0x00ce40 ||
               pc == 0x00ce42 || pc == 0x00ce56 || pc == 0x00ce90;
    }
    void observe(std::uint32_t pc, std::uint16_t opcode, std::uint8_t ccr,
                 std::uint64_t cycle, const std::uint16_t *registers) {
        if (!selected(pc) || cycle < 86732220 || cycle > 86732240) return;
        if (count_ == capacity) { ++dropped_; return; }
        auto &event = events_[count_++];
        event.pc = pc; event.opcode = opcode; event.ccr = ccr; event.cycle = cycle;
        for (std::size_t i = 0; i < event.registers.size(); ++i) event.registers[i] = registers[i];
    }
    void read(std::uint32_t address, std::uint8_t value, std::uint64_t cycle) {
        if (address != 0x2301d1 || cycle < 86732220 || cycle > 86732226) return;
        if (read_count_ == reads_.size()) { ++dropped_; return; }
        reads_[read_count_++] = {address, value, cycle};
    }
    std::size_t read_count() const { return read_count_; }
    const Read &read_event(std::size_t index) const { return reads_[index]; }
    std::size_t count() const { return count_; }
    std::size_t dropped() const { return dropped_; }
    const Event &event(std::size_t index) const { return events_[index]; }
private:
    std::array<Event, capacity> events_{};
    std::array<Read, capacity> reads_{};
    std::size_t count_ = 0, read_count_ = 0, dropped_ = 0;
};
}
