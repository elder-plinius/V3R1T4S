#include <algorithm>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <utility>
#include <vector>

using namespace std;

struct AdjItem {
    int v;
    int eid;
    bool operator<(const AdjItem& o) const { return v < o.v; }
};

int main(int argc, char** argv) {
    if (argc < 2) {
        cerr << "Usage: clique_cover <kprefix>\n";
        return 1;
    }
    string prefix = argv[1];
    string kg_path = prefix + ".kgraph";
    string clq_path = prefix + ".cliques";

    auto t0 = chrono::steady_clock::now();
    ifstream kg(kg_path, ios::binary);
    if (!kg) {
        cerr << "ERROR: cannot open " << kg_path << "\n";
        return 2;
    }
    int64_t kn = 0, fixed_w = 0;
    kg.read(reinterpret_cast<char*>(&kn), sizeof(kn));
    kg.read(reinterpret_cast<char*>(&fixed_w), sizeof(fixed_w));
    if (kn == 0) {
        ofstream co(clq_path, ios::binary);
        uint32_t z = 0;
        co.write(reinterpret_cast<const char*>(&z), sizeof(z));
        cout << "CLIQUES orig_e=0 num_cliques=0 ge3=0 pairs=0 max_c=0 secs=0\n";
        return 0;
    }

    vector<int64_t> cw(kn);
    vector<int32_t> k_off(kn + 1);
    kg.read(reinterpret_cast<char*>(cw.data()), kn * sizeof(int64_t));
    kg.read(reinterpret_cast<char*>(k_off.data()), (kn + 1) * sizeof(int32_t));
    int32_t ne = k_off[kn];
    vector<int32_t> k_edges(ne);
    if (ne > 0) kg.read(reinterpret_cast<char*>(k_edges.data()), ne * sizeof(int32_t));

    // Build sorted adjacency list with shared undirected edge IDs
    vector<vector<AdjItem>> adj(kn);
    for (int u = 0; u < kn; ++u) adj[u].reserve(k_off[u + 1] - k_off[u]);
    int M = 0;
    for (int u = 0; u < kn; ++u) {
        for (int e = k_off[u]; e < k_off[u + 1]; ++e) {
            int v = k_edges[e];
            if (u < v) {
                int eid = M++;
                adj[u].push_back({v, eid});
                adj[v].push_back({u, eid});
            }
        }
    }
    for (int u = 0; u < kn; ++u) sort(adj[u].begin(), adj[u].end());

    vector<int> order(kn);
    for (int i = 0; i < kn; ++i) order[i] = i;
    sort(order.begin(), order.end(), [&](int a, int b) {
        if (adj[a].size() != adj[b].size()) return adj[a].size() > adj[b].size();
        return a < b;
    });

    vector<uint8_t> covered(M, 0);
    vector<vector<int32_t>> cliques;
    cliques.reserve(M / 3 + 16);

    vector<int> cands;
    vector<int> next_cands;
    vector<int> uncov_mark(kn, 0);
    int um_timer = 1;

    for (int u : order) {
        for (const auto& it : adj[u]) {
            if (covered[it.eid]) continue;
            int v = it.v;
            vector<int32_t> clq = {u, v};

            // Mark uncovered neighbors of u or v slightly preferred, intersect sorted adj[u] & adj[v]
            int tm = ++um_timer;
            for (const auto& xu : adj[u]) if (!covered[xu.eid]) uncov_mark[xu.v] = tm;
            for (const auto& xv : adj[v]) if (!covered[xv.eid]) uncov_mark[xv.v] = tm;

            cands.clear();
            size_t iu = 0, iv = 0;
            const auto& au = adj[u];
            const auto& av = adj[v];
            while (iu < au.size() && iv < av.size()) {
                if (au[iu].v == av[iv].v) {
                    int w = au[iu].v;
                    if (!covered[au[iu].eid] || !covered[av[iv].eid]) {
                        cands.push_back(w);
                    }
                    ++iu; ++iv;
                } else if (au[iu].v < av[iv].v) {
                    ++iu;
                } else {
                    ++iv;
                }
            }

            while (!cands.empty() && clq.size() < 64) {
                // Pick w in cands that maximizes overlap with cands (bounded check for speed)
                int best_w = cands[0];
                if (cands.size() > 1) {
                    int best_sc = -1;
                    size_t lim = min<size_t>(cands.size(), 16);
                    for (size_t ci = 0; ci < lim; ++ci) {
                        int w = cands[ci];
                        int sc = (uncov_mark[w] == tm) ? 2 : 0;
                        // Count common in cands via two-pointer
                        const auto& aw = adj[w];
                        size_t a = 0, b = 0;
                        while (a < aw.size() && b < cands.size()) {
                            if (aw[a].v == cands[b]) { sc += 1; ++a; ++b; }
                            else if (aw[a].v < cands[b]) ++a;
                            else ++b;
                        }
                        if (sc > best_sc) { best_sc = sc; best_w = w; }
                    }
                }
                clq.push_back(best_w);
                next_cands.clear();
                const auto& aw = adj[best_w];
                size_t a = 0, b = 0;
                while (a < aw.size() && b < cands.size()) {
                    if (aw[a].v == cands[b]) {
                        next_cands.push_back(cands[b]);
                        ++a; ++b;
                    } else if (aw[a].v < cands[b]) {
                        ++a;
                    } else {
                        ++b;
                    }
                }
                cands.swap(next_cands);
            }

            // Mark all pairs in clq covered & assert edge existence
            for (size_t i = 0; i < clq.size(); ++i) {
                int ca = clq[i];
                for (size_t j = i + 1; j < clq.size(); ++j) {
                    int cb = clq[j];
                    AdjItem key{cb, 0};
                    auto iter = lower_bound(adj[ca].begin(), adj[ca].end(), key);
                    if (iter == adj[ca].end() || iter->v != cb) {
                        cerr << "ERROR: non-edge in emitted clique (" << ca << "," << cb << ")\n";
                        return 4;
                    }
                    covered[iter->eid] = 1;
                }
            }
            cliques.push_back(move(clq));
        }
    }

    for (int eid = 0; eid < M; ++eid) {
        if (!covered[eid]) {
            cerr << "ERROR: edge " << eid << " not covered!\n";
            return 5;
        }
    }

    uint32_t ge3 = 0, pairs = 0, max_c = 0;
    ofstream co(clq_path, ios::binary);
    uint32_t nc = (uint32_t)cliques.size();
    co.write(reinterpret_cast<const char*>(&nc), sizeof(nc));
    for (const auto& c : cliques) {
        uint32_t sz = (uint32_t)c.size();
        if (sz >= 3) ++ge3;
        else ++pairs;
        if (sz > max_c) max_c = sz;
        co.write(reinterpret_cast<const char*>(&sz), sizeof(sz));
        co.write(reinterpret_cast<const char*>(c.data()), sz * sizeof(int32_t));
    }

    double dt = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    cout << "CLIQUES orig_e=" << M << " num_cliques=" << nc << " ge3=" << ge3
         << " pairs=" << pairs << " max_c=" << max_c << " secs=" << dt << "\n";
    return 0;
}
