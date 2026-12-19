// Bounded dispatch context for the observed write to the SCI1 source byte.
#pragma once
#include <array>
#include <vector>
#include <cstddef>
#include <cstdint>

namespace yamanix {
class Sci1SourceWriterTrace {
public:
    static constexpr std::size_t capacity = 70000;

    struct Dispatch {
        std::uint32_t pc;
        std::uint16_t opcode;
        std::uint8_t ccr;
        std::uint64_t cycle;
        std::array<std::uint16_t, 16> registers;
    };
    static constexpr bool selected(std::uint64_t cycle) {
        // Six RTEs before selector entry and two BEQs before interrupt entry.
        for (auto end : {71599280u, 72495278u, 73116052u, 77980048u, 81007274u, 83727290u})
            if (cycle >= end - 16000 && cycle <= end + 16) return true;
        for (auto start : {72110390u, 73614390u})
            if (cycle >= start - 4 && cycle <= start + 16000) return true;
        return false;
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
    std::vector<Dispatch> events_ = std::vector<Dispatch>(capacity);
    std::size_t count_ = 0, dropped_ = 0;
};
}
