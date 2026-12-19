// Standalone selector observer for disposable probe builds only.
#pragma once
#include <array>
#include <vector>
#include <cstddef>
#include <cstdint>

namespace yamanix {
class Sci1SourceWriterTrace {
public:
    static constexpr std::size_t capacity = 70000;
    static constexpr std::uint64_t first = 0, last = 89999999;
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
        if (pc == 0x03c734 && (registers[0] & 255) != 1) active_ = true;
        if (!active_) return;
        const bool resumed = previous_.pc == 0x03c900;
        Dispatch current{pc, opcode, ccr, cycle, {}};
        for (std::size_t i = 0; i < 16; ++i) current.registers[i] = registers[i];
        if (pc == 0x03c734 || pc == 0x03c748 || previous_.pc == 0x03c748 ||
                pc == 0x03c900 || resumed)
            append(current);
        if (resumed) active_ = false;
        previous_ = current;
    }
    std::size_t count() const { return count_; }
    std::size_t dropped() const { return dropped_; }
    const Dispatch &event(std::size_t i) const { return events_[i]; }
private:
    bool active_ = false;
    Dispatch previous_{};
    void append(const Dispatch &event) {
        if (count_ == capacity) ++dropped_;
        else events_[count_++] = event;
    }
    std::vector<Dispatch> events_ = std::vector<Dispatch>(capacity);
    std::size_t count_ = 0, dropped_ = 0;
};
}
