#include <algorithm>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <iostream>
#include <queue>
#include <random>
#include <sstream>
#include <string>
#include <utility>
#include <vector>

using namespace std;

struct UndoOp {
    int kind; // 1=FIX1(v), 2=FOLD_DEG1(v,u), 3=FOLD_DEG2(v,a,b,vp)
    int v, a, b, vp;
};

static inline void swap_pop(vector<int>& vec, int val) {
    for (size_t i = 0; i < vec.size(); ++i) {
        if (vec[i] == val) {
            vec[i] = vec.back();
            vec.pop_back();
            return;
        }
    }
}

static bool has_edge_vec(const vector<int>& vec, int target) {
    for (int x : vec) {
        if (x == target) return true;
    }
    return false;
}

struct ExactBnB {
    int n = 0;
    vector<int64_t> w;
    vector<uint64_t> nmask;
    int64_t best_w = 0;
    uint64_t best_mask = 0;

    void dfs(int idx, uint64_t allowed, int64_t cur_w, uint64_t cur_mask) {
        if (cur_w > best_w) {
            best_w = cur_w;
            best_mask = cur_mask;
        }
        if (idx >= n) return;
        uint64_t rem = allowed >> idx;
        if (!rem) return;
        int64_t ub = 0;
        uint64_t tmp = allowed & (~0ULL << idx);
        while (tmp) {
            int b = __builtin_ctzll(tmp);
            ub += w[b];
            tmp &= (tmp - 1);
        }
        if (cur_w + ub <= best_w) return;
        int next_idx = idx + __builtin_ctzll(rem);
        uint64_t bit = 1ULL << next_idx;
        dfs(next_idx + 1, allowed & ~nmask[next_idx] & ~bit, cur_w + w[next_idx], cur_mask | bit);
        dfs(next_idx + 1, allowed & ~bit, cur_w, cur_mask);
    }

    int64_t solve(const vector<int>& verts, const vector<int64_t>& kw, const vector<vector<int>>& adj,
                  const vector<int>& global_to_local, vector<uint8_t>& out_in_is) {
        n = (int)verts.size();
        vector<int> order(n);
        for (int i = 0; i < n; ++i) order[i] = i;
        sort(order.begin(), order.end(), [&](int i, int j) {
            int vi = verts[i], vj = verts[j];
            if (kw[vi] != kw[vj]) return kw[vi] > kw[vj];
            return adj[vi].size() < adj[vj].size();
        });
        vector<int> inv_pos(n);
        w.assign(n, 0);
        nmask.assign(n, 0);
        for (int pos = 0; pos < n; ++pos) {
            int gv = verts[order[pos]];
            inv_pos[order[pos]] = pos;
            w[pos] = kw[gv];
        }
        for (int pos = 0; pos < n; ++pos) {
            int gv = verts[order[pos]];
            uint64_t m = 0;
            for (int gu : adj[gv]) {
                int lu = global_to_local[gu];
                if (lu >= 0) m |= (1ULL << inv_pos[lu]);
            }
            nmask[pos] = m;
        }
        best_w = 0;
        best_mask = 0;
        uint64_t all = (n == 64) ? ~0ULL : ((1ULL << n) - 1ULL);
        dfs(0, all, 0, 0);
        for (int pos = 0; pos < n; ++pos) {
            int gv = verts[order[pos]];
            out_in_is[gv] = ((best_mask >> pos) & 1ULL) ? 1 : 0;
        }
        return best_w;
    }
};

struct SmallExactL {
    int n = 0;
    vector<int64_t> w;
    vector<uint32_t> nmask;
    int64_t best_w = 0;
    uint32_t best_mask = 0;

    void dfs(int idx, uint32_t allowed, int64_t cur_w, uint32_t cur_mask) {
        if (cur_w > best_w) {
            best_w = cur_w;
            best_mask = cur_mask;
        }
        if (idx >= n) return;
        uint32_t rem = allowed >> idx;
        if (!rem) return;
        int64_t ub = 0;
        uint32_t tmp = allowed & (~0U << idx);
        while (tmp) {
            int b = __builtin_ctz(tmp);
            ub += w[b];
            tmp &= (tmp - 1);
        }
        if (cur_w + ub <= best_w) return;
        int next_idx = idx + __builtin_ctz(rem);
        uint32_t bit = 1U << next_idx;
        dfs(next_idx + 1, allowed & ~nmask[next_idx] & ~bit, cur_w + w[next_idx], cur_mask | bit);
        dfs(next_idx + 1, allowed & ~bit, cur_w, cur_mask);
    }

    int64_t solve(const vector<int64_t>& weights, const vector<uint32_t>& masks) {
        n = (int)weights.size();
        w = weights;
        nmask = masks;
        best_w = 0;
        best_mask = 0;
        uint32_t all = (n == 32) ? ~0U : ((1U << n) - 1U);
        dfs(0, all, 0, 0);
        return best_w;
    }
};

static bool load_ksol_file(const string& path, int kn, vector<uint8_t>& out_is) {
    ifstream ks(path, ios::binary);
    if (!ks) return false;
    int32_t fkn = -1;
    ks.read(reinterpret_cast<char*>(&fkn), sizeof(fkn));
    if (fkn != kn) return false;
    out_is.assign(kn, 0);
    if (kn > 0) ks.read(reinterpret_cast<char*>(out_is.data()), kn);
    return true;
}

static void save_ksol_file(const string& path, int kn, const vector<uint8_t>& in_is) {
    ofstream ks(path, ios::binary);
    int32_t fkn = (int32_t)kn;
    ks.write(reinterpret_cast<const char*>(&fkn), sizeof(fkn));
    if (kn > 0) ks.write(reinterpret_cast<const char*>(in_is.data()), kn);
}

// Exact Bipartite Konig Recombination on symmetric difference I1 XOR I2
static vector<uint8_t> merge_two_is(
    int kn,
    bool all_unit,
    const vector<int64_t>& cw,
    const vector<int>& k_off,
    const vector<int>& k_edges,
    const vector<uint8_t>& I1,
    const vector<uint8_t>& I2
) {
    // Validate parents
    for (int i = 0; i < kn; ++i) {
        if (I1[i]) {
            for (int e = k_off[i]; e < k_off[i + 1]; ++e) {
                if (I1[k_edges[e]]) { cerr << "INTERNAL ERROR: I1 invalid edge (" << i << "," << k_edges[e] << ")\n"; exit(6); }
            }
        }
        if (I2[i]) {
            for (int e = k_off[i]; e < k_off[i + 1]; ++e) {
                if (I2[k_edges[e]]) { cerr << "INTERNAL ERROR: I2 invalid edge (" << i << "," << k_edges[e] << ")\n"; exit(6); }
            }
        }
    }
    vector<uint8_t> child(kn, 0);
    vector<int> L_verts, R_verts;
    vector<int> l_idx(kn, -1), r_idx(kn, -1);

    for (int i = 0; i < kn; ++i) {
        if (I1[i] && I2[i]) {
            child[i] = 1;
        } else if (I1[i]) {
            l_idx[i] = (int)L_verts.size();
            L_verts.push_back(i);
        } else if (I2[i]) {
            r_idx[i] = (int)R_verts.size();
            R_verts.push_back(i);
        }
    }
    int nL = (int)L_verts.size();
    int nR = (int)R_verts.size();
    if (nL == 0) {
        for (int rv : R_verts) child[rv] = 1;
        return child;
    }
    if (nR == 0) {
        for (int lv : L_verts) child[lv] = 1;
        return child;
    }

    if (all_unit) {
        vector<vector<int>> badj(nL);
        vector<vector<int>> radj(nR);
        for (int li = 0; li < nL; ++li) {
            int gv = L_verts[li];
            for (int e = k_off[gv]; e < k_off[gv + 1]; ++e) {
                int ri = r_idx[k_edges[e]];
                if (ri >= 0) {
                    badj[li].push_back(ri);
                    radj[ri].push_back(li);
                }
            }
        }

        // Hopcroft-Karp with greedy seed + iterative DFS
        vector<int> pairL(nL, -1), pairR(nR, -1), dist(nL, 0);
        for (int li = 0; li < nL; ++li) {
            for (int ri : badj[li]) {
                if (pairR[ri] == -1) {
                    pairL[li] = ri;
                    pairR[ri] = li;
                    break;
                }
            }
        }

        const int INF = 1e9;
        vector<int> q(nL);
        auto bfs = [&]() -> bool {
            int head = 0, tail = 0;
            bool found_free = false;
            for (int u = 0; u < nL; ++u) {
                if (pairL[u] == -1) {
                    dist[u] = 0;
                    q[tail++] = u;
                } else {
                    dist[u] = INF;
                }
            }
            while (head < tail) {
                int u = q[head++];
                int du = dist[u];
                for (int r : badj[u]) {
                    int pu = pairR[r];
                    if (pu == -1) {
                        found_free = true;
                    } else if (dist[pu] == INF) {
                        dist[pu] = du + 1;
                        q[tail++] = pu;
                    }
                }
            }
            return found_free;
        };

        vector<pair<int, size_t>> st;
        st.reserve(nL);
        auto dfs_iter = [&](int start) -> bool {
            st.clear();
            st.emplace_back(start, 0);
            while (!st.empty()) {
                int u = st.back().first;
                size_t& ei = st.back().second;
                if (ei < badj[u].size()) {
                    int r = badj[u][ei++];
                    int pu = pairR[r];
                    if (pu == -1) {
                        int cur_r = r;
                        for (int idx = (int)st.size() - 1; idx >= 0; --idx) {
                            int su = st[idx].first;
                            int old_r = pairL[su];
                            pairL[su] = cur_r;
                            pairR[cur_r] = su;
                            cur_r = old_r;
                        }
                        return true;
                    } else if (dist[pu] == dist[u] + 1) {
                        st.emplace_back(pu, 0);
                    }
                } else {
                    dist[u] = INF;
                    st.pop_back();
                }
            }
            return false;
        };

        while (bfs()) {
            for (int u = 0; u < nL; ++u) {
                if (pairL[u] == -1) dfs_iter(u);
            }
        }

        // Konig alternating reachability from unmatched L
        vector<uint8_t> visL(nL, 0), visR(nR, 0);
        int head = 0, tail = 0;
        for (int u = 0; u < nL; ++u) {
            if (pairL[u] == -1) {
                visL[u] = 1;
                q[tail++] = u;
            }
        }
        while (head < tail) {
            int u = q[head++];
            for (int r : badj[u]) {
                if (!visR[r]) {
                    visR[r] = 1;
                    int pu = pairR[r];
                    if (pu != -1 && !visL[pu]) {
                        visL[pu] = 1;
                        q[tail++] = pu;
                    }
                }
            }
        }

        for (int li = 0; li < nL; ++li) {
            if (visL[li]) child[L_verts[li]] = 1;
        }
        for (int ri = 0; ri < nR; ++ri) {
            if (!visR[ri]) child[R_verts[ri]] = 1;
        }
    } else {
        // Weighted fallback: pick heavier side per connected component of G[L U R]
        vector<uint8_t> vis(kn, 0);
        vector<int> sym;
        sym.reserve(nL + nR);
        for (int lv : L_verts) sym.push_back(lv);
        for (int rv : R_verts) sym.push_back(rv);
        for (int start : sym) {
            if (vis[start]) continue;
            vector<int> compL, compR;
            int64_t wL = 0, wR = 0;
            queue<int> cq;
            cq.push(start);
            vis[start] = 1;
            while (!cq.empty()) {
                int u = cq.front();
                cq.pop();
                if (l_idx[u] >= 0) { compL.push_back(u); wL += cw[u]; }
                else { compR.push_back(u); wR += cw[u]; }
                for (int e = k_off[u]; e < k_off[u + 1]; ++e) {
                    int v = k_edges[e];
                    if ((l_idx[v] >= 0 || r_idx[v] >= 0) && !vis[v]) {
                        vis[v] = 1;
                        cq.push(v);
                    }
                }
            }
            const vector<int>& pick = (wL >= wR) ? compL : compR;
            for (int u : pick) child[u] = 1;
        }
    }

    // Safety assertion: merged child must have 0 internal conflicts
    for (int i = 0; i < kn; ++i) {
        if (!child[i]) continue;
        for (int e = k_off[i]; e < k_off[i + 1]; ++e) {
            if (child[k_edges[e]]) {
                cerr << "INTERNAL ERROR: Konig merge produced invalid edge (" << i << "," << k_edges[e] << ")\n";
                exit(6);
            }
        }
    }
    return child;
}

int main(int argc, char** argv) {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int secs = 60;
    uint64_t seed = 5111;
    string out_path;
    string dump_prefix;
    string load_ksol_path;
    string warm_ksol_path;
    string merge_ksols_arg;

    for (int i = 1; i < argc; ++i) {
        string arg = argv[i];
        if (arg == "--secs" && i + 1 < argc) secs = atoi(argv[++i]);
        else if (arg == "--seed" && i + 1 < argc) seed = strtoull(argv[++i], nullptr, 10);
        else if (arg == "--out" && i + 1 < argc) out_path = argv[++i];
        else if (arg == "--dump-kernel" && i + 1 < argc) dump_prefix = argv[++i];
        else if (arg == "--load-ksol" && i + 1 < argc) load_ksol_path = argv[++i];
        else if (arg == "--warm-ksol" && i + 1 < argc) warm_ksol_path = argv[++i];
        else if (arg == "--merge-ksols" && i + 1 < argc) merge_ksols_arg = argv[++i];
    }

    auto t_start = chrono::steady_clock::now();

    // Streaming WCNF parser from stdin
    int nv = 0;
    int64_t top_w = -1;
    bool old_fmt = false;

    vector<pair<int, int>> orig_hard;
    orig_hard.reserve(1000000);
    vector<pair<int, int>> raw_neg_edges;
    raw_neg_edges.reserve(1000000);
    vector<pair<int, int>> raw_imps;

    vector<int64_t> soft_w(1, 0);
    vector<uint8_t> is_soft(1, 0);
    int64_t total_soft_w = 0;

    auto ensure_v = [&](int v) {
        if (v > nv) {
            nv = v;
            soft_w.resize(nv + 1, 0);
            is_soft.resize(nv + 1, 0);
        }
    };

    string line;
    while (getline(cin, line)) {
        if (line.empty()) continue;
        size_t pos = 0;
        while (pos < line.size() && (line[pos] == ' ' || line[pos] == '\t' || line[pos] == '\r')) ++pos;
        if (pos >= line.size() || line[pos] == 'c') continue;
        if (line[pos] == 'p') {
            old_fmt = true;
            istringstream iss(line.substr(pos));
            string p, fmt;
            int nvars = 0, ncls = 0;
            int64_t tw = -1;
            iss >> p >> fmt >> nvars >> ncls >> tw;
            ensure_v(nvars);
            top_w = tw;
            continue;
        }
        const char* s = line.c_str() + pos;
        char* endp = nullptr;
        bool is_hard = false;
        int64_t w = 0;
        if (*s == 'h' && (s[1] == ' ' || s[1] == '\t')) {
            is_hard = true;
            s += 2;
        } else {
            w = strtoll(s, &endp, 10);
            s = endp;
            if (old_fmt && top_w > 0 && w >= top_w) is_hard = true;
        }
        int lits[4];
        int nl = 0;
        while (*s) {
            while (*s && (*s == ' ' || *s == '\t' || *s == '\r')) ++s;
            if (!*s) break;
            long val = strtol(s, &endp, 10);
            if (endp == s) break;
            s = endp;
            if (val == 0) break;
            if (nl < 4) lits[nl++] = (int)val;
            ensure_v((int)(val < 0 ? -val : val));
        }
        if (nl == 0) continue;
        if (is_hard) {
            if (nl != 2) { cerr << "ERROR: hard clause len != 2\n"; return 2; }
            int a = lits[0], b = lits[1];
            orig_hard.emplace_back(a, b);
            if (a < 0 && b < 0) raw_neg_edges.emplace_back(-a, -b);
            else if (a < 0 && b > 0) raw_imps.emplace_back(-a, b);
            else if (a > 0 && b < 0) raw_imps.emplace_back(-b, a);
            else { cerr << "ERROR: positive binary hard clause\n"; return 2; }
        } else {
            if (nl != 1 || lits[0] <= 0) { cerr << "ERROR: unexpected soft clause\n"; return 2; }
            int v = lits[0];
            soft_w[v] += w;
            is_soft[v] = 1;
            total_soft_w += w;
        }
    }

    vector<vector<int>> imp_in(nv + 1);
    for (auto [u, v] : raw_imps) {
        if (!is_soft[u] || is_soft[v]) { cerr << "ERROR: invalid implication edge\n"; return 2; }
        imp_in[v].push_back(u);
    }

    vector<int> v_to_s(nv + 1, -1);
    vector<int> s_to_orig;
    s_to_orig.reserve(nv);
    for (int v = 1; v <= nv; ++v) {
        if (is_soft[v]) {
            v_to_s[v] = (int)s_to_orig.size();
            s_to_orig.push_back(v);
        }
    }
    int ns = (int)s_to_orig.size();

    vector<uint8_t> dead_s(ns, 0);
    vector<pair<int, int>> ss_edges;
    ss_edges.reserve(raw_neg_edges.size());
    for (auto [u, v] : raw_neg_edges) {
        bool su = is_soft[u], sv = is_soft[v];
        if (!su && !sv) { cerr << "ERROR: A-A conflict\n"; return 2; }
        if (su && sv) {
            int iu = v_to_s[u], iv = v_to_s[v];
            if (iu == iv) dead_s[iu] = 1;
            else ss_edges.emplace_back(min(iu, iv), max(iu, iv));
        } else {
            int s_var = su ? u : v;
            int a_var = su ? v : u;
            int is_idx = v_to_s[s_var];
            for (int imp_s : imp_in[a_var]) {
                int i2 = v_to_s[imp_s];
                if (i2 == is_idx) dead_s[is_idx] = 1;
                else ss_edges.emplace_back(min(is_idx, i2), max(is_idx, i2));
            }
        }
    }

    int max_kvars = ns * 2 + 16;
    vector<uint8_t> active(ns, 1);
    vector<int64_t> kw(ns, 0);
    bool all_unit_graph = true;
    for (int i = 0; i < ns; ++i) {
        if (dead_s[i]) active[i] = 0;
        kw[i] = soft_w[s_to_orig[i]];
        if (kw[i] <= 0 && active[i]) active[i] = 0;
        if (active[i] && kw[i] != 1) all_unit_graph = false;
    }

    vector<vector<int>> adj(ns);
    {
        vector<int> deg(ns, 0);
        for (auto [a, b] : ss_edges) {
            if (!dead_s[a] && !dead_s[b]) { deg[a]++; deg[b]++; }
        }
        for (int i = 0; i < ns; ++i) adj[i].reserve(deg[i]);
        for (auto [a, b] : ss_edges) {
            if (!dead_s[a] && !dead_s[b]) {
                adj[a].push_back(b);
                adj[b].push_back(a);
            }
        }
        vector<pair<int, int>>().swap(raw_neg_edges);
        vector<pair<int, int>>().swap(ss_edges);
        vector<pair<int, int>>().swap(raw_imps);

        for (int i = 0; i < ns; ++i) {
            if (adj[i].size() > 1) {
                sort(adj[i].begin(), adj[i].end());
                adj[i].erase(unique(adj[i].begin(), adj[i].end()), adj[i].end());
            }
        }
    }

    int64_t orig_edges_cnt = 0;
    for (int i = 0; i < ns; ++i) orig_edges_cnt += (int64_t)adj[i].size();
    orig_edges_cnt /= 2;

    // Exact Kernelization with Undo Stack (+ Unconfined for unweighted graphs)
    int total_kvars = ns;
    int64_t base_w = 0;
    vector<UndoOp> undo_stack;
    undo_stack.reserve(ns);

    vector<int> mark(max_kvars, 0);
    int mark_timer = 1;

    queue<int> workq;
    vector<uint8_t> in_wq(max_kvars, 0);
    auto push_q = [&](int v) {
        if (v >= 0 && v < total_kvars && active[v] && !in_wq[v]) {
            in_wq[v] = 1;
            workq.push(v);
        }
    };
    auto remove_vertex = [&](int z) {
        if (!active[z]) return;
        active[z] = 0;
        for (int y : adj[z]) {
            swap_pop(adj[y], z);
            push_q(y);
        }
        adj[z].clear();
    };

    for (int i = 0; i < ns; ++i) {
        if (active[i]) push_q(i);
    }

    vector<uint8_t> unc_in_s(max_kvars, 0);
    vector<int> unc_cnt_s(max_kvars, 0);

    auto is_unconfined = [&](int root) -> bool {
        if (!all_unit_graph || adj[root].size() > 24 || adj[root].size() < 2) return false;
        vector<int> S_list;
        vector<int> N_S_list;
        auto cleanup = [&]() {
            for (int x : S_list) unc_in_s[x] = 0;
            for (int x : N_S_list) unc_cnt_s[x] = 0;
        };
        auto add_to_S = [&](int x) {
            unc_in_s[x] = 1;
            S_list.push_back(x);
            for (int u : adj[x]) {
                if (!unc_in_s[u]) {
                    if (unc_cnt_s[u] == 0) N_S_list.push_back(u);
                    unc_cnt_s[u]++;
                }
            }
        };
        add_to_S(root);
        while (S_list.size() <= 8) {
            int best_u = -1;
            int best_ext = 999999;
            int best_w = -1;
            for (int u : N_S_list) {
                if (unc_in_s[u] || unc_cnt_s[u] != 1) continue;
                int ext_cnt = 0;
                int lone_w = -1;
                for (int w : adj[u]) {
                    if (!unc_in_s[w] && unc_cnt_s[w] == 0) {
                        ++ext_cnt;
                        lone_w = w;
                        if (ext_cnt >= best_ext && ext_cnt >= 2) break;
                    }
                }
                if (ext_cnt < best_ext) {
                    best_ext = ext_cnt;
                    best_u = u;
                    best_w = lone_w;
                    if (best_ext == 0) break;
                }
            }
            if (best_u < 0) { cleanup(); return false; }
            if (best_ext == 0) { cleanup(); return true; }
            if (best_ext == 1 && best_w >= 0 && adj[best_w].size() <= 24) {
                add_to_S(best_w);
            } else {
                cleanup();
                return false;
            }
        }
        cleanup();
        return false;
    };

    auto run_kernel_queue = [&]() {
        while (!workq.empty()) {
            int v = workq.front();
            workq.pop();
            in_wq[v] = 0;
            if (!active[v]) continue;

            // 1. DEG0
            if (adj[v].empty()) {
                base_w += kw[v];
                undo_stack.push_back({1, v, -1, -1, -1});
                remove_vertex(v);
                continue;
            }

            // 2. WEIGHT_DOM
            {
                int64_t sum_nb = 0;
                for (int u : adj[v]) sum_nb += kw[u];
                if (kw[v] >= sum_nb) {
                    base_w += kw[v];
                    undo_stack.push_back({1, v, -1, -1, -1});
                    vector<int> nbs = adj[v];
                    remove_vertex(v);
                    for (int u : nbs) remove_vertex(u);
                    continue;
                }
            }

            // 3. DEG1
            if (adj[v].size() == 1) {
                int u = adj[v][0];
                if (kw[v] >= kw[u]) {
                    base_w += kw[v];
                    undo_stack.push_back({1, v, -1, -1, -1});
                    remove_vertex(v);
                    remove_vertex(u);
                } else {
                    base_w += kw[v];
                    kw[u] -= kw[v];
                    undo_stack.push_back({2, v, u, -1, -1});
                    remove_vertex(v);
                    push_q(u);
                }
                continue;
            }

            // 4. DEG2
            if (adj[v].size() == 2) {
                int a = adj[v][0], b = adj[v][1];
                bool ab_edge = has_edge_vec(adj[a], b);
                if (ab_edge) {
                    if (kw[v] >= kw[a] && kw[v] >= kw[b]) {
                        base_w += kw[v];
                        undo_stack.push_back({1, v, -1, -1, -1});
                        remove_vertex(v);
                        remove_vertex(a);
                        remove_vertex(b);
                        continue;
                    }
                } else if (kw[v] >= kw[a] && kw[v] >= kw[b]) {
                    if (kw[a] + kw[b] <= kw[v]) {
                        base_w += kw[v];
                        undo_stack.push_back({1, v, -1, -1, -1});
                        remove_vertex(v);
                        remove_vertex(a);
                        remove_vertex(b);
                        continue;
                    } else if (adj[a].size() + adj[b].size() <= 64) {
                        int64_t w_vp = kw[a] + kw[b] - kw[v];
                        base_w += kw[v];
                        int t = ++mark_timer;
                        mark[v] = mark[a] = mark[b] = t;
                        vector<int> n_union;
                        n_union.reserve(adj[a].size() + adj[b].size());
                        for (int y : adj[a]) {
                            if (mark[y] != t) { mark[y] = t; n_union.push_back(y); }
                        }
                        for (int y : adj[b]) {
                            if (mark[y] != t) { mark[y] = t; n_union.push_back(y); }
                        }
                        int vp = total_kvars++;
                        if (vp >= (int)active.size()) {
                            int newsz = vp * 2 + 16;
                            active.resize(newsz, 0);
                            kw.resize(newsz, 0);
                            adj.resize(newsz);
                            in_wq.resize(newsz, 0);
                            mark.resize(newsz, 0);
                            unc_in_s.resize(newsz, 0);
                            unc_cnt_s.resize(newsz, 0);
                        }
                        if (w_vp != 1) all_unit_graph = false;
                        undo_stack.push_back({3, v, a, b, vp});
                        remove_vertex(v);
                        remove_vertex(a);
                        remove_vertex(b);
                        active[vp] = 1;
                        kw[vp] = w_vp;
                        adj[vp] = n_union;
                        for (int y : n_union) {
                            adj[y].push_back(vp);
                            push_q(y);
                        }
                        push_q(vp);
                        continue;
                    }
                }
            }

            // 5. SIMPLICIAL deg <= 12
            if (adj[v].size() <= 12) {
                int d = (int)adj[v].size();
                int64_t max_nb = 0;
                for (int u : adj[v]) max_nb = max(max_nb, kw[u]);
                if (kw[v] >= max_nb) {
                    bool is_clique = true;
                    for (int i = 0; i < d && is_clique; ++i) {
                        int a = adj[v][i];
                        if ((int)adj[a].size() < d) { is_clique = false; break; }
                        int t = ++mark_timer;
                        for (int x : adj[a]) mark[x] = t;
                        for (int j = i + 1; j < d; ++j) {
                            if (mark[adj[v][j]] != t) { is_clique = false; break; }
                        }
                    }
                    if (is_clique) {
                        base_w += kw[v];
                        undo_stack.push_back({1, v, -1, -1, -1});
                        vector<int> nbs = adj[v];
                        remove_vertex(v);
                        for (int u : nbs) remove_vertex(u);
                        continue;
                    }
                }
            }

            // 6. DOMINANCE deg <= 24
            if (adj[v].size() <= 24) {
                int t = ++mark_timer;
                mark[v] = t;
                for (int x : adj[v]) mark[x] = t;
                int dv = (int)adj[v].size();
                int dom_target = -1;
                for (int u : adj[v]) {
                    if (kw[v] >= kw[u] && (int)adj[u].size() >= dv) {
                        int matched = 0;
                        for (int y : adj[u]) {
                            if (mark[y] == t) ++matched;
                        }
                        if (matched == dv) {
                            dom_target = u;
                            break;
                        }
                    }
                }
                if (dom_target >= 0) {
                    remove_vertex(dom_target);
                    push_q(v);
                    continue;
                }
            }

            // 7. UNCONFINED (exact unweighted reduction)
            if (is_unconfined(v)) {
                vector<int> nbs = adj[v];
                remove_vertex(v);
                for (int u : nbs) push_q(u);
                continue;
            }
        }
    };

    run_kernel_queue();

    // Split active kernel into connected components
    vector<uint8_t> final_in_is(total_kvars, 0);
    vector<int> comp_seen(total_kvars, 0);
    vector<int> global_to_local(total_kvars, -1);
    vector<int> large_verts;
    int64_t exact_comp_w = 0;
    ExactBnB bnb;

    for (int i = 0; i < total_kvars; ++i) {
        if (!active[i] || comp_seen[i]) continue;
        vector<int> comp;
        comp.push_back(i);
        comp_seen[i] = 1;
        for (size_t head = 0; head < comp.size(); ++head) {
            int u = comp[head];
            for (int wv : adj[u]) {
                if (active[wv] && !comp_seen[wv]) {
                    comp_seen[wv] = 1;
                    comp.push_back(wv);
                }
            }
        }
        if (comp.size() <= 48) {
            for (int j = 0; j < (int)comp.size(); ++j) global_to_local[comp[j]] = j;
            exact_comp_w += bnb.solve(comp, kw, adj, global_to_local, final_in_is);
            for (int gv : comp) global_to_local[gv] = -1;
        } else {
            for (int gv : comp) large_verts.push_back(gv);
        }
    }

    int kn = (int)large_verts.size();
    vector<int> k_map(total_kvars, -1);
    for (int i = 0; i < kn; ++i) k_map[large_verts[i]] = i;

    vector<int64_t> cw(kn);
    vector<int> k_off(kn + 1, 0);
    int64_t kern_edges_cnt = 0;
    bool all_unit_kern = true;
    for (int i = 0; i < kn; ++i) {
        int gv = large_verts[i];
        cw[i] = kw[gv];
        if (cw[i] != 1) all_unit_kern = false;
        k_off[i + 1] = k_off[i] + (int)adj[gv].size();
        kern_edges_cnt += (int64_t)adj[gv].size();
    }
    kern_edges_cnt /= 2;
    vector<int> k_edges(k_off[kn]);
    for (int i = 0; i < kn; ++i) {
        int gv = large_verts[i];
        int p = k_off[i];
        for (int gu : adj[gv]) k_edges[p++] = k_map[gu];
    }

    // Write .kgraph if requested
    if (!dump_prefix.empty()) {
        ofstream kg(dump_prefix + ".kgraph", ios::binary);
        int64_t hdr[2] = {(int64_t)kn, base_w + exact_comp_w};
        kg.write(reinterpret_cast<const char*>(hdr), sizeof(hdr));
        if (kn > 0) {
            kg.write(reinterpret_cast<const char*>(cw.data()), kn * sizeof(int64_t));
            kg.write(reinterpret_cast<const char*>(k_off.data()), (kn + 1) * sizeof(int));
            if (!k_edges.empty()) kg.write(reinterpret_cast<const char*>(k_edges.data()), k_edges.size() * sizeof(int));
        }
    }

    int64_t best_kern_w = 0;
    vector<uint8_t> best_kern_is(kn, 0);
    uint64_t total_iters = 0;
    uint64_t merge_count = 0;
    int64_t merge_gains = 0;

    if (!load_ksol_path.empty()) {
        if (!load_ksol_file(load_ksol_path, kn, best_kern_is)) {
            cerr << "ERROR: cannot load ksol " << load_ksol_path << "\n";
            return 3;
        }
        for (int i = 0; i < kn; ++i) if (best_kern_is[i]) best_kern_w += cw[i];
    } else if (kn > 0) {
        mt19937_64 rng(seed);

        vector<uint8_t> in_is(kn, 0);
        vector<int> tight(kn, 0);
        vector<int64_t> blocker_w(kn, 0);
        vector<uint64_t> last_flip(kn, 0);
        vector<uint32_t> freq(kn, 0);
        uint64_t step_cnt = 0;
        int64_t cur_w = 0;

        vector<int> free_q;
        vector<uint8_t> in_fq(kn, 0);
        vector<int> k1_q;
        vector<uint8_t> in_k1q(kn, 0);
        vector<int> cand_u;
        vector<uint8_t> in_cu(kn, 0);
        vector<int> is_list;
        vector<int> is_pos(kn, -1);

        auto push_fq = [&](int v) {
            if (!in_is[v] && tight[v] == 0 && !in_fq[v]) { in_fq[v] = 1; free_q.push_back(v); }
        };
        auto push_k1q = [&](int v) {
            if (!in_is[v] && cw[v] > blocker_w[v] && !in_k1q[v]) { in_k1q[v] = 1; k1_q.push_back(v); }
        };
        auto push_cu = [&](int u) {
            if (in_is[u] && !in_cu[u]) { in_cu[u] = 1; cand_u.push_back(u); }
        };

        auto add_v = [&](int v) {
            in_is[v] = 1;
            cur_w += cw[v];
            is_pos[v] = (int)is_list.size();
            is_list.push_back(v);
            last_flip[v] = ++step_cnt;
            freq[v]++;
            for (int e = k_off[v]; e < k_off[v + 1]; ++e) {
                int u = k_edges[e];
                tight[u]++;
                blocker_w[u] += cw[v];
            }
        };

        auto rem_v = [&](int v) {
            in_is[v] = 0;
            cur_w -= cw[v];
            int p = is_pos[v];
            int bk = is_list.back();
            is_list[p] = bk;
            is_pos[bk] = p;
            is_list.pop_back();
            is_pos[v] = -1;
            last_flip[v] = ++step_cnt;
            for (int e = k_off[v]; e < k_off[v + 1]; ++e) {
                int u = k_edges[e];
                tight[u]--;
                blocker_w[u] -= cw[v];
                if (tight[u] == 0) push_fq(u);
                else {
                    if (cw[u] > blocker_w[u]) push_k1q(u);
                    if (tight[u] == 1) {
                        for (int e2 = k_off[u]; e2 < k_off[u + 1]; ++e2) {
                            int b = k_edges[e2];
                            if (in_is[b]) { push_cu(b); break; }
                        }
                    }
                }
            }
        };

        auto load_state = [&](const vector<uint8_t>& target) {
            while (!is_list.empty()) rem_v(is_list.back());
            cand_u.clear(); fill(in_cu.begin(), in_cu.end(), 0);
            k1_q.clear(); fill(in_k1q.begin(), in_k1q.end(), 0);
            free_q.clear(); fill(in_fq.begin(), in_fq.end(), 0);
            for (int i = 0; i < kn; ++i) if (target[i]) add_v(i);
            for (int i = 0; i < kn; ++i) {
                if (!in_is[i]) {
                    if (tight[i] == 0) push_fq(i);
                    else if (cw[i] > blocker_w[i]) push_k1q(i);
                }
            }
            for (int u : is_list) push_cu(u);
        };

        auto fill_free = [&]() {
            while (!free_q.empty()) {
                vector<int> avail;
                avail.reserve(free_q.size());
                for (int v : free_q) {
                    in_fq[v] = 0;
                    if (!in_is[v] && tight[v] == 0) avail.push_back(v);
                }
                free_q.clear();
                if (avail.empty()) break;
                sort(avail.begin(), avail.end(), [&](int a, int b) {
                    if (cw[a] != cw[b]) return cw[a] > cw[b];
                    int da = k_off[a + 1] - k_off[a];
                    int db = k_off[b + 1] - k_off[b];
                    if (da != db) return da < db;
                    return last_flip[a] < last_flip[b];
                });
                for (int v : avail) {
                    if (!in_is[v] && tight[v] == 0) add_v(v);
                }
            }
        };

        vector<int> l_mark(kn, -1);
        vector<int> l_verts;
        vector<int64_t> l_w;
        vector<uint32_t> l_masks;
        SmallExactL exact_l;
        vector<int> d2_mark(kn, 0);
        int l_timer = 1, d2_timer = 1;

        auto local_search = [&](chrono::steady_clock::time_point dl) {
            fill_free();
            int passes = 0;
            while (passes < 5000) {
                ++passes;
                if ((passes & 31) == 0 && chrono::steady_clock::now() >= dl) break;
                bool improved = false;

                while (!k1_q.empty()) {
                    int v = k1_q.back();
                    k1_q.pop_back();
                    in_k1q[v] = 0;
                    if (!in_is[v] && cw[v] > blocker_w[v]) {
                        vector<int> evict;
                        for (int e = k_off[v]; e < k_off[v + 1]; ++e) {
                            int u = k_edges[e];
                            if (in_is[u]) evict.push_back(u);
                        }
                        for (int u : evict) rem_v(u);
                        add_v(v);
                        fill_free();
                        improved = true;
                        break;
                    }
                }
                if (improved) continue;

                while (!cand_u.empty()) {
                    int u = cand_u.back();
                    cand_u.pop_back();
                    in_cu[u] = 0;
                    if (!in_is[u]) continue;

                    l_verts.clear();
                    int64_t max_possible = 0;
                    for (int e = k_off[u]; e < k_off[u + 1]; ++e) {
                        int x = k_edges[e];
                        if (!in_is[x] && tight[x] == 1) {
                            l_verts.push_back(x);
                            max_possible += cw[x];
                        }
                    }
                    if (max_possible <= cw[u] || l_verts.empty()) continue;

                    int L = (int)l_verts.size();
                    if (L == 1) {
                        rem_v(u);
                        add_v(l_verts[0]);
                        fill_free();
                        improved = true;
                        break;
                    } else if (L <= 24) {
                        sort(l_verts.begin(), l_verts.end(), [&](int a, int b) { return cw[a] > cw[b]; });
                        for (int i = 0; i < L; ++i) l_mark[l_verts[i]] = i;
                        l_w.resize(L);
                        l_masks.assign(L, 0);
                        for (int i = 0; i < L; ++i) {
                            int x = l_verts[i];
                            l_w[i] = cw[x];
                            uint32_t m = 0;
                            for (int e = k_off[x]; e < k_off[x + 1]; ++e) {
                                int idx_y = l_mark[k_edges[e]];
                                if (idx_y >= 0) m |= (1U << idx_y);
                            }
                            l_masks[i] = m;
                        }
                        for (int x : l_verts) l_mark[x] = -1;
                        int64_t bw = exact_l.solve(l_w, l_masks);
                        if (bw > cw[u]) {
                            uint32_t bm = exact_l.best_mask;
                            rem_v(u);
                            for (int i = 0; i < L; ++i) if ((bm >> i) & 1U) add_v(l_verts[i]);
                            fill_free();
                            improved = true;
                            break;
                        }
                    } else {
                        sort(l_verts.begin(), l_verts.end(), [&](int a, int b) { return cw[a] > cw[b]; });
                        int t = ++l_timer;
                        for (int x : l_verts) d2_mark[x] = t;
                        int best_i = -1, best_j = -1;
                        int64_t best_pair_w = cw[l_verts[0]];
                        for (int i = 0; i < L && i < 32; ++i) {
                            int xi = l_verts[i];
                            int t_adj = ++d2_timer;
                            for (int e = k_off[xi]; e < k_off[xi + 1]; ++e) d2_mark[k_edges[e]] = t_adj;
                            for (int j = i + 1; j < L; ++j) {
                                int xj = l_verts[j];
                                if (cw[xi] + cw[xj] <= best_pair_w) break;
                                if (d2_mark[xj] != t_adj) {
                                    best_pair_w = cw[xi] + cw[xj];
                                    best_i = i; best_j = j;
                                    break;
                                }
                            }
                        }
                        if (best_pair_w > cw[u] && best_i >= 0) {
                            int x1 = l_verts[best_i], x2 = l_verts[best_j];
                            rem_v(u);
                            add_v(x1);
                            if (tight[x2] == 0) add_v(x2);
                            fill_free();
                            improved = true;
                            break;
                        }
                    }
                }
                if (!improved) break;
            }
        };

        auto deadline = t_start + chrono::seconds(secs);

        if (!merge_ksols_arg.empty()) {
            // Exact multi-file Konig recombination + short seam polish
            vector<string> paths;
            istringstream ss(merge_ksols_arg);
            string tok;
            while (getline(ss, tok, ',')) {
                if (!tok.empty()) paths.push_back(tok);
            }
            vector<uint8_t> acc_is;
            int64_t acc_w = 0;
            for (const string& p : paths) {
                vector<uint8_t> cur_f;
                if (!load_ksol_file(p, kn, cur_f)) {
                    cerr << "ERROR: failed loading ksol for merge: " << p << "\n";
                    return 3;
                }
                int64_t cw_f = 0;
                for (int i = 0; i < kn; ++i) if (cur_f[i]) cw_f += cw[i];
                if (acc_is.empty()) {
                    acc_is = move(cur_f);
                    acc_w = cw_f;
                } else {
                    int64_t max_p = max(acc_w, cw_f);
                    vector<uint8_t> child = merge_two_is(kn, all_unit_kern, cw, k_off, k_edges, acc_is, cur_f);
                    ++merge_count;
                    load_state(child);
                    local_search(t_start + chrono::seconds(5));
                    if (cur_w >= max_p) {
                        if (cur_w > max_p) merge_gains += (cur_w - max_p);
                        acc_is = in_is;
                        acc_w = cur_w;
                    } else if (cw_f > acc_w) {
                        acc_is = move(cur_f);
                        acc_w = cw_f;
                    }
                }
            }
            best_kern_is = move(acc_is);
            best_kern_w = acc_w;
        } else {
            // Solution Pool (EvoMWIS)
            const size_t MAX_POOL = 12;
            vector<vector<uint8_t>> pool_is;
            vector<int64_t> pool_w;

            auto add_to_pool = [&](const vector<uint8_t>& sol, int64_t w) {
                for (size_t i = 0; i < pool_is.size(); ++i) {
                    if (pool_w[i] == w && pool_is[i] == sol) return;
                }
                if (pool_is.size() < MAX_POOL) {
                    pool_is.push_back(sol);
                    pool_w.push_back(w);
                } else {
                    size_t worst = 0;
                    for (size_t i = 1; i < pool_w.size(); ++i) {
                        if (pool_w[i] < pool_w[worst]) worst = i;
                    }
                    if (w > pool_w[worst] || (w == pool_w[worst] && (rng() & 1ULL))) {
                        pool_is[worst] = sol;
                        pool_w[worst] = w;
                    }
                }
            };

            // Seed initial pool: 4 randomized greedy starts (+ optional warm-ksol)
            if (!warm_ksol_path.empty()) {
                vector<uint8_t> w_is;
                if (load_ksol_file(warm_ksol_path, kn, w_is)) {
                    load_state(w_is);
                    local_search(deadline);
                    best_kern_w = cur_w;
                    best_kern_is = in_is;
                    add_to_pool(in_is, cur_w);
                }
            }

            vector<int> init_ord(kn);
            for (int i = 0; i < kn; ++i) init_ord[i] = i;
            vector<double> rscore(kn, 0.0);
            for (int r = 0; r < 4; ++r) {
                if (chrono::steady_clock::now() >= deadline) break;
                if (r == 0) {
                    for (int i = 0; i < kn; ++i) {
                        rscore[i] = (double)cw[i] / (double)(k_off[i + 1] - k_off[i] + 1);
                    }
                } else if (r == 1) {
                    for (int i = 0; i < kn; ++i) {
                        rscore[i] = -(double)(k_off[i + 1] - k_off[i]);
                    }
                } else {
                    for (int i = 0; i < kn; ++i) {
                        double noise = ((rng() & 255ULL) / 512.0);
                        rscore[i] = (double)cw[i] / (double)(k_off[i + 1] - k_off[i] + 1) + noise;
                    }
                }
                sort(init_ord.begin(), init_ord.end(), [&](int a, int b) {
                    if (rscore[a] != rscore[b]) return rscore[a] > rscore[b];
                    if (cw[a] != cw[b]) return cw[a] > cw[b];
                    return a < b;
                });
                while (!is_list.empty()) rem_v(is_list.back());
                cand_u.clear(); fill(in_cu.begin(), in_cu.end(), 0);
                k1_q.clear(); fill(in_k1q.begin(), in_k1q.end(), 0);
                free_q.clear(); fill(in_fq.begin(), in_fq.end(), 0);
                for (int v : init_ord) if (tight[v] == 0) add_v(v);
                for (int u : is_list) push_cu(u);
                local_search(deadline);
                add_to_pool(in_is, cur_w);
                if (cur_w > best_kern_w) {
                    best_kern_w = cur_w;
                    best_kern_is = in_is;
                }
            }

            // Start main EvoMWIS loop from the best seed found
            if (!pool_is.empty()) {
                load_state(best_kern_is);
            }

            while (chrono::steady_clock::now() < deadline) {
                // Macro-round of 200 ILS steps without resetting
                for (int step = 0; step < 200; ++step) {
                    if (chrono::steady_clock::now() >= deadline) break;
                    ++total_iters;

                    if (!is_list.empty()) {
                        int plateau_steps = (int)(rng() % 16);
                        for (int ps = 0; ps < plateau_steps; ++ps) {
                            int u = is_list[rng() % is_list.size()];
                            int best_x = -1;
                            uint64_t oldest = UINT64_MAX;
                            for (int e = k_off[u]; e < k_off[u + 1]; ++e) {
                                int x = k_edges[e];
                                if (!in_is[x] && tight[x] == 1 && cw[x] == cw[u]) {
                                    if (last_flip[x] < oldest) { oldest = last_flip[x]; best_x = x; }
                                }
                            }
                            if (best_x >= 0) { rem_v(u); add_v(best_x); fill_free(); }
                        }
                        local_search(deadline);
                        if (cur_w > best_kern_w) { best_kern_w = cur_w; best_kern_is = in_is; }
                    }

                    if (chrono::steady_clock::now() >= deadline) break;

                    // Localized cluster perturbation
                    int anchor = -1;
                    int64_t best_sc = INT64_MIN;
                    for (int t = 0; t < 32; ++t) {
                        int cand = (int)(rng() % kn);
                        if (in_is[cand]) continue;
                        int64_t sc = cw[cand] - blocker_w[cand] - (int64_t)(freq[cand] % 7);
                        if (sc > best_sc) { best_sc = sc; anchor = cand; }
                    }
                    if (anchor < 0) break;

                    vector<int> evict;
                    for (int e = k_off[anchor]; e < k_off[anchor + 1]; ++e) {
                        int u = k_edges[e];
                        if (in_is[u]) evict.push_back(u);
                    }
                    vector<int> d2_cands;
                    for (int u : evict) {
                        for (int e2 = k_off[u]; e2 < k_off[u + 1]; ++e2) {
                            int z = k_edges[e2];
                            if (z != anchor && !in_is[z]) d2_cands.push_back(z);
                        }
                        rem_v(u);
                    }
                    add_v(anchor);

                    int extra_k = (int)(rng() % 4);
                    if (!d2_cands.empty() && extra_k > 0) {
                        shuffle(d2_cands.begin(), d2_cands.end(), rng);
                        int added = 0;
                        for (int z : d2_cands) {
                            if (added >= extra_k) break;
                            if (in_is[z]) continue;
                            bool hit_anchor = false;
                            for (int e = k_off[z]; e < k_off[z + 1]; ++e) {
                                if (k_edges[e] == anchor) { hit_anchor = true; break; }
                            }
                            if (hit_anchor) continue;
                            evict.clear();
                            for (int e = k_off[z]; e < k_off[z + 1]; ++e) {
                                int u = k_edges[e];
                                if (in_is[u]) evict.push_back(u);
                            }
                            for (int u : evict) rem_v(u);
                            add_v(z);
                            ++added;
                        }
                    }

                    fill_free();
                    local_search(deadline);
                    if (cur_w > best_kern_w) { best_kern_w = cur_w; best_kern_is = in_is; }
                }

                if (chrono::steady_clock::now() >= deadline) break;

                // Insert current into pool & perform Exact Bipartite Konig Recombination
                add_to_pool(in_is, cur_w);
                if (pool_is.size() >= 2) {
                    size_t i1 = rng() % pool_is.size();
                    size_t i2 = rng() % pool_is.size();
                    if (i2 == i1) i2 = (i1 + 1) % pool_is.size();
                    int64_t max_p = max(pool_w[i1], pool_w[i2]);
                    vector<uint8_t> child = merge_two_is(kn, all_unit_kern, cw, k_off, k_edges, pool_is[i1], pool_is[i2]);
                    ++merge_count;
                    load_state(child);
                    local_search(deadline);
                    if (cur_w > max_p) merge_gains += (cur_w - max_p);
                    add_to_pool(in_is, cur_w);
                    if (cur_w > best_kern_w) { best_kern_w = cur_w; best_kern_is = in_is; }
                    // With 25% chance diversify to another pool member instead of child
                    if ((rng() & 3ULL) == 0ULL) {
                        size_t pick = rng() % pool_is.size();
                        load_state(pool_is[pick]);
                    }
                }
            }
        }
    }

    if (!dump_prefix.empty()) {
        save_ksol_file(dump_prefix + ".ksol", kn, best_kern_is);
    }

    for (int i = 0; i < kn; ++i) final_in_is[large_verts[i]] = best_kern_is[i];

    for (int i = (int)undo_stack.size() - 1; i >= 0; --i) {
        const UndoOp& op = undo_stack[i];
        if (op.kind == 1) final_in_is[op.v] = 1;
        else if (op.kind == 2) final_in_is[op.v] = final_in_is[op.a] ? 0 : 1;
        else if (op.kind == 3) {
            if (final_in_is[op.vp]) { final_in_is[op.a] = 1; final_in_is[op.b] = 1; final_in_is[op.v] = 0; }
            else { final_in_is[op.v] = 1; final_in_is[op.a] = 0; final_in_is[op.b] = 0; }
        }
    }

    vector<uint8_t> assign(nv + 1, 0);
    for (int i = 0; i < ns; ++i) {
        if (!dead_s[i] && final_in_is[i]) assign[s_to_orig[i]] = 1;
    }
    for (int v = 1; v <= nv; ++v) {
        if (!is_soft[v]) {
            uint8_t val = 0;
            for (int u : imp_in[v]) if (assign[u]) { val = 1; break; }
            assign[v] = val;
        }
    }

    int64_t hard_viols = 0;
    for (auto [a, b] : orig_hard) {
        bool va = (a > 0) ? (assign[a] != 0) : (assign[-a] == 0);
        bool vb = (b > 0) ? (assign[b] != 0) : (assign[-b] == 0);
        if (!va && !vb) ++hard_viols;
    }
    if (hard_viols > 0) {
        cerr << "SELF-CHECK FAILED: hard_viols=" << hard_viols << "\n";
        return 4;
    }

    int64_t sat_soft_w = 0;
    for (int v = 1; v <= nv; ++v) if (is_soft[v] && assign[v]) sat_soft_w += soft_w[v];
    int64_t expected_is_w = base_w + exact_comp_w + best_kern_w;
    if (sat_soft_w != expected_is_w) {
        cerr << "SELF-CHECK FAILED: sat_soft_w=" << sat_soft_w << " != expected_is_w=" << expected_is_w << "\n";
        return 5;
    }
    int64_t wcnf_cost = total_soft_w - sat_soft_w;

    if (!out_path.empty()) {
        ofstream fo(out_path);
        for (int v = 1; v <= nv; ++v) {
            if (v > 1) fo << ' ';
            fo << (assign[v] ? v : -v);
        }
        fo << '\n';
    }

    double dt = chrono::duration<double>(chrono::steady_clock::now() - t_start).count();
    cout << "RESULT cost=" << wcnf_cost
         << " is_w=" << sat_soft_w
         << " orig_v=" << ns
         << " orig_e=" << orig_edges_cnt
         << " kern_v=" << kn
         << " kern_e=" << kern_edges_cnt
         << " merges=" << merge_count
         << " merge_gains=" << merge_gains
         << " iters=" << total_iters
         << " secs=" << dt << "\n";
    return 0;
}
