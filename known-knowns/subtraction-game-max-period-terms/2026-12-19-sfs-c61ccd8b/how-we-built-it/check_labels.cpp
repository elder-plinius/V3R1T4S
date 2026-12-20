// Pointwise audit. Compile with the two independent source directories in the include path.
#define WINDOW_LIBRARY
#include "window.cpp"
#undef WINDOW_LIBRARY
#define main replay_cli
#include "replay.cpp"
#undef main

#include <iostream>
#include <string>

int main(int argc, char **argv) {
    try {
        if (argc != 2) throw std::invalid_argument("use tiny, swapped or full");
        std::string mode = argv[1];
        if (mode != "tiny" && mode != "swapped" && mode != "full")
            throw std::invalid_argument("unknown mode");
        const unsigned n = (mode == "full" ? 27u : 3u);
        const unsigned total = 1u << (n - 1);
        const unsigned block = std::min(1u << 18, total);
        std::map<std::uint64_t, unsigned> left, right;
        unsigned errors = 0;
        std::uint64_t highest = 0;
        std::vector<unsigned> top;
        Replay replay(n);
        for (unsigned mask = 0; mask < total; ++mask) {
            const std::uint64_t x = period(n,mask);
            // The deliberate fault preserves the complete histogram at n=3.
            const unsigned other = (mode == "swapped" && mask < 2) ? 1-mask : mask;
            const std::uint64_t y = replay.period(other);
            if (x > highest) { highest=x; top.clear(); }
            if (x == highest) top.push_back(mask);
            ++left[x];
            ++right[y];
            if (x != y) {
                if (errors < 5) std::cout << "mismatch " << mask << " " << x << " " << y << "\n";
                ++errors;
            }
            if ((mask + 1) % block == 0) {
                std::cout << "covered " << mask+1 << " errors " << errors << std::endl;
            }
        }
        std::cout << "sets " << total << " bins " << left.size() << " equal_counts "
                  << (left == right) << " mismatches " << errors << "\n";
        if (errors || left != right || !std::cout.good()) return 1;
        for (auto m: top) std::cout << "maximiser " << m << " " << highest << "\n";
        std::cout << "PASS\n";
    } catch (const std::exception &e) {
        std::cerr << e.what() << '\n';
        return 2;
    }
}
