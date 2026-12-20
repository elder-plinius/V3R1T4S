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

struct Graph {
    int32_t ng = 0;
    int32_t mg = 0;
    int32_t small_opt_cost = 0;
    std::vector<uint8_t> init_S;
    std::vector<int32_t> offsets;
    std::vector<int32_t> adj;
};

static bool load_graph(const std::string& path, Graph& g, const std::string& warm_txt) {
    FILE* f = std::fopen(path.c_str(), "rb");
    if (!f) return false;
    if (std::fread(&g.ng, sizeof(int32_t), 1, f) != 1) return false;
    if (std::fread(&g.mg, sizeof(int32_t), 1, f) != 1) return false;
    if (std::fread(&g.small_opt_cost, sizeof(int32_t), 1, f) != 1) return false;
    g.init_S.resize(g.ng);
    g.offsets.resize(g.ng + 1);
    g.adj.resize(2LL * g.mg);
    if (std::fread(g.init_S.data(), 1, g.ng, f) != (size_t)g.ng) return false;
    if (std::fread(g.offsets.data(), sizeof(int32_t), g.ng + 1, f) != (size_t)(g.ng + 1)) return false;
    if (std::fread(g.adj.data(), sizeof(int32_t), 2LL * g.mg, f) != (size_t)(2LL * g.mg)) return false;
    std::fclose(f);

    if (!warm_txt.empty()) {
        std::ifstream wf(warm_txt);
        if (wf.good()) {
            std::fill(g.init_S.begin(), g.init_S.end(), 0);
            int32_t small_c = 0;
            if (wf >> small_c) {
                int32_t gi;
                while (wf >> gi) {
                    if (gi >= 0 && gi < g.ng) g.init_S[gi] = 1;
                }
            }
        }
    }
    return true;
}

// Exact bitset MIDS solver for induced subgraph on K <= 64 vertices.
// Finds an MIDS of G[U] of size <= max_allowed (returns false if none <= max_allowed or node budget hit).
struct ExactMids64 {
    int K = 0;
    uint64_t closed_nbr[64]{};
    int best_sz = 999;
    uint64_t best_mask = 0;
    uint64_t nodes_visited = 0;
    uint64_t node_limit = 80000;
    bool hit_limit = false;

    void dfs(uint64_t undom, uint64_t avail, uint64_t chosen, int chosen_sz) {
        if (chosen_sz >= best_sz) return;

        // Unit propagation of forced vertices
        while (undom) {
            // Check each undominated vertex for dead (0 options) or forced (1 option)
            uint64_t tmp = undom;
            int forced_u = -1;
            while (tmp) {
                int w = __builtin_ctzll(tmp);
                tmp &= tmp - 1;
                uint64_t opts = closed_nbr[w] & avail;
                if (!opts) return;  // impossible to dominate w
                if ((opts & (opts - 1)) == 0) {
                    forced_u = __builtin_ctzll(opts);
                    break;
                }
            }
            if (forced_u >= 0) {
                chosen |= (1ULL << forced_u);
                chosen_sz++;
                if (chosen_sz >= best_sz) return;
                uint64_t cn = closed_nbr[forced_u];
                undom &= ~cn;
                avail &= ~cn;
            } else {
                break;
            }
        }

        if (!undom) {
            // Check independence is guaranteed because selecting u clears closed_nbr[u] from avail.
            // Ensure maximality? Every vertex in U is dominated (undom == 0), and A is independent,
            // so A is ALWAYS a maximal independent set of G[U]!
            best_sz = chosen_sz;
            best_mask = chosen;
            return;
        }

        if (++nodes_visited > node_limit) {
            hit_limit = true;
            return;
        }

        // Fast lower bound: max coverage among remaining avail
        int max_cov = 0;
        {
            uint64_t a = avail;
            while (a) {
                int u = __builtin_ctzll(a);
                a &= a - 1;
                int c = __builtin_popcountll(closed_nbr[u] & undom);
                if (c > max_cov) max_cov = c;
            }
        }
        int rem_undom = __builtin_popcountll(undom);
        if (max_cov == 0) return;
        int lb = (rem_undom + max_cov - 1) / max_cov;
        if (chosen_sz + lb >= best_sz) return;

        // Pick undominated vertex w with fewest available dominators (MRV)
        int best_w = -1;
        int best_opts_cnt = 999;
        uint64_t best_opts = 0;
        {
            uint64_t tmp = undom;
            while (tmp) {
                int w = __builtin_ctzll(tmp);
                tmp &= tmp - 1;
                uint64_t opts = closed_nbr[w] & avail;
                int cnt = __builtin_popcountll(opts);
                if (cnt < best_opts_cnt) {
                    best_opts_cnt = cnt;
                    best_opts = opts;
                    best_w = w;
                    if (cnt == 2) break;
                }
            }
        }

        // Sort candidate options by descending coverage of undom
        int cands[64];
        int scores[64];
        int nc = 0;
        {
            uint64_t tmp = best_opts;
            while (tmp) {
                int u = __builtin_ctzll(tmp);
                tmp &= tmp - 1;
                cands[nc] = u;
                scores[nc] = __builtin_popcountll(closed_nbr[u] & undom);
                nc++;
            }
        }
        for (int i = 0; i < nc; ++i) {
            for (int j = i + 1; j < nc; ++j) {
                if (scores[j] > scores[i]) {
                    std::swap(scores[i], scores[j]);
                    std::swap(cands[i], cands[j]);
                }
            }
        }

        uint64_t cur_avail = avail;
        for (int i = 0; i < nc; ++i) {
            if (hit_limit || chosen_sz + 1 >= best_sz) break;
            int u = cands[i];
            if (!(cur_avail & (1ULL << u))) continue;
            uint64_t cn = closed_nbr[u];
            dfs(undom & ~cn, cur_avail & ~cn, chosen | (1ULL << u), chosen_sz + 1);
            // Exclude u in subsequent branches
            cur_avail &= ~(1ULL << u);
        }
    }

    bool solve(int k, int cutoff_exclusive, uint64_t node_lim = 60000) {
        K = k;
        best_sz = cutoff_exclusive;
        best_mask = 0;
        nodes_visited = 0;
        node_limit = node_lim;
        hit_limit = false;
        uint64_t all = (k == 64) ? ~0ULL : ((1ULL << k) - 1ULL);
        dfs(all, all, 0ULL, 0);
        return best_sz < cutoff_exclusive;
    }
};

struct SolverState {
    const Graph& g;
    std::vector<uint8_t> in_S;
    std::vector<int32_t> dom_cnt;
    int32_t s_size = 0;

    std::vector<int32_t> S_list;
    std::vector<int32_t> S_pos;

    std::vector<int32_t> dom2_list;
    std::vector<int32_t> dom2_pos;

    std::vector<uint64_t> tabu_until;
    std::vector<int32_t> stamp;
    int32_t cur_stamp = 1;
    uint64_t iter = 0;
    std::mt19937_64 rng;

    std::vector<int32_t> scratch_U;
    std::vector<int32_t> scratch_R;
    std::vector<int32_t> scratch_A;
    std::vector<int32_t> u_idx;

    explicit SolverState(const Graph& graph, uint64_t seed)
        : g(graph),
          in_S(graph.ng, 0),
          dom_cnt(graph.ng, 0),
          S_pos(graph.ng, -1),
          dom2_pos(graph.ng, -1),
          tabu_until(graph.ng, 0),
          stamp(graph.ng, 0),
          rng(seed),
          u_idx(graph.ng, -1) {
        load_S(graph.init_S);
    }

    void sync_lists() {
        S_list.clear();
        dom2_list.clear();
        std::fill(S_pos.begin(), S_pos.end(), -1);
        std::fill(dom2_pos.begin(), dom2_pos.end(), -1);
        std::fill(dom_cnt.begin(), dom_cnt.end(), 0);
        s_size = 0;
        for (int32_t u = 0; u < g.ng; ++u) {
            if (in_S[u]) {
                S_pos[u] = (int32_t)S_list.size();
                S_list.push_back(u);
                s_size++;
                dom_cnt[u]++;
                for (int32_t ei = g.offsets[u]; ei < g.offsets[u + 1]; ++ei) {
                    dom_cnt[g.adj[ei]]++;
                }
            }
        }
        for (int32_t v = 0; v < g.ng; ++v) {
            if (!in_S[v] && dom_cnt[v] >= 2) {
                dom2_pos[v] = (int32_t)dom2_list.size();
                dom2_list.push_back(v);
            }
        }
    }

    void load_S(const std::vector<uint8_t>& src) {
        in_S = src;
        sync_lists();
    }

    inline void track_dom2_add(int32_t w) {
        if (!in_S[w] && dom_cnt[w] >= 2 && dom2_pos[w] < 0) {
            dom2_pos[w] = (int32_t)dom2_list.size();
            dom2_list.push_back(w);
        }
    }
    inline void track_dom2_del(int32_t w) {
        if (dom2_pos[w] >= 0 && (in_S[w] || dom_cnt[w] < 2)) {
            int32_t p = dom2_pos[w];
            int32_t last = dom2_list.back();
            dom2_list[p] = last;
            dom2_pos[last] = p;
            dom2_list.pop_back();
            dom2_pos[w] = -1;
        }
    }

    void remove_from_S(int32_t u) {
        in_S[u] = 0;
        s_size--;
        int32_t p = S_pos[u];
        int32_t last = S_list.back();
        S_list[p] = last;
        S_pos[last] = p;
        S_list.pop_back();
        S_pos[u] = -1;

        dom_cnt[u]--;
        if (dom_cnt[u] >= 2) track_dom2_add(u);
        for (int32_t ei = g.offsets[u]; ei < g.offsets[u + 1]; ++ei) {
            int32_t w = g.adj[ei];
            dom_cnt[w]--;
            if (dom_cnt[w] == 1) track_dom2_del(w);
        }
    }

    void add_to_S(int32_t v) {
        in_S[v] = 1;
        s_size++;
        S_pos[v] = (int32_t)S_list.size();
        S_list.push_back(v);
        track_dom2_del(v);

        dom_cnt[v]++;
        for (int32_t ei = g.offsets[v]; ei < g.offsets[v + 1]; ++ei) {
            int32_t w = g.adj[ei];
            dom_cnt[w]++;
            if (dom_cnt[w] == 2) track_dom2_add(w);
        }
    }

    // Collect undominated vertices U after temporary removal of R (already removed from S!)
    // Exact set of undominated vertices: any w whose dom_cnt[w] == 0.
    // Note: every vertex whose dom_cnt dropped to 0 MUST be either in R or in N(R)!
    void collect_undom_after_rem(const std::vector<int32_t>& R, std::vector<int32_t>& U) {
        U.clear();
        int32_t st = ++cur_stamp;
        if (st > 2000000000) {
            std::fill(stamp.begin(), stamp.end(), 0);
            cur_stamp = 1;
            st = 1;
        }
        for (int32_t u : R) {
            if (!in_S[u] && dom_cnt[u] == 0 && stamp[u] != st) {
                stamp[u] = st;
                U.push_back(u);
            }
            for (int32_t ei = g.offsets[u]; ei < g.offsets[u + 1]; ++ei) {
                int32_t w = g.adj[ei];
                if (!in_S[w] && dom_cnt[w] == 0 && stamp[w] != st) {
                    stamp[w] = st;
                    U.push_back(w);
                }
            }
        }
    }

    // Try greedy randomized MIDS on G[U] when |U| > 64 or as fast baseline
    void greedy_mids_U(const std::vector<int32_t>& U, std::vector<int32_t>& out_A, bool rand_tie) {
        out_A.clear();
        int K = (int)U.size();
        for (int i = 0; i < K; ++i) u_idx[U[i]] = i;

        std::vector<uint8_t> dom(K, 0);
        std::vector<uint8_t> alive(K, 1);
        std::vector<int32_t> u_deg(K, 0);
        for (int i = 0; i < K; ++i) {
            int32_t u = U[i];
            int cnt = 0;
            for (int32_t ei = g.offsets[u]; ei < g.offsets[u + 1]; ++ei) {
                if (u_idx[g.adj[ei]] >= 0) cnt++;
            }
            u_deg[i] = cnt;
        }
        int rem_undom = K;
        while (rem_undom > 0) {
            // Find min-degree undominated target, or max-undom-coverage candidate
            int best_i = -1;
            int best_score = -1000000;
            for (int i = 0; i < K; ++i) {
                if (!alive[i]) continue;
                int32_t u = U[i];
                int cov = dom[i] ? 0 : 1;
                for (int32_t ei = g.offsets[u]; ei < g.offsets[u + 1]; ++ei) {
                    int j = u_idx[g.adj[ei]];
                    if (j >= 0 && !dom[j]) cov++;
                }
                if (cov == 0) continue;
                int sc = cov * 1024 - u_deg[i] * 8 + (rand_tie ? (int)(rng() & 63ULL) : 0);
                if (sc > best_score) {
                    best_score = sc;
                    best_i = i;
                }
            }
            if (best_i < 0) break;
            out_A.push_back(U[best_i]);
            auto block_node = [&](int j) {
                if (!dom[j]) {
                    dom[j] = 1;
                    rem_undom--;
                }
                alive[j] = 0;
            };
            block_node(best_i);
            int32_t bu = U[best_i];
            for (int32_t ei = g.offsets[bu]; ei < g.offsets[bu + 1]; ++ei) {
                int j = u_idx[g.adj[ei]];
                if (j >= 0) block_node(j);
            }
        }
        for (int i = 0; i < K; ++i) u_idx[U[i]] = -1;
    }

    // Attempt exact (or greedy) replacement of R subset S.
    // Returns delta = |new_A| - |R| (<= 0 means accepted if accept_eq && delta == 0, else delta < 0).
    int try_replace_R(const std::vector<int32_t>& R, bool allow_eq, uint64_t node_lim = 50000) {
        int r_sz = (int)R.size();
        if (r_sz == 0) return 1;
        for (int32_t u : R) remove_from_S(u);
        collect_undom_after_rem(R, scratch_U);

        int K = (int)scratch_U.size();
        bool found = false;
        scratch_A.clear();

        if (K == 0) {
            found = true;
        } else if (K <= 64) {
            ExactMids64 solver;
            for (int i = 0; i < K; ++i) u_idx[scratch_U[i]] = i;
            for (int i = 0; i < K; ++i) {
                uint64_t mask = (1ULL << i);
                int32_t u = scratch_U[i];
                for (int32_t ei = g.offsets[u]; ei < g.offsets[u + 1]; ++ei) {
                    int j = u_idx[g.adj[ei]];
                    if (j >= 0) mask |= (1ULL << j);
                }
                solver.closed_nbr[i] = mask;
            }
            for (int i = 0; i < K; ++i) u_idx[scratch_U[i]] = -1;

            int cutoff = allow_eq ? (r_sz + 1) : r_sz;
            if (solver.solve(K, cutoff, node_lim)) {
                uint64_t m = solver.best_mask;
                // Wait: if allow_eq and |A| == r_sz, check if A != R (skip identical set!)
                for (int i = 0; i < K; ++i) {
                    if (m & (1ULL << i)) scratch_A.push_back(scratch_U[i]);
                }
                found = true;
            }
        } else {
            // Greedy multistart on larger U
            int trials = (K < 250) ? 4 : 2;
            std::vector<int32_t> cand;
            for (int t = 0; t < trials; ++t) {
                greedy_mids_U(scratch_U, cand, t > 0);
                if ((int)cand.size() < r_sz || (allow_eq && (int)cand.size() == r_sz)) {
                    if (!found || cand.size() < scratch_A.size()) {
                        scratch_A = cand;
                        found = true;
                    }
                }
            }
        }

        if (found) {
            int new_sz = (int)scratch_A.size();
            bool same_as_R = false;
            if (new_sz == r_sz) {
                // Check if scratch_A is literally R
                int match = 0;
                for (int32_t a : scratch_A) {
                    for (int32_t u : R) {
                        if (a == u) {
                            match++;
                            break;
                        }
                    }
                }
                same_as_R = (match == r_sz);
            }
            if (new_sz < r_sz || (allow_eq && new_sz == r_sz && !same_as_R)) {
                for (int32_t a : scratch_A) add_to_S(a);
                return new_sz - r_sz;
            }
        }
        // Revert
        for (int32_t u : R) add_to_S(u);
        return 1;
    }

    // Specific forced-(v)-swap when v not in S has dom_cnt[v] >= 2:
    // Removes S_v = N(v) cap S, adds v, then solves G[U] optimally.
    int try_force_v_move(int32_t v, bool allow_eq) {
        if (in_S[v] || dom_cnt[v] < 2) return 1;
        scratch_R.clear();
        for (int32_t ei = g.offsets[v]; ei < g.offsets[v + 1]; ++ei) {
            int32_t u = g.adj[ei];
            if (in_S[u]) scratch_R.push_back(u);
        }
        int k = (int)scratch_R.size();
        if (k < 2) return 1;
        for (int32_t u : scratch_R) remove_from_S(u);
        add_to_S(v);
        collect_undom_after_rem(scratch_R, scratch_U);

        int K = (int)scratch_U.size();
        bool found = false;
        scratch_A.clear();
        int budget_rem = allow_eq ? k : (k - 1);  // total new = 1 + |A| <= k (if eq) or k-1 (if strict)

        if (K == 0) {
            found = true;
        } else if (K <= 64) {
            ExactMids64 solver;
            for (int i = 0; i < K; ++i) u_idx[scratch_U[i]] = i;
            for (int i = 0; i < K; ++i) {
                uint64_t mask = (1ULL << i);
                int32_t u = scratch_U[i];
                for (int32_t ei = g.offsets[u]; ei < g.offsets[u + 1]; ++ei) {
                    int j = u_idx[g.adj[ei]];
                    if (j >= 0) mask |= (1ULL << j);
                }
                solver.closed_nbr[i] = mask;
            }
            for (int i = 0; i < K; ++i) u_idx[scratch_U[i]] = -1;

            if (solver.solve(K, budget_rem, 50000)) {
                for (int i = 0; i < K; ++i) {
                    if (solver.best_mask & (1ULL << i)) scratch_A.push_back(scratch_U[i]);
                }
                found = true;
            }
        } else {
            std::vector<int32_t> cand;
            greedy_mids_U(scratch_U, cand, true);
            if ((int)cand.size() < budget_rem) {
                scratch_A = cand;
                found = true;
            }
        }

        if (found) {
            int new_tot = 1 + (int)scratch_A.size();
            for (int32_t a : scratch_A) add_to_S(a);
            return new_tot - k;
        }
        remove_from_S(v);
        for (int32_t u : scratch_R) add_to_S(u);
        return 1;
    }

    // Build small S-cluster R of size 2..max_r within 2 hops of center S-node u (via common non-S neighbors)
    void collect_dist2_S_ball(int32_t u, int max_r, std::vector<int32_t>& R) {
        R.clear();
        R.push_back(u);
        int32_t st = ++cur_stamp;
        stamp[u] = st;
        std::vector<int32_t> cands;
        for (int32_t ei = g.offsets[u]; ei < g.offsets[u + 1]; ++ei) {
            int32_t mid = g.adj[ei];
            for (int32_t ej = g.offsets[mid]; ej < g.offsets[mid + 1]; ++ej) {
                int32_t w = g.adj[ej];
                if (in_S[w] && stamp[w] != st) {
                    stamp[w] = st;
                    cands.push_back(w);
                }
            }
        }
        std::shuffle(cands.begin(), cands.end(), rng);
        for (int i = 0; i < (int)cands.size() && (int)R.size() < max_r; ++i) {
            R.push_back(cands[i]);
        }
    }

    // Build broader BFS S-ball (radius 3-5) for ruin & recreate
    void collect_bfs_S_ball(int32_t seed_node, int target_r, std::vector<int32_t>& R) {
        R.clear();
        int32_t st = ++cur_stamp;
        std::vector<int32_t> q;
        q.push_back(seed_node);
        stamp[seed_node] = st;
        size_t head = 0;
        while (head < q.size() && (int)R.size() < target_r && q.size() < 400) {
            int32_t x = q[head++];
            if (in_S[x]) R.push_back(x);
            for (int32_t ei = g.offsets[x]; ei < g.offsets[x + 1]; ++ei) {
                int32_t w = g.adj[ei];
                if (stamp[w] != st) {
                    stamp[w] = st;
                    q.push_back(w);
                }
            }
        }
    }

    bool verify_valid() const {
        for (int32_t u = 0; u < g.ng; ++u) {
            if (in_S[u]) {
                for (int32_t ei = g.offsets[u]; ei < g.offsets[u + 1]; ++ei) {
                    if (in_S[g.adj[ei]]) return false;
                }
            } else {
                bool ok = false;
                for (int32_t ei = g.offsets[u]; ei < g.offsets[u + 1]; ++ei) {
                    if (in_S[g.adj[ei]]) {
                        ok = true;
                        break;
                    }
                }
                if (!ok) return false;
            }
        }
        return true;
    }
};

struct GlobalBest {
    std::mutex mtx;
    int32_t best_giant_size = 0;
    int32_t small_opt_cost = 0;
    std::vector<uint8_t> best_S;
    std::chrono::steady_clock::time_point start_time;
    std::chrono::steady_clock::time_point last_imp_time;
    std::string out_path;

    void maybe_update(int tid, const std::vector<uint8_t>& S_cand, int32_t sz, const SolverState& st_ref) {
        std::lock_guard<std::mutex> lk(mtx);
        if (sz < best_giant_size) {
            if (!st_ref.verify_valid()) {
                std::fprintf(stderr, "ERROR: invalid MIDS detected in thread %d\n", tid);
                return;
            }
            best_giant_size = sz;
            best_S = S_cand;
            auto now = std::chrono::steady_clock::now();
            last_imp_time = now;
            double dt = std::chrono::duration<double>(now - start_time).count();
            std::printf("[MIDS_LS t=%.1fs thr=%d] NEW BEST total=%d (giant=%d, small=%d)\n",
                        dt, tid, sz + small_opt_cost, sz, small_opt_cost);
            std::fflush(stdout);

            std::string tmp = out_path + ".tmp";
            FILE* f = std::fopen(tmp.c_str(), "w");
            if (f) {
                std::fprintf(f, "%d\n", small_opt_cost);
                for (int32_t i = 0; i < (int32_t)best_S.size(); ++i) {
                    if (best_S[i]) std::fprintf(f, "%d\n", i);
                }
                std::fclose(f);
                std::rename(tmp.c_str(), out_path.c_str());
            }
        }
    }
};

static void worker(int tid, const Graph& g, GlobalBest& gb, double budget_secs, uint64_t seed_base) {
    SolverState st(g, seed_base + (uint64_t)tid * 1000003ULL + 7ULL);
    int32_t local_best_sz = st.s_size;
    std::vector<uint8_t> local_best_S = st.in_S;

    auto t_end = gb.start_time + std::chrono::duration<double>(budget_secs);

    // Exhaustive fast greedy pass over dom2_list
    auto polish_dom2 = [&](bool allow_eq) {
        int improvements = 0;
        std::vector<int32_t> snap = st.dom2_list;
        std::shuffle(snap.begin(), snap.end(), st.rng);
        for (int32_t v : snap) {
            if (std::chrono::steady_clock::now() >= t_end) break;
            if (st.in_S[v] || st.dom_cnt[v] < 2) continue;
            if (allow_eq && st.tabu_until[v] > st.iter) continue;
            int d = st.try_force_v_move(v, allow_eq);
            st.iter++;
            if (d < 0) {
                improvements++;
                if (st.s_size < local_best_sz) {
                    local_best_sz = st.s_size;
                    local_best_S = st.in_S;
                    gb.maybe_update(tid, st.in_S, st.s_size, st);
                }
            } else if (d == 0) {
                st.tabu_until[v] = st.iter + 200;
            }
        }
        return improvements;
    };

    // Initial full dom2 sweep
    while (polish_dom2(false) > 0) {}

    // Sweep S-balls (R = {u} and small dist-2 clusters)
    uint64_t cycle = 0;
    auto last_sync = std::chrono::steady_clock::now();
    std::vector<int32_t> R;
    while (std::chrono::steady_clock::now() < t_end) {
        cycle++;
        // Thread role specialization:
        // tid 0, 1: systematic S-ball exact LNS (k=1,2,3,4,5,6) + dom2 polish
        // tid 2, 3: medium/large BFS ruin-and-recreate (k=8..30) + exact polish
        // tid 4, 5: plateau-walk (allow_eq) + small-ball exact polish
        int sweep_sz = std::min((int)st.S_list.size(), (tid < 2) ? 6000 : 2500);
        for (int step = 0; step < sweep_sz; ++step) {
            if ((step & 255) == 0 && std::chrono::steady_clock::now() >= t_end) break;

            if (tid < 2) {
                int idx = st.rng() % st.S_list.size();
                int32_t u = st.S_list[idx];
                int r_target = 1 + (int)(st.rng() % 5);
                if (r_target == 1) {
                    R.assign(1, u);
                } else {
                    st.collect_dist2_S_ball(u, r_target, R);
                }
                int d = st.try_replace_R(R, (step % 7 == 0), 40000);
                st.iter++;
                if (d < 0 && st.s_size < local_best_sz) {
                    local_best_sz = st.s_size;
                    local_best_S = st.in_S;
                    gb.maybe_update(tid, st.in_S, st.s_size, st);
                }
            } else if (tid < 4) {
                int32_t center;
                if (!st.dom2_list.empty() && (st.rng() & 1)) {
                    center = st.dom2_list[st.rng() % st.dom2_list.size()];
                } else {
                    center = st.S_list[st.rng() % st.S_list.size()];
                }
                int r_target = 6 + (int)(st.rng() % 18);
                st.collect_bfs_S_ball(center, r_target, R);
                int d = st.try_replace_R(R, (step % 5 == 0), 60000);
                st.iter++;
                if (d < 0 && st.s_size < local_best_sz) {
                    local_best_sz = st.s_size;
                    local_best_S = st.in_S;
                    gb.maybe_update(tid, st.in_S, st.s_size, st);
                }
            } else {
                // Plateau walk on dom2 + 2-node S clusters
                if (!st.dom2_list.empty() && (st.rng() % 3 != 0)) {
                    int32_t v = st.dom2_list[st.rng() % st.dom2_list.size()];
                    if (st.tabu_until[v] <= st.iter) {
                        int d = st.try_force_v_move(v, true);
                        st.iter++;
                        if (d == 0) st.tabu_until[v] = st.iter + 150;
                        if (d < 0 && st.s_size < local_best_sz) {
                            local_best_sz = st.s_size;
                            local_best_S = st.in_S;
                            gb.maybe_update(tid, st.in_S, st.s_size, st);
                        }
                    }
                } else {
                    int32_t u = st.S_list[st.rng() % st.S_list.size()];
                    st.collect_dist2_S_ball(u, 2 + (int)(st.rng() % 4), R);
                    int d = st.try_replace_R(R, true, 30000);
                    st.iter++;
                    if (d < 0 && st.s_size < local_best_sz) {
                        local_best_sz = st.s_size;
                        local_best_S = st.in_S;
                        gb.maybe_update(tid, st.in_S, st.s_size, st);
                    }
                }
            }
        }

        // Strict polish on dom2 after each cycle
        while (std::chrono::steady_clock::now() < t_end && polish_dom2(false) > 0) {}

        // Periodically sync with global best or diversify
        auto now = std::chrono::steady_clock::now();
        if (std::chrono::duration<double>(now - last_sync).count() > 20.0) {
            last_sync = now;
            std::vector<uint8_t> gS;
            int32_t gsz;
            {
                std::lock_guard<std::mutex> lk(gb.mtx);
                gsz = gb.best_giant_size;
                gS = gb.best_S;
            }
            if (gsz < st.s_size - (tid >= 4 ? 15 : 3)) {
                st.load_S(gS);
                local_best_sz = gsz;
                local_best_S = gS;
                // Diversify on tid >= 2 by running a few plateau moves
                if (tid >= 2) {
                    for (int p = 0; p < 12; ++p) {
                        if (st.dom2_list.empty()) break;
                        int32_t v = st.dom2_list[st.rng() % st.dom2_list.size()];
                        st.try_force_v_move(v, true);
                    }
                }
            }
        }
    }
}

int main(int argc, char** argv) {
    if (argc < 5) {
        std::fprintf(stderr, "Usage: %s <bin> <out_txt> <budget_secs> <threads> [seed] [warm_txt]\n", argv[0]);
        return 1;
    }
    std::string bin_p = argv[1];
    std::string out_p = argv[2];
    double budget = std::atof(argv[3]);
    int n_threads = std::atoi(argv[4]);
    uint64_t seed_base = (argc >= 6) ? std::strtoull(argv[5], nullptr, 10) : 20261215ULL;
    std::string warm_txt = (argc >= 7) ? argv[6] : "";

    Graph g;
    if (!load_graph(bin_p, g, warm_txt)) {
        std::fprintf(stderr, "Failed to load %s\n", bin_p.c_str());
        return 1;
    }

    int init_giant = 0;
    for (uint8_t x : g.init_S) init_giant += x;
    std::printf("Loaded %s: ng=%d mg=%d init_giant=%d small=%d total=%d threads=%d budget=%.1fs\n",
                bin_p.c_str(), g.ng, g.mg, init_giant, g.small_opt_cost, init_giant + g.small_opt_cost, n_threads, budget);
    std::fflush(stdout);

    GlobalBest gb;
    gb.best_giant_size = init_giant;
    gb.small_opt_cost = g.small_opt_cost;
    gb.best_S = g.init_S;
    gb.start_time = std::chrono::steady_clock::now();
    gb.last_imp_time = gb.start_time;
    gb.out_path = out_p;

    // Write initial
    {
        FILE* f = std::fopen(out_p.c_str(), "w");
        if (f) {
            std::fprintf(f, "%d\n", gb.small_opt_cost);
            for (int32_t i = 0; i < g.ng; ++i) {
                if (gb.best_S[i]) std::fprintf(f, "%d\n", i);
            }
            std::fclose(f);
        }
    }

    std::vector<std::thread> thrs;
    for (int t = 0; t < n_threads; ++t) {
        thrs.emplace_back(worker, t, std::cref(g), std::ref(gb), budget, seed_base);
    }
    for (auto& th : thrs) th.join();

    double total_dt = std::chrono::duration<double>(std::chrono::steady_clock::now() - gb.start_time).count();
    std::printf("DONE dt=%.1fs final_total=%d (giant=%d, small=%d)\n",
                total_dt, gb.best_giant_size + gb.small_opt_cost, gb.best_giant_size, gb.small_opt_cost);
    return 0;
}
