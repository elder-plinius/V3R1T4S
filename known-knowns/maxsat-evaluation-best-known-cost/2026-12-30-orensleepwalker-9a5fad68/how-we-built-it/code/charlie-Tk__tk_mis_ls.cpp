#include <algorithm>
#include <atomic>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <iostream>
#include <mutex>
#include <numeric>
#include <random>
#include <string>
#include <thread>
#include <vector>

struct RailGraph {
    uint32_t n = 0;
    uint32_t n_vars = 0;
    uint64_t m_edges = 0;
    std::vector<uint64_t> offsets;
    std::vector<uint32_t> adj;
};

static bool load_rail_csr(const std::string& path, RailGraph& g) {
    FILE* f = std::fopen(path.c_str(), "rb");
    if (!f) return false;
    char magic[8];
    if (std::fread(magic, 1, 8, f) != 8 || std::memcmp(magic, "RAILCSR1", 8) != 0) return false;
    if (std::fread(&g.n, sizeof(uint32_t), 1, f) != 1) return false;
    if (std::fread(&g.n_vars, sizeof(uint32_t), 1, f) != 1) return false;
    if (std::fread(&g.m_edges, sizeof(uint64_t), 1, f) != 1) return false;
    g.offsets.resize(g.n + 1);
    g.adj.resize(2ULL * g.m_edges);
    if (std::fread(g.offsets.data(), sizeof(uint64_t), g.n + 1, f) != g.n + 1) return false;
    if (std::fread(g.adj.data(), sizeof(uint32_t), 2ULL * g.m_edges, f) != 2ULL * g.m_edges) return false;
    std::fclose(f);
    return true;
}

static bool load_is_file(const std::string& path, uint32_t n, std::vector<uint8_t>& in_I) {
    std::ifstream f(path);
    if (!f.good()) return false;
    std::fill(in_I.begin(), in_I.end(), 0);
    size_t k = 0;
    if (!(f >> k)) return false;
    for (size_t i = 0; i < k; ++i) {
        uint32_t v;
        if (!(f >> v) || v >= n) return false;
        in_I[v] = 1;
    }
    return true;
}

// Exact bitset Maximum Independent Set on K <= 64 vertices using Tomita-style / greedy-coloring branch-and-bound
struct ExactMis64 {
    int K = 0;
    uint64_t non_nbr[64]{}; // non_nbr[u] = vertices in U NOT equal to u and NOT adjacent to u
    int best_sz = 0;
    uint64_t best_mask = 0;
    uint64_t nodes = 0;
    uint64_t node_limit = 120000;
    bool hit_limit = false;

    void dfs(uint64_t cand, uint64_t cur_mask, int cur_sz) {
        if (!cand) {
            if (cur_sz > best_sz) {
                best_sz = cur_sz;
                best_mask = cur_mask;
            }
            return;
        }
        int pop = __builtin_popcountll(cand);
        if (cur_sz + pop <= best_sz) return;
        if (++nodes > node_limit) {
            hit_limit = true;
            return;
        }

        // Greedy vertex coloring upper bound on G[cand]
        int color_order[64];
        int color_val[64];
        int n_ord = 0;
        uint64_t rem = cand;
        int num_colors = 0;
        while (rem) {
            num_colors++;
            if (cur_sz + num_colors > best_sz) {
                // Continue building order only if needed, wait: we need color_val[i] <= best_sz - cur_sz as candidates
            }
            uint64_t ind_set = rem;
            while (ind_set) {
                int u = __builtin_ctzll(ind_set);
                color_order[n_ord] = u;
                color_val[n_ord] = num_colors;
                n_ord++;
                rem &= ~(1ULL << u);
                ind_set &= non_nbr[u];
            }
        }
        if (cur_sz + num_colors <= best_sz) return;

        // Branch backwards from highest color down to color > (best_sz - cur_sz)
        int need = best_sz - cur_sz;
        for (int idx = n_ord - 1; idx >= 0; --idx) {
            if (hit_limit) return;
            if (cur_sz + color_val[idx] <= best_sz) return;
            int v = color_order[idx];
            if (!(cand & (1ULL << v))) continue;
            dfs(cand & non_nbr[v], cur_mask | (1ULL << v), cur_sz + 1);
            cand &= ~(1ULL << v);
        }
    }

    bool solve(int k, int min_target_inclusive, uint64_t limit = 120000) {
        K = k;
        best_sz = min_target_inclusive - 1;
        best_mask = 0;
        nodes = 0;
        node_limit = limit;
        hit_limit = false;
        uint64_t all = (k == 64) ? ~0ULL : ((1ULL << k) - 1ULL);
        dfs(all, 0ULL, 0);
        return best_sz >= min_target_inclusive;
    }
};

struct MisState {
    const RailGraph& g;
    std::vector<uint8_t> in_I;
    std::vector<int32_t> tight;
    std::vector<uint32_t> I_list;
    std::vector<int32_t> I_pos;
    std::vector<uint32_t> free_list;
    std::vector<int32_t> free_pos;
    std::vector<int32_t> free_idx_map;
    std::vector<int32_t> stamp;
    std::vector<uint64_t> tabu_until;
    int32_t cur_stamp = 1;
    uint64_t iter = 0;
    std::mt19937_64 rng;

    std::vector<uint32_t> scratch_R, scratch_F, scratch_A;

    explicit MisState(const RailGraph& gr, const std::vector<uint8_t>& init_I, uint64_t seed)
        : g(gr),
          in_I(gr.n, 0),
          tight(gr.n, 0),
          I_pos(gr.n, -1),
          free_pos(gr.n, -1),
          free_idx_map(gr.n, -1),
          stamp(gr.n, 0),
          tabu_until(gr.n, 0),
          rng(seed) {
        load_I(init_I);
    }

    void load_I(const std::vector<uint8_t>& src) {
        in_I = src;
        I_list.clear();
        free_list.clear();
        std::fill(I_pos.begin(), I_pos.end(), -1);
        std::fill(free_pos.begin(), free_pos.end(), -1);
        std::fill(tight.begin(), tight.end(), 0);
        for (uint32_t u = 0; u < g.n; ++u) {
            if (in_I[u]) {
                I_pos[u] = (int32_t)I_list.size();
                I_list.push_back(u);
                for (uint64_t ei = g.offsets[u]; ei < g.offsets[u + 1]; ++ei) {
                    tight[g.adj[ei]]++;
                }
            }
        }
        for (uint32_t v = 0; v < g.n; ++v) {
            if (!in_I[v] && tight[v] == 0) {
                free_pos[v] = (int32_t)free_list.size();
                free_list.push_back(v);
            }
        }
    }

    inline void add_free(uint32_t v) {
        if (!in_I[v] && tight[v] == 0 && free_pos[v] < 0) {
            free_pos[v] = (int32_t)free_list.size();
            free_list.push_back(v);
        }
    }
    inline void del_free(uint32_t v) {
        if (free_pos[v] >= 0 && (in_I[v] || tight[v] > 0)) {
            int32_t p = free_pos[v];
            uint32_t last = free_list.back();
            free_list[p] = last;
            free_pos[last] = p;
            free_list.pop_back();
            free_pos[v] = -1;
        }
    }

    void add_v(uint32_t v) {
        in_I[v] = 1;
        I_pos[v] = (int32_t)I_list.size();
        I_list.push_back(v);
        del_free(v);
        for (uint64_t ei = g.offsets[v]; ei < g.offsets[v + 1]; ++ei) {
            uint32_t w = g.adj[ei];
            if (++tight[w] == 1) del_free(w);
        }
    }

    void rem_v(uint32_t u) {
        in_I[u] = 0;
        int32_t p = I_pos[u];
        uint32_t last = I_list.back();
        I_list[p] = last;
        I_pos[last] = p;
        I_list.pop_back();
        I_pos[u] = -1;
        if (tight[u] == 0) add_free(u);
        for (uint64_t ei = g.offsets[u]; ei < g.offsets[u + 1]; ++ei) {
            uint32_t w = g.adj[ei];
            if (--tight[w] == 0) add_free(w);
        }
    }

    void make_maximal() {
        while (!free_list.empty()) {
            // Pick min-free-degree free vertex
            uint32_t best = free_list[rng() % free_list.size()];
            add_v(best);
        }
    }

    // Fast check if (1, 2) improvement exists around u in I_list
    bool try_1_to_2(uint32_t u) {
        std::vector<uint32_t> T;
        for (uint64_t ei = g.offsets[u]; ei < g.offsets[u + 1]; ++ei) {
            uint32_t w = g.adj[ei];
            if (tight[w] == 1) T.push_back(w);
        }
        if (T.size() < 2) return false;
        int32_t st = ++cur_stamp;
        for (uint32_t w : T) stamp[w] = st;
        int ts = (int)T.size();
        for (int i = 0; i < ts; ++i) {
            uint32_t a = T[i];
            // Check how many T vertices are adjacent to a
            int adj_in_T = 0;
            int32_t st2 = ++cur_stamp;
            for (uint64_t ei = g.offsets[a]; ei < g.offsets[a + 1]; ++ei) {
                uint32_t z = g.adj[ei];
                if (tight[z] == 1) {
                    // Check if z in N(u) via slow scan? Better: mark T with st first!
                }
            }
            // Mark neighbors of a with st2, check any w in T[i+1..] not marked st2!
            for (uint64_t ei = g.offsets[a]; ei < g.offsets[a + 1]; ++ei) stamp[g.adj[ei]] = st2;
            for (int j = i + 1; j < ts; ++j) {
                if (stamp[T[j]] != st2) {
                    // Found non-adjacent pair (a, T[j]) in T(u)!
                    rem_v(u);
                    add_v(a);
                    add_v(T[j]);
                    make_maximal();
                    return true;
                }
            }
        }
        return false;
    }

    void collect_R_cluster(uint32_t u, int max_r, std::vector<uint32_t>& R) {
        R.clear();
        R.push_back(u);
        int32_t st = ++cur_stamp;
        stamp[u] = st;
        std::vector<uint32_t> cands;
        for (uint64_t ei = g.offsets[u]; ei < g.offsets[u + 1]; ++ei) {
            uint32_t mid = g.adj[ei];
            if (tight[mid] > 3) continue;
            for (uint64_t ej = g.offsets[mid]; ej < g.offsets[mid + 1]; ++ej) {
                uint32_t w = g.adj[ej];
                if (in_I[w] && stamp[w] != st) {
                    stamp[w] = st;
                    cands.push_back(w);
                }
            }
        }
        std::shuffle(cands.begin(), cands.end(), rng);
        for (size_t i = 0; i < cands.size() && (int)R.size() < max_r; ++i) R.push_back(cands[i]);
    }

    // Remove R subset I, solve G[F_free] exactly if |F_free| <= 64 (or greedy), accept if >= target
    int try_cluster_replace(const std::vector<uint32_t>& R, bool allow_eq) {
        int r_sz = (int)R.size();
        if (r_sz == 0) return 0;
        for (uint32_t u : R) rem_v(u);
        // Copy free_list into scratch_F! (Notice free_list IS EXACTLY all vertices free w.r.t. I \ R!)
        scratch_F = free_list;
        int K = (int)scratch_F.size();
        int target = allow_eq ? r_sz : (r_sz + 1);
        bool ok = false;
        scratch_A.clear();

        if (K <= r_sz) {
            // Cannot strictly beat r_sz; at most tie
            ok = false;
        } else if (K <= 64) {
            ExactMis64 solver;
            uint64_t all = (K == 64) ? ~0ULL : ((1ULL << K) - 1ULL);
            for (int i = 0; i < K; ++i) {
                free_idx_map[scratch_F[i]] = i;
                solver.non_nbr[i] = all & ~(1ULL << i);
            }
            for (int i = 0; i < K; ++i) {
                uint32_t u = scratch_F[i];
                for (uint64_t ei = g.offsets[u]; ei < g.offsets[u + 1]; ++ei) {
                    int32_t j = free_idx_map[g.adj[ei]];
                    if (j >= 0) solver.non_nbr[i] &= ~(1ULL << j);
                }
            }
            for (int i = 0; i < K; ++i) free_idx_map[scratch_F[i]] = -1;

            if (solver.solve(K, target, 100000)) {
                uint64_t m = solver.best_mask;
                for (int i = 0; i < K; ++i) {
                    if (m & (1ULL << i)) scratch_A.push_back(scratch_F[i]);
                }
                ok = true;
            }
        } else if (K <= 250) {
            // Fast randomized min-degree greedy on F
            for (int i = 0; i < K; ++i) free_idx_map[scratch_F[i]] = i;
            std::vector<int> fdeg(K, 0);
            for (int i = 0; i < K; ++i) {
                uint32_t u = scratch_F[i];
                for (uint64_t ei = g.offsets[u]; ei < g.offsets[u + 1]; ++ei) {
                    if (free_idx_map[g.adj[ei]] >= 0) fdeg[i]++;
                }
            }
            for (int t = 0; t < 5; ++t) {
                std::vector<uint8_t> dead(K, 0);
                std::vector<uint32_t> cand;
                while (true) {
                    int best_i = -1, best_sc = 1e9;
                    for (int i = 0; i < K; ++i) {
                        if (dead[i]) continue;
                        int sc = fdeg[i] * 16 + (int)(rng() & 15ULL);
                        if (sc < best_sc) {
                            best_sc = sc;
                            best_i = i;
                        }
                    }
                    if (best_i < 0) break;
                    uint32_t bu = scratch_F[best_i];
                    cand.push_back(bu);
                    dead[best_i] = 1;
                    for (uint64_t ei = g.offsets[bu]; ei < g.offsets[bu + 1]; ++ei) {
                        int32_t j = free_idx_map[g.adj[ei]];
                        if (j >= 0) dead[j] = 1;
                    }
                }
                if ((int)cand.size() >= target && cand.size() > scratch_A.size()) {
                    scratch_A = std::move(cand);
                    ok = true;
                }
            }
            for (int i = 0; i < K; ++i) free_idx_map[scratch_F[i]] = -1;
        }

        if (ok) {
            bool same = false;
            if ((int)scratch_A.size() == r_sz) {
                int match = 0;
                for (uint32_t a : scratch_A)
                    for (uint32_t u : R)
                        if (a == u) { match++; break; }
                same = (match == r_sz);
            }
            if ((int)scratch_A.size() > r_sz || (allow_eq && (int)scratch_A.size() == r_sz && !same)) {
                for (uint32_t a : scratch_A) add_v(a);
                make_maximal();
                return (int)scratch_A.size() - r_sz;
            }
        }
        for (uint32_t u : R) add_v(u);
        return 0;
    }

    bool verify() const {
        for (uint32_t u : I_list) {
            if (!in_I[u]) return false;
            for (uint64_t ei = g.offsets[u]; ei < g.offsets[u + 1]; ++ei) {
                if (in_I[g.adj[ei]]) return false;
            }
        }
        return true;
    }
};

struct GlobalBest {
    std::mutex mtx;
    size_t best_sz = 0;
    uint32_t n_soft = 0;
    std::vector<uint8_t> best_I;
    std::chrono::steady_clock::time_point t0;
    std::string out_path;

    void maybe_update(int tid, const MisState& st, const char* tag) {
        std::lock_guard<std::mutex> lk(mtx);
        if (st.I_list.size() > best_sz) {
            if (!st.verify()) return;
            best_sz = st.I_list.size();
            best_I = st.in_I;
            double dt = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
            std::printf("[TK_MIS_LS t=%.1fs thr=%d %s] NEW BEST |IS|=%zu cost=%u\n",
                        dt, tid, tag, best_sz, n_soft - (uint32_t)best_sz);
            std::fflush(stdout);
            std::string tmp = out_path + ".tmp";
            FILE* f = std::fopen(tmp.c_str(), "w");
            if (f) {
                std::fprintf(f, "%zu\n", best_sz);
                for (uint32_t i = 0; i < n_soft; ++i) {
                    if (best_I[i]) std::fprintf(f, "%u ", i);
                }
                std::fprintf(f, "\n");
                std::fclose(f);
                std::rename(tmp.c_str(), out_path.c_str());
            }
        }
    }
};

static void worker(int tid, const RailGraph& g, const std::vector<uint8_t>& init_I, GlobalBest& gb, double secs, uint64_t seed) {
    MisState st(g, init_I, seed + (uint64_t)tid * 1000003ULL + 17ULL);
    auto t_end = gb.t0 + std::chrono::duration<double>(secs);
    std::vector<uint32_t> R;

    auto sweep_1_to_2 = [&]() {
        bool any = false;
        std::vector<uint32_t> snap = st.I_list;
        std::shuffle(snap.begin(), snap.end(), st.rng);
        for (uint32_t u : snap) {
            if (!st.in_I[u]) continue;
            if (st.try_1_to_2(u)) {
                any = true;
                gb.maybe_update(tid, st, "1-2");
            }
        }
        return any;
    };

    while (sweep_1_to_2()) {}
    auto last_sync = std::chrono::steady_clock::now();

    while (std::chrono::steady_clock::now() < t_end) {
        if (tid < 2) {
            // Exact cluster augmentation (k, k+1) with occasional plateau move
            for (int step = 0; step < 600 && std::chrono::steady_clock::now() < t_end; ++step) {
                uint32_t u = st.I_list[st.rng() % st.I_list.size()];
                int max_r = 2 + (int)(st.rng() % 5);
                st.collect_R_cluster(u, max_r, R);
                int d = st.try_cluster_replace(R, (step % 5 == 0));
                if (d > 0) {
                    gb.maybe_update(tid, st, "CLUSTER");
                    while (sweep_1_to_2()) {}
                }
            }
        } else if (tid < 4) {
            // ARW-style fast (1, 1) plateau random walk + (1, 2) greedily
            for (int step = 0; step < 2000 && std::chrono::steady_clock::now() < t_end; ++step) {
                uint32_t u = st.I_list[st.rng() % st.I_list.size()];
                if (st.try_1_to_2(u)) {
                    gb.maybe_update(tid, st, "ARW_1-2");
                    continue;
                }
                std::vector<uint32_t> T;
                for (uint64_t ei = g.offsets[u]; ei < g.offsets[u + 1]; ++ei) {
                    uint32_t w = g.adj[ei];
                    if (st.tight[w] == 1 && st.tabu_until[w] <= st.iter) T.push_back(w);
                }
                if (!T.empty()) {
                    uint32_t w = T[st.rng() % T.size()];
                    st.rem_v(u);
                    st.add_v(w);
                    st.make_maximal();
                    st.iter++;
                    st.tabu_until[u] = st.iter + 250;
                    gb.maybe_update(tid, st, "ARW_PLAT");
                }
            }
        } else {
            // Local-ball Ruin & Recreate + exact polish
            uint32_t u = st.I_list[st.rng() % st.I_list.size()];
            int target_r = 8 + (int)(st.rng() % 14);
            st.collect_R_cluster(u, target_r, R);
            if (st.try_cluster_replace(R, true) > 0) {
                gb.maybe_update(tid, st, "RUIN");
            }
            while (sweep_1_to_2()) {}
        }

        auto now = std::chrono::steady_clock::now();
        if (std::chrono::duration<double>(now - last_sync).count() > 15.0) {
            last_sync = now;
            std::vector<uint8_t> gI;
            size_t gsz;
            {
                std::lock_guard<std::mutex> lk(gb.mtx);
                gsz = gb.best_sz;
                gI = gb.best_I;
            }
            if (gsz > st.I_list.size() + 3) {
                st.load_I(gI);
            }
        }
    }
}

int main(int argc, char** argv) {
    if (argc < 5) {
        std::fprintf(stderr, "Usage: %s <csr> <warm_is> <out_best_is> <secs> [threads=6] [seed=20261215]\n", argv[0]);
        return 1;
    }
    RailGraph g;
    if (!load_rail_csr(argv[1], g)) return 1;
    std::vector<uint8_t> init_I(g.n, 0);
    if (!load_is_file(argv[2], g.n, init_I)) return 1;
    std::string out_p = argv[3];
    double secs = std::atof(argv[4]);
    int n_threads = (argc >= 6) ? std::atoi(argv[5]) : 6;
    uint64_t seed = (argc >= 7) ? std::strtoull(argv[6], nullptr, 10) : 20261215ULL;

    size_t init_sz = 0;
    for (uint8_t x : init_I) init_sz += x;
    std::printf("Loaded %s: n=%u m=%lu init_IS=%zu init_cost=%u threads=%d secs=%.0fs\n",
                argv[1], g.n, (unsigned long)g.m_edges, init_sz, g.n - (uint32_t)init_sz, n_threads, secs);
    std::fflush(stdout);

    GlobalBest gb;
    gb.best_sz = init_sz;
    gb.n_soft = g.n;
    gb.best_I = init_I;
    gb.t0 = std::chrono::steady_clock::now();
    gb.out_path = out_p;

    std::vector<std::thread> thrs;
    for (int t = 0; t < n_threads; ++t) thrs.emplace_back(worker, t, std::cref(g), std::cref(init_I), std::ref(gb), secs, seed);
    for (auto& th : thrs) th.join();
    std::printf("DONE best_IS=%zu best_cost=%u\n", gb.best_sz, g.n - (uint32_t)gb.best_sz);
    return 0;
}
