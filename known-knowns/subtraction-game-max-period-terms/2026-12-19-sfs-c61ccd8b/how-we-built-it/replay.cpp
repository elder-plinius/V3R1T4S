// C++17. One process, half-open ranges of lower-move masks.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <exception>
#include <limits>
#include <map>
#include <stdexcept>
#include <vector>

namespace {
using std::size_t;
using std::uint32_t;
using std::uint64_t;
using std::uint8_t;
// Extended locally from the public n<=26 replay source, draft #1515.
constexpr unsigned max_n = 27;
static_assert(max_n < 32, "moves, mex and calendar must fit");
static_assert(sizeof(uint8_t) == 1, "one byte per nimber");
constexpr size_t none = std::numeric_limits<size_t>::max();

#ifdef REPLAY_FORCE_COLLISIONS
constexpr size_t buckets = 1;
size_t index_of(uint64_t) { return 0; }
#else
constexpr unsigned index_bits = 11;
constexpr size_t buckets = size_t{1} << index_bits;
size_t index_of(uint64_t suffix) {
    // Unsigned multiplication wraps by design. Every collision is checked.
    return (suffix * UINT64_C(11400714819323198485)) >> (64 - index_bits);
}
#endif

uint32_t decimal(const char *s) {
    if (!*s) throw std::invalid_argument("missing decimal argument");
    uint32_t value = 0;
    for (; *s; ++s) {
        if (*s < '0' || *s > '9') throw std::invalid_argument("invalid decimal");
        const unsigned digit = *s - '0';
        if (value > (UINT32_MAX - digit) / 10)
            throw std::overflow_error("decimal out of range");
        value = 10 * value + digit;
    }
    return value;
}

unsigned mex(uint32_t options) {
    // At most 27 legal moves, so at least one bit of the complement is set.
#if (defined(__GNUC__) || defined(__clang__)) && !defined(REPLAY_PORTABLE_MEX)
    return static_cast<unsigned>(__builtin_ctzll(~uint64_t(options)));
#else
    unsigned v = 0;
    while (options & (uint32_t{1} << v)) ++v;
    return v;
#endif
}

struct Tip {
    size_t last;
    uint32_t generation;
};
struct Candidate {
    uint64_t suffix;
    size_t previous;
};

class Replay {
    const unsigned n;
    const uint64_t keep;
    std::array<Tip, buckets> tips{};
    uint32_t epoch = 0;
    std::vector<uint8_t> stream;
    std::vector<Candidate> positions;

    void grow() {
        const size_t limit = std::min(stream.max_size(), positions.max_size());
        const size_t old = stream.size();
        if (old >= limit) throw std::length_error("out of index space");
        const size_t next = old > limit / 2 ? limit : old * 2;
        positions.resize(next);
        stream.resize(next);
    }

public:
    explicit Replay(unsigned width)
        : n(width), keep((uint64_t{1} << (5 * std::min(width, 12u))) - 1),
          stream(1024), positions(1024) {
        if (!width || width > max_n) throw std::invalid_argument("invalid width");
    }

    size_t period(uint32_t mask) {
        if (mask >= (uint32_t{1} << (n - 1)))
            throw std::invalid_argument("invalid mask");
        std::array<unsigned, max_n> moves;
        unsigned count = 0;
        for (unsigned d = 1; d < n; ++d)
            if (mask & (uint32_t{1} << (d - 1))) moves[count++] = d;
        moves[count++] = n;

        // Calls may repeat masks in the callable interface. Epoch zero marks
        // untouched buckets. No position outside this call is reachable.
        if (++epoch == 0) {
            tips.fill(Tip{});
            ++epoch;
        }
        const uint32_t generation = epoch;
        std::array<uint32_t, 32> calendar{};
        uint64_t suffix = 0;
        for (size_t i = 0; ; ++i) {
            if (i == stream.size()) grow();
            const unsigned slot = static_cast<unsigned>(i & 31u);
            const unsigned value = mex(calendar[slot]);
            calendar[slot] = 0;
            const uint32_t bit = uint32_t{1} << value;
            for (unsigned k = 0; k < count; ++k)
                calendar[(slot + moves[k]) & 31u] |= bit;

            stream[i] = static_cast<uint8_t>(value);
            suffix = ((suffix << 5) | value) & keep;
            if (i < n - 1) continue;

            // A suffix only selects candidates. The first equal full window
            // closes the deterministic cycle at its least period.
            Tip &tip = tips[index_of(suffix)];
            const size_t first = tip.generation == generation ? tip.last : none;
            const size_t start = i - (n - 1);
            for (size_t end = first; end != none; end = positions[end].previous) {
                if (positions[end].suffix != suffix) continue;
                const size_t earlier = end - (n - 1);
                if (std::memcmp(&stream[start], &stream[earlier], n) == 0)
                    return i - end;
            }
            positions[i] = {suffix, first};
            tip = {i, generation};
        }
    }
};

int run(int argc, char **argv) {
    if (argc != 4) throw std::invalid_argument("usage: replay n low high");
    const uint32_t n = decimal(argv[1]);
    const uint32_t low = decimal(argv[2]);
    const uint32_t high = decimal(argv[3]);
    if (!n || n > max_n || low >= high || high > (uint32_t{1} << (n - 1)))
        throw std::invalid_argument("expected 1<=n<=27 and 0<=low<high<=2^(n-1)");
    Replay replay(n);
    std::map<size_t, uint32_t> histogram;
    size_t best = 0;
    uint32_t witness = low;
    uint32_t completed = 0;
    for (uint32_t mask = low; mask < high; ++mask) {
        const size_t p = replay.period(mask);
        ++histogram[p];
        ++completed;
        if (p > best) {
            best = p;
            witness = mask;
        }
    }
    if (completed != high - low || !best) throw std::runtime_error("incomplete");
    std::printf("%u %u %u %u %zu %u %u\n",
                unsigned(n), unsigned(low), unsigned(high), unsigned(completed),
                best, unsigned(witness), unsigned(histogram.at(best)));
    for (const auto &item : histogram)
        std::printf("%zu %u\n", item.first, unsigned(item.second));
    if (std::fflush(stdout) || std::ferror(stdout))
        throw std::runtime_error("stdout write failed");
    return 0;
}
} // namespace

int main(int argc, char **argv) {
    try {
        return run(argc, argv);
    } catch (const std::exception &e) {
        std::fprintf(stderr, "replay: %s\n", e.what());
        return 1;
    }
}
