// orb: orbit-model search for A(26,6,11) codes invariant under a group G acting on coordinates
// 0 (fixed) and 1 + 5g + j for (g, j) in Z5 x Z5 (g = block, j = place in block).
//
// usage: orb GENS startcode outfile --seed S --iters I [--threads T] [--chunk C]
//   GENS  comma list of generators: T (g,j+1)  B (g+1,j)  L (g,j+g)  Q (g,j+g^2)  M2 (g,2j)  Rj (g,-j)  R (-g,j)
//         G2 (2g,j).  G = closure.
//   Vertices = G-orbits of weight-11 words of full size |G| whose words are pairwise at distance >= 6; two vertices
//   are adjacent when some cross pair is at distance < 6 (tested from one representative against the other orbit).
//   Incumbent = the full orbits contained in startcode. Each thread runs the cwlib iterated local search for maximum
//   independent set from the incumbent with its own seed, in chunks of C perturbations; outfile is rewritten
//   (all words of the selected orbits plus a greedy choice of compatible short orbits) whenever a thread beats the
//   best size seen. stdout: orbit statistics, "IMPROVE orbits k words m", periodic "thread t chunk c best b".
#include "cwlib.hpp"
#include <thread>
#include <mutex>
#include <atomic>
#include <array>
#include <map>

static int PT(int g, int j) { return 1 + 5 * g + j; }
typedef array<uint8_t, 26> Perm;
struct Elem { Perm p; u64 tab[4][128]; };
static vector<Elem> GRP;
static inline u64 app(const Elem& e, u64 x) {
    return e.tab[0][x & 127] | e.tab[1][(x >> 7) & 127] | e.tab[2][(x >> 14) & 127] | e.tab[3][(x >> 21) & 127];
}
static Perm mk(int kind) {
    Perm p; p[0] = 0;
    for (int g = 0; g < 5; g++) for (int j = 0; j < 5; j++) {
        int gg = g, jj = j;
        switch (kind) {
            case 0: jj = (j + 1) % 5; break;              // T
            case 1: gg = (g + 1) % 5; break;              // B
            case 2: jj = (j + g) % 5; break;              // L
            case 3: jj = (j + g * g) % 5; break;          // Q
            case 4: jj = (2 * j) % 5; break;              // M2
            case 5: jj = (5 - j) % 5; break;              // Rj
            case 6: gg = (5 - g) % 5; break;              // R
            case 7: gg = (2 * g) % 5; break;              // G2
        }
        p[PT(g, j)] = PT(gg, jj);
    }
    return p;
}
static void build_group(const string& spec) {
    const char* names[] = {"T", "B", "L", "Q", "M2", "Rj", "R", "G2"};
    vector<Perm> gens;
    size_t a = 0;
    while (a <= spec.size()) {
        size_t b = spec.find(',', a); if (b == string::npos) b = spec.size();
        string s = spec.substr(a, b - a);
        int k = -1; for (int i = 0; i < 8; i++) if (s == names[i]) k = i;
        if (k < 0) { fprintf(stderr, "bad generator %s\n", s.c_str()); exit(2); }
        gens.push_back(mk(k)); a = b + 1;
    }
    Perm e; for (int i = 0; i < 26; i++) e[i] = i;
    vector<Perm> G = {e}; size_t q = 0;
    while (q < G.size()) {
        Perm x = G[q++];
        for (auto& g : gens) {
            Perm y; for (int i = 0; i < 26; i++) y[i] = g[x[i]];
            if (find(G.begin(), G.end(), y) == G.end()) G.push_back(y);
        }
    }
    sort(G.begin(), G.end());
    for (auto& p : G) {
        Elem el; el.p = p;
        for (int c = 0; c < 4; c++) for (int v = 0; v < 128; v++) {
            u64 y = 0; for (int i = 0; i < 7; i++) if (v >> i & 1 && c * 7 + i < 26) y |= 1ULL << p[c * 7 + i];
            el.tab[c][v] = y;
        }
        GRP.push_back(el);
    }
}

static Cell C;
static vector<int> orbitOf;   // word rank -> orbit id
static vector<u64> rep;       // orbit id -> least word
static vector<int> osize; static vector<char> ovalid;
static vector<int> vtx;       // orbit id -> vertex index (full valid orbits) or -1
static vector<int> vorb;      // vertex -> orbit id

static vector<u64> orbit_words(u64 x) {
    vector<u64> v; v.reserve(GRP.size());
    for (auto& e : GRP) v.push_back(app(e, x));
    sort(v.begin(), v.end()); v.erase(unique(v.begin(), v.end()), v.end());
    return v;
}

static void enumerate_orbits() {
    u64 N = BIN[26][11];
    orbitOf.assign(N, -1);
    u64 x = (1ULL << 11) - 1;
    for (u64 k = 0; k < N; k++) {
        if (orbitOf[k] < 0) {
            int id = rep.size();
            vector<u64> ws = orbit_words(x);
            bool ok = true;
            for (u64 y : ws) { orbitOf[rank_word(y)] = id; if (y != x && pc(x & y) >= C.t) ok = false; }
            rep.push_back(x); osize.push_back(ws.size()); ovalid.push_back(ok);
        }
        if (k + 1 < N) { u64 lo = x & -x, r = x + lo; x = (((r ^ x) >> 2) / lo) | r; }
    }
}

static Graph build_orbit_graph(int threads) {
    int V = vorb.size();
    Graph g; g.V = V; g.off.assign(V + 1, 0);
    auto nbrs = [&](int v, vector<int>& out) {
        out.clear(); int me = vorb[v];
        for_ball(C, rep[me], [&](u64 y) {
            int o = orbitOf[rank_word(y)];
            if (o != me && vtx[o] >= 0) out.push_back(vtx[o]);
        });
        sort(out.begin(), out.end()); out.erase(unique(out.begin(), out.end()), out.end());
    };
    auto pass = [&](bool fill) {
        vector<thread> th;
        for (int t = 0; t < threads; t++) th.emplace_back([&, t] {
            vector<int> L;
            for (int v = t; v < V; v += threads) {
                nbrs(v, L);
                if (!fill) g.off[v + 1] = L.size();
                else copy(L.begin(), L.end(), g.adj.begin() + g.off[v]);
            }
        });
        for (auto& x : th) x.join();
    };
    pass(false);
    for (int i = 0; i < V; i++) g.off[i + 1] += g.off[i];
    g.adj.resize(g.off[V]);
    pass(true);
    return g;
}

// all words of the chosen vertices, then short valid orbits added greedily (in orbit-id order) when compatible
static vector<u64> expand(const vector<int>& sol, size_t& nshortw) {
    vector<u64> code;
    for (int v : sol) for (u64 y : orbit_words(rep[vorb[v]])) code.push_back(y);
    Blocker blk; blk.init(C, code.size() * 2 + 64);
    for (u64 y : code) blk.add(y);
    nshortw = 0;
    for (size_t o = 0; o < rep.size(); o++) {
        if (!ovalid[o] || osize[o] == (int)GRP.size()) continue;
        vector<u64> ws = orbit_words(rep[o]);
        bool ok = true; for (u64 y : ws) if (!blk.free_(y)) { ok = false; break; }
        if (!ok) continue;
        for (u64 y : ws) { blk.add(y); code.push_back(y); }
        nshortw += ws.size();
    }
    sort(code.begin(), code.end());
    return code;
}

struct Run : ILS {
    Run(const Graph& G, mt19937_64& R) : ILS(G, R) {}
};

int main(int argc, char** argv) {
    init_binom();
    if (argc < 4) { fprintf(stderr, "usage: orb GENS startcode outfile --seed S --iters I [--threads T] [--chunk C]\n"); return 2; }
    u64 seed = 1; long long iters = 1000000, chunk = 20000; int threads = 1; string dump, expandf;
    for (int i = 4; i + 1 < argc; i += 2) {
        string a = argv[i];
        if (a == "--seed") seed = strtoull(argv[i + 1], 0, 10);
        else if (a == "--iters") iters = atoll(argv[i + 1]);
        else if (a == "--threads") threads = atoi(argv[i + 1]);
        else if (a == "--chunk") chunk = atoll(argv[i + 1]);
        else if (a == "--dump") dump = argv[i + 1];
        else if (a == "--expand") expandf = argv[i + 1];
        else { fprintf(stderr, "bad option %s\n", a.c_str()); return 2; }
    }
    C = make_cell(26, 6, 11);
    build_group(argv[1]);
    int Gs = GRP.size();
    printf("group %s order %d\n", argv[1], Gs); fflush(stdout);
    enumerate_orbits();
    map<int, long> bySize, validBySize;
    for (size_t o = 0; o < rep.size(); o++) { bySize[osize[o]]++; if (ovalid[o]) validBySize[osize[o]]++; }
    printf("orbits %zu\n", rep.size());
    for (auto& kv : bySize) printf("  size %d: %ld orbits, %ld self-compatible\n", kv.first, kv.second, validBySize[kv.first]);
    vtx.assign(rep.size(), -1);
    for (size_t o = 0; o < rep.size(); o++) if (ovalid[o] && osize[o] == Gs) { vtx[o] = vorb.size(); vorb.push_back(o); }
    vector<u64> start; string err;
    if (!read_code(argv[2], C, start, err)) { printf("INVALID start %s\n", err.c_str()); return 3; }
    sort(start.begin(), start.end());
    vector<int> inc;
    {
        vector<char> seen(rep.size(), 0);
        for (u64 x : start) {
            int o = orbitOf[rank_word(x)]; if (seen[o]) continue; seen[o] = 1;
            bool all = true; for (u64 y : orbit_words(rep[o])) if (!binary_search(start.begin(), start.end(), y)) { all = false; break; }
            if (all && vtx[o] >= 0) inc.push_back(vtx[o]);
        }
        sort(inc.begin(), inc.end());
    }
    printf("start code %zu words; full orbits inside it: %zu (%zu words)\n", start.size(), inc.size(), inc.size() * (size_t)Gs);
    fflush(stdout);
    if (!dump.empty()) {
        // set-packing model: one line per vertex: vertex, orbit size, incumbent flag, then the distinct canonical
        // 9-subsets (least image under G) of the representative's 9-subsets; two vertices conflict iff they share one
        FILE* f = fopen(dump.c_str(), "w");
        for (int v = 0; v < (int)vorb.size(); v++) {
            vector<u64> keys;
            for_subsets(rep[vorb[v]], C.t, [&](u64 s) {
                u64 m = ~0ULL; for (auto& e : GRP) m = min(m, app(e, s)); keys.push_back(m); return true; });
            sort(keys.begin(), keys.end()); keys.erase(unique(keys.begin(), keys.end()), keys.end());
            fprintf(f, "%d %d %d", v, Gs, (int)binary_search(inc.begin(), inc.end(), v));
            for (u64 k : keys) fprintf(f, " %llu", (unsigned long long)k);
            fprintf(f, "\n");
        }
        fclose(f);
        printf("dumped %zu vertices to %s\n", vorb.size(), dump.c_str());
        return 0;
    }
    if (!expandf.empty()) {
        // vertex ids (one per line, as in the dump) -> code file
        vector<int> sol; FILE* f = fopen(expandf.c_str(), "r"); int v;
        while (f && fscanf(f, "%d", &v) == 1) sol.push_back(v);
        if (f) fclose(f);
        size_t ns = 0; vector<u64> code = expand(sol, ns);
        write_code(argv[3], C, code, string("orb ") + argv[1] + " --expand | orbits " + to_string(sol.size()) + " M=" + to_string(code.size()));
        printf("expanded %zu orbits + %zu short-orbit words = %zu\n", sol.size(), ns, code.size());
        return 0;
    }
    Graph g = build_orbit_graph(threads);
    long long mn = 1LL << 40, mx = 0;
    for (int v = 0; v < g.V; v++) { mn = min<long long>(mn, g.deg(v)); mx = max<long long>(mx, g.deg(v)); }
    printf("graph V %d E %lld degree min %lld mean %.1f max %lld\n", g.V, (long long)g.adj.size() / 2, mn,
           g.V ? (double)g.adj.size() / g.V : 0.0, mx);
    fflush(stdout);
    // check incumbent independence
    for (int v : inc) for (int i = g.off[v]; i < g.off[v + 1]; i++)
        if (binary_search(inc.begin(), inc.end(), g.adj[i])) { printf("incumbent not independent\n"); return 4; }

    mutex mu; size_t best = inc.size();
    const char* out = argv[3];
    string hdr = string("orb ") + argv[1] + " <start> <out>";
    for (int i = 4; i < argc; i++) hdr += string(" ") + argv[i];
    auto report = [&](const vector<int>& sol, int t, long long c) {
        lock_guard<mutex> lk(mu);
        if (sol.size() <= best) return;
        best = sol.size();
        size_t ns = 0; vector<u64> code = expand(sol, ns);
        string h = hdr + " | thread " + to_string(t) + " chunk " + to_string(c) + " orbits " + to_string(sol.size()) +
                   " shortwords " + to_string(ns) + " M=" + to_string(code.size());
        write_code(out, C, code, h);
        printf("IMPROVE thread %d chunk %lld orbits %zu words %zu (short-orbit words %zu)\n", t, c, sol.size(), code.size(), ns);
        fflush(stdout);
    };
    {
        size_t ns = 0; vector<u64> code = expand(inc, ns);
        printf("incumbent invariant code: %zu full orbits + %zu short-orbit words = %zu\n", inc.size(), ns, code.size());
        string o2 = string(out) + ".incumbent";
        write_code(o2.c_str(), C, code, hdr + " | incumbent");
        fflush(stdout);
    }
    vector<thread> th;
    for (int t = 0; t < threads; t++) th.emplace_back([&, t] {
        mt19937_64 rng(seed * 1000003ULL + t);
        Run s(g, rng);
        // first chunk from the incumbent; later chunks continue from the walk's best (run() leaves it in place)
        vector<int> cur = inc;
        for (long long c = 0; c * chunk < iters; c++) {
            cur = s.run(cur, chunk);
            report(cur, t, c);
            { lock_guard<mutex> lk(mu); printf("thread %d chunk %lld size %zu best %zu\n", t, c, cur.size(), best); fflush(stdout); }
        }
    });
    for (auto& x : th) x.join();
    printf("RESULT group %s order %d incumbent %zu best orbits %zu\n", argv[1], Gs, inc.size(), best);
    return 0;
}
