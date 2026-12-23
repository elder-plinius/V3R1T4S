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
// Provenance: adapted only from local previous.cpp, an independent extension
// of published draft #1521 (width 27, with earlier lineage in draft #1515).
// Width 29 retains the same scheduled mex and full-window replay.
constexpr unsigned max_n = 29;
static_assert(max_n < 32, "moves, mex and calendar must fit");
static_assert(5 * 12 < std::numeric_limits<uint64_t>::digits, "suffix shift must fit");
static_assert(std::numeric_limits<unsigned>::digits >= 32, "decimal output needs 32 bits");
static_assert(std::numeric_limits<size_t>::digits >= 32, "index space");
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
        const unsigned digit = static_cast<unsigned>(*s - '0');
        if (value > (UINT32_MAX - digit) / 10)
            throw std::overflow_error("decimal out of range");
        value = 10 * value + digit;
    }
    return value;
}

unsigned mex(uint32_t options) {
    // At most 29 legal moves, so at least one bit of the complement is set.
#if (defined(__GNUC__) || defined(__clang__)) && !defined(REPLAY_PORTABLE_MEX)
    return static_cast<unsigned>(__builtin_ctzll(~uint64_t(options)));
#else
    unsigned v = 0;
    while (options & 1u) {
        ++v;
        options >>= 1;
    }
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
        // Every move lies in [1,29]. Within the next 32 slots each
        // target has a unique absolute heap. Clear the current slot
        // after reading it and before the next circuit starts.
        std::array<uint32_t, 32> calendar{};
        uint64_t suffix = 0;
        for (size_t i = 0; ; ++i) {
            if (i == stream.size()) grow();
            const unsigned slot = static_cast<unsigned>(i & 31u);
            const unsigned value = mex(calendar[slot]);
            calendar[slot] = 0;
            // The mex is at most count <= 29. Every scheduled bit fits.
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

std::array<uint8_t, 4> encode_period(size_t p) {
    if (!p || p > UINT32_MAX)
        throw std::overflow_error("period outside positive uint32 range");
    return {static_cast<uint8_t>(p), static_cast<uint8_t>(p >> 8),
            static_cast<uint8_t>(p >> 16), static_cast<uint8_t>(p >> 24)};
}

class Labels {
    std::FILE *file = nullptr;
    std::array<uint8_t, 16384> bytes;
    size_t used = 0;

    void drain() {
        if (used && std::fwrite(bytes.data(), 1, used, file) != used)
            throw std::runtime_error("period write failed");
        used = 0;
    }

public:
    explicit Labels(const char *path) {
        if (!path) return;
        file = std::fopen(path, "wbx");  // exclusive create, refuse any old output
        if (!file) throw std::runtime_error("cannot create new period file");
    }

    Labels(const Labels&) = delete;
    Labels& operator=(const Labels&) = delete;

    ~Labels() {
        // Only reached with file still open while propagating a failure.
        if (file && std::fclose(file))
            std::fprintf(stderr, "replay: period close also failed\n");
    }

    void append(size_t p) {
        const auto word = encode_period(p);
        if (!file) return;
        std::memcpy(bytes.data() + used, word.data(), word.size());
        used += word.size();
        if (used == bytes.size()) drain();
    }

    void finish() {
        if (!file) return;
        drain();
        const bool failed = std::fflush(file) || std::ferror(file);
        const int closed = std::fclose(file);
        file = nullptr;
        if (failed || closed)
            throw std::runtime_error("period flush or close failed");
    }
};

int run(int argc, char **argv) {
    if (argc != 4 && argc != 5)
        throw std::invalid_argument("usage: replay WIDTH FIRST STOP [OUT]");
    const uint32_t n = decimal(argv[1]);
    const uint32_t low = decimal(argv[2]);
    const uint32_t high = decimal(argv[3]);
    if (!n || n > max_n || low >= high || high > (uint32_t{1} << (n - 1)))
        throw std::invalid_argument("expected 1<=n<=29 and 0<=low<high<=2^(n-1)");
    Replay replay(n);
    Labels labels(argc == 5 ? argv[4] : nullptr);
    std::map<size_t, uint32_t> histogram;
    size_t best = 0;
    uint32_t witness = low;
    uint32_t completed = 0;
    for (uint32_t mask = low; mask < high; ++mask) {
        const size_t p = replay.period(mask);
        labels.append(p);
        ++histogram[p];
        ++completed;
        if (p > best) {
            best = p;
            witness = mask;
        }
    }
    if (completed != high - low || !best) throw std::runtime_error("incomplete");
    labels.finish();
    if (std::printf("%u %u %u %u %zu %u %u\n",
                    unsigned(n), unsigned(low), unsigned(high), unsigned(completed),
                    best, unsigned(witness), unsigned(histogram.at(best))) < 0)
        throw std::runtime_error("header write failed");
    for (const auto &item : histogram)
        if (std::printf("%zu %u\n", item.first, unsigned(item.second)) < 0)
            throw std::runtime_error("histogram write failed");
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
