#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <exception>
#include <limits>
#include <map>
#include <utility>

namespace timetables {
using U = std::uint64_t;
using M = std::uint32_t;
using Wide = __uint128_t;
constexpr unsigned layers = 30;
inline unsigned first(U x) { return unsigned(__builtin_ctzll(x)); }

struct Word {
    U bits[layers]{};
    unsigned used = 0;
};

// Value layers follow David Eppstein, Lemma 2, FUN 2018.
struct Greedy {
    const U forbid;
    // No predecessor at a negative heap contributes a ban.
    U carry[layers]{};
    unsigned used = 0;
    Greedy(unsigned n, M m) : forbid(1 | (U(m) << 1) | (U(1) << n)) {}

    void generate(Word& out) {
        // Every bit left in free has seen all values below v.
        // There are at most n legal predecessors, hence v never exceeds n.
        U free = ~U(0);
        unsigned v = 0;
        do {
            U candidates = free & ~carry[v], placed = 0, high = 0;
            while (candidates) {
                unsigned p = first(candidates);
                placed |= U(1) << p;
                candidates &= ~(forbid << p);
                // Upper half of forbid << p, including the p = 0 case.
                high |= (forbid >> 1) >> (63 - p);
            }
            carry[v] = high;
            out.bits[v++] = placed;
            free ^= placed; // placed is a subset of free
        } while (free);
        // Retire stale layers in both the carry and the reused word.
        for (unsigned j = v; j < used; ++j) carry[j] = 0;
        for (unsigned j = v; j < out.used; ++j) out.bits[j] = 0;
        used = out.used = v;
    }
};

// The first n heaps in the checkpoint word. Search by the final symbol
// and then require the entire partition into value classes to agree.
struct Anchor {
    U bits[layers];
    unsigned used, last;
    const unsigned n;
    const U mask;

    explicit Anchor(unsigned width) : n(width), mask((U(1) << n) - 1) {}

    void set(const Word& w) {
        used = 0;
        last = 0;
        for (unsigned v = 0; v < w.used; ++v) {
            const U x = bits[v] = w.bits[v] & mask;
            if (x) used = v + 1;
            if (x >> (n - 1)) last = v;
        }
    }

    template<bool initial>
    unsigned search(const Word& prev, const Word& cur) const {
        U ends = cur.bits[last];
        if constexpr (initial) ends &= ~mask;
        while (ends) {
            unsigned end = first(ends);
            unsigned v = 0;
            for (; v < used; ++v) {
                U x;
                if constexpr (initial) x = cur.bits[v] >> (end + 1 - n);
                else {
                    Wide pair = (Wide(cur.bits[v]) << 64) | prev.bits[v];
                    x = U(pair >> (65 + end - n));
                }
                if ((x & mask) != bits[v]) break;
            }
            // Matching maps cover every position, ruling out extra values.
            if (v == used) return end;
            ends &= ends - 1;
        }
        return 64;
    }
};

// An epoch counts words in 192 bits. There are fewer than 2^143
// complete states and each epoch doubles, so the high limb cannot wrap.
struct Length {
    U lo = 1;
    Wide hi = 0;
    void twice() {
        hi = (hi << 1) | (lo >> 63);
        lo <<= 1;
    }
};

// The endpoint is inclusive. Check the quotient before multiplication.
// At word 2^26 the subtraction can still bring d back into range.
static M distance(U word, Wide wraps, unsigned end, unsigned n) {
    if (wraps || word > (U(1) << 26)) return 0;
    const U d = 64 * word + end + 1 - n;
    return d <= UINT32_MAX ? M(d) : 0;
}

// Zero signals a proven period outside the output representation.
static M period(unsigned n, M m) {
    Greedy game(n,m);
    Word a,b;
    Word *cur = &a, *prev = &b;
    Anchor anchor(n);
    Length span;
    for (;;) {
        game.generate(*cur);
        anchor.set(*cur);
        unsigned e = anchor.search<true>(*prev,*cur);
        if (e < 64) return e + 1 - n;
        U word = 1;
        Wide wraps = 0;
        while (word != span.lo || wraps != span.hi) {
            std::swap(cur,prev);
            game.generate(*cur);
            e = anchor.search<false>(*prev,*cur);
            if (e < 64) return distance(word,wraps,e,n);
            if (++word == 0) ++wraps;
        }
        span.twice();
    }
}
} // namespace timetables

#ifndef TIMETABLES_TEST
namespace timetables {
static_assert(std::numeric_limits<unsigned>::digits == 32, "32-bit unsigned required");
static_assert(sizeof(M) == 4, "four-byte periods required");

static bool decimal(const char* s, M& result) {
    if (!*s) return false;
    M x = 0;
    for (; *s; ++s) {
        if (*s < '0' || *s > '9') return false;
        M digit = M(*s - '0');
        if (x > (UINT32_MAX - digit) / 10) return false;
        x = 10 * x + digit;
    }
    result = x;
    return true;
}

struct Output {
    std::FILE* file = nullptr;
    unsigned char bytes[16384];
    unsigned filled = 0;
    ~Output() { if (file) std::fclose(file); }

    bool flush() {
        if (!filled) return true;
        unsigned size = std::exchange(filled, 0u);
        return std::fwrite(bytes, 1, size, file) == size && !std::ferror(file);
    }
    bool put(M p) {
        bytes[filled++] = static_cast<unsigned char>(p);
        bytes[filled++] = static_cast<unsigned char>(p >> 8);
        bytes[filled++] = static_cast<unsigned char>(p >> 16);
        bytes[filled++] = static_cast<unsigned char>(p >> 24);
        return filled != sizeof(bytes) || flush();
    }
    bool finish() {
        if (!file) return true;
        bool ok = flush() && std::fflush(file) == 0 && !std::ferror(file);
        return std::fclose(std::exchange(file, nullptr)) == 0 && ok;
    }
};

static int error(const char* message) {
    std::fprintf(stderr, "%s\n", message);
    return EXIT_FAILURE;
}

static int run(int argc, char** argv) {
    M n, lo, hi;
    if ((argc != 4 && argc != 5) || !decimal(argv[1],n) ||
        !decimal(argv[2],lo) || !decimal(argv[3],hi) ||
        n < 1 || n > 29 || lo >= hi || hi > (M(1) << (n-1)))
        return error("expected WIDTH FIRST STOP [OUT] with a nonempty in-bounds decimal range");
    Output out;
    if (argc == 5) {
        out.file = std::fopen(argv[4], "wbx");
        if (!out.file) return error("cannot create a new output file");
    }
    constexpr unsigned common = 1024;
    // At most 2^28 games, so all counts and the one-past mask fit.
    M histogram[common]{};
    std::map<M,M> larger;
    M best = 0, witness = 0, ties = 0;
    for (M m = lo; m < hi; ++m) {
        const M p = period(n,m);
        if (!p) return error("least period exceeds 32 bits");
        if (out.file && !out.put(p)) return error("short binary write");
        if (p < common) ++histogram[p];
        else ++larger[p];
        if (p > best) {
            best = p;
            witness = m;
            ties = 1;
        } else if (p == best) ++ties;
    }
    if (!out.finish()) return error("binary output failed");
    if (std::printf("%u %u %u %u %u %u %u\n",n,lo,hi,hi-lo,best,witness,ties) < 0)
        return error("summary write failed");
    for (M p = 1; p < common; ++p)
        if (histogram[p] && std::printf("%u %u\n",p,histogram[p]) < 0)
            return error("histogram write failed");
    for (const auto& bin : larger)
        if (std::printf("%u %u\n",bin.first,bin.second) < 0)
            return error("histogram write failed");
    if (std::fflush(stdout) || std::ferror(stdout) || std::fclose(stdout))
        return error("standard output failed");
    return EXIT_SUCCESS;
}
} // namespace timetables

int main(int argc, char** argv) {
    try { return timetables::run(argc,argv); }
    catch (const std::exception&) { return timetables::error("calculation failed"); }
}
#endif
