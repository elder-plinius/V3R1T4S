#include <bits/stdc++.h>
#include <thread>
#include <atomic>
using namespace std;

// Deterministic 64-bit Miller-Rabin to verify CRT primes
static uint64_t mulmod(uint64_t a, uint64_t b, uint64_t m) {
    return (uint64_t)((unsigned __int128)a * b % m);
}
static uint64_t powmod(uint64_t a, uint64_t e, uint64_t m) {
    uint64_t r = 1;
    while (e) {
        if (e & 1) r = mulmod(r, a, m);
        a = mulmod(a, a, m);
        e >>= 1;
    }
    return r;
}
static bool is_prime64(uint64_t n) {
    if (n < 2) return false;
    for (uint64_t p : {2ULL,3ULL,5ULL,7ULL,11ULL,13ULL,17ULL,19ULL,23ULL,29ULL,31ULL,37ULL}) {
        if (n == p) return true;
        if (n % p == 0) return false;
    }
    uint64_t d = n - 1; int s = 0;
    while ((d & 1) == 0) { d >>= 1; s++; }
    for (uint64_t a : {2ULL,325ULL,9375ULL,28178ULL,450775ULL,9780504ULL,1795265022ULL}) {
        if (a % n == 0) continue;
        uint64_t x = powmod(a, d, n);
        if (x == 1 || x == n - 1) continue;
        bool comp = true;
        for (int r = 1; r < s; ++r) {
            x = mulmod(x, x, n);
            if (x == n - 1) { comp = false; break; }
        }
        if (comp) return false;
    }
    return true;
}

// Column-major D4 helper using MAXIMUM representative
struct D4ColMax {
    int n;
    uint8_t rev[128];
    uint64_t tr[7][128], r90[7][128], r270[7][128], atr[7][128];

    void init(int n_) {
        n = n_;
        int lim = 1 << n;
        for (int v = 0; v < lim; ++v) {
            uint8_t rv = 0;
            for (int r = 0; r < n; ++r) if ((v >> r) & 1) rv |= (1u << (n - 1 - r));
            rev[v] = rv;
        }
        // In column-major: bit = c * n + r
        for (int c = 0; c < n; ++c) {
            for (int v = 0; v < lim; ++v) {
                uint64_t t = 0, a90 = 0, a270 = 0, at = 0;
                for (int r = 0; r < n; ++r) {
                    if ((v >> r) & 1) {
                        // transpose: (r, c) -> (c, r), bit = r * n + c
                        t    |= 1ULL << (r * n + c);
                        // rot 90: (r, c) -> (c, n-1-r), bit = (n-1-r)*n + c
                        a90  |= 1ULL << ((n - 1 - r) * n + c);
                        // rot 270: (r, c) -> (n-1-c, r), bit = r*n + (n-1-c)
                        a270 |= 1ULL << (r * n + (n - 1 - c));
                        // anti-trans: (r, c) -> (n-1-c, n-1-r), bit = (n-1-r)*n + (n-1-c)
                        at   |= 1ULL << ((n - 1 - r) * n + (n - 1 - c));
                    }
                }
                tr[c][v] = t; r90[c][v] = a90; r270[c][v] = a270; atr[c][v] = at;
            }
        }
    }

    inline uint64_t canon_max(uint64_t s) const {
        uint64_t m = (1ULL << n) - 1;
        uint64_t vflip = 0, hflip = 0, r180 = 0, t = 0, a90 = 0, a270 = 0, at = 0;
        for (int c = 0; c < n; ++c) {
            uint8_t cv = (uint8_t)((s >> (c * n)) & m);
            uint8_t cvr = rev[cv];
            vflip |= (uint64_t)cvr << (c * n);                 // flip rows
            hflip |= (uint64_t)cv  << ((n - 1 - c) * n);       // flip cols
            r180  |= (uint64_t)cvr << ((n - 1 - c) * n);       // rot 180
            t     |= tr[c][cv];
            a90   |= r90[c][cv];
            a270  |= r270[c][cv];
            at    |= atr[c][cv];
        }
        uint64_t best = s;
        if (vflip > best) best = vflip;
        if (hflip > best) best = hflip;
        if (r180  > best) best = r180;
        if (t     > best) best = t;
        if (a90   > best) best = a90;
        if (a270  > best) best = a270;
        if (at    > best) best = at;
        return best;
    }

    inline int orbit_size(uint64_t s) const {
        uint64_t m = (1ULL << n) - 1;
        uint64_t syms[8];
        syms[0] = s;
        uint64_t vflip = 0, hflip = 0, r180 = 0, t = 0, a90 = 0, a270 = 0, at = 0;
        for (int c = 0; c < n; ++c) {
            uint8_t cv = (uint8_t)((s >> (c * n)) & m);
            uint8_t cvr = rev[cv];
            vflip |= (uint64_t)cvr << (c * n);
            hflip |= (uint64_t)cv  << ((n - 1 - c) * n);
            r180  |= (uint64_t)cvr << ((n - 1 - c) * n);
            t     |= tr[c][cv];
            a90   |= r90[c][cv];
            a270  |= r270[c][cv];
            at    |= atr[c][cv];
        }
        syms[1] = vflip; syms[2] = hflip; syms[3] = r180;
        syms[4] = t; syms[5] = a90; syms[6] = a270; syms[7] = at;
        sort(syms, syms + 8);
        return (int)(unique(syms, syms + 8) - syms);
    }
};

struct FlatMap {
    static constexpr uint64_t EMPTY = ~0ULL;
    struct Slot { uint64_t k; uint64_t v; };
    vector<Slot> tab;
    size_t mask = 0, sz = 0;

    void init(size_t pow2_cap) { tab.assign(pow2_cap, {EMPTY, 0}); mask = pow2_cap - 1; sz = 0; }
    static inline size_t hash64(uint64_t x) {
        x = (x ^ (x >> 33)) * 0xff51afd7ed558ccdULL;
        x = (x ^ (x >> 33)) * 0xc4ceb9fe1a85ec53ULL;
        return (size_t)(x ^ (x >> 33));
    }
    inline void add(uint64_t k, uint64_t delta) {
        size_t i = hash64(k) & mask;
        while (true) {
            if (tab[i].k == k) { tab[i].v += delta; return; }
            if (tab[i].k == EMPTY) { tab[i].k = k; tab[i].v = delta; sz++; return; }
            i = (i + 1) & mask;
        }
    }
    inline size_t find_slot(uint64_t k) const {
        size_t i = hash64(k) & mask;
        while (true) {
            if (tab[i].k == k) return i;
            if (tab[i].k == EMPTY) return ~0ULL;
            i = (i + 1) & mask;
        }
    }
};

// Column-by-column BACKWARD ASM subtraction transition:
// S_prev = S - A, where A is an ASM and S_prev in {0, 1}.
// So A_{r,c} = +1 requires S_{r,c} == 1 -> S_prev_{r,c} = 0
//    A_{r,c} = -1 requires S_{r,c} == 0 -> S_prev_{r,c} = 1
//    A_{r,c} =  0 leaves S_prev_{r,c} = S_{r,c}
struct ColSubTrans {
    uint8_t prev_col;
    uint8_t next_rs;
};

struct BackwardSolver {
    int n;
    uint64_t full;
    D4ColMax d4;
    vector<ColSubTrans> ct[2][128][128];

    void init(int n_) {
        n = n_;
        full = (1ULL << (n * n)) - 1;
        d4.init(n);
        int lim = 1 << n;
        for (int is_last_col = 0; is_last_col < 2; ++is_last_col) {
            for (int cs = 0; cs < lim; ++cs) {
                for (int rs = 0; rs < lim; ++rs) {
                    ct[is_last_col][cs][rs].clear();
                    function<void(int, int, uint8_t, uint8_t)> dfs = [&](int r, int csum, uint8_t pc, uint8_t nrs) {
                        if (r == n) {
                            if (csum == 1) ct[is_last_col][cs][rs].push_back({pc, nrs});
                            return;
                        }
                        int sbit = (cs >> r) & 1;
                        int rbit = (rs >> r) & 1;
                        // v = 0
                        if (!is_last_col || rbit == 1)
                            dfs(r + 1, csum, pc | (sbit << r), nrs | (rbit << r));
                        // v = +1: requires sbit == 1 -> pc bit 0; requires csum == 0, rbit == 0 -> csum 1, nrs bit 1
                        if (sbit == 1 && csum == 0 && rbit == 0)
                            dfs(r + 1, 1, pc, nrs | (1 << r));
                        // v = -1: requires sbit == 0 -> pc bit 1; requires csum == 1, rbit == 1, !is_last_col -> csum 0, nrs bit 0
                        if (!is_last_col && sbit == 0 && csum == 1 && rbit == 1)
                            dfs(r + 1, 0, pc | (1 << r), nrs);
                    };
                    dfs(0, 0, 0, 0);
                }
            }
        }
    }

    template <typename Fn>
    inline void for_each_prev(uint64_t st, Fn&& cb) const {
        uint8_t m = (uint8_t)((1 << n) - 1);
        uint8_t cols[7];
        for (int c = 0; c < n; ++c) cols[c] = (uint8_t)((st >> (c * n)) & m);
        auto rec = [&](auto&& self, int c, uint8_t rs, uint64_t acc) -> void {
            if (c == n - 1) {
                for (const auto& t : ct[1][cols[c]][rs])
                    cb(acc | ((uint64_t)t.prev_col << (c * n)));
                return;
            }
            for (const auto& t : ct[0][cols[c]][rs])
                self(self, c + 1, t.next_rs, acc | ((uint64_t)t.prev_col << (c * n)));
        };
        rec(rec, 0, 0, 0);
    }

    template <typename Fn>
    inline void for_each_prev_7(uint64_t st, Fn&& cb) const {
        uint8_t c0 = st & 127, c1 = (st >> 7) & 127, c2 = (st >> 14) & 127, c3 = (st >> 21) & 127;
        uint8_t c4 = (st >> 28) & 127, c5 = (st >> 35) & 127, c6 = (st >> 42) & 127;
        for (const auto& t0 : ct[0][c0][0]) {
            uint64_t s0 = t0.prev_col;
            for (const auto& t1 : ct[0][c1][t0.next_rs]) {
                uint64_t s1 = s0 | ((uint64_t)t1.prev_col << 7);
                for (const auto& t2 : ct[0][c2][t1.next_rs]) {
                    uint64_t s2 = s1 | ((uint64_t)t2.prev_col << 14);
                    for (const auto& t3 : ct[0][c3][t2.next_rs]) {
                        uint64_t s3 = s2 | ((uint64_t)t3.prev_col << 21);
                        for (const auto& t4 : ct[0][c4][t3.next_rs]) {
                            uint64_t s4 = s3 | ((uint64_t)t4.prev_col << 28);
                            for (const auto& t5 : ct[0][c5][t4.next_rs]) {
                                uint64_t s5 = s4 | ((uint64_t)t5.prev_col << 35);
                                for (const auto& t6 : ct[1][c6][t5.next_rs]) {
                                    cb(s5 | ((uint64_t)t6.prev_col << 42));
                                }
                            }
                        }
                    }
                }
            }
        }
    }

    unsigned __int128 solve(int nthreads, uint64_t p1, uint64_t p2) {
        if (n == 0 || n == 1) return 1;
        int half = n / 2; // backward steps: J -> L_{n-1} -> ... -> L_{n-half}
        auto t0 = chrono::steady_clock::now();

        vector<pair<uint64_t, uint64_t>> cur = {{full, 1ULL}};
        FlatMap b_half;
        for (int step = 1; step <= half; ++step) {
            auto tk0 = chrono::steady_clock::now();
            size_t cap = 1024;
            if (n == 6 && step == 2) cap = 1 << 15;
            if (n == 6 && step == 3) cap = 1 << 17;
            if (n == 7 && step == 1) cap = 1 << 12;
            if (n == 7 && step == 2) cap = 1 << 20;
            if (n == 7 && step == 3) cap = 1 << 24;

            FlatMap nxt;
            nxt.init(cap);

            if (n == 7 && step == 3 && nthreads > 1) {
                vector<FlatMap> locals(nthreads);
                for (int t = 0; t < nthreads; ++t) locals[t].init(cap);
                vector<thread> threads;
                for (int t = 0; t < nthreads; ++t) {
                    threads.emplace_back([&, t]() {
                        auto& lm = locals[t];
                        for (size_t i = t; i < cur.size(); i += nthreads) {
                            uint64_t st = cur[i].first, w = cur[i].second;
                            for_each_prev_7(st, [&](uint64_t ps) { lm.add(d4.canon_max(ps), w); });
                        }
                    });
                }
                for (auto& th : threads) th.join();
                for (int t = 0; t < nthreads; ++t) {
                    for (const auto& sl : locals[t].tab)
                        if (sl.k != FlatMap::EMPTY) nxt.add(sl.k, sl.v);
                    locals[t].tab.clear();
                    locals[t].tab.shrink_to_fit();
                }
            } else {
                for (const auto& [st, w] : cur) {
                    if (n == 7) for_each_prev_7(st, [&](uint64_t ps) { nxt.add(d4.canon_max(ps), w); });
                    else        for_each_prev(st, [&](uint64_t ps) { nxt.add(d4.canon_max(ps), w); });
                }
            }

            cur.clear();
            cur.reserve(nxt.sz);
            for (const auto& sl : nxt.tab)
                if (sl.k != FlatMap::EMPTY) cur.push_back({sl.k, sl.v});
            auto tk1 = chrono::steady_clock::now();
            cout << "  [M2] n=" << n << " back-step " << step << " (L" << (n - step) << "): orbits=" << cur.size()
                 << " time=" << chrono::duration_cast<chrono::milliseconds>(tk1 - tk0).count() << "ms" << endl;
            if (step == half) b_half = std::move(nxt);
        }

        // Convert b_half to single-state backward count F_back(U) = W(U) / orb(U)
        for (auto& sl : b_half.tab) {
            if (sl.k != FlatMap::EMPTY) {
                int os = d4.orbit_size(sl.k);
                if (sl.v % os != 0) { cerr << "M2 ERROR: b_half not div by orb!" << endl; exit(1); }
                sl.v /= (uint64_t)os;
            }
        }

        auto tc0 = chrono::steady_clock::now();
        uint64_t sum_p1 = 0, sum_p2 = 0;
        if (n % 2 == 0) {
            // Even n: L_{n/2} is self-complementary; dot W_back(R) with F_back(canon_max(full ^ R))
            for (const auto& [st, w] : cur) {
                uint64_t comp = d4.canon_max(full ^ st);
                size_t sl = b_half.find_slot(comp);
                uint64_t f = (sl == ~0ULL) ? 0 : b_half.tab[sl].v;
                sum_p1 = (sum_p1 + mulmod(w % p1, f % p1, p1)) % p1;
                sum_p2 = (sum_p2 + mulmod(w % p2, f % p2, p2)) % p2;
            }
        } else {
            // Odd n: EXPLICITLY MATERIALIZE L_{half} (backward step half+1: L_{n-half} -> L_{half})!
            // Pre-populate keys of L_{half} as {canon_max(full ^ st) : st in L_{n-half}}
            FlatMap key_map;
            key_map.init(b_half.tab.size());
            for (const auto& [st, w] : cur) {
                key_map.add(d4.canon_max(full ^ st), 0);
            }
            // Atomic accumulator array aligned with key_map.tab slots
            vector<atomic<uint64_t>> acc_arr(key_map.tab.size());
            for (auto& a : acc_arr) a.store(0, memory_order_relaxed);

            atomic<size_t> done_cnt{0};
            vector<thread> threads;
            for (int t = 0; t < nthreads; ++t) {
                threads.emplace_back([&, t]() {
                    for (size_t i = t; i < cur.size(); i += nthreads) {
                        uint64_t st = cur[i].first, w = cur[i].second;
                        auto push = [&](uint64_t ps) {
                            size_t sl = key_map.find_slot(d4.canon_max(ps));
                            acc_arr[sl].fetch_add(w, memory_order_relaxed);
                        };
                        if (n == 7) for_each_prev_7(st, push);
                        else        for_each_prev(st, push);
                        if (n == 7) {
                            size_t d = done_cnt.fetch_add(1, memory_order_relaxed) + 1;
                            if (d % 1000000 == 0) {
                                auto now = chrono::steady_clock::now();
                                double sec = chrono::duration_cast<chrono::milliseconds>(now - tc0).count() / 1000.0;
                                cout << "  [M2 n=7 L4->L3] " << d << " / " << cur.size()
                                     << " orbits (" << fixed << setprecision(1) << (100.0 * d / cur.size())
                                     << "%) elapsed=" << sec << "s" << endl;
                            }
                        }
                    }
                });
            }
            for (auto& th : threads) th.join();

            // Verify every L_{half} orbit W_back4(T) is divisible by orb(T), then dot with F_fwd3(T) = F_back3(J - T)!
            // Wait: sum_{T in L_3} orb(T) * F_fwd3(T) * F_back4(T) = sum_{T in L_3} W_back4(T) * F_back3(canon_max(full ^ T))!
            uint64_t max_b4 = 0;
            for (size_t i = 0; i < key_map.tab.size(); ++i) {
                uint64_t k = key_map.tab[i].k;
                if (k == FlatMap::EMPTY) continue;
                uint64_t wb4 = acc_arr[i].load(memory_order_relaxed);
                int os = d4.orbit_size(k);
                if (wb4 % os != 0) { cerr << "M2 ERROR: wb4 not div by orb!" << endl; exit(1); }
                uint64_t fb4 = wb4 / (uint64_t)os;
                if (fb4 > max_b4) max_b4 = fb4;
                size_t comp_sl = b_half.find_slot(d4.canon_max(full ^ k));
                uint64_t ff3 = (comp_sl == ~0ULL) ? 0 : b_half.tab[comp_sl].v;
                // Contribution of orbit k: wb4 * ff3
                sum_p1 = (sum_p1 + mulmod(wb4 % p1, ff3 % p1, p1)) % p1;
                sum_p2 = (sum_p2 + mulmod(wb4 % p2, ff3 % p2, p2)) % p2;
            }
            cout << "  [M2] n=" << n << " max_F_back4=" << max_b4 << endl;
        }

        // CRT reconstruction from (sum_p1 mod p1, sum_p2 mod p2)
        // x = sum_p1 + p1 * (((sum_p2 - sum_p1) mod p2) * inv(p1, p2) mod p2)
        uint64_t inv_p1_p2 = powmod(p1 % p2, p2 - 2, p2);
        uint64_t diff = (sum_p2 >= (sum_p1 % p2)) ? (sum_p2 - (sum_p1 % p2)) : (p2 - (sum_p1 % p2) + sum_p2);
        uint64_t k_crt = mulmod(diff, inv_p1_p2, p2);
        unsigned __int128 ans = (unsigned __int128)sum_p1 + (unsigned __int128)p1 * k_crt;

        auto tc1 = chrono::steady_clock::now();
        cout << "  [M2] n=" << n << " mod p1=" << sum_p1 << " mod p2=" << sum_p2
             << " combine=" << chrono::duration_cast<chrono::milliseconds>(tc1 - tc0).count() << "ms"
             << " total=" << chrono::duration_cast<chrono::milliseconds>(tc1 - t0).count() << "ms" << endl;
        return ans;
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
    uint64_t p1 = 2305843009213693951ULL; // 2^61 - 1
    uint64_t p2 = 1000000000000000003ULL; // 10^18 + 3
    if (!is_prime64(p1) || !is_prime64(p2)) { cerr << "Prime check failed!" << endl; return 1; }
    cout << "CRT primes verified: p1=" << p1 << " p2=" << p2 << endl;
    for (int n = 0; n <= max_n; ++n) {
        BackwardSolver sv;
        if (n >= 1) sv.init(n);
        unsigned __int128 ans = (n == 0) ? 1 : sv.solve(nthreads, p1, p2);
        cout << "A144017(" << n << ") = " << to_str_u128(ans) << endl;
    }
    return 0;
}
