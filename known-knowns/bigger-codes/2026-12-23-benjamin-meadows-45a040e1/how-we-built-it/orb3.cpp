// orb3: orbit-model search for binary constant-weight codes on n <= 32 coordinates (2w <= n), invariant under a
// group G of coordinate permutations. The orbit program orb2 of pull request #1545 of this repository, with explicit
// generators: GENS = @FILE reads one generator per line as n space-separated images (line "p0 p1 ... p(n-1)" maps
// coordinate i to p_i). Named generators (below) still work for n = 25 and 26.
// Memory: one int per weight-w word (4 C(n,w) bytes: 620 MB at n = 30, w = 15; 2.4 GB at n = 32, w = 16).
//
// usage: orb3 n d w GENS startcode outprefix --seed S --iters I [--threads T] [--chunk C] [--start smith|scratch|both]
//   Coordinates: n = 26: coordinate 0 is fixed and point (g, j) is coordinate 1 + 5g + j; n = 25: point (g, j) is
//   coordinate 5g + j (g = block 0..4, j = place 0..4); coordinate i = character i of a code line.
//   GENS  comma list of generators: T (g,j+1)  B (g+1,j)  L (g,j+g)  Q (g,j+g^2)  M2 (g,2j)  Rj (g,-j)  R (-g,j)
//         G2 (2g,j).  G = closure.
//   Vertices = G-orbits of weight-w words of full size |G| whose words are pairwise at distance >= d; two vertices
//   are adjacent when some cross pair is closer than d (tested from one representative against the other orbit).
//   The incumbent is the set of full orbits contained in startcode. Thread t starts from the incumbent (smith),
//   from the empty set (scratch), or with both: even t from the incumbent, odd t from scratch. Thread t runs the
//   cwlib iterated local search for maximum independent set with its own generator mt19937_64(S * 1000003 + t), in
//   chunks of C perturbations up to I in total.
// Output (all code files: '#' header without paths, then sorted 0/1 rows):
//   outprefix.incumbent.txt   the incumbent's invariant code
//   outprefix.t<t>.txt        thread t's best, rewritten whenever thread t beats its own best
//   outprefix.best.txt        written at the end: the largest thread result, the lowest t among equal sizes
// A code file holds all words of the chosen orbits plus short self-compatible orbits added greedily in orbit-id
// order when compatible. Every output is a function of the arguments, the start file and the thread count only:
// threads share no random state and the final choice does not depend on which thread finished first.
// stdout: orbit statistics, "IMPROVE thread t chunk c orbits k words m", "thread t chunk c size s best b",
// "THREAD t start smith|scratch best orbits k words m", "RESULT ...".
#include "cwlib64.hpp"
#include <thread>
#include <mutex>
#include <array>
#include <map>

static int NN = 26, OFF = 1;
static int PT(int g, int j) { return OFF + 5 * g + j; }
typedef array<uint8_t, 32> Perm;
struct Elem { Perm p; u64 tab[4][256]; };
static vector<Elem> GRP;
static inline u64 app(const Elem& e, u64 x) {
    return e.tab[0][x & 255] | e.tab[1][(x >> 8) & 255] | e.tab[2][(x >> 16) & 255] | e.tab[3][(x >> 24) & 255];
}
static Perm mk(int kind) {
    Perm p; for (int i = 0; i < 32; i++) p[i] = i;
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
    if (!spec.empty() && spec[0] == '@') {
        ifstream in(spec.substr(1)); string line;
        if (!in) { fprintf(stderr, "cannot read %s\n", spec.c_str() + 1); exit(2); }
        while (getline(in, line)) {
            if (line.empty() || line[0] == '#') continue;
            Perm p; for (int i = 0; i < 32; i++) p[i] = i;
            vector<int> img; size_t q = 0;
            while (q < line.size()) { while (q < line.size() && line[q] == ' ') q++; if (q >= line.size()) break; img.push_back(atoi(line.c_str() + q)); while (q < line.size() && line[q] != ' ') q++; }
            vector<int> chk = img; sort(chk.begin(), chk.end());
            if ((int)img.size() != NN) { fprintf(stderr, "generator length %zu != n\n", img.size()); exit(2); }
            for (int i = 0; i < NN; i++) if (chk[i] != i) { fprintf(stderr, "not a permutation\n"); exit(2); }
            for (int i = 0; i < NN; i++) p[i] = img[i];
            gens.push_back(p);
        }
        a = spec.size() + 1;
    } else if (NN != 25 && NN != 26) { fprintf(stderr, "named generators need n = 25 or 26; use @FILE\n"); exit(2); }
    while (a <= spec.size()) {
        size_t b = spec.find(',', a); if (b == string::npos) b = spec.size();
        string s = spec.substr(a, b - a);
        int k = -1; for (int i = 0; i < 8; i++) if (s == names[i]) k = i;
        if (k < 0) { fprintf(stderr, "bad generator %s\n", s.c_str()); exit(2); }
        gens.push_back(mk(k)); a = b + 1;
    }
    Perm e; for (int i = 0; i < 32; i++) e[i] = i;
    vector<Perm> G = {e}; size_t q = 0;
    while (q < G.size()) {
        Perm x = G[q++];
        for (auto& g : gens) {
            Perm y; for (int i = 0; i < 32; i++) y[i] = i < NN ? g[x[i]] : i;
            if (find(G.begin(), G.end(), y) == G.end()) G.push_back(y);
        }
    }
    sort(G.begin(), G.end());
    for (auto& p : G) {
        Elem el; el.p = p;
        for (int c = 0; c < 4; c++) for (int v = 0; v < 256; v++) {
            u64 y = 0; for (int i = 0; i < 8; i++) if (v >> i & 1 && c * 8 + i < NN) y |= 1ULL << p[c * 8 + i];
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
    u64 N = BIN[NN][C.w];
    orbitOf.assign(N, -1);
    u64 x = (1ULL << C.w) - 1;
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

int main(int argc, char** argv) {
    init_binom();
    if (argc < 7) {
        fprintf(stderr, "usage: orb3 n d w GENS startcode outprefix --seed S --iters I [--threads T] [--chunk C] "
                        "[--start smith|scratch|both]\n");
        return 2;
    }
    NN = atoi(argv[1]); int d = atoi(argv[2]), w = atoi(argv[3]);
    if (NN < 2 || NN > 32) { fprintf(stderr, "n must be at most 32\n"); return 2; }
    OFF = NN == 26 ? 1 : 0;
    u64 seed = 1; long long iters = 1000000, chunk = 20000; int threads = 1; string mode = "smith";
    for (int i = 7; i + 1 < argc; i += 2) {
        string a = argv[i];
        if (a == "--seed") seed = strtoull(argv[i + 1], 0, 10);
        else if (a == "--iters") iters = atoll(argv[i + 1]);
        else if (a == "--threads") threads = atoi(argv[i + 1]);
        else if (a == "--chunk") chunk = atoll(argv[i + 1]);
        else if (a == "--start") mode = argv[i + 1];
        else { fprintf(stderr, "bad option %s\n", a.c_str()); return 2; }
    }
    if ((argc - 7) % 2 || (mode != "smith" && mode != "scratch" && mode != "both")) { fprintf(stderr, "bad options\n"); return 2; }
    C = make_cell(NN, d, w);
    if (C.comp) { fprintf(stderr, "2w > n not supported\n"); return 2; }
    build_group(argv[4]);
    int Gs = GRP.size();
    printf("cell n %d d %d w %d group %s order %d\n", NN, d, w, argv[4], Gs); fflush(stdout);
    enumerate_orbits();
    map<int, long> bySize, validBySize;
    for (size_t o = 0; o < rep.size(); o++) { bySize[osize[o]]++; if (ovalid[o]) validBySize[osize[o]]++; }
    printf("orbits %zu\n", rep.size());
    for (auto& kv : bySize) printf("  size %d: %ld orbits, %ld self-compatible\n", kv.first, kv.second, validBySize[kv.first]);
    vtx.assign(rep.size(), -1);
    for (size_t o = 0; o < rep.size(); o++) if (ovalid[o] && osize[o] == Gs) { vtx[o] = vorb.size(); vorb.push_back(o); }
    vector<u64> start; string err;
    if (!read_code(argv[5], C, start, err)) { printf("INVALID start %s\n", err.c_str()); return 3; }
    if (!check_code(C, start, err)) { printf("INVALID start %s\n", err.c_str()); return 3; }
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
    Graph g = build_orbit_graph(threads);
    long long mn = 1LL << 40, mx = 0;
    for (int v = 0; v < g.V; v++) { mn = min<long long>(mn, g.deg(v)); mx = max<long long>(mx, g.deg(v)); }
    printf("graph V %d E %lld degree min %lld mean %.1f max %lld\n", g.V, (long long)g.adj.size() / 2, g.V ? mn : 0,
           g.V ? (double)g.adj.size() / g.V : 0.0, mx);
    fflush(stdout);
    for (int v : inc) for (long long i = g.off[v]; i < g.off[v + 1]; i++)
        if (binary_search(inc.begin(), inc.end(), g.adj[i])) { printf("incumbent not independent\n"); return 4; }

    string pre = argv[6];
    string hdr = string("orb3 ") + argv[1] + " " + argv[2] + " " + argv[3] + " " + argv[4] + " <start> <out>";
    for (int i = 7; i < argc; i++) hdr += string(" ") + argv[i];
    {
        size_t ns = 0; vector<u64> code = expand(inc, ns);
        printf("incumbent invariant code: %zu full orbits + %zu short-orbit words = %zu\n", inc.size(), ns, code.size());
        write_code((pre + ".incumbent.txt").c_str(), C, code, hdr + " | incumbent orbits " + to_string(inc.size()) +
                   " M=" + to_string(code.size()));
        fflush(stdout);
    }
    mutex mu;
    vector<vector<int>> tbest(threads);
    vector<string> tmode(threads);
    vector<thread> th;
    for (int t = 0; t < threads; t++) {
        bool scratch = mode == "scratch" || (mode == "both" && t % 2 == 1);
        tmode[t] = scratch ? "scratch" : "smith";
    }
    for (int t = 0; t < threads; t++) th.emplace_back([&, t] {
        mt19937_64 rng(seed * 1000003ULL + t);
        ILS s(g, rng);
        vector<int> cur; if (tmode[t] == "smith") cur = inc;
        size_t mybest = 0; bool first = true;
        string tf = pre + ".t" + to_string(t) + ".txt";
        for (long long c = 0; c * chunk < iters; c++) {
            cur = s.run(cur, chunk);
            if (first || cur.size() > mybest) {
                first = false; mybest = cur.size(); tbest[t] = cur;
                size_t ns = 0; vector<u64> code = expand(cur, ns);
                write_code(tf.c_str(), C, code, hdr + " | thread " + to_string(t) + " start " + tmode[t] + " chunk " +
                           to_string(c) + " orbits " + to_string(cur.size()) + " shortwords " + to_string(ns) +
                           " M=" + to_string(code.size()));
                lock_guard<mutex> lk(mu);
                printf("IMPROVE thread %d chunk %lld orbits %zu words %zu (short-orbit words %zu)\n", t, c, cur.size(), code.size(), ns);
                fflush(stdout);
            }
            lock_guard<mutex> lk(mu);
            printf("thread %d chunk %lld size %zu best %zu\n", t, c, cur.size(), mybest); fflush(stdout);
        }
    });
    for (auto& x : th) x.join();
    int bt = 0;
    for (int t = 0; t < threads; t++) {
        size_t ns = 0; vector<u64> code = expand(tbest[t], ns);
        printf("THREAD %d start %s best orbits %zu words %zu\n", t, tmode[t].c_str(), tbest[t].size(), code.size());
        if (tbest[t].size() > tbest[bt].size()) bt = t;
    }
    size_t ns = 0; vector<u64> code = expand(tbest[bt], ns);
    if (!check_code(C, code, err)) { printf("BUG best code invalid: %s\n", err.c_str()); return 5; }
    write_code((pre + ".best.txt").c_str(), C, code, hdr + " | best thread " + to_string(bt) + " start " + tmode[bt] +
               " orbits " + to_string(tbest[bt].size()) + " M=" + to_string(code.size()));
    printf("RESULT cell %d %d %d group %s order %d incumbent %zu best thread %d orbits %zu words %zu\n", NN, d, w, argv[4], Gs,
           inc.size(), bt, tbest[bt].size(), code.size());
    return 0;
}
