// Last observed E5 value change before the selected SCI1 source load.
#pragma once
#include <array>
#include <cstddef>
#include <cstdint>

namespace yamanix {
class Sci1E5OriginTrace {
public:
    static constexpr std::uint64_t target_cycle = 76549268;
    struct Dispatch {
        std::uint32_t pc = 0;
        std::uint16_t opcode = 0;
        std::uint8_t ccr = 0;
        std::uint64_t cycle = 0;
        std::array<std::uint16_t, 16> registers{};
    };
    struct Read {
        std::uint32_t address;
        std::uint16_t value, mask;
        std::uint64_t cycle;
        bool operator==(const Read &) const = default;
    };
    void read(std::uint32_t address, std::uint16_t value, std::uint16_t mask, std::uint64_t cycle) {
        if (address < 0x2301aa || address > 0x2301ac || cycle < 76547540 || cycle > 76547550) return;
        if (read_count_ == reads_.size()) { ++dropped_; return; }
        reads_[read_count_++] = {address, value, mask, cycle};
    }
    std::size_t read_count() const { return read_count_; }
    std::size_t dropped() const { return dropped_; }
    const Read &read_at(std::size_t i) const { return reads_[i]; }
    void dispatch(std::uint32_t pc, std::uint16_t opcode, std::uint8_t ccr,
                  std::uint64_t cycle, const std::uint16_t *registers) {
        if (reached_) return;
        Dispatch current;
        current.pc = pc; current.opcode = opcode; current.ccr = ccr; current.cycle = cycle;
        for (std::size_t i = 0; i < current.registers.size(); ++i) current.registers[i] = registers[i];
        if (has_previous_ && previous_.registers[13] != current.registers[13]) {
            before_ = previous_; after_ = current; has_change_ = true;
        }
        if (cycle >= target_cycle) {
            target_ = current;
            has_predecessor_ = has_previous_;
            predecessor_ = previous_;
            reached_ = true;
            return;
        }
        previous_ = current; has_previous_ = true;
    }
    bool reached() const { return reached_; }
    const Dispatch *before() const { return has_change_ ? &before_ : nullptr; }
    const Dispatch *after() const { return has_change_ ? &after_ : nullptr; }
    const Dispatch *predecessor() const { return has_predecessor_ ? &predecessor_ : nullptr; }
    const Dispatch *target() const { return reached_ ? &target_ : nullptr; }
private:
    std::array<Read, 2> reads_{};
    std::size_t read_count_ = 0, dropped_ = 0;
    Dispatch previous_{}, before_{}, after_{}, predecessor_{}, target_{};
    bool has_previous_ = false, has_change_ = false, has_predecessor_ = false, reached_ = false;
};
}
