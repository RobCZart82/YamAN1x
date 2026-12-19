// Observe the selected NVRAM byte until the SCI1 caller consumes it.
#pragma once
#include <cstdint>
#include <optional>

namespace yamanix {
class Sci1OperandOriginTrace {
public:
    static constexpr std::uint32_t address = 0x2301d1;
    static constexpr std::uint64_t read_cycle = 86732226;
    struct Access {
        std::uint16_t data, mask;
        std::uint32_t pc;
        std::uint8_t ccr;
        std::uint64_t cycle;
        std::uint8_t value() const { return std::uint8_t(data); }
    };
    bool wants_write(std::uint32_t aligned, std::uint16_t mask, std::uint64_t cycle) const {
        return !read_ && aligned == (address & ~std::uint32_t(1)) && (mask & 0x00ff) &&
               cycle <= read_cycle;
    }
    void write(std::uint32_t aligned, std::uint16_t data, std::uint16_t mask,
               std::uint32_t pc, std::uint8_t ccr, std::uint64_t cycle) {
        if (!wants_write(aligned, mask, cycle)) return;
        ++writes_;
        last_ = Access{std::uint16_t(data & mask), mask, pc & 0xffffff, ccr, cycle};
    }
    void read(std::uint32_t aligned, std::uint16_t data, std::uint16_t mask, std::uint64_t cycle) {
        if (aligned != (address & ~std::uint32_t(1)) || !(mask & 0x00ff) || cycle != read_cycle) return;
        ++reads_;
        if (!read_) read_ = Access{std::uint16_t(data & 0x00ff), 0x00ff, 0, 0, cycle};
    }
    std::uint64_t writes() const { return writes_; }
    std::uint64_t reads() const { return reads_; }
    const std::optional<Access>& last_write() const { return last_; }
    const std::optional<Access>& selected_read() const { return read_; }
private:
    std::uint64_t writes_ = 0, reads_ = 0;
    std::optional<Access> last_, read_;
};
}
