// Parallel Weighted MWIS Iterated Local Search for railway-timetabling (pure neg-binary hard, pos-unit soft).
// Usage: mwis_wls <inst.wcnf[.xz]> <seed_sol_plain> <secs> <threads> <out_sol_plain>
#include <algorithm>
#include <atomic>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <mutex>
#include <numeric>
#include <random>
#include <string>
#include <thread>
#include <utility>
#include <vector>

struct ExactWMIS20 {
    int k = 0;
    long long w[20]{};
    uint32_t non_nbr[20]{};
    long long best_w = 0;
    uint32_t best_mask = 0;
    long long suffix_w[21]{};

    void dfs(uint32_t cand, uint32_t cur_mask, long long cur_w) {
        if (!cand) {
            if (cur_w > best_w) {
                best_w = cur_w;
                best_mask = cur_mask;
            }
            return;
        }
        long long rem_ub = 0;
        uint32_t t = cand;
        while (t) {
            int i = __builtin_ctz(t);
            rem_ub += w[i];
            t &= t - 1;
        }
        if (cur_w + rem_ub <= best_w) return;
        int u = __builtin_ctz(cand);
        uint32_t bit = 1u << u;
        uint32_t rest = cand & ~bit;
        dfs(rest & non_nbr[u], cur_mask | bit, cur_w + w[u]);
        dfs(rest, cur_mask, cur_w);
    }
};

int main(int argc, char **argv) {
    if (argc < 6) {
        fprintf(stderr, "Usage: %s <inst.wcnf[.xz]> <seed_sol_plain> <secs> <threads> <out_sol_plain>\n", argv[0]);
        return 1;
    }
    std::string inst_path = argv[1];
    std::string seed_path = argv[2];
    double max_secs = strtod(argv[3], nullptr);
    int n_threads = std::max(1, atoi(argv[4]));
    std::string out_path = argv[5];

    auto t0 = std::chrono::steady_clock::now();
    bool is_xz = (inst_path.size() >= 3 && inst_path.substr(inst_path.size() - 3) == ".xz");
    FILE *fp = is_xz ? popen(("xzcat '" + inst_path + "'").c_str(), "r") : fopen(inst_path.c_str(), "r");
    if (!fp) { perror("open inst"); return 1; }

    int nv = 0;
    long long old_top = 0;
    bool is_old = false;
    std::vector<std::pair<int, int>> edges;
    edges.reserve(1 << 22);
    std::vector<long long> wt(1, 0);
    std::vector<uint8_t> has_soft(1, 0);

    static char buf[1 << 20];
    std::vector<int> lits;
    while (fgets(buf, sizeof(buf), fp)) {
        const char *p = buf;
        while (*p == ' ' || *p == '\t') p++;
        if (!*p || *p == '\n' || *p == '\r' || *p == 'c') continue;
        if (*p == 'p') {
            long long pnv = 0, pnc = 0, ptop = 0;
            if (sscanf(p, "p wcnf %lld %lld %lld", &pnv, &pnc, &ptop) == 3) {
                is_old = true;
                old_top = ptop;
                if (pnv > nv) {
                    nv = (int)pnv;
                    wt.resize(nv + 1, 0);
                    has_soft.resize(nv + 1, 0);
                }
            }
            continue;
        }
        bool is_hard = false;
        long long w = 1;
        if (*p == 'h' && (p[1] == ' ' || p[1] == '\t')) {
            is_hard = true;
            p += 2;
        } else {
            char *endp = nullptr;
            w = strtoll(p, &endp, 10);
            if (endp == p) continue;
            p = endp;
            if (is_old && old_top > 0 && w >= old_top) is_hard = true;
        }
        lits.clear();
        while (*p) {
            while (*p == ' ' || *p == '\t') p++;
            if (!*p || *p == '\n' || *p == '\r') break;
            char *endp = nullptr;
            long v = strtol(p, &endp, 10);
            if (endp == p) break;
            p = endp;
            if (v == 0) break;
            lits.push_back((int)v);
        }
        if (is_hard) {
            if (lits.size() != 2 || lits[0] >= 0 || lits[1] >= 0) {
                fprintf(stderr, "ERROR: expected negative binary hard clause\n");
                return 2;
            }
            int u = -lits[0], v = -lits[1];
            if (u == v) continue;
            int mx = std::max(u, v);
            if (mx > nv) { nv = mx; wt.resize(nv + 1, 0); has_soft.resize(nv + 1, 0); }
            if (u > v) std::swap(u, v);
            edges.emplace_back(u, v);
        } else {
            if (lits.size() != 1 || lits[0] <= 0) {
                fprintf(stderr, "ERROR: expected positive unit soft clause\n");
                return 2;
            }
            int u = lits[0];
            if (u > nv) { nv = u; wt.resize(nv + 1, 0); has_soft.resize(nv + 1, 0); }
            wt[u] += w;
            has_soft[u] = 1;
        }
    }
    if (is_xz) pclose(fp);
    else fclose(fp);

    // Deduplicate edges and build CSR
    std::sort(edges.begin(), edges.end());
    edges.erase(std::unique(edges.begin(), edges.end()), edges.end());
    std::vector<int> deg(nv + 2, 0);
    for (const auto &e : edges) { deg[e.first]++; deg[e.second]++; }
    std::vector<size_t> off(nv + 2, 0);
    for (int v = 1; v <= nv; v++) off[v + 1] = off[v] + (size_t)deg[v];
    std::vector<int> adj(off[nv + 1]);
    std::vector<size_t> cur = off;
    for (const auto &e : edges) {
        adj[cur[e.first]++] = e.second;
        adj[cur[e.second]++] = e.first;
    }

    long long sum_w = 0;
    for (int v = 1; v <= nv; v++) sum_w += wt[v];

    // Load seed independent set
    std::vector<uint8_t> seed_I(nv + 1, 0);
    {
        std::ifstream fs(seed_path);
        if (!fs) { perror("open seed"); return 1; }
        int lit;
        while (fs >> lit) {
            int av = lit < 0 ? -lit : lit;
            if (1 <= av && av <= nv) seed_I[av] = (lit > 0) ? 1 : 0;
        }
    }
    long long seed_w = 0;
    for (int v = 1; v <= nv; v++) {
        if (seed_I[v]) {
            seed_w += wt[v];
            for (size_t k = off[v]; k < off[v + 1]; k++) {
                if (seed_I[adj[k]]) {
                    fprintf(stderr, "ERROR: edge conflict in seed at %d - %d\n", v, adj[k]);
                    return 3;
                }
            }
        }
    }

    double load_dt = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
    fprintf(stdout, "LOADED nv=%d edges=%zu sum_w=%lld seed_w=%lld seed_cost=%lld threads=%d load_dt=%.2fs\n",
            nv, edges.size(), sum_w, seed_w, sum_w - seed_w, n_threads, load_dt);
    fflush(stdout);

    auto write_sol = [&](const std::vector<uint8_t> &I) {
        std::string tmp = out_path + ".tmp";
        FILE *fo = fopen(tmp.c_str(), "w");
        if (!fo) return;
        static char wbuf[1 << 20];
        setvbuf(fo, wbuf, _IOFBF, sizeof(wbuf));
        for (int v = 1; v <= nv; v++) {
            fprintf(fo, "%d%c", I[v] ? v : -v, (v == nv) ? '\n' : ' ');
        }
        fflush(fo);
        fclose(fo);
        rename(tmp.c_str(), out_path.c_str());
    };

    std::mutex mtx;
    long long global_best_w = seed_w;
    std::vector<uint8_t> global_best_I = seed_I;
    write_sol(global_best_I);

    auto t_search0 = std::chrono::steady_clock::now();
    std::atomic<bool> stop_flag{false};

    auto worker = [&](int tid) {
        std::mt19937 rng((uint32_t)(20261222u + tid * 7919u));
        std::vector<uint8_t> in_I(nv + 1, 0);
        std::vector<int> tight(nv + 1, 0);
        std::vector<long long> conf_w(nv + 1, 0);
        std::vector<int> I_list;
        I_list.reserve(nv / 2 + 1);
        long long cur_w = 0;

        auto rebuild_state = [&](const std::vector<uint8_t> &src) {
            in_I = src;
            std::fill(tight.begin(), tight.end(), 0);
            std::fill(conf_w.begin(), conf_w.end(), 0);
            I_list.clear();
            cur_w = 0;
            for (int v = 1; v <= nv; v++) {
                if (in_I[v]) {
                    cur_w += wt[v];
                    I_list.push_back(v);
                    for (size_t k = off[v]; k < off[v + 1]; k++) {
                        int u = adj[k];
                        tight[u]++;
                        conf_w[u] += wt[v];
                    }
                }
            }
        };

        auto add_v = [&](int v) {
            in_I[v] = 1;
            cur_w += wt[v];
            for (size_t k = off[v]; k < off[v + 1]; k++) {
                int u = adj[k];
                tight[u]++;
                conf_w[u] += wt[v];
            }
        };

        auto rem_v = [&](int v) {
            in_I[v] = 0;
            cur_w -= wt[v];
            for (size_t k = off[v]; k < off[v + 1]; k++) {
                int u = adj[k];
                tight[u]--;
                conf_w[u] -= wt[v];
            }
        };

        auto check_best = [&]() {
            if (cur_w > global_best_w) {
                std::lock_guard<std::mutex> lk(mtx);
                if (cur_w > global_best_w) {
                    global_best_w = cur_w;
                    global_best_I = in_I;
                    write_sol(global_best_I);
                    double dt = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
                    fprintf(stdout, "DROP cost=%lld is_w=%lld tid=%d dt=%.2fs\n", sum_w - cur_w, cur_w, tid, dt);
                    fflush(stdout);
                }
            }
        };

        // Scratch arrays for fast moves
        std::vector<int> mark(nv + 1, 0);
        std::vector<int> cand_id(nv + 1, 0);
        int mark_gen = 0;
        std::vector<int> cand, c_deg, order_idx, pick, freed, evict, bfs_q;
        cand.reserve(1024); c_deg.reserve(1024); order_idx.reserve(1024);
        pick.reserve(256); freed.reserve(256); evict.reserve(256); bfs_q.reserve(128);

        auto greedy_fill_list = [&](const std::vector<int> &pool) {
            if (pool.empty()) return;
            std::vector<int> cands;
            cands.reserve(pool.size());
            for (int v : pool) {
                if (!in_I[v] && tight[v] == 0 && wt[v] > 0) cands.push_back(v);
            }
            std::sort(cands.begin(), cands.end(), [&](int a, int b) { return wt[a] > wt[b]; });
            for (int v : cands) {
                if (!in_I[v] && tight[v] == 0) add_v(v);
            }
        };

        auto greedy_fill_all = [&]() {
            std::vector<int> cands;
            for (int v = 1; v <= nv; v++) {
                if (!in_I[v] && tight[v] == 0 && wt[v] > 0) cands.push_back(v);
            }
            std::sort(cands.begin(), cands.end(), [&](int a, int b) { return wt[a] > wt[b]; });
            for (int v : cands) {
                if (!in_I[v] && tight[v] == 0) add_v(v);
            }
        };

        auto local_search = [&]() {
            bool improved_any = true;
            std::vector<int> verts(nv);
            std::iota(verts.begin(), verts.end(), 1);
            int pass = 0;
            while (improved_any && !stop_flag.load()) {
                improved_any = false;
                pass++;
                // Check time
                if (std::chrono::duration<double>(std::chrono::steady_clock::now() - t_search0).count() >= max_secs) {
                    stop_flag.store(true);
                    break;
                }
                // 1. Collect I vertices and try weighted (1->k) swaps
                I_list.clear();
                for (int v = 1; v <= nv; v++) if (in_I[v]) I_list.push_back(v);
                std::shuffle(I_list.begin(), I_list.end(), rng);

                for (int u : I_list) {
                    if (!in_I[u]) continue;
                    cand.clear();
                    for (size_t k = off[u]; k < off[u + 1]; k++) {
                        int w = adj[k];
                        if (!in_I[w] && tight[w] == 1 && wt[w] > 0) cand.push_back(w);
                    }
                    if (cand.empty()) continue;
                    int cs = (int)cand.size();
                    long long best_sw = 0;
                    pick.clear();

                    if (cs == 1) {
                        if (wt[cand[0]] > wt[u]) { best_sw = wt[cand[0]]; pick.push_back(cand[0]); }
                    } else {
                        for (int i = 0; i < cs; i++) cand_id[cand[i]] = i + 1;
                        if (cs <= 20) {
                            ExactWMIS20 ex;
                            ex.k = cs;
                            for (int i = 0; i < cs; i++) {
                                ex.w[i] = wt[cand[i]];
                                ex.non_nbr[i] = ((1u << cs) - 1u) & ~(1u << i);
                            }
                            for (int i = 0; i < cs; i++) {
                                int v = cand[i];
                                for (size_t k = off[v]; k < off[v + 1]; k++) {
                                    int id = cand_id[adj[k]];
                                    if (id > 0) ex.non_nbr[i] &= ~(1u << (id - 1));
                                }
                            }
                            ex.dfs((1u << cs) - 1u, 0, 0);
                            if (ex.best_w > wt[u]) {
                                best_sw = ex.best_w;
                                for (int i = 0; i < cs; i++) if (ex.best_mask & (1u << i)) pick.push_back(cand[i]);
                            }
                        } else {
                            // Try 2 greedy orders: descending wt, descending wt/(deg_in_cand+1)
                            c_deg.assign(cs, 0);
                            for (int i = 0; i < cs; i++) {
                                int v = cand[i];
                                for (size_t k = off[v]; k < off[v + 1]; k++) {
                                    if (cand_id[adj[k]] > 0) c_deg[i]++;
                                }
                            }
                            std::vector<uint8_t> blocked(cs, 0);
                            for (int mode = 0; mode < 2; mode++) {
                                order_idx.resize(cs);
                                std::iota(order_idx.begin(), order_idx.end(), 0);
                                if (mode == 0) {
                                    std::sort(order_idx.begin(), order_idx.end(), [&](int a, int b) {
                                        return wt[cand[a]] > wt[cand[b]];
                                    });
                                } else {
                                    std::sort(order_idx.begin(), order_idx.end(), [&](int a, int b) {
                                        return (double)wt[cand[a]] / (c_deg[a] + 1.0) > (double)wt[cand[b]] / (c_deg[b] + 1.0);
                                    });
                                }
                                std::fill(blocked.begin(), blocked.end(), 0);
                                long long tw = 0;
                                std::vector<int> tpick;
                                for (int i : order_idx) {
                                    if (blocked[i]) continue;
                                    int v = cand[i];
                                    tpick.push_back(v);
                                    tw += wt[v];
                                    for (size_t k = off[v]; k < off[v + 1]; k++) {
                                        int id = cand_id[adj[k]];
                                        if (id > 0) blocked[id - 1] = 1;
                                    }
                                }
                                if (tw > best_sw) { best_sw = tw; pick = std::move(tpick); }
                            }
                        }
                        for (int i = 0; i < cs; i++) cand_id[cand[i]] = 0;
                    }

                    if (best_sw > wt[u] && !pick.empty()) {
                        rem_v(u);
                        for (int pv : pick) add_v(pv);
                        improved_any = true;
                    }
                }

                // 2. Weighted (k->1) strictly improving add-and-evict
                for (int v = 1; v <= nv; v++) {
                    if (!in_I[v] && conf_w[v] < wt[v]) {
                        evict.clear();
                        freed.clear();
                        for (size_t k = off[v]; k < off[v + 1]; k++) {
                            int u = adj[k];
                            if (in_I[u]) evict.push_back(u);
                        }
                        for (int u : evict) rem_v(u);
                        add_v(v);
                        for (int u : evict) {
                            for (size_t k = off[u]; k < off[u + 1]; k++) {
                                int w = adj[k];
                                if (!in_I[w] && tight[w] == 0 && wt[w] > 0) freed.push_back(w);
                            }
                        }
                        greedy_fill_list(freed);
                        improved_any = true;
                    }
                }
            }
            check_best();
        };

        rebuild_state(seed_I);
        greedy_fill_all();
        local_search();

        int stall = 0;
        std::uniform_int_distribution<int> ball_dist(8, 35);
        std::uniform_int_distribution<int> v_dist(1, nv);

        while (!stop_flag.load()) {
            if (std::chrono::duration<double>(std::chrono::steady_clock::now() - t_search0).count() >= max_secs) {
                stop_flag.store(true);
                break;
            }
            long long prev_best;
            {
                std::lock_guard<std::mutex> lk(mtx);
                prev_best = global_best_w;
                if (stall > 15) {
                    rebuild_state(global_best_I);
                    stall = 0;
                }
            }
            // Ruin-and-recreate around a random BFS ball
            int r = v_dist(rng);
            int bsz = ball_dist(rng);
            bfs_q.clear();
            mark_gen++;
            bfs_q.push_back(r);
            mark[r] = mark_gen;
            for (size_t qi = 0; qi < bfs_q.size() && (int)bfs_q.size() < bsz; qi++) {
                int u = bfs_q[qi];
                size_t b = off[u], e = off[u + 1];
                size_t d = e - b;
                if (d == 0) continue;
                size_t step = (d > 8) ? (1 + (rng() % (d / 4 + 1))) : 1;
                size_t start = rng() % d;
                for (size_t j = 0; j < d && (int)bfs_q.size() < bsz; j += step) {
                    int w = adj[b + (start + j) % d];
                    if (mark[w] != mark_gen) {
                        mark[w] = mark_gen;
                        bfs_q.push_back(w);
                    }
                }
            }
            evict.clear();
            for (int u : bfs_q) if (in_I[u]) evict.push_back(u);
            for (int u : evict) rem_v(u);
            // Force a random non-conflicting seed vertex inside the ball into I
            if (!in_I[r] && tight[r] == 0 && wt[r] > 0) add_v(r);
            else {
                std::shuffle(bfs_q.begin(), bfs_q.end(), rng);
                for (int u : bfs_q) {
                    if (!in_I[u] && tight[u] == 0 && wt[u] > 0) {
                        add_v(u);
                        break;
                    }
                }
            }
            // Refill all freed neighbors greedily (with randomized order occasionally)
            freed.clear();
            for (int u : bfs_q) {
                for (size_t k = off[u]; k < off[u + 1]; k++) {
                    int w = adj[k];
                    if (!in_I[w] && tight[w] == 0 && wt[w] > 0) freed.push_back(w);
                }
            }
            for (int u : evict) {
                for (size_t k = off[u]; k < off[u + 1]; k++) {
                    int w = adj[k];
                    if (!in_I[w] && tight[w] == 0 && wt[w] > 0) freed.push_back(w);
                }
            }
            greedy_fill_list(freed);
            local_search();

            long long now_best;
            {
                std::lock_guard<std::mutex> lk(mtx);
                now_best = global_best_w;
            }
            if (now_best > prev_best) stall = 0;
            else stall++;
        }
    };

    std::vector<std::thread> ths;
    for (int t = 0; t < n_threads; t++) ths.emplace_back(worker, t);
    for (auto &th : ths) th.join();

    double dt = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
    fprintf(stdout, "DONE best_cost=%lld best_w=%lld seed_cost=%lld delta=%+lld dt=%.2fs\n",
            sum_w - global_best_w, global_best_w, sum_w - seed_w, (sum_w - global_best_w) - (sum_w - seed_w), dt);
    fflush(stdout);
    return 0;
}
