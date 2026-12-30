#include <bits/stdc++.h>
using namespace std;

struct G64 {
    int n;
    uint64_t adj[64];
};

static inline void do_lc(G64& g, uint64_t active, int v) {
    uint64_t nb = g.adj[v] & active;
    uint64_t m = nb;
    while (m) {
        int u = __builtin_ctzll(m);
        m &= m - 1;
        g.adj[u] ^= (nb & ~(1ULL << u));
    }
}

static inline void do_pivot(G64& g, uint64_t active, int u, int v) {
    do_lc(g, active, u);
    do_lc(g, active, v);
    do_lc(g, active, u);
}

// Check if g restricted to active is edgeless
static inline bool is_edgeless(const G64& g, uint64_t active) {
    uint64_t m = active;
    while (m) {
        int u = __builtin_ctzll(m);
        m &= m - 1;
        if (g.adj[u] & active) return false;
    }
    return true;
}

bool bouchet_dfs(const G64& g, uint64_t active, int iso, int target, atomic<bool>& found, uint64_t& nodes) {
    if (found.load(memory_order_relaxed)) return true;
    int rem = __builtin_popcountll(active);
    if (iso + rem < target) return false;
    nodes++;

    uint64_t non_iso = 0;
    uint64_t m = active;
    while (m) {
        int u = __builtin_ctzll(m);
        m &= m - 1;
        if ((g.adj[u] & active) == 0) iso++;
        else non_iso |= (1ULL << u);
    }

    if (non_iso == 0) {
        if (iso >= target) { found.store(true, memory_order_relaxed); return true; }
        return false;
    }

    int rem2 = __builtin_popcountll(non_iso);
    if (iso + rem2 - 1 < target) return false;

    int u = __builtin_ctzll(non_iso);
    int v = __builtin_ctzll(g.adj[u] & non_iso);
    uint64_t next_active = non_iso & ~(1ULL << u);

    // Fast leaf check when iso + rem2 - 1 == target:
    // eliminating u MUST leave next_active completely edgeless!
    if (iso + rem2 - 1 == target) {
        if (is_edgeless(g, next_active)) { found.store(true, memory_order_relaxed); return true; }
        {
            G64 g2 = g; do_lc(g2, non_iso, u);
            if (is_edgeless(g2, next_active)) { found.store(true, memory_order_relaxed); return true; }
        }
        {
            G64 g3 = g; do_pivot(g3, non_iso, u, v);
            if (is_edgeless(g3, next_active)) { found.store(true, memory_order_relaxed); return true; }
        }
        return false;
    }

    // Branch 1: G - u
    if (bouchet_dfs(g, next_active, iso, target, found, nodes)) return true;

    // Branch 2: G*u - u
    {
        G64 g2 = g;
        do_lc(g2, non_iso, u);
        if (bouchet_dfs(g2, next_active, iso, target, found, nodes)) return true;
    }

    // Branch 3: G^(uv) - u
    {
        G64 g3 = g;
        do_pivot(g3, non_iso, u, v);
        if (bouchet_dfs(g3, next_active, iso, target, found, nodes)) return true;
    }
    return false;
}

int parse_graph6(const string& s, G64& g) {
    int idx = 0;
    int n = (int)s[idx++] - 63;
    if (n == 63) {
        n = (((int)s[idx] - 63) << 12) | (((int)s[idx+1] - 63) << 6) | ((int)s[idx+2] - 63);
        idx += 3;
    }
    g.n = n;
    for (int i = 0; i < n; i++) g.adj[i] = 0;
    int bit = 5;
    int val = (idx < (int)s.size()) ? ((int)s[idx++] - 63) : 0;
    for (int j = 1; j < n; j++) {
        for (int i = 0; i < j; i++) {
            if ((val >> bit) & 1) {
                g.adj[i] |= (1ULL << j);
                g.adj[j] |= (1ULL << i);
            }
            if (--bit < 0) {
                bit = 5;
                val = (idx < (int)s.size()) ? ((int)s[idx++] - 63) : 0;
            }
        }
    }
    return n;
}

struct Job { G64 g; uint64_t active; int iso; };

void expand_jobs(const G64& g, uint64_t active, int iso, int target, int depth, vector<Job>& out, atomic<bool>& found) {
    if (found.load()) return;
    uint64_t non_iso = 0, m = active;
    while (m) {
        int u = __builtin_ctzll(m); m &= m - 1;
        if ((g.adj[u] & active) == 0) iso++;
        else non_iso |= (1ULL << u);
    }
    if (non_iso == 0) { if (iso >= target) found.store(true); return; }
    int rem2 = __builtin_popcountll(non_iso);
    if (iso + rem2 - 1 < target) return;
    if (depth == 0) { out.push_back({g, non_iso, iso}); return; }
    int u = __builtin_ctzll(non_iso);
    int v = __builtin_ctzll(g.adj[u] & non_iso);
    uint64_t next_active = non_iso & ~(1ULL << u);
    expand_jobs(g, next_active, iso, target, depth - 1, out, found);
    { G64 g2 = g; do_lc(g2, non_iso, u); expand_jobs(g2, next_active, iso, target, depth - 1, out, found); }
    { G64 g3 = g; do_pivot(g3, non_iso, u, v); expand_jobs(g3, next_active, iso, target, depth - 1, out, found); }
}

int main(int argc, char** argv) {
    if (argc < 3) { cerr << "Usage: cert_bouchet_mt <target_k> <graph6> [threads=3]\n"; return 1; }
    int target = stoi(argv[1]);
    string g6 = argv[2];
    int nthreads = (argc >= 4) ? stoi(argv[3]) : 3;
    G64 g; parse_graph6(g6, g);
    uint64_t all = (g.n == 64) ? ~0ULL : ((1ULL << g.n) - 1ULL);

    auto t0 = chrono::steady_clock::now();
    atomic<bool> found{false};
    vector<Job> jobs;
    expand_jobs(g, all, 0, target, 3, jobs, found); // 27 subtrees, ZERO symmetry assumptions!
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
                    bouchet_dfs(jobs[id].g, jobs[id].active, jobs[id].iso, target, found, local_nodes);
                }
                total_nodes.fetch_add(local_nodes);
            });
        }
        for (auto& th : ths) th.join();
    }
    auto t1 = chrono::steady_clock::now();
    double sec = chrono::duration<double>(t1 - t0).count();
    cout << "METHOD1_BOUCHET g6=" << g6 << " n=" << g.n << " target_k=" << target
         << " has_Ek=" << (found.load() ? 1 : 0) << " jobs=" << jobs.size()
         << " nodes=" << total_nodes.load() << " time=" << fixed << setprecision(2) << sec << "s\n" << flush;
    return 0;
}
