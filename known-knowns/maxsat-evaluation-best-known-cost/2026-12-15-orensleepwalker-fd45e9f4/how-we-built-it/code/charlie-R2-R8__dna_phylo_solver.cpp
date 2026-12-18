// Exact Mutation-Tree ILS + Exhaustive Local Search + SA for 3-Gamete Perfect Phylogeny MaxSAT.
// Every tree T on nodes {0 (root), 1..M} is 100% conflict-free; cell attachment is solved EXACTLY in O(N*M).
// Usage: ./dna_phylo_solver <dna_prob.txt> <out_tree.txt> <secs> <seed>
#include <algorithm>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>

int N, M;
std::vector<int64_t> base0;         // N
std::vector<int64_t> delta_flat;    // M * N (delta[m * N + c])
std::vector<int> start_parent;      // M + 1

struct EvalWork {
    std::vector<int> head, nxt;
    std::vector<int> stk, tin, tout;
    std::vector<int64_t> path_cost; // (M + 1) * N
    std::vector<int64_t> best_c;    // N

    void init() {
        head.assign(M + 1, -1);
        nxt.assign(M + 1, -1);
        stk.reserve(M + 1);
        tin.assign(M + 1, 0);
        tout.assign(M + 1, 0);
        path_cost.assign((size_t)(M + 1) * N, 0);
        best_c.assign(N, 0);
    }

    int64_t eval(const std::vector<int>& parent, std::vector<int>* out_home = nullptr) {
        std::fill(head.begin(), head.end(), -1);
        for (int u = 1; u <= M; ++u) {
            int p = parent[u];
            nxt[u] = head[p];
            head[p] = u;
        }
        for (int c = 0; c < N; ++c) {
            path_cost[c] = base0[c];
            best_c[c] = base0[c];
        }
        if (out_home) out_home->assign(N, 0);

        stk.clear();
        stk.push_back(0);
        while (!stk.empty()) {
            int p = stk.back();
            stk.pop_back();
            const int64_t* pc_p = &path_cost[(size_t)p * N];
            for (int u = head[p]; u != -1; u = nxt[u]) {
                stk.push_back(u);
                int64_t* pc_u = &path_cost[(size_t)u * N];
                const int64_t* del = &delta_flat[(size_t)(u - 1) * N];
                if (out_home) {
                    for (int c = 0; c < N; ++c) {
                        int64_t v = pc_p[c] + del[c];
                        pc_u[c] = v;
                        if (v < best_c[c]) {
                            best_c[c] = v;
                            (*out_home)[c] = u;
                        }
                    }
                } else {
                    for (int c = 0; c < N; ++c) {
                        int64_t v = pc_p[c] + del[c];
                        pc_u[c] = v;
                        if (v < best_c[c]) best_c[c] = v;
                    }
                }
            }
        }
        __int128 tot = 0;
        for (int c = 0; c < N; ++c) tot += best_c[c];
        return (int64_t)tot;
    }

    void compute_tin_tout(const std::vector<int>& parent) {
        std::fill(head.begin(), head.end(), -1);
        for (int u = 1; u <= M; ++u) {
            int p = parent[u];
            nxt[u] = head[p];
            head[p] = u;
        }
        int timer = 0;
        // iterative Euler tour
        struct Frame { int u; int edge; };
        std::vector<Frame> fstk;
        fstk.reserve(M + 1);
        fstk.push_back({0, head[0]});
        tin[0] = ++timer;
        while (!fstk.empty()) {
            auto& top = fstk.back();
            int v = top.edge;
            if (v != -1) {
                top.edge = nxt[v];
                tin[v] = ++timer;
                fstk.push_back({v, head[v]});
            } else {
                tout[top.u] = timer;
                fstk.pop_back();
            }
        }
    }

    inline bool is_desc(int p, int u) const {
        return tin[u] <= tin[p] && tout[p] <= tout[u];
    }
};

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
    while (fi >> c >> m >> w0 >> w1) {
        base0[c] += w0;
        delta_flat[(size_t)m * N + c] += (w1 - w0);
    }

    double secs = std::atof(argv[3]);
    uint64_t seed = std::strtoull(argv[4], nullptr, 10);
    std::mt19937_64 rng(seed);
    auto t0 = std::chrono::steady_clock::now();

    EvalWork ew;
    ew.init();

    std::vector<int> best_p = start_parent;
    int64_t best_cost = ew.eval(best_p);
    std::cerr << "INIT tree_eval=" << best_cost << "\n";

    std::vector<int> cur_p = best_p;
    int64_t cur_cost = best_cost;

    auto hill_climb = [&](std::vector<int>& p, int64_t& pc, int max_rounds) {
        std::vector<int> order(M);
        std::iota(order.begin(), order.end(), 1);
        for (int rd = 0; rd < max_rounds; ++rd) {
            bool impr = false;
            std::shuffle(order.begin(), order.end(), rng);
            for (int u : order) {
                double el = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
                if (el >= secs) return;
                ew.compute_tin_tout(p);
                int old_par = p[u];
                int best_par = old_par;
                int64_t best_sc = pc;
                // Test all valid non-descendant parents for subtree u (SPR)
                for (int cand = 0; cand <= M; ++cand) {
                    if (cand == old_par || ew.is_desc(cand, u)) continue;
                    p[u] = cand;
                    int64_t nc = ew.eval(p);
                    if (nc < best_sc) {
                        best_sc = nc;
                        best_par = cand;
                    }
                }
                p[u] = best_par;
                if (best_sc < pc) {
                    pc = best_sc;
                    impr = true;
                    if (pc < best_cost) {
                        best_cost = pc;
                        best_p = p;
                        std::cerr << "NEW BEST (SPR) " << best_cost << "\n";
                    }
                }
            }
            // Also try parent-child edge swaps / single-node reinsertions!
            std::shuffle(order.begin(), order.end(), rng);
            for (int u : order) {
                double el = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
                if (el >= secs) return;
                // Swap label of u with parent[u] (if parent[u] > 0):
                int pu = p[u];
                if (pu > 0) {
                    // Swap roles of u and pu in tree:
                    std::vector<int> tp = p;
                    int gpu = p[pu];
                    for (int x = 1; x <= M; ++x) {
                        if (tp[x] == u) tp[x] = pu;
                        else if (tp[x] == pu) tp[x] = u;
                    }
                    tp[u] = gpu;
                    tp[pu] = u;
                    int64_t nc = ew.eval(tp);
                    if (nc < pc) {
                        p = tp;
                        pc = nc;
                        impr = true;
                        if (pc < best_cost) {
                            best_cost = pc;
                            best_p = p;
                            std::cerr << "NEW BEST (PSWAP) " << best_cost << "\n";
                        }
                    }
                }
                // Detach u cleanly (lift its children to p[u]) and reinsert as leaf under best node
                std::vector<int> tp = p;
                int old_pu = p[u];
                for (int x = 1; x <= M; ++x) if (tp[x] == u) tp[x] = old_pu;
                int best_newp = -1;
                int64_t best_nc = pc;
                for (int cand = 0; cand <= M; ++cand) {
                    if (cand == u) continue;
                    tp[u] = cand;
                    int64_t nc = ew.eval(tp);
                    if (nc < best_nc) { best_nc = nc; best_newp = cand; }
                }
                if (best_newp >= 0) {
                    tp[u] = best_newp;
                    p = tp;
                    pc = best_nc;
                    impr = true;
                    if (pc < best_cost) {
                        best_cost = pc;
                        best_p = p;
                        std::cerr << "NEW BEST (LEAF) " << best_cost << "\n";
                    }
                }
            }
            if (!impr) break;
        }
    };

    // Initial full hill-climb
    hill_climb(cur_p, cur_cost, 15);

    // Iterated Local Search (perturbations + hill-climb + SA moves)
    uint64_t iters = 0;
    while (true) {
        double el = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
        if (el >= secs) break;
        ++iters;

        cur_p = best_p;
        cur_cost = best_cost;

        // Random perturbation: 2..6 random SPR / parent-swap / leaf-reinsert / edge-split moves
        int k_pert = 2 + (rng() % 5);
        for (int k = 0; k < k_pert; ++k) {
            int mv = rng() % 4;
            int u = 1 + (rng() % M);
            if (mv == 0) {
                ew.compute_tin_tout(cur_p);
                std::vector<int> cands;
                for (int c = 0; c <= M; ++c) if (c != cur_p[u] && !ew.is_desc(c, u)) cands.push_back(c);
                if (!cands.empty()) cur_p[u] = cands[rng() % cands.size()];
            } else if (mv == 1 && cur_p[u] > 0) {
                int pu = cur_p[u], gpu = cur_p[pu];
                for (int x = 1; x <= M; ++x) {
                    if (cur_p[x] == u) cur_p[x] = pu;
                    else if (cur_p[x] == pu) cur_p[x] = u;
                }
                cur_p[u] = gpu;
                cur_p[pu] = u;
            } else if (mv == 2) {
                // Insert node u between (p[v], v)
                ew.compute_tin_tout(cur_p);
                int v = 1 + (rng() % M);
                if (u != v && !ew.is_desc(v, u)) {
                    int old_pu = cur_p[u];
                    for (int x = 1; x <= M; ++x) if (cur_p[x] == u) cur_p[x] = old_pu;
                    cur_p[u] = cur_p[v];
                    cur_p[v] = u;
                }
            } else {
                // Leaf reinsert u under random node
                int old_pu = cur_p[u];
                for (int x = 1; x <= M; ++x) if (cur_p[x] == u) cur_p[x] = old_pu;
                int c = rng() % (M + 1);
                while (c == u) c = rng() % (M + 1);
                cur_p[u] = c;
            }
        }
        cur_cost = ew.eval(cur_p);
        hill_climb(cur_p, cur_cost, 4);
    }

    std::vector<int> best_home;
    int64_t final_cost = ew.eval(best_p, &best_home);
    std::ofstream fo(argv[2]);
    fo << final_cost << "\n";
    for (int m = 1; m <= M; ++m) fo << best_p[m] << (m == M ? "\n" : " ");
    for (int c = 0; c < N; ++c) fo << best_home[c] << (c + 1 == N ? "\n" : " ");
    std::cout << "DONE best=" << final_cost << " ils_iters=" << iters << "\n";
    return 0;
}
