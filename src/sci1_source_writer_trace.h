// Bounded dispatch context for the observed write to the SCI1 source byte.
#pragma once
#include <array>
#include <cstddef>
#include <cstdint>

namespace yamanix {
class Sci1SourceWriterTrace {
public:
    static constexpr std::size_t capacity = 8;
    static constexpr std::uint64_t first = 76549268, last = 76549282;
    struct Dispatch {
        std::uint32_t pc;
        std::uint16_t opcode;
        std::uint8_t ccr;
        std::uint64_t cycle;
        std::array<std::uint16_t, 16> registers;
    };
    static constexpr bool selected(std::uint64_t cycle) {
        return cycle >= first && cycle <= last;
    }
    void dispatch(std::uint32_t pc, std::uint16_t opcode, std::uint8_t ccr,
                  std::uint64_t cycle, const std::uint16_t *registers) {
        if (!selected(cycle)) return;
        if (count_ == capacity) { ++dropped_; return; }
        auto &event = events_[count_++];
        event.pc = pc; event.opcode = opcode; event.ccr = ccr; event.cycle = cycle;
        for (std::size_t i = 0; i < event.registers.size(); ++i) event.registers[i] = registers[i];
    }
    std::size_t count() const { return count_; }
    std::size_t dropped() const { return dropped_; }
    const Dispatch &event(std::size_t i) const { return events_[i]; }
private:
    std::array<Dispatch, capacity> events_{};
    std::size_t count_ = 0, dropped_ = 0;
};
}
