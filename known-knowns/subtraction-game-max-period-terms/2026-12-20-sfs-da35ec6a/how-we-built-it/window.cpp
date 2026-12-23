// Width-29 extension of the local previous.cpp, independently authored
// from published draft #1521. Exact nimber windows for 1 <= n <= 29.
#include <charconv>
#include <climits>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <exception>
#include <limits>
#include <map>
#include <memory>
#include <stdexcept>
#include <system_error>

namespace {
using Word = std::uint32_t;
using Length = std::uint64_t;
constexpr unsigned limit = 29;
static_assert(CHAR_BIT == 8, "eight-bit bytes required for period labels");
static_assert(limit < std::numeric_limits<Word>::digits, "nimber and mask width");
static_assert(std::numeric_limits<unsigned>::digits >= 32, "summary integer width");

// Each one-hot symbol is a bit at its nimber index. Unavailable moves
// address the zero-filled prefix during the first n transitions.
struct History {
    unsigned n, count = 0, start = 0;
    unsigned offset[limit];
    Word ring[2 * limit] = {};

    History(unsigned size, Word lower) : n(size) {
        if (!n || n > limit || lower >= (Word(1) << (n - 1)))
            throw std::invalid_argument("invalid n or mask");
        for (unsigned d = 1; d < n; ++d) {
            if ((lower >> (d - 1)) & 1u) offset[count++] = n - d;
        }
        offset[count++] = 0; // Mandatory subtraction n.
        for (unsigned i = 0; i < n; ++i) step();
    }

    const Word* window() const { return ring + start; }

    void step() {
        const Word* w = window();
        Word seen = 0;
        unsigned j = 0;
#ifndef WINDOW_SCALAR
        for (; j + 4 <= count; j += 4) {
            seen |= w[offset[j]] | w[offset[j+1]] |
                    w[offset[j+2]] | w[offset[j+3]];
        }
#endif
        for (; j < count; ++j) seen |= w[offset[j]];
        // Isolate the least zero bit. At most 29 bits can be set.
        const Word symbol = (~seen) & (seen + 1u);
        ring[start] = ring[start + n] = symbol;
        if (++start == n) start = 0;
    }
};

Length period(unsigned n, Word lower) {
    History h(n, lower);
    Word saved[limit];
    const std::size_t bytes = n * sizeof(Word);
    std::memcpy(saved, h.window(), bytes);
    Length power = 1, distance = 0;
    for (;;) {
        h.step();
        // Each phase starts at zero and ends by 2^63 steps.
        ++distance;
#ifndef WINDOW_NO_FILTER
        if (saved[n-1] == h.window()[n-1] &&
            std::memcmp(saved, h.window(), bytes) == 0) return distance;
#else
        if (std::memcmp(saved, h.window(), bytes) == 0) return distance;
#endif
        if (distance == power) {
            if (power > std::numeric_limits<Length>::max()/2)
                throw std::overflow_error("cycle counter exhausted");
            power *= 2;
            std::memcpy(saved, h.window(), bytes);
            distance = 0;
        }
    }
}

#ifndef WINDOW_LIBRARY
void encode(Length length, unsigned char (&bytes)[4]) {
    if (length > std::numeric_limits<Word>::max())
        throw std::overflow_error("period exceeds unsigned 32-bit label");
    for (unsigned j = 0; j < 4; ++j)
        bytes[j] = static_cast<unsigned char>(length >> (8 * j));
}

Word parse(const char* str) {
    Word x = 0;
    const char* end = str + std::strlen(str);
    auto status = std::from_chars(str, end, x, 10);
    if (status.ec != std::errc{} || status.ptr != end)
        throw std::invalid_argument("expected unsigned decimal integer");
    return x;
}
#endif
} // namespace

#ifndef WINDOW_LIBRARY
int main(int argc, char** argv) {
    try {
        if (argc != 4 && argc != 5)
            throw std::invalid_argument("usage: window WIDTH FIRST STOP [OUT]");
        const Word n = parse(argv[1]), low = parse(argv[2]), high = parse(argv[3]);
        if (n < 1 || n > limit || low >= high || high > (Word(1) << (n-1)))
            throw std::invalid_argument("invalid n or range");
        std::unique_ptr<std::FILE, decltype(&std::fclose)> labels(
            argc == 5 ? std::fopen(argv[4], "wbx") : nullptr, &std::fclose);
        if (argc == 5 && !labels)
            throw std::runtime_error("cannot create new label file");
        std::map<Length, Word> histogram;
        Length maximum = 0;
        Word first = 0, ties = 0, done = 0;
        for (Word mask = low; mask < high; ++mask) {
            const Length length = period(n, mask);
            unsigned char bytes[4];
            encode(length, bytes);
            if (labels && std::fwrite(bytes, 1, sizeof bytes, labels.get()) != sizeof bytes)
                throw std::runtime_error("label write failed");
            ++histogram[length];
            ++done;
            if (length > maximum) {
                maximum = length;
                first = mask;
                ties = 1;
            } else if (length == maximum) {
                ++ties;
            }
        }
        if (done != high - low) throw std::runtime_error("incomplete range");
        if (labels) {
            if (std::fflush(labels.get()) != 0 || std::ferror(labels.get()))
                throw std::runtime_error("label flush failed");
            if (std::fclose(labels.release()) != 0)
                throw std::runtime_error("label close failed");
        }
        if (std::printf("%u %u %u %u %llu %u %u\n", unsigned(n), unsigned(low),
                        unsigned(high), unsigned(done), (unsigned long long)maximum,
                        unsigned(first), unsigned(ties)) < 0)
            throw std::runtime_error("header write failed");
        for (const auto& pair : histogram)
            if (std::printf("%llu %u\n", (unsigned long long)pair.first, unsigned(pair.second)) < 0)
                throw std::runtime_error("histogram write failed");
        if (std::fflush(stdout) != 0 || std::ferror(stdout))
            throw std::runtime_error("summary flush failed");
        return 0;
    } catch (const std::exception& e) {
        std::fprintf(stderr, "window: %s\n", e.what());
        return 1;
    }
}
#endif
