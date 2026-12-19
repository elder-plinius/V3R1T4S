// A389690(26), a separate exhaustive verifier. C++17, no external inputs except
// the candidate object. Cycle test after Gabriel Nivasch, Cycle detection using
// a stack, https://www.gabrielnivasch.org/fun/cycle-detection
#include <cstdint>
#include <cstring>
#include <fstream>
#include <iostream>
#include <iterator>
#include <map>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

using word = std::uint32_t;
using pos = std::size_t;
constexpr unsigned width = 26;
constexpr word choices = word(1) << (width - 1);

struct States {
    std::vector<unsigned char> symbols;
    std::vector<pos> pending;
    pos period(unsigned n, word moves) {
        symbols.clear();
        pending.clear();
        // Before each heap, bit d-1 records the value d heaps ago.
        // Unfilled positions belong to no value. Bits above n are ignored.
        word ages[width + 1] = {};
        for (;;) {
            unsigned g = 0;
            while (g <= n && (moves & ages[g])) ++g;
            if (g > n) throw std::logic_error("too many option values");
            for (word& row : ages) row <<= 1;
            ages[g] |= 1;
            symbols.push_back(static_cast<unsigned char>(g));
            if (symbols.size() < n) continue;
            const pos here = symbols.size() - n;
            // Strictly increasing lexicographic order of complete words.
            while (!pending.empty()) {
                const pos past = pending.back();
                const int order = std::memcmp(&symbols[past], &symbols[here], n);
                if (order == 0) return here - past;
                if (order < 0) break;
                pending.pop_back();
            }
            pending.push_back(here);
        }
    }
};

// Slow specification check for small games. No representation shared
// with the age masks or with the increasing stack.
pos direct(unsigned n, word moves) {
    std::map<std::vector<unsigned>, pos> first;
    std::vector<unsigned> values;
    for (;;) {
        bool seen[width + 1] = {};
        for (unsigned d = 1; d <= n && d <= values.size(); ++d)
            if ((moves >> (d-1)) & 1) seen[values[values.size()-d]] = true;
        unsigned g = 0;
        while (g <= n && seen[g]) ++g;
        if (g > n) throw std::logic_error("too many option values");
        values.push_back(g);
        if (values.size() < n) continue;
        std::vector<unsigned> key(values.end()-n, values.end());
        auto saved = first.emplace(key, values.size());
        if (!saved.second) return values.size() - saved.first->second;
    }
}

void self_test(States& s) {
    word total = 0;
    for (unsigned n = 1; n <= 12; ++n) {
        for (word set = word(1) << (n-1); set < (word(1) << n); ++set) {
            if (s.period(n, set) != direct(n, set))
                throw std::logic_error("small game disagreement");
            ++total;
        }
    }
    for (word set : {choices, choices*2-1, choices+10048978, choices+31281558})
        if (s.period(width, set) != direct(width, set))
            throw std::logic_error("boundary or witness disagreement");
    std::cout << "direct comparison " << total << " small games, four width-26 cases\n";
}

std::string calculate(States& s, word count) {
    std::map<pos, word> bins;
    pos longest = 0;
    word witness = 0;
    for (word i = 0; i < count; ++i) {
        // Descending order. Replace on ties to give the least mask.
        const word set = (choices*2 - 1) - i;
        const pos period = s.period(width, set);
        if (period == 0) throw std::logic_error("empty cycle");
        ++bins[period];
        if (period >= longest) {
            longest = period;
            witness = set;
        }
        if ((i+1) % (1u<<20) == 0)
            std::cerr << "checked " << (i+1) << " of " << count << '\n';
    }
    std::cout << "sets " << count << " bins " << bins.size() << " maximum "
              << longest << " occurrences " << bins.at(longest) << '\n';
    std::ostringstream out;
    out << "sequence A389690\nn " << width << "\nvalue " << longest
        << "\nsets " << count << "\nmaximising";
    for (unsigned d = 1; d <= width; ++d)
        if ((witness >> (d-1)) & 1) out << " " << d;
    out << "\nhistogram " << bins.size() << "\n";
    for (const auto& bin : bins) out << bin.first << " " << bin.second << "\n";
    return out.str();
}

int main(int argc, char** argv) {
    try {
        if (argc != 2) throw std::invalid_argument("give the object file or --pilot");
        States states;
        self_test(states);
        if (std::string(argv[1]) == "--pilot") {
            calculate(states, 1u << 17);
            std::cout << "pilot only\n";
            return 0;
        }
        std::ifstream file(argv[1], std::ios::binary);
        if (!file) throw std::runtime_error("object missing");
        const std::string check = calculate(states, choices);
        const std::string object((std::istreambuf_iterator<char>(file)),
                                 std::istreambuf_iterator<char>());
        if (file.bad() || check != object) throw std::runtime_error("object differs");
        std::cout << "PASS\n";
        return 0;
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        std::cout << "FAIL\n";
        return 1;
    }
}
