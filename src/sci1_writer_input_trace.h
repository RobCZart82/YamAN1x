// Bounded observation of the input to the selected SCI1 operand write.
#pragma once
#include <array>
#include <cstddef>
#include <cstdint>

namespace yamanix {
class Sci1WriterInputTrace {
public:
    static constexpr std::uint32_t source = 0x2298ff, destination = 0x2301d1;
    static constexpr std::uint64_t first = 86732198, last = 86732220;
    static constexpr std::size_t capacity = 8;
    struct Dispatch {
        std::uint32_t pc; std::uint16_t opcode; std::uint8_t ccr;
        std::uint64_t cycle; std::array<std::uint16_t, 16> registers;
    };
    struct Access {
        bool write; std::uint32_t address, pc; std::uint16_t mask;
        std::uint8_t value, ccr; std::uint64_t cycle;
    };
    static constexpr bool selected(std::uint32_t pc, std::uint64_t cycle) {
        return cycle >= first && cycle <= last &&
            (pc == 0xce2a || pc == 0xce30 || pc == 0xce34 || pc == 0xce3a);
    }
    bool wants_access(bool write, std::uint32_t aligned, std::uint16_t mask, std::uint64_t cycle) const {
        return cycle >= first && cycle <= last && (mask & 0x00ff) &&
            aligned == ((write ? destination : source) & ~std::uint32_t(1));
    }
    void dispatch(std::uint32_t pc, std::uint16_t opcode, std::uint8_t ccr, std::uint64_t cycle,
                  const std::uint16_t *registers) {
        if (!selected(pc, cycle)) return;
        if (dispatch_count_ == capacity) { ++dropped_; return; }
        auto &event = dispatches_[dispatch_count_++];
        event.pc = pc; event.opcode = opcode; event.ccr = ccr; event.cycle = cycle;
        for (std::size_t i = 0; i < event.registers.size(); ++i) event.registers[i] = registers[i];
    }
    void access(bool write, std::uint32_t aligned, std::uint16_t data, std::uint16_t mask,
                std::uint32_t pc, std::uint8_t ccr, std::uint64_t cycle) {
        if (!wants_access(write, aligned, mask, cycle)) return;
        if (access_count_ == capacity) { ++dropped_; return; }
        accesses_[access_count_++] = {write, aligned + 1, pc & 0xffffff, mask,
                                     std::uint8_t(data), ccr, cycle};
    }
    std::size_t dispatch_count() const { return dispatch_count_; }
    std::size_t access_count() const { return access_count_; }
    std::size_t dropped() const { return dropped_; }
    const Dispatch &dispatch_at(std::size_t i) const { return dispatches_[i]; }
    const Access &access_at(std::size_t i) const { return accesses_[i]; }
private:
    std::array<Dispatch, capacity> dispatches_{};
    std::array<Access, capacity> accesses_{};
    std::size_t dispatch_count_ = 0, access_count_ = 0, dropped_ = 0;
};
}
