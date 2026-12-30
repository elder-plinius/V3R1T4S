#include <bits/stdc++.h>
#include <thread>
using namespace std;

// Fast flat open-addressing hash map (uint64_t -> uint64_t), key 0 is forbidden (or handled via empty sentinel ~0ULL)
struct FlatMap {
    static constexpr uint64_t EMPTY = ~0ULL;
    struct Slot { uint64_t k; uint64_t v; };
    vector<Slot> tab;
    size_t mask = 0;
    size_t sz = 0;

    void init(size_t pow2_cap) {
        tab.assign(pow2_cap, {EMPTY, 0});
        mask = pow2_cap - 1;
        sz = 0;
    }
    static inline size_t hash64(uint64_t x) {
        x ^= x >> 30;
        x *= 0xbf58476d1ce4e5b9ULL;
        x ^= x >> 27;
        x *= 0x94d049bb133111ebULL;
        x ^= x >> 31;
        return (size_t)x;
    }
    inline void add(uint64_t k, uint64_t delta) {
        size_t i = hash64(k) & mask;
        while (true) {
            if (tab[i].k == k) { tab[i].v += delta; return; }
            if (tab[i].k == EMPTY) { tab[i].k = k; tab[i].v = delta; sz++; return; }
            i = (i + 1) & mask;
        }
    }
    inline uint64_t get(uint64_t k) const {
        size_t i = hash64(k) & mask;
        while (true) {
            if (tab[i].k == k) return tab[i].v;
            if (tab[i].k == EMPTY) return 0;
            i = (i + 1) & mask;
        }
    }
};

struct D4Helper {
    int n;
    uint8_t rev[128];
    uint64_t trans_tab[7][128];     // row r with value v -> bits placed in col r (transpose)
    uint64_t r90_tab[7][128];       // rot 90: (r, c) -> (c, n-1-r)
    uint64_t r270_tab[7][128];      // rot 270: (r, c) -> (n-1-c, r)
    uint64_t antitrans_tab[7][128]; // anti-trans: (r, c) -> (n-1-c, n-1-r)

    void init(int n_) {
        n = n_;
        int lim = 1 << n;
        for (int v = 0; v < lim; ++v) {
            uint8_t rv = 0;
            for (int c = 0; c < n; ++c) if ((v >> c) & 1) rv |= (1u << (n - 1 - c));
            rev[v] = rv;
        }
        for (int r = 0; r < n; ++r) {
            for (int v = 0; v < lim; ++v) {
                uint64_t t = 0, r90 = 0, r270 = 0, at = 0;
                for (int c = 0; c < n; ++c) {
                    if ((v >> c) & 1) {
                        t |= 1ULL << (c * n + r);
                        r90 |= 1ULL << (c * n + (n - 1 - r));
                        r270 |= 1ULL << ((n - 1 - c) * n + r);
                        at |= 1ULL << ((n - 1 - c) * n + (n - 1 - r));
                    }
                }
                trans_tab[r][v] = t;
                r90_tab[r][v] = r90;
                r270_tab[r][v] = r270;
                antitrans_tab[r][v] = at;
            }
        }
    }

    inline uint64_t canon(uint64_t s) const {
        uint64_t m = (1ULL << n) - 1;
        uint64_t hflip = 0, vflip = 0, r180 = 0, tr = 0, r90 = 0, r270 = 0, at = 0;
        for (int r = 0; r < n; ++r) {
            uint8_t rv = (uint8_t)((s >> (r * n)) & m);
            uint8_t rvr = rev[rv];
            hflip |= (uint64_t)rvr << (r * n);
            vflip |= (uint64_t)rv << ((n - 1 - r) * n);
            r180  |= (uint64_t)rvr << ((n - 1 - r) * n);
            tr    |= trans_tab[r][rv];
            r90   |= r90_tab[r][rv];
            r270  |= r270_tab[r][rv];
            at    |= antitrans_tab[r][rv];
        }
        uint64_t best = s;
        if (hflip < best) best = hflip;
        if (vflip < best) best = vflip;
        if (r180  < best) best = r180;
        if (tr    < best) best = tr;
        if (r90   < best) best = r90;
        if (r270  < best) best = r270;
        if (at    < best) best = at;
        return best;
    }

    inline int orbit_size(uint64_t s) const {
        uint64_t m = (1ULL << n) - 1;
        uint64_t syms[8];
        syms[0] = s;
        uint64_t hflip = 0, vflip = 0, r180 = 0, tr = 0, r90 = 0, r270 = 0, at = 0;
        for (int r = 0; r < n; ++r) {
            uint8_t rv = (uint8_t)((s >> (r * n)) & m);
            uint8_t rvr = rev[rv];
            hflip |= (uint64_t)rvr << (r * n);
            vflip |= (uint64_t)rv << ((n - 1 - r) * n);
            r180  |= (uint64_t)rvr << ((n - 1 - r) * n);
            tr    |= trans_tab[r][rv];
            r90   |= r90_tab[r][rv];
            r270  |= r270_tab[r][rv];
            at    |= antitrans_tab[r][rv];
        }
        syms[1] = hflip; syms[2] = vflip; syms[3] = r180;
        syms[4] = tr; syms[5] = r90; syms[6] = r270; syms[7] = at;
        sort(syms, syms + 8);
        return (int)(unique(syms, syms + 8) - syms);
    }
};

struct RowTrans {
    uint8_t next_row;
    uint8_t next_cs;
};

struct Solver {
    int n;
    uint64_t full;
    D4Helper d4;
    vector<RowTrans> rt[2][128][128];

    void init(int n_) {
        n = n_;
        full = (1ULL << (n * n)) - 1;
        d4.init(n);
        int lim = 1 << n;
        for (int is_last = 0; is_last < 2; ++is_last) {
            for (int rs = 0; rs < lim; ++rs) {
                for (int cs = 0; cs < lim; ++cs) {
                    rt[is_last][rs][cs].clear();
                    function<void(int, int, uint8_t, uint8_t)> dfs = [&](int c, int rsum, uint8_t nr, uint8_t ncs) {
                        if (c == n) {
                            if (rsum == 1) rt[is_last][rs][cs].push_back({nr, ncs});
                            return;
                        }
                        int sbit = (rs >> c) & 1;
                        int cbit = (cs >> c) & 1;
                        if (!is_last || cbit == 1)
                            dfs(c + 1, rsum, nr | (sbit << c), ncs | (cbit << c));
                        if (sbit == 0 && rsum == 0 && cbit == 0)
                            dfs(c + 1, 1, nr | (1 << c), ncs | (1 << c));
                        if (!is_last && sbit == 1 && rsum == 1 && cbit == 1)
                            dfs(c + 1, 0, nr, ncs);
                    };
                    dfs(0, 0, 0, 0);
                }
            }
        }
    }

    template <typename Fn>
    inline void for_each_next(uint64_t st, Fn&& cb) const {
        uint8_t m = (uint8_t)((1 << n) - 1);
        uint8_t rows[7];
        for (int r = 0; r < n; ++r) rows[r] = (uint8_t)((st >> (r * n)) & m);
        auto rec = [&](auto&& self, int r, uint8_t cs, uint64_t acc) -> void {
            if (r == n - 1) {
                for (const auto& t : rt[1][rows[r]][cs]) {
                    cb(acc | ((uint64_t)t.next_row << (r * n)));
                }
                return;
            }
            for (const auto& t : rt[0][rows[r]][cs]) {
                self(self, r + 1, t.next_cs, acc | ((uint64_t)t.next_row << (r * n)));
            }
        };
        rec(rec, 0, 0, 0);
    }

    // Specialized unrolled n=7 version for maximum speed
    template <typename Fn>
    inline void for_each_next_7(uint64_t st, Fn&& cb) const {
        uint8_t r0 = st & 127, r1 = (st >> 7) & 127, r2 = (st >> 14) & 127, r3 = (st >> 21) & 127;
        uint8_t r4 = (st >> 28) & 127, r5 = (st >> 35) & 127, r6 = (st >> 42) & 127;
        for (const auto& t0 : rt[0][r0][0]) {
            uint64_t s0 = t0.next_row;
            for (const auto& t1 : rt[0][r1][t0.next_cs]) {
                uint64_t s1 = s0 | ((uint64_t)t1.next_row << 7);
                for (const auto& t2 : rt[0][r2][t1.next_cs]) {
                    uint64_t s2 = s1 | ((uint64_t)t2.next_row << 14);
                    for (const auto& t3 : rt[0][r3][t2.next_cs]) {
                        uint64_t s3 = s2 | ((uint64_t)t3.next_row << 21);
                        for (const auto& t4 : rt[0][r4][t3.next_cs]) {
                            uint64_t s4 = s3 | ((uint64_t)t4.next_row << 28);
                            for (const auto& t5 : rt[0][r5][t4.next_cs]) {
                                uint64_t s5 = s4 | ((uint64_t)t5.next_row << 35);
                                for (const auto& t6 : rt[1][r6][t5.next_cs]) {
                                    cb(s5 | ((uint64_t)t6.next_row << 42));
                                }
                            }
                        }
                    }
                }
            }
        }
    }

    unsigned __int128 solve(int nthreads) {
        if (n == 0 || n == 1) return 1;
        int half = n / 2; // For n=2:1, n=3:1, n=4:2, n=5:2, n=6:3, n=7:3
        auto t0 = chrono::steady_clock::now();

        // Forward DP on D4 orbits up to layer 'half'
        vector<pair<uint64_t, uint64_t>> cur = {{0ULL, 1ULL}};
        for (int k = 1; k <= half; ++k) {
            auto tk0 = chrono::steady_clock::now();
            size_t cap = 1024;
            if (n == 6 && k == 2) cap = 1 << 15;
            if (n == 6 && k == 3) cap = 1 << 17;
            if (n == 7 && k == 1) cap = 1 << 12;
            if (n == 7 && k == 2) cap = 1 << 20;
            if (n == 7 && k == 3) cap = 1 << 24; // 16.7M slots = 256 MB for ~8.63M orbits

            FlatMap nxt;
            nxt.init(cap);

            if (n == 7 && k == 3 && nthreads > 1) {
                // Parallel L2 -> L3 using thread-local sharding or merging?
                // Wait: L2 has 390816 orbits, ~842M edges.
                // Let's shard by hash(canon) % nthreads? Better: each thread computes its own shard or buffers!
                // Even simpler: 3 threads, each processes 1/3 of L2 into 3 buffers of size 1<<18,
                // OR 3 mutex-locked shards? Even better: 16 shards with 16 spinlocks/mutexes, or
                // since 3 threads x 256 MB = 768 MB is STILL < 1 GB, each thread can just have its own FlatMap?
                // Wait: 8.63M orbits in 3 FlatMaps = 3 x 256 MB = 768 MB, then merge! SUPER CLEAN AND LOCK-FREE!
                vector<FlatMap> locals(nthreads);
                for (int t = 0; t < nthreads; ++t) locals[t].init(cap);
                vector<thread> threads;
                for (int t = 0; t < nthreads; ++t) {
                    threads.emplace_back([&, t]() {
                        auto& lm = locals[t];
                        for (size_t i = t; i < cur.size(); i += nthreads) {
                            uint64_t st = cur[i].first;
                            uint64_t w = cur[i].second;
                            for_each_next_7(st, [&](uint64_t ns) {
                                lm.add(d4.canon(ns), w);
                            });
                        }
                    });
                }
                for (auto& th : threads) th.join();
                // Merge locals into nxt
                for (int t = 0; t < nthreads; ++t) {
                    for (const auto& sl : locals[t].tab) {
                        if (sl.k != FlatMap::EMPTY) nxt.add(sl.k, sl.v);
                    }
                    locals[t].tab.clear();
                    locals[t].tab.shrink_to_fit();
                }
            } else {
                for (const auto& [st, w] : cur) {
                    if (n == 7) {
                        for_each_next_7(st, [&](uint64_t ns) { nxt.add(d4.canon(ns), w); });
                    } else {
                        for_each_next(st, [&](uint64_t ns) { nxt.add(d4.canon(ns), w); });
                    }
                }
            }

            cur.clear();
            cur.reserve(nxt.sz);
            for (const auto& sl : nxt.tab) {
                if (sl.k != FlatMap::EMPTY) cur.push_back({sl.k, sl.v});
            }
            auto tk1 = chrono::steady_clock::now();
            cout << "  n=" << n << " L" << k << ": orbits=" << cur.size()
                 << " time=" << chrono::duration_cast<chrono::milliseconds>(tk1 - tk0).count() << "ms" << endl;
            if (k == half) {
                // Convert nxt values from W_half(U) to F_half(U) = W_half(U) / orb(U)
                uint64_t total_states = 0;
                uint64_t max_F = 0;
                for (auto& sl : nxt.tab) {
                    if (sl.k != FlatMap::EMPTY) {
                        int os = d4.orbit_size(sl.k);
                        if (sl.v % os != 0) {
                            cerr << "ERROR: W not divisible by orbit size!" << endl;
                            exit(1);
                        }
                        sl.v /= (uint64_t)os;
                        total_states += (uint64_t)os;
                        if (sl.v > max_F) max_F = sl.v;
                    }
                }
                cout << "  n=" << n << " L" << half << " total_states=" << total_states
                     << " max_F=" << max_F << endl;

                // Now combine!
                auto tc0 = chrono::steady_clock::now();
                unsigned __int128 total = 0;
                if (n % 2 == 0) {
                    // Even n: sum_{R in L_half} W_half(R) * F_half(canon(full ^ R))
                    for (const auto& [st, w] : cur) {
                        uint64_t comp = d4.canon(full ^ st);
                        uint64_t f_comp = nxt.get(comp);
                        total += (unsigned __int128)w * f_comp;
                    }
                } else {
                    // Odd n: sum_{R in L_half} W_half(R) * sum_{P_{half+1} in next(R)} F_half(canon(full ^ P_{half+1}))
                    vector<unsigned __int128> partial(nthreads, 0);
                    atomic<size_t> done_cnt{0};
                    vector<thread> threads;
                    for (int t = 0; t < nthreads; ++t) {
                        threads.emplace_back([&, t]() {
                            unsigned __int128 loc = 0;
                            for (size_t i = t; i < cur.size(); i += nthreads) {
                                uint64_t st = cur[i].first;
                                uint64_t w = cur[i].second;
                                unsigned __int128 inner = 0;
                                if (n == 7) {
                                    for_each_next_7(st, [&](uint64_t p4) {
                                        inner += nxt.get(d4.canon(full ^ p4));
                                    });
                                } else {
                                    for_each_next(st, [&](uint64_t p4) {
                                        inner += nxt.get(d4.canon(full ^ p4));
                                    });
                                }
                                loc += (unsigned __int128)w * inner;
                                if (n == 7) {
                                    size_t d = done_cnt.fetch_add(1, memory_order_relaxed) + 1;
                                    if (d % 1000000 == 0) {
                                        auto now = chrono::steady_clock::now();
                                        double sec = chrono::duration_cast<chrono::milliseconds>(now - tc0).count() / 1000.0;
                                        cout << "  [n=7 MITM] " << d << " / " << cur.size()
                                             << " orbits (" << fixed << setprecision(1) << (100.0 * d / cur.size())
                                             << "%) elapsed=" << sec << "s" << endl;
                                    }
                                }
                            }
                            partial[t] = loc;
                        });
                    }
                    for (auto& th : threads) th.join();
                    for (int t = 0; t < nthreads; ++t) total += partial[t];
                }
                auto tc1 = chrono::steady_clock::now();
                cout << "  n=" << n << " MITM combine time="
                     << chrono::duration_cast<chrono::milliseconds>(tc1 - tc0).count() << "ms"
                     << " total_time=" << chrono::duration_cast<chrono::milliseconds>(tc1 - t0).count() << "ms" << endl;
                return total;
            }
        }
        return 0;
    }
};

string to_str_u128(unsigned __int128 x) {
    if (x == 0) return "0";
    string s;
    while (x > 0) { s.push_back('0' + (int)(x % 10)); x /= 10; }
    reverse(s.begin(), s.end());
    return s;
}

int main(int argc, char** argv) {
    int max_n = (argc > 1) ? atoi(argv[1]) : 6;
    int nthreads = (argc > 2) ? atoi(argv[2]) : 3;
    for (int n = 0; n <= max_n; ++n) {
        Solver sv;
        if (n >= 1) sv.init(n);
        unsigned __int128 ans = (n == 0) ? 1 : sv.solve(nthreads);
        cout << "A144017(" << n << ") = " << to_str_u128(ans) << endl;
    }
    return 0;
}
