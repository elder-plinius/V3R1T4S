// High-speed Exact Mutation-Tree LAHC / SA / ILS Solver for 3-Gamete Perfect Phylogeny MaxSAT.
// Uses exact O(N) incremental SPR + Leaf-Reinsert evaluation + All-Pair Swaps + Guided Restarts.
// Usage: ./dna_phylo_v2 <dna_prob.txt> <out_tree.txt> <secs> <seed> [use_scratch=0|1]
#include <algorithm>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>

static int N, M;
static std::vector<int64_t> base0;       // N
static std::vector<int64_t> delta_flat;  // M * N: delta[m * N + c]
static std::vector<int> start_parent;    // M + 1

struct TreeCtx {
    std::vector<int> head, nxt, pre, tin, tout;
    std::vector<int64_t> path;     // (M + 1) * N
    std::vector<int64_t> best_c;   // N
    std::vector<int64_t> bout, bin; // N

    void init() {
        head.assign(M + 1, -1);
        nxt.assign(M + 1, -1);
        pre.assign(M + 1, 0);
        tin.assign(M + 1, 0);
        tout.assign(M + 1, 0);
        path.assign((size_t)(M + 1) * N, 0);
        best_c.assign(N, 0);
        bout.assign(N, 0);
        bin.assign(N, 0);
    }

    int64_t build_eval(const std::vector<int>& parent, std::vector<int>* out_home = nullptr) {
        std::fill(head.begin(), head.end(), -1);
        for (int u = 1; u <= M; ++u) {
            int p = parent[u];
            nxt[u] = head[p];
            head[p] = u;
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
        tin[0] = ++timer;
        pre[0] = 0;
        stk.push_back({0, head[0]});
        while (!stk.empty()) {
            auto& f = stk.back();
            int v = f.e;
            if (v != -1) {
                f.e = nxt[v];
                int p = f.u;
                tin[v] = ++timer;
                pre[timer - 1] = v;
                const int64_t* pp = &path[(size_t)p * N];
                int64_t* pv = &path[(size_t)v * N];
                const int64_t* dl = &delta_flat[(size_t)(v - 1) * N];
                if (out_home) {
                    for (int c = 0; c < N; ++c) {
                        int64_t val = pp[c] + dl[c];
                        pv[c] = val;
                        if (val < best_c[c]) { best_c[c] = val; (*out_home)[c] = v; }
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
                tout[f.u] = timer;
                stk.pop_back();
            }
        }
        __int128 tot = 0;
        for (int c = 0; c < N; ++c) tot += best_c[c];
        return (int64_t)tot;
    }

    inline bool is_desc(int cand, int u) const {
        return tin[u] <= tin[cand] && tin[cand] <= tout[u];
    }

    // Precompute best_out and best_in for moving subtree(u); exact O(M*N) once, then O(N) per cand!
    void prep_spr(int u) {
        const int64_t INF = (1LL << 60);
        for (int c = 0; c < N; ++c) {
            bout[c] = path[c]; // root is always outside u (u >= 1)
            bin[c] = INF;
        }
        int tu = tin[u], tou = tout[u];
        for (int t = 2; t <= M + 1; ++t) {
            int v = pre[t - 1];
            const int64_t* pv = &path[(size_t)v * N];
            if (t >= tu && t <= tou) {
                for (int c = 0; c < N; ++c) if (pv[c] < bin[c]) bin[c] = pv[c];
            } else {
                for (int c = 0; c < N; ++c) if (pv[c] < bout[c]) bout[c] = pv[c];
            }
        }
    }

    inline int64_t eval_spr_cand(int old_p, int cand) const {
        const int64_t* po = &path[(size_t)old_p * N];
        const int64_t* pc = &path[(size_t)cand * N];
        __int128 tot = 0;
        for (int c = 0; c < N; ++c) {
            int64_t in_v = bin[c] + (pc[c] - po[c]);
            tot += (bout[c] < in_v ? bout[c] : in_v);
        }
        return (int64_t)tot;
    }
};

// Exhaustive fast local search (all SPRs + all Leaf-Reinverts + parent-swaps + random subset/full node swaps)
int64_t local_polish(TreeCtx& ctx, std::vector<int>& p, int64_t cur_cost, std::mt19937_64& rng,
                     std::chrono::steady_clock::time_point t0, double secs, bool try_all_swaps) {
    std::vector<int> order(M);
    std::iota(order.begin(), order.end(), 1);
    for (int rd = 0; rd < 20; ++rd) {
        bool impr = false;
        std::shuffle(order.begin(), order.end(), rng);
        // 1. O(N)-per-cand exact SPR sweep
        for (int u : order) {
            double el = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
            if (el >= secs) return cur_cost;
            ctx.build_eval(p);
            ctx.prep_spr(u);
            int old_p = p[u], best_cand = old_p;
            int64_t best_sc = cur_cost;
            for (int cand = 0; cand <= M; ++cand) {
                if (cand == old_p || ctx.is_desc(cand, u)) continue;
                int64_t nc = ctx.eval_spr_cand(old_p, cand);
                if (nc < best_sc) { best_sc = nc; best_cand = cand; }
            }
            if (best_cand != old_p) {
                p[u] = best_cand;
                cur_cost = best_sc;
                impr = true;
            }
        }
        // 2. O(N)-per-cand exact Leaf-Reinsert sweep
        std::shuffle(order.begin(), order.end(), rng);
        for (int u : order) {
            double el = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
            if (el >= secs) return cur_cost;
            std::vector<int> tp = p;
            int old_pu = tp[u];
            for (int x = 1; x <= M; ++x) if (tp[x] == u) tp[x] = old_pu;
            tp[u] = 0;
            ctx.build_eval(tp); // now u is leaf under 0; best_out for u excludes only u!
            ctx.prep_spr(u);
            const int64_t* p0 = &ctx.path[0];
            const int64_t* dl = &delta_flat[(size_t)(u - 1) * N];
            int best_cand = -1;
            int64_t best_sc = cur_cost;
            for (int cand = 0; cand <= M; ++cand) {
                if (cand == u) continue;
                const int64_t* pc = &ctx.path[(size_t)cand * N];
                __int128 tot = 0;
                for (int c = 0; c < N; ++c) {
                    int64_t uv = pc[c] + dl[c];
                    tot += (ctx.bout[c] < uv ? ctx.bout[c] : uv);
                }
                if ((int64_t)tot < best_sc) { best_sc = (int64_t)tot; best_cand = cand; }
            }
            if (best_cand >= 0) {
                tp[u] = best_cand;
                p = tp;
                cur_cost = best_sc;
                impr = true;
            }
        }
        // 3. Relocate a subtree or swap two mutation labels in the tree
        if (try_all_swaps) {
            // Try parent-child + sibling + random/all pair swaps
            int lim = (M <= 120) ? (M * (M - 1) / 2) : 2500;
            for (int k = 0; k < lim; ++k) {
                if ((k & 127) == 0) {
                    double el = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
                    if (el >= secs) return cur_cost;
                }
                int u, v;
                if (M <= 120) {
                    // deterministic decode of k
                    int a = 1, rem = k;
                    while (rem >= M - a) { rem -= (M - a); ++a; }
                    u = a; v = a + 1 + rem;
                } else {
                    u = 1 + (rng() % M);
                    v = 1 + (rng() % M);
                    if (u == v) continue;
                }
                std::vector<int> tp = p;
                // Swap labels u and v across parent array:
                std::swap(tp[u], tp[v]);
                for (int x = 1; x <= M; ++x) {
                    if (tp[x] == u) tp[x] = v;
                    else if (tp[x] == v) tp[x] = u;
                }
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
    std::ios::sync_with_stdio(false);
    std::ifstream fi(argv[1]);
    if (!fi) return 1;
    fi >> N >> M;
    base0.assign(N, 0);
    delta_flat.assign((size_t)M * N, 0);
    start_parent.assign(M + 1, 0);
    for (int m = 1; m <= M; ++m) fi >> start_parent[m];
    int c, m;
    int64_t w0, w1;
    int64_t min_w = (1LL << 60);
    while (fi >> c >> m >> w0 >> w1) {
        base0[c] += w0;
        delta_flat[(size_t)m * N + c] += (w1 - w0);
        if (w0 > 0 && w0 < min_w) min_w = w0;
        if (w1 > 0 && w1 < min_w) min_w = w1;
    }

    double secs = std::atof(argv[3]);
    uint64_t seed = std::strtoull(argv[4], nullptr, 10);
    std::mt19937_64 rng(seed);
    auto t0 = std::chrono::steady_clock::now();

    TreeCtx ctx;
    ctx.init();

    std::vector<int> best_p = start_parent;
    int64_t best_cost = ctx.build_eval(best_p);
    std::cerr << "INIT tree_eval=" << best_cost << " min_w=" << min_w << "\n";

    // Multi-start greedy construction from weighted observed columns (plus warm start)
    auto greedy_tree = [&](bool randomized) {
        // Compute support of each mutation (cells preferring 1: delta < 0)
        std::vector<int> p(M + 1, 0);
        // Assign each cell a score/cluster or build top-down / incremental insertion:
        std::vector<int> perm(M);
        std::iota(perm.begin(), perm.end(), 1);
        std::vector<double> score(M + 1, 0.0);
        for (int m2 = 1; m2 <= M; ++m2) {
            for (int c2 = 0; c2 < N; ++c2) {
                if (delta_flat[(size_t)(m2 - 1) * N + c2] < 0) score[m2] += 1.0;
            }
            if (randomized) score[m2] *= std::uniform_real_distribution<double>(0.6, 1.4)(rng);
        }
        std::sort(perm.begin(), perm.end(), [&](int a, int b) { return score[a] > score[b]; });
        std::fill(p.begin(), p.end(), 0);
        // Greedy incremental insertion: insert u under existing placed node maximizing cost reduction
        for (int idx = 0; idx < M; ++idx) {
            int u = perm[idx];
            // Only placed nodes {0} U perm[0..idx-1] can be parents (actually putting u under 0, then evaluating all placed)
            ctx.build_eval(p);
            ctx.prep_spr(u);
            int best_q = 0;
            int64_t b_sc = ctx.eval_spr_cand(0, 0);
            for (int j = 0; j < idx; ++j) {
                int q = perm[j];
                if (ctx.is_desc(q, u)) continue;
                int64_t sc = ctx.eval_spr_cand(0, q);
                if (sc < b_sc) { b_sc = sc; best_q = q; }
            }
            p[u] = best_q;
        }
        return p;
    };

    best_cost = local_polish(ctx, best_p, best_cost, rng, t0, secs, true);
    std::cerr << "AFTER_POLISH best=" << best_cost << "\n";

    // Also try 3 greedy scratch starts + polish
    for (int g = 0; g < 3; ++g) {
        double el = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
        if (el >= secs) break;
        auto gp = greedy_tree(g > 0);
        int64_t gc = ctx.build_eval(gp);
        gc = local_polish(ctx, gp, gc, rng, t0, secs, true);
        std::cerr << "GREEDY_" << g << " cost=" << gc << "\n";
        if (gc < best_cost) {
            best_cost = gc; best_p = gp;
            std::cerr << "NEW BEST (GREEDY) " << best_cost << "\n";
        }
    }

    // Simulated Annealing + ILS Polish cycles (crosses +min_w barriers!)
    std::vector<int> cur_p = best_p;
    int64_t cur_cost = best_cost;

    uint64_t step = 0, cycles = 0;
    const double T_hi = 1.6 * (double)min_w;
    const double T_lo = 0.03 * (double)min_w;
    const uint64_t CYCLE_LEN = 30000ULL;
    while (true) {
        double el = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
        if (el >= secs) break;
        ++step;

        uint64_t pos_in_cyc = step % CYCLE_LEN;
        if (pos_in_cyc == 0) {
            ++cycles;
            // Polish cur_p before restarting from best_p + shake
            cur_cost = local_polish(ctx, cur_p, cur_cost, rng, t0, secs, false);
            if (cur_cost < best_cost) {
                best_cost = cur_cost;
                best_p = cur_p;
                std::cerr << "NEW BEST (END_POLISH) " << best_cost << " step=" << step << "\n";
            }
            cur_p = best_p;
            int k_pert = 2 + (rng() % 5);
            for (int k = 0; k < k_pert; ++k) {
                int u = 1 + (rng() % M);
                int mv = rng() % 3;
                if (mv == 0) {
                    ctx.build_eval(cur_p);
                    std::vector<int> cands;
                    for (int q = 0; q <= M; ++q) if (!ctx.is_desc(q, u)) cands.push_back(q);
                    cur_p[u] = cands[rng() % cands.size()];
                } else if (mv == 1) {
                    int v = 1 + (rng() % M);
                    if (u != v) {
                        std::swap(cur_p[u], cur_p[v]);
                        for (int x = 1; x <= M; ++x) {
                            if (cur_p[x] == u) cur_p[x] = v;
                            else if (cur_p[x] == v) cur_p[x] = u;
                        }
                    }
                } else {
                    int old_pu = cur_p[u];
                    for (int x = 1; x <= M; ++x) if (cur_p[x] == u) cur_p[x] = old_pu;
                    int q = rng() % (M + 1); while (q == u) q = rng() % (M + 1);
                    cur_p[u] = q;
                }
            }
            cur_cost = ctx.build_eval(cur_p);
            continue;
        }

        double frac = (double)pos_in_cyc / (double)CYCLE_LEN;
        double temp = T_hi * std::pow(T_lo / T_hi, frac);

        int mv = rng() % 10;
        std::vector<int> cand_p = cur_p;
        int64_t nc;
        if (mv < 5) {
            ctx.build_eval(cur_p);
            int u = 1 + (rng() % M);
            ctx.prep_spr(u);
            int old_p = cur_p[u], best_q = -1;
            int64_t b_sc = (1LL << 62);
            int tries = (mv == 0) ? 1 : 8; // mv==0 picks pure random move, mv<5 best of 8
            for (int t = 0; t < tries; ++t) {
                int q = rng() % (M + 1);
                if (q == old_p || ctx.is_desc(q, u)) continue;
                int64_t sc = ctx.eval_spr_cand(old_p, q);
                if (sc < b_sc) { b_sc = sc; best_q = q; }
            }
            if (best_q < 0) continue;
            cand_p[u] = best_q;
            nc = b_sc;
        } else if (mv < 7) {
            int u = 1 + (rng() % M), v = 1 + (rng() % M);
            if (u == v) continue;
            std::swap(cand_p[u], cand_p[v]);
            for (int x = 1; x <= M; ++x) {
                if (cand_p[x] == u) cand_p[x] = v;
                else if (cand_p[x] == v) cand_p[x] = u;
            }
            nc = ctx.build_eval(cand_p);
        } else if (mv == 7) {
            // Insert node u between (p[v], v)
            ctx.build_eval(cur_p);
            int u = 1 + (rng() % M), v = 1 + (rng() % M);
            if (u == v || ctx.is_desc(v, u)) continue;
            int old_pu = cand_p[u];
            for (int x = 1; x <= M; ++x) if (cand_p[x] == u) cand_p[x] = old_pu;
            cand_p[u] = cand_p[v];
            cand_p[v] = u;
            nc = ctx.build_eval(cand_p);
        } else {
            int u = 1 + (rng() % M);
            int old_pu = cand_p[u];
            for (int x = 1; x <= M; ++x) if (cand_p[x] == u) cand_p[x] = old_pu;
            cand_p[u] = 0;
            ctx.build_eval(cand_p);
            ctx.prep_spr(u);
            const int64_t* dl = &delta_flat[(size_t)(u - 1) * N];
            int best_q = -1; int64_t b_sc = (1LL << 62);
            for (int t = 0; t < 8; ++t) {
                int q = rng() % (M + 1);
                if (q == u) continue;
                const int64_t* pc = &ctx.path[(size_t)q * N];
                __int128 tot = 0;
                for (int c2 = 0; c2 < N; ++c2) {
                    int64_t uv = pc[c2] + dl[c2];
                    tot += (ctx.bout[c2] < uv ? ctx.bout[c2] : uv);
                }
                if ((int64_t)tot < b_sc) { b_sc = (int64_t)tot; best_q = q; }
            }
            if (best_q < 0) continue;
            cand_p[u] = best_q;
            nc = b_sc;
        }

        double diff = (double)(nc - cur_cost);
        if (diff <= 0.0 || std::uniform_real_distribution<double>(0.0, 1.0)(rng) < std::exp(-diff / temp)) {
            cur_p = cand_p;
            cur_cost = nc;
            if (cur_cost < best_cost) {
                best_cost = cur_cost;
                best_p = cur_p;
                std::cerr << "NEW BEST (SA) " << best_cost << " step=" << step << "\n";
                best_cost = local_polish(ctx, best_p, best_cost, rng, t0, secs, true);
                cur_p = best_p;
                cur_cost = best_cost;
            }
        }
    }

    std::vector<int> best_home;
    int64_t final_cost = ctx.build_eval(best_p, &best_home);
    std::ofstream fo(argv[2]);
    fo << final_cost << "\n";
    for (int m2 = 1; m2 <= M; ++m2) fo << best_p[m2] << (m2 == M ? "\n" : " ");
    for (int c2 = 0; c2 < N; ++c2) fo << best_home[c2] << (c2 + 1 == N ? "\n" : " ");
    std::cout << "DONE best=" << final_cost << " steps=" << step << " cycles=" << cycles << "\n";
    return 0;
}
