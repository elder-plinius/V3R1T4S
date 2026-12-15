// Exact Mutation-Tree Multi-Start + 3-Mode Detach/Reinsert + Euler Prefix/Suffix Engine + Guided LNS/SA Solver
// Usage: ./dna_phylo_v4 <dna_prob.txt> <out_tree.txt> <secs> <seed> <mode> [init_tree.txt]
//   mode 0: warm-start + balanced LNS / SA
//   mode 1: cold-start (12 diverse 3-mode greedy starts) + LNS / SA
//   mode 2: warm-start + heavy LNS Ruin-and-Recreate
//   mode 3: warm-start + wider-temperature SA + LNS
#include <algorithm>
#include <cassert>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <string>
#include <vector>

static int N, M;
static std::vector<int64_t> base0;       // N
static std::vector<int64_t> delta_flat;  // M * N: delta[(m-1)*N + c]
static std::vector<int> start_parent;    // M + 1
static std::vector<int64_t> cell_lb;     // N: theoretical min cost per cell

struct TreeCtx {
    int K = 0; // active node count (<= M + 1)
    std::vector<int> head, nxt, pre, tin, tout, parent_cur, child_cnt;
    std::vector<int64_t> path;       // (M + 1) * N
    std::vector<int64_t> best_c;     // N
    std::vector<int64_t> bin_sub;    // (M + 1) * N
    std::vector<int64_t> bin_strict; // (M + 1) * N
    std::vector<int64_t> pref_min;   // (M + 2) * N: min over pre[0..len-1]
    std::vector<int64_t> suff_min;   // (M + 2) * N: min over pre[pos..K-1]
    std::vector<int64_t> tmp_buf;    // N
    std::vector<int> active_list;    // active nodes in DFS preorder

    void init() {
        head.assign(M + 1, -1);
        nxt.assign(M + 1, -1);
        pre.assign(M + 1, 0);
        tin.assign(M + 1, -1);
        tout.assign(M + 1, -1);
        parent_cur.assign(M + 1, 0);
        child_cnt.assign(M + 1, 0);
        path.assign((size_t)(M + 1) * N, 0);
        best_c.assign(N, 0);
        bin_sub.assign((size_t)(M + 1) * N, 0);
        bin_strict.assign((size_t)(M + 1) * N, 0);
        pref_min.assign((size_t)(M + 2) * N, 0);
        suff_min.assign((size_t)(M + 2) * N, 0);
        tmp_buf.assign(N, 0);
        active_list.reserve(M + 1);
    }

    int64_t build_eval(const std::vector<int>& p, std::vector<int>* out_home = nullptr) {
        std::fill(head.begin(), head.end(), -1);
        for (int u = 1; u <= M; ++u) {
            int pu = p[u];
            nxt[u] = head[pu];
            head[pu] = u;
        }
        for (int c = 0; c < N; ++c) {
            path[c] = base0[c];
            best_c[c] = base0[c];
        }
        if (out_home) out_home->assign(N, 0);

        int timer = 0;
        struct Frame { int u; int e; };
        std::vector<Frame> stk;
        stk.reserve(M + 1);
        tin[0] = timer;
        pre[timer] = 0;
        ++timer;
        stk.push_back({0, head[0]});
        while (!stk.empty()) {
            auto& f = stk.back();
            int v = f.e;
            if (v != -1) {
                f.e = nxt[v];
                int pu = f.u;
                tin[v] = timer;
                pre[timer] = v;
                ++timer;
                const int64_t* pp = &path[(size_t)pu * N];
                int64_t* pv = &path[(size_t)v * N];
                const int64_t* dl = &delta_flat[(size_t)(v - 1) * N];
                if (out_home) {
                    for (int c = 0; c < N; ++c) {
                        int64_t val = pp[c] + dl[c];
                        pv[c] = val;
                        if (val < best_c[c]) {
                            best_c[c] = val;
                            (*out_home)[c] = v;
                        }
                    }
                } else {
                    for (int c = 0; c < N; ++c) {
                        int64_t val = pp[c] + dl[c];
                        pv[c] = val;
                        if (val < best_c[c]) best_c[c] = val;
                    }
                }
                stk.push_back({v, head[v]});
            } else {
                tout[f.u] = timer - 1;
                stk.pop_back();
            }
        }
        assert(timer == M + 1);
        K = timer;
        __int128 tot = 0;
        for (int c = 0; c < N; ++c) tot += best_c[c];
        return (int64_t)tot;
    }

    int64_t build_active(const std::vector<int>& p, const std::vector<uint8_t>& active) {
        const int64_t INF = (1LL << 60);
        std::fill(head.begin(), head.end(), -1);
        std::fill(child_cnt.begin(), child_cnt.end(), 0);
        std::fill(tin.begin(), tin.end(), -1);
        for (int u = 1; u <= M; ++u) {
            if (!active[u]) continue;
            int pu = p[u];
            assert(pu >= 0 && active[pu]);
            parent_cur[u] = pu;
            nxt[u] = head[pu];
            head[pu] = u;
            ++child_cnt[pu];
        }
        parent_cur[0] = -1;
        for (int c = 0; c < N; ++c) {
            path[c] = base0[c];
            best_c[c] = base0[c];
            bin_strict[c] = INF;
        }

        int timer = 0;
        active_list.clear();
        struct Frame { int u; int e; };
        std::vector<Frame> stk;
        stk.reserve(M + 1);
        tin[0] = timer;
        pre[timer] = 0;
        active_list.push_back(0);
        ++timer;
        stk.push_back({0, head[0]});

        while (!stk.empty()) {
            auto& f = stk.back();
            int u = f.u;
            int v = f.e;
            if (v != -1) {
                f.e = nxt[v];
                tin[v] = timer;
                pre[timer] = v;
                active_list.push_back(v);
                ++timer;
                const int64_t* pp = &path[(size_t)u * N];
                int64_t* pv = &path[(size_t)v * N];
                const int64_t* dl = &delta_flat[(size_t)(v - 1) * N];
                int64_t* bs_v = &bin_strict[(size_t)v * N];
                for (int c = 0; c < N; ++c) {
                    int64_t val = pp[c] + dl[c];
                    pv[c] = val;
                    if (val < best_c[c]) best_c[c] = val;
                    bs_v[c] = INF;
                }
                stk.push_back({v, head[v]});
            } else {
                tout[u] = timer - 1;
                const int64_t* pu_path = &path[(size_t)u * N];
                const int64_t* bs_u = &bin_strict[(size_t)u * N];
                int64_t* sub_u = &bin_sub[(size_t)u * N];
                if (u != 0) {
                    int pu = parent_cur[u];
                    int64_t* bs_p = &bin_strict[(size_t)pu * N];
                    for (int c = 0; c < N; ++c) {
                        int64_t sv = (pu_path[c] < bs_u[c]) ? pu_path[c] : bs_u[c];
                        sub_u[c] = sv;
                        if (sv < bs_p[c]) bs_p[c] = sv;
                    }
                } else {
                    for (int c = 0; c < N; ++c) {
                        sub_u[c] = (pu_path[c] < bs_u[c]) ? pu_path[c] : bs_u[c];
                    }
                }
                stk.pop_back();
            }
        }
        K = timer;
        // Prefix & suffix mins over pre[0..K-1]
        for (int c = 0; c < N; ++c) {
            pref_min[c] = INF;
            suff_min[(size_t)K * N + c] = INF;
        }
        for (int i = 0; i < K; ++i) {
            int w = pre[i];
            const int64_t* pw = &path[(size_t)w * N];
            const int64_t* pr = &pref_min[(size_t)i * N];
            int64_t* pn = &pref_min[(size_t)(i + 1) * N];
            for (int c = 0; c < N; ++c) {
                pn[c] = (pr[c] < pw[c]) ? pr[c] : pw[c];
            }
        }
        for (int i = K - 1; i >= 0; --i) {
            int w = pre[i];
            const int64_t* pw = &path[(size_t)w * N];
            const int64_t* sn = &suff_min[(size_t)(i + 1) * N];
            int64_t* sc = &suff_min[(size_t)i * N];
            for (int c = 0; c < N; ++c) {
                sc[c] = (sn[c] < pw[c]) ? sn[c] : pw[c];
            }
        }
        __int128 tot = 0;
        for (int c = 0; c < N; ++c) tot += best_c[c];
        return (int64_t)tot;
    }

    inline bool is_desc(int cand, int u) const {
        return tin[u] >= 0 && tin[cand] >= tin[u] && tin[cand] <= tout[u];
    }

    // Fast SPR evaluation after build_active on all nodes (tmp_buf holds bout[u])
    void prep_bout_sub(int u) {
        const int64_t* pr = &pref_min[(size_t)tin[u] * N];
        const int64_t* sf = &suff_min[(size_t)(tout[u] + 1) * N];
        for (int c = 0; c < N; ++c) {
            tmp_buf[c] = (pr[c] < sf[c]) ? pr[c] : sf[c];
        }
    }

    inline int64_t eval_spr_cand(int u, int old_p, int cand) const {
        const int64_t* po = &path[(size_t)old_p * N];
        const int64_t* pc = &path[(size_t)cand * N];
        const int64_t* bu = &bin_sub[(size_t)u * N];
        __int128 tot = 0;
        for (int c = 0; c < N; ++c) {
            int64_t in_v = bu[c] + (pc[c] - po[c]);
            tot += (tmp_buf[c] < in_v ? tmp_buf[c] : in_v);
        }
        return (int64_t)tot;
    }

    struct Placement {
        int mode;   // 1=leaf under arg, 2=splice above arg, 3=splice below all of arg
        int arg;
        int64_t cost;
    };

    // Given build_active already called with active[u] == 0, evaluate ALL 3 placement modes for u simultaneously
    Placement best_3mode_placement(int u, std::mt19937_64* rng_jitter = nullptr, double noise_amp = 0.0) const {
        const int64_t* dl = &delta_flat[(size_t)(u - 1) * N];
        int best_mode = 1, best_arg = 0;
        int64_t best_true = (1LL << 62);
        double best_noisy = 1e30;
        std::uniform_real_distribution<double> u01(0.0, 1.0);

        for (int q : active_list) {
            // Mode 1: Leaf under q
            {
                const int64_t* pq = &path[(size_t)q * N];
                __int128 tot = 0;
                for (int c = 0; c < N; ++c) {
                    int64_t uv = pq[c] + dl[c];
                    tot += (best_c[c] < uv ? best_c[c] : uv);
                }
                int64_t tc = (int64_t)tot;
                double sc = rng_jitter ? ((double)tc + (u01(*rng_jitter) - 0.5) * noise_amp) : (double)tc;
                if (sc < best_noisy || (!rng_jitter && tc < best_true)) {
                    best_noisy = sc;
                    best_true = tc;
                    best_mode = 1;
                    best_arg = q;
                }
            }
            // Mode 2: Splice-Above q (q >= 1)
            if (q >= 1) {
                int pv = parent_cur[q];
                const int64_t* ppv = &path[(size_t)pv * N];
                const int64_t* bsq = &bin_sub[(size_t)q * N];
                const int64_t* pr = &pref_min[(size_t)tin[q] * N];
                const int64_t* sf = &suff_min[(size_t)(tout[q] + 1) * N];
                __int128 tot = 0;
                for (int c = 0; c < N; ++c) {
                    int64_t bout = (pr[c] < sf[c]) ? pr[c] : sf[c];
                    int64_t mv = (ppv[c] < bsq[c]) ? ppv[c] : bsq[c];
                    int64_t in_v = mv + dl[c];
                    tot += (bout < in_v ? bout : in_v);
                }
                int64_t tc = (int64_t)tot;
                double sc = rng_jitter ? ((double)tc + (u01(*rng_jitter) - 0.5) * noise_amp) : (double)tc;
                if (sc < best_noisy || (!rng_jitter && tc < best_true)) {
                    best_noisy = sc;
                    best_true = tc;
                    best_mode = 2;
                    best_arg = q;
                }
            }
            // Mode 3: Splice-Below-All q (when q has >= 2 children)
            if (child_cnt[q] >= 2) {
                const int64_t* pq = &path[(size_t)q * N];
                const int64_t* bst = &bin_strict[(size_t)q * N];
                const int64_t* pr = &pref_min[(size_t)(tin[q] + 1) * N];
                const int64_t* sf = &suff_min[(size_t)(tout[q] + 1) * N];
                __int128 tot = 0;
                for (int c = 0; c < N; ++c) {
                    int64_t bout = (pr[c] < sf[c]) ? pr[c] : sf[c];
                    int64_t mv = (pq[c] < bst[c]) ? pq[c] : bst[c];
                    int64_t in_v = mv + dl[c];
                    tot += (bout < in_v ? bout : in_v);
                }
                int64_t tc = (int64_t)tot;
                double sc = rng_jitter ? ((double)tc + (u01(*rng_jitter) - 0.5) * noise_amp) : (double)tc;
                if (sc < best_noisy || (!rng_jitter && tc < best_true)) {
                    best_noisy = sc;
                    best_true = tc;
                    best_mode = 3;
                    best_arg = q;
                }
            }
        }
        return {best_mode, best_arg, best_true};
    }
};

static inline void detach_node(std::vector<int>& p, std::vector<uint8_t>& active, int u) {
    int pu = p[u];
    for (int x = 1; x <= M; ++x) {
        if (active[x] && p[x] == u) p[x] = pu;
    }
    p[u] = -1;
    active[u] = 0;
}

static inline void apply_placement(std::vector<int>& p, std::vector<uint8_t>& active, int u,
                                   const TreeCtx::Placement& pl) {
    if (pl.mode == 1) {
        p[u] = pl.arg;
    } else if (pl.mode == 2) {
        int v = pl.arg;
        p[u] = p[v];
        p[v] = u;
    } else {
        int q = pl.arg;
        for (int x = 1; x <= M; ++x) {
            if (active[x] && p[x] == q) p[x] = u;
        }
        p[u] = q;
    }
    active[u] = 1;
}

static inline void apply_label_swap(std::vector<int>& p, int u, int v) {
    std::swap(p[u], p[v]);
    for (int x = 1; x <= M; ++x) {
        if (p[x] == u) p[x] = v;
        else if (p[x] == v) p[x] = u;
    }
}

static void save_tree(const std::string& out_path, TreeCtx& ctx, const std::vector<int>& p, int64_t expected_cost) {
    std::vector<int> home;
    int64_t exact_cost = ctx.build_eval(p, &home);
    assert(exact_cost == expected_cost);
    std::string tmp_path = out_path + ".tmp";
    {
        std::ofstream fo(tmp_path);
        fo << exact_cost << "\n";
        for (int m2 = 1; m2 <= M; ++m2) fo << p[m2] << (m2 == M ? "\n" : " ");
        for (int c2 = 0; c2 < N; ++c2) fo << home[c2] << (c2 + 1 == N ? "\n" : " ");
    }
    std::rename(tmp_path.c_str(), out_path.c_str());
}

int64_t full_pair_swaps(TreeCtx& ctx, std::vector<int>& p, int64_t cur_cost,
                        std::chrono::steady_clock::time_point t0, double secs) {
    for (int round = 0; round < 5; ++round) {
        bool impr = false;
        for (int u = 1; u <= M; ++u) {
            if (std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count() >= secs) return cur_cost;
            for (int v = u + 1; v <= M; ++v) {
                std::vector<int> tp = p;
                apply_label_swap(tp, u, v);
                int64_t nc = ctx.build_eval(tp);
                if (nc < cur_cost) {
                    p = tp;
                    cur_cost = nc;
                    impr = true;
                }
            }
        }
        if (!impr) break;
    }
    return cur_cost;
}

int64_t local_polish(TreeCtx& ctx, std::vector<int>& p, int64_t cur_cost, std::mt19937_64& rng,
                     std::chrono::steady_clock::time_point t0, double secs, bool try_swaps) {
    std::vector<int> order(M);
    std::iota(order.begin(), order.end(), 1);
    std::vector<uint8_t> active(M + 1, 1);

    for (int rd = 0; rd < 30; ++rd) {
        bool impr = false;

        // 1. Exact SPR sweep (using Euler prefix/suffix min engine)
        std::shuffle(order.begin(), order.end(), rng);
        bool tree_dirty = true;
        for (int u : order) {
            if (std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count() >= secs) return cur_cost;
            if (tree_dirty) {
                ctx.build_active(p, active);
                tree_dirty = false;
            }
            ctx.prep_bout_sub(u);
            int old_p = p[u], best_cand = old_p;
            int64_t best_sc = cur_cost;
            for (int cand = 0; cand <= M; ++cand) {
                if (cand == old_p || ctx.is_desc(cand, u)) continue;
                int64_t nc = ctx.eval_spr_cand(u, old_p, cand);
                if (nc < best_sc) {
                    best_sc = nc;
                    best_cand = cand;
                }
            }
            if (best_cand != old_p) {
                p[u] = best_cand;
                cur_cost = best_sc;
                impr = true;
                tree_dirty = true;
            }
        }

        // 2. Exact 3-mode Detach + Reinsert sweep (Leaf, Splice-Above, Splice-Below-All)
        std::shuffle(order.begin(), order.end(), rng);
        for (int u : order) {
            if (std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count() >= secs) return cur_cost;
            std::vector<int> tp = p;
            detach_node(tp, active, u);
            ctx.build_active(tp, active);
            auto pl = ctx.best_3mode_placement(u);
            if (pl.cost < cur_cost) {
                apply_placement(tp, active, u, pl);
                p = tp;
                cur_cost = pl.cost;
                impr = true;
            } else {
                active[u] = 1;
            }
        }

        // 3. Adjacent parent-child swaps + label swaps
        if (try_swaps) {
            std::shuffle(order.begin(), order.end(), rng);
            for (int u : order) {
                if (std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count() >= secs) return cur_cost;
                int pu = p[u];
                if (pu > 0) {
                    std::vector<int> tp = p;
                    apply_label_swap(tp, u, pu);
                    int64_t nc = ctx.build_eval(tp);
                    if (nc < cur_cost) {
                        p = tp;
                        cur_cost = nc;
                        impr = true;
                    }
                }
            }
            int lim = (M <= 120) ? (M * (M - 1) / 2) : 3000;
            for (int k = 0; k < lim; ++k) {
                if ((k & 127) == 0 && std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count() >= secs) return cur_cost;
                int u, v;
                if (M <= 120) {
                    int a = 1, rem = k;
                    while (rem >= M - a) { rem -= (M - a); ++a; }
                    u = a;
                    v = a + 1 + rem;
                } else {
                    u = 1 + (int)(rng() % M);
                    v = 1 + (int)(rng() % M);
                    if (u == v) continue;
                }
                std::vector<int> tp = p;
                apply_label_swap(tp, u, v);
                int64_t nc = ctx.build_eval(tp);
                if (nc < cur_cost) {
                    p = tp;
                    cur_cost = nc;
                    impr = true;
                }
            }
        }
        if (!impr) break;
    }
    return cur_cost;
}

int main(int argc, char** argv) {
    if (argc < 6) {
        std::cerr << "Usage: " << argv[0] << " <prob.txt> <out.txt> <secs> <seed> <mode> [init_tree.txt]\n";
        return 1;
    }
    std::ios::sync_with_stdio(false);
    std::ifstream fi(argv[1]);
    if (!fi) return 1;
    fi >> N >> M;
    base0.assign(N, 0);
    delta_flat.assign((size_t)M * N, 0);
    start_parent.assign(M + 1, 0);
    for (int m2 = 1; m2 <= M; ++m2) fi >> start_parent[m2];
    int c_idx, m_idx;
    int64_t w0, w1;
    int64_t min_w = (1LL << 60);
    while (fi >> c_idx >> m_idx >> w0 >> w1) {
        base0[c_idx] += w0;
        delta_flat[(size_t)m_idx * N + c_idx] += (w1 - w0);
        if (w0 > 0 && w0 < min_w) min_w = w0;
        if (w1 > 0 && w1 < min_w) min_w = w1;
    }

    cell_lb.assign(N, 0);
    for (int c2 = 0; c2 < N; ++c2) {
        int64_t lb = base0[c2];
        for (int m2 = 0; m2 < M; ++m2) {
            int64_t d = delta_flat[(size_t)m2 * N + c2];
            if (d < 0) lb += d;
        }
        cell_lb[c2] = lb;
    }

    std::string out_path = argv[2];
    double secs = std::atof(argv[3]);
    uint64_t seed = std::strtoull(argv[4], nullptr, 10);
    int mode = std::atoi(argv[5]);
    if (argc >= 7 && std::string(argv[6]).size() > 0) {
        std::ifstream f_init(argv[6]);
        if (f_init) {
            int64_t dummy_cost = 0;
            f_init >> dummy_cost;
            for (int m2 = 1; m2 <= M; ++m2) f_init >> start_parent[m2];
        }
    }

    std::mt19937_64 rng(seed);
    auto t0 = std::chrono::steady_clock::now();

    TreeCtx ctx;
    ctx.init();

    std::vector<int> best_p = start_parent;
    int64_t best_cost = ctx.build_eval(best_p);
    std::cerr << "INIT cost=" << best_cost << " min_w=" << min_w << " mode=" << mode << " N=" << N << " M=" << M << "\n";

    auto report_new_best = [&](const char* tag, uint64_t iter_num) {
        best_cost = full_pair_swaps(ctx, best_p, best_cost, t0, secs);
        save_tree(out_path, ctx, best_p, best_cost);
        double el = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
        std::cerr << "NEW BEST (" << tag << ") " << best_cost << " iter=" << iter_num << " t=" << el << "s\n";
    };

    // Save initial valid warm-start if not cold-start
    if (mode != 1) {
        save_tree(out_path, ctx, best_p, best_cost);
        int64_t pc = local_polish(ctx, best_p, best_cost, rng, t0, secs, true);
        if (pc < best_cost) {
            best_cost = pc;
            report_new_best("WARM_POLISH", 0);
        }
    }

    // Diverse 3-mode greedy constructor
    auto greedy_3mode = [&](int gmode) {
        std::vector<int> p(M + 1, -1);
        p[0] = 0;
        std::vector<uint8_t> active(M + 1, 0);
        active[0] = 1;
        std::vector<int> perm(M);
        std::iota(perm.begin(), perm.end(), 1);
        std::vector<double> score(M + 1, 0.0);
        for (int m2 = 1; m2 <= M; ++m2) {
            double pos_cnt = 0.0, neg_wt = 0.0;
            for (int c2 = 0; c2 < N; ++c2) {
                int64_t d = delta_flat[(size_t)(m2 - 1) * N + c2];
                if (d < 0) { pos_cnt += 1.0; neg_wt += (double)(-d); }
            }
            if (gmode == 0) score[m2] = pos_cnt;
            else if (gmode == 1) score[m2] = neg_wt;
            else if (gmode == 2) score[m2] = pos_cnt * std::uniform_real_distribution<double>(0.5, 1.5)(rng);
            else if (gmode == 3) score[m2] = neg_wt * std::uniform_real_distribution<double>(0.5, 1.5)(rng);
            else score[m2] = std::uniform_real_distribution<double>(0.0, 1.0)(rng);
        }
        std::sort(perm.begin(), perm.end(), [&](int a, int b) { return score[a] > score[b]; });
        for (int u : perm) {
            ctx.build_active(p, active);
            auto pl = ctx.best_3mode_placement(u);
            apply_placement(p, active, u, pl);
        }
        return p;
    };

    int n_starts = (mode == 1) ? 12 : 2;
    double greedy_cap = (mode == 1) ? (secs * 0.40) : (secs * 0.08);
    for (int g = 0; g < n_starts; ++g) {
        double el = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
        if (el >= greedy_cap) break;
        auto gp = greedy_3mode(g % 5);
        int64_t gc = ctx.build_eval(gp);
        gc = local_polish(ctx, gp, gc, rng, t0, secs, true);
        std::cerr << "GREEDY_" << g << " cost=" << gc << "\n";
        if (gc < best_cost) {
            best_cost = gc;
            best_p = gp;
            report_new_best("GREEDY", (uint64_t)g);
        }
    }

    // Guided LNS Ruin-and-Recreate helper
    auto ruin_and_recreate = [&](std::vector<int>& p, int op, int k, double noise_amp) -> int64_t {
        std::vector<uint8_t> active(M + 1, 1);
        std::vector<int> removed;
        removed.reserve(k);

        if (op == 0) {
            // Random subset ruin
            std::vector<int> perm(M);
            std::iota(perm.begin(), perm.end(), 1);
            std::shuffle(perm.begin(), perm.end(), rng);
            for (int i = 0; i < k && i < M; ++i) removed.push_back(perm[i]);
        } else if (op == 1) {
            // Local tree neighborhood ruin: pick seed node, walk parents/children/siblings via BFS
            ctx.build_active(p, active);
            int seed_u = 1 + (int)(rng() % M);
            std::vector<uint8_t> in_rem(M + 1, 0);
            std::vector<int> q_bfs = {seed_u};
            in_rem[seed_u] = 1;
            for (size_t qi = 0; qi < q_bfs.size() && (int)removed.size() < k; ++qi) {
                int x = q_bfs[qi];
                removed.push_back(x);
                if (p[x] > 0 && !in_rem[p[x]]) { in_rem[p[x]] = 1; q_bfs.push_back(p[x]); }
                for (int ch = 1; ch <= M; ++ch) {
                    if ((p[ch] == x || (p[x] > 0 && p[ch] == p[x])) && !in_rem[ch]) {
                        in_rem[ch] = 1;
                        q_bfs.push_back(ch);
                    }
                }
            }
            while ((int)removed.size() < k) {
                int x = 1 + (int)(rng() % M);
                if (!in_rem[x]) { in_rem[x] = 1; removed.push_back(x); }
            }
        } else {
            // High-Error-Cell guided ruin
            ctx.build_eval(p);
            std::vector<double> weights(N, 0.0);
            double wsum = 0.0;
            for (int c2 = 0; c2 < N; ++c2) {
                int64_t excess = ctx.best_c[c2] - cell_lb[c2];
                double wt = (excess > 0) ? (double)excess : 1.0;
                weights[c2] = wt;
                wsum += wt;
            }
            std::vector<uint8_t> in_rem(M + 1, 0);
            for (int tries = 0; tries < k * 4 && (int)removed.size() < k; ++tries) {
                double r = std::uniform_real_distribution<double>(0.0, wsum)(rng);
                int picked_c = N - 1;
                double acc = 0.0;
                for (int c2 = 0; c2 < N; ++c2) {
                    acc += weights[c2];
                    if (acc >= r) { picked_c = c2; break; }
                }
                std::vector<int> cands;
                for (int m2 = 1; m2 <= M; ++m2) {
                    if (!in_rem[m2] && delta_flat[(size_t)(m2 - 1) * N + picked_c] < 0) cands.push_back(m2);
                }
                if (!cands.empty()) {
                    int chosen = cands[rng() % cands.size()];
                    in_rem[chosen] = 1;
                    removed.push_back(chosen);
                }
            }
            while ((int)removed.size() < k) {
                int x = 1 + (int)(rng() % M);
                if (!in_rem[x]) { in_rem[x] = 1; removed.push_back(x); }
            }
        }

        for (int u : removed) detach_node(p, active, u);
        std::shuffle(removed.begin(), removed.end(), rng);
        for (int u : removed) {
            ctx.build_active(p, active);
            auto pl = (noise_amp > 0.0) ? ctx.best_3mode_placement(u, &rng, noise_amp) : ctx.best_3mode_placement(u);
            apply_placement(p, active, u, pl);
        }
        return ctx.build_eval(p);
    };

    // Main Alternating LNS + SA + Polish loop
    std::vector<int> cur_p = best_p;
    int64_t cur_cost = best_cost;
    double T_hi = (mode == 3) ? (16.0 * (double)min_w) : (mode == 2 ? 2.5 * (double)min_w : 5.0 * (double)min_w);
    double T_lo = 0.02 * (double)min_w;
    uint64_t lns_iters = 0, sa_steps = 0;
    const uint64_t SA_CYCLE = (mode == 2) ? 8000ULL : 20000ULL;
    const int LNS_BURST = (mode == 2) ? 14 : 6;
    const int k_max = std::min(mode == 2 ? 35 : 24, std::max(6, M / 3));

    while (true) {
        double el = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
        if (el >= secs) break;

        // Phase A: Guided LNS Ruin-and-Recreate burst from best / cur
        for (int lb = 0; lb < LNS_BURST; ++lb) {
            if (std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count() >= secs) break;
            ++lns_iters;
            std::vector<int> cand_p = (lb % 3 == 0) ? best_p : cur_p;
            int op = (int)(lns_iters % 3);
            int k = 4 + (int)(rng() % (k_max - 3));
            double noise = (rng() % 3 == 0) ? (1.5 * (double)min_w) : 0.0;
            int64_t nc = ruin_and_recreate(cand_p, op, k, noise);
            nc = local_polish(ctx, cand_p, nc, rng, t0, secs, true);
            if (nc < cur_cost || (rng() % 5 == 0 && (double)(nc - cur_cost) < 4.0 * (double)min_w)) {
                cur_p = cand_p;
                cur_cost = nc;
            }
            if (nc < best_cost) {
                best_cost = nc;
                best_p = cand_p;
                cur_p = cand_p;
                cur_cost = nc;
                report_new_best("LNS", lns_iters);
            }
        }

        // Phase B: Fast Multi-Move SA cycle
        std::vector<uint8_t> all_active(M + 1, 1);
        for (uint64_t s = 0; s < SA_CYCLE; ++s) {
            if ((s & 63) == 0 && std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count() >= secs) break;
            ++sa_steps;
            double frac = (double)s / (double)SA_CYCLE;
            double temp = T_hi * std::pow(T_lo / T_hi, frac);
            int mv = (int)(rng() % 10);
            std::vector<int> cand_p = cur_p;
            int64_t nc = cur_cost;

            if (mv < 5) {
                // Fast SPR move
                ctx.build_active(cur_p, all_active);
                int u = 1 + (int)(rng() % M);
                ctx.prep_bout_sub(u);
                int old_p = cur_p[u], best_q = -1;
                int64_t b_sc = (1LL << 62);
                int tries = (mv == 0) ? 1 : 8;
                for (int t = 0; t < tries; ++t) {
                    int q = (int)(rng() % (M + 1));
                    if (q == old_p || ctx.is_desc(q, u)) continue;
                    int64_t sc = ctx.eval_spr_cand(u, old_p, q);
                    if (sc < b_sc) { b_sc = sc; best_q = q; }
                }
                if (best_q < 0) continue;
                cand_p[u] = best_q;
                nc = b_sc;
            } else if (mv < 7) {
                // Label swap
                int u = 1 + (int)(rng() % M), v = 1 + (int)(rng() % M);
                if (u == v) continue;
                apply_label_swap(cand_p, u, v);
                nc = ctx.build_eval(cand_p);
            } else {
                // 3-mode single-node detach + random/sampled reinsert
                int u = 1 + (int)(rng() % M);
                std::vector<uint8_t> tmp_act(M + 1, 1);
                detach_node(cand_p, tmp_act, u);
                ctx.build_active(cand_p, tmp_act);
                auto pl = ctx.best_3mode_placement(u, &rng, 2.0 * (double)min_w);
                apply_placement(cand_p, tmp_act, u, pl);
                nc = pl.cost;
            }

            double diff = (double)(nc - cur_cost);
            if (diff <= 0.0 || std::uniform_real_distribution<double>(0.0, 1.0)(rng) < std::exp(-diff / temp)) {
                cur_p = cand_p;
                cur_cost = nc;
                if (cur_cost < best_cost) {
                    cur_cost = local_polish(ctx, cur_p, cur_cost, rng, t0, secs, true);
                    if (cur_cost < best_cost) {
                        best_cost = cur_cost;
                        best_p = cur_p;
                        report_new_best("SA", sa_steps);
                    }
                }
            }
        }
        // Reset cur_p occasionally to best_p with small kick
        if (rng() % 2 == 0) {
            cur_p = best_p;
            cur_cost = best_cost;
        }
    }

    best_cost = full_pair_swaps(ctx, best_p, best_cost, t0, secs + 5.0);
    save_tree(out_path, ctx, best_p, best_cost);
    std::cout << "DONE best=" << best_cost << " lns_iters=" << lns_iters << " sa_steps=" << sa_steps << "\n";
    return 0;
}
