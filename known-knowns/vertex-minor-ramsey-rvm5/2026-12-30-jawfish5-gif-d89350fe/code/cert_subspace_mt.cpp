#include <bits/stdc++.h>
using namespace std;

struct G64 { int n; uint64_t A[64]; };

int parse_graph6(const string& s, G64& g) {
    int idx = 0;
    int n = (int)s[idx++] - 63;
    if (n == 63) {
        n = (((int)s[idx] - 63) << 12) | (((int)s[idx+1] - 63) << 6) | ((int)s[idx+2] - 63);
        idx += 3;
    }
    g.n = n;
    for (int i = 0; i < n; i++) g.A[i] = 0;
    int bit = 5;
    int val = (idx < (int)s.size()) ? ((int)s[idx++] - 63) : 0;
    for (int j = 1; j < n; j++) {
        for (int i = 0; i < j; i++) {
            if ((val >> bit) & 1) { g.A[i] |= (1ULL << j); g.A[j] |= (1ULL << i); }
            if (--bit < 0) { bit = 5; val = (idx < (int)s.size()) ? ((int)s[idx++] - 63) : 0; }
        }
    }
    return n;
}

bool fast_dfs(int d, const uint64_t* U, const uint64_t* V, uint64_t active, int k, atomic<bool>& found, uint64_t& nodes) {
    if (found.load(memory_order_relaxed)) return true;
    nodes++;
    if (d == k) {
        uint64_t rem = active;
        while (rem) {
            int i = __builtin_ctzll(rem); rem &= rem - 1;
            if (U[i] && V[i] && U[i] != V[i]) return false;
        }
        found.store(true, memory_order_relaxed);
        return true;
    }
    if (d == k + 1) {
        uint64_t c[3]; int c_cnt = 0; bool has_any = false;
        uint64_t rem = active;
        while (rem) {
            int i = __builtin_ctzll(rem); rem &= rem - 1;
            uint64_t u = U[i], v = V[i];
            if (u && v && u != v) {
                uint64_t w = u ^ v;
                if (!has_any) { has_any = true; c[0] = u; c[1] = v; c[2] = w; c_cnt = 3; }
                else {
                    int nc = 0;
                    for (int t = 0; t < c_cnt; t++) if (c[t] == u || c[t] == v || c[t] == w) c[nc++] = c[t];
                    c_cnt = nc;
                    if (c_cnt == 0) return false;
                }
            }
        }
        found.store(true, memory_order_relaxed);
        return true;
    }
    int best_i = -1;
    uint64_t new_active = 0, rem = active;
    while (rem) {
        int i = __builtin_ctzll(rem); rem &= rem - 1;
        if (U[i] && V[i] && U[i] != V[i]) { new_active |= (1ULL << i); if (best_i == -1) best_i = i; }
    }
    if (best_i == -1) { found.store(true, memory_order_relaxed); return true; }
    uint64_t next_active = new_active & ~(1ULL << best_i);
    uint64_t masks[3] = { U[best_i], V[best_i], U[best_i] ^ V[best_i] };
    uint64_t nU[64], nV[64];
    for (int t = 0; t < 3; t++) {
        uint64_t mask = masks[t]; int p = __builtin_ctzll(mask);
        uint64_t m = next_active;
        while (m) {
            int i = __builtin_ctzll(m); m &= m - 1;
            uint64_t ui = U[i], vi = V[i];
            if ((ui >> p) & 1ULL) ui ^= mask;
            if ((vi >> p) & 1ULL) vi ^= mask;
            nU[i] = ui; nV[i] = vi;
        }
        if (fast_dfs(d - 1, nU, nV, next_active, k, found, nodes)) return true;
    }
    return false;
}

struct Job { uint64_t U[64], V[64], active; int d; };

void expand_jobs(int d, const uint64_t* U, const uint64_t* V, uint64_t active, int k, int depth, vector<Job>& out, atomic<bool>& found) {
    if (found.load() || d < k) return;
    int best_i = -1; uint64_t new_active = 0, rem = active;
    while (rem) {
        int i = __builtin_ctzll(rem); rem &= rem - 1;
        if (U[i] && V[i] && U[i] != V[i]) { new_active |= (1ULL << i); if (best_i == -1) best_i = i; }
    }
    if (best_i == -1) { found.store(true); return; }
    if (depth == 0 || d <= k + 1) {
        Job jb; jb.d = d; jb.active = new_active;
        memcpy(jb.U, U, sizeof(jb.U)); memcpy(jb.V, V, sizeof(jb.V));
        out.push_back(jb);
        return;
    }
    uint64_t next_active = new_active & ~(1ULL << best_i);
    uint64_t masks[3] = { U[best_i], V[best_i], U[best_i] ^ V[best_i] };
    uint64_t nU[64], nV[64];
    for (int t = 0; t < 3; t++) {
        uint64_t mask = masks[t]; int p = __builtin_ctzll(mask);
        uint64_t m = next_active;
        while (m) {
            int i = __builtin_ctzll(m); m &= m - 1;
            uint64_t ui = U[i], vi = V[i];
            if ((ui >> p) & 1ULL) ui ^= mask;
            if ((vi >> p) & 1ULL) vi ^= mask;
            nU[i] = ui; nV[i] = vi;
        }
        expand_jobs(d - 1, nU, nV, next_active, k, depth - 1, out, found);
    }
}

int main(int argc, char** argv) {
    if (argc < 3) { cerr << "Usage: cert_subspace_mt <target_k> <graph6> [threads=3]\n"; return 1; }
    int target = stoi(argv[1]);
    string g6 = argv[2];
    int nthreads = (argc >= 4) ? stoi(argv[3]) : 3;
    G64 g; parse_graph6(g6, g);
    uint64_t U0[64], V0[64];
    for (int i = 0; i < g.n; i++) { U0[i] = 1ULL << i; V0[i] = g.A[i]; }
    uint64_t all = (g.n == 64) ? ~0ULL : ((1ULL << g.n) - 1ULL);

    auto t0 = chrono::steady_clock::now();
    atomic<bool> found{false};
    vector<Job> jobs;
    expand_jobs(g.n, U0, V0, all, target, 3, jobs, found); // 27 subtrees, ZERO symmetry assumptions!
    atomic<size_t> next_j{0};
    atomic<uint64_t> total_nodes{0};
    if (!found.load()) {
        vector<thread> ths;
        for (int th = 0; th < nthreads; th++) {
            ths.emplace_back([&]() {
                uint64_t local_nodes = 0;
                while (!found.load(memory_order_relaxed)) {
                    size_t id = next_j.fetch_add(1);
                    if (id >= jobs.size()) break;
                    fast_dfs(jobs[id].d, jobs[id].U, jobs[id].V, jobs[id].active, target, found, local_nodes);
                }
                total_nodes.fetch_add(local_nodes);
            });
        }
        for (auto& th : ths) th.join();
    }
    auto t1 = chrono::steady_clock::now();
    double sec = chrono::duration<double>(t1 - t0).count();
    cout << "METHOD2_SUBSPACE g6=" << g6 << " n=" << g.n << " target_k=" << target
         << " has_Ek=" << (found.load() ? 1 : 0) << " jobs=" << jobs.size()
         << " nodes=" << total_nodes.load() << " time=" << fixed << setprecision(2) << sec << "s\n" << flush;
    return 0;
}
