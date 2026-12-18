// cwlib.hpp: shared pieces of maxcheck and rr for binary constant-weight codes with n <= 64.
//
// A word is a u64 with bit i = coordinate i. Two weight-w words are at distance >= d (d even) exactly when they share
// at most w - d/2 ones, so "close" means sharing at least t = w - d/2 + 1 ones. Codes with 2w > n are complemented on
// input and back on output, so the search always works with w <= n/2. Every loop that feeds a decision iterates over
// sorted vectors, never over a hash container, so a run is a function of its inputs and the seed alone.
#pragma once
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <random>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;
using u64 = uint64_t;

static inline int pc(u64 x) { return __builtin_popcountll(x); }

struct Cell {
    int n = 0, d = 0, w = 0;  // w after complementing, d rounded up to even
    int w_in = 0;             // weight as given
    bool comp = false;
    int t = 0;                // close = share >= t ones
    u64 full = 0;
};

static u64 BIN[65][65];
static void init_binom() {
    for (int i = 0; i <= 64; i++) {
        BIN[i][0] = 1;
        for (int j = 1; j <= i; j++) BIN[i][j] = BIN[i - 1][j - 1] + (j < i ? BIN[i - 1][j] : 0);
    }
}
static inline double binom_d(int a, int b) { return (b < 0 || b > a) ? 0.0 : (double)BIN[a][b]; }

static Cell make_cell(int n, int d, int w) {
    Cell c;
    c.n = n; c.d = d + (d & 1); c.w_in = w;
    c.comp = 2 * w > n;
    c.w = c.comp ? n - w : w;
    c.t = c.w - c.d / 2 + 1;
    c.full = n == 64 ? ~0ULL : ((1ULL << n) - 1);
    return c;
}

// Colex rank of a weight-w word among all C(n,w) words, and its inverse.
static inline u64 rank_word(u64 x) {
    u64 r = 0; int i = 1;
    while (x) { int p = __builtin_ctzll(x); r += BIN[p][i++]; x &= x - 1; }
    return r;
}
static inline u64 unrank_word(u64 r, int n, int w) {
    u64 x = 0; int p = n - 1;
    for (int i = w; i >= 1; i--) {
        while (BIN[p][i] > r) p--;
        x |= 1ULL << p; r -= BIN[p][i]; p--;
    }
    return x;
}

// Number of weight-w words sharing at least t ones with a fixed weight-w word (the word itself included).
static double ball_size(const Cell& c) {
    double s = 0;
    for (int j = 0; j <= c.w - c.t; j++) s += binom_d(c.w, j) * binom_d(c.n - c.w, j);
    return s;
}

static inline bool next_comb(int* idx, int k, int N) {  // next k-subset of {0..N-1} in lex order
    int i = k - 1;
    while (i >= 0 && idx[i] == N - k + i) i--;
    if (i < 0) return false;
    idx[i]++;
    for (int j = i + 1; j < k; j++) idx[j] = idx[j - 1] + 1;
    return true;
}

// Calls f(y) for every weight-w word y sharing at least t ones with x (x itself first).
template <class F> static void for_ball(const Cell& c, u64 x, F f) {
    int ones[64], zeros[64], no = 0, nz = 0;
    for (int i = 0; i < c.n; i++) { if (x >> i & 1) ones[no++] = i; else zeros[nz++] = i; }
    f(x);
    int a[64], b[64];
    for (int j = 1; j <= c.w - c.t; j++) {
        if (j > no || j > nz) break;
        for (int i = 0; i < j; i++) a[i] = i;
        do {
            u64 drop = 0;
            for (int i = 0; i < j; i++) drop |= 1ULL << ones[a[i]];
            for (int i = 0; i < j; i++) b[i] = i;
            do {
                u64 add = 0;
                for (int i = 0; i < j; i++) add |= 1ULL << zeros[b[i]];
                f((x ^ drop) | add);
            } while (next_comb(b, j, nz));
        } while (next_comb(a, j, no));
    }
}

// Calls f(s) for every t-subset s of the ones of x; stops early when f returns false.
template <class F> static bool for_subsets(u64 x, int t, F f) {
    int ones[64], no = 0;
    while (x) { ones[no++] = __builtin_ctzll(x); x &= x - 1; }
    if (t > no || t <= 0) return true;
    int a[64];
    for (int i = 0; i < t; i++) a[i] = i;
    do {
        u64 s = 0;
        for (int i = 0; i < t; i++) s |= 1ULL << ones[a[i]];
        if (!f(s)) return false;
    } while (next_comb(a, t, no));
    return true;
}

static inline u64 mix64(u64 x) {
    x += 0x9e3779b97f4a7c15ULL;
    x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
    x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;
    return x ^ (x >> 31);
}

// Open-addressing multiset of nonzero u64 keys with counts; zero-count keys are purged on growth.
struct CountMap {
    vector<u64> key; vector<uint32_t> cnt; u64 mask = 0; size_t used = 0;
    void init(size_t want) {
        size_t cap = 16;
        while (cap < want * 2) cap <<= 1;
        key.assign(cap, 0); cnt.assign(cap, 0); mask = cap - 1; used = 0;
    }
    inline size_t find(u64 k) const {
        size_t h = mix64(k) & mask;
        while (key[h] && key[h] != k) h = (h + 1) & mask;
        return h;
    }
    inline uint32_t get(u64 k) const { size_t h = find(k); return key[h] ? cnt[h] : 0; }
    void grow() {
        vector<u64> ok = key; vector<uint32_t> oc = cnt;
        size_t live = 0;
        for (size_t i = 0; i < ok.size(); i++) live += ok[i] && oc[i];
        init(max(live * 2, (size_t)16));
        for (size_t i = 0; i < ok.size(); i++)
            if (ok[i] && oc[i]) { size_t h = find(ok[i]); key[h] = ok[i]; cnt[h] = oc[i]; used++; }
    }
    inline void inc(u64 k) {
        if ((used + 1) * 10 > key.size() * 7) grow();
        size_t h = find(k);
        if (!key[h]) { key[h] = k; cnt[h] = 0; used++; }
        cnt[h]++;
    }
    inline void dec(u64 k) { size_t h = find(k); if (key[h] && cnt[h]) cnt[h]--; }
};

// Answers "is x at distance >= d from every word of the current code?". Hash mode keeps the multiset of t-subsets
// of the code words; scan mode compares x with every code word.
struct Blocker {
    Cell c; bool hash = true;
    CountMap cm;
    vector<u64> words; unordered_map<u64, size_t> pos;
    void init(const Cell& cell, size_t M) {
        c = cell;
        double per = binom_d(c.w, c.t);
        hash = per * (double)max<size_t>(M, 1) <= 1.5e8 && per * 4 <= (double)max<size_t>(M, 64);
        if (hash) cm.init((size_t)(per * (double)max<size_t>(M, 1)) + 16);
    }
    void add(u64 x) {
        if (hash) { for_subsets(x, c.t, [&](u64 s) { cm.inc(s); return true; }); return; }
        pos[x] = words.size(); words.push_back(x);
    }
    void remove(u64 x) {
        if (hash) { for_subsets(x, c.t, [&](u64 s) { cm.dec(s); return true; }); return; }
        auto it = pos.find(x);
        if (it == pos.end()) return;
        size_t i = it->second; u64 last = words.back();
        words[i] = last; pos[last] = i; words.pop_back(); pos.erase(x);
    }
    bool free_(u64 x) const {
        if (hash) return for_subsets(x, c.t, [&](u64 s) { return cm.get(s) == 0; });
        for (u64 y : words) if (pc(x & y) >= c.t) return false;
        return true;
    }
};

// Reads a code: one word per line as n characters 0/1, character i = coordinate i; '#' starts a comment.
static bool read_code(const char* path, const Cell& c, vector<u64>& out, string& err) {
    ifstream f(path);
    if (!f) { err = string("cannot open ") + path; return false; }
    string line; long ln = 0;
    while (getline(f, line)) {
        ln++;
        size_t h = line.find('#');
        if (h != string::npos) line.resize(h);
        string s;
        for (char ch : line) if (ch != ' ' && ch != '\t' && ch != '\r') s += ch;
        if (s.empty()) continue;
        if ((int)s.size() != c.n) { err = "line " + to_string(ln) + ": length " + to_string(s.size()); return false; }
        u64 x = 0;
        for (int i = 0; i < c.n; i++) {
            if (s[i] == '1') x |= 1ULL << i;
            else if (s[i] != '0') { err = "line " + to_string(ln) + ": not 0/1"; return false; }
        }
        if (pc(x) != c.w_in) { err = "line " + to_string(ln) + ": weight " + to_string(pc(x)); return false; }
        out.push_back(c.comp ? (~x & c.full) : x);
    }
    return true;
}

// Checks the code (distinct words, all pairs far enough) by inserting it word by word into a blocker.
static bool check_code(const Cell& c, const vector<u64>& code, string& err) {
    Blocker b; b.init(c, code.size());
    vector<u64> s = code; sort(s.begin(), s.end());
    if (adjacent_find(s.begin(), s.end()) != s.end()) { err = "repeated word"; return false; }
    for (u64 x : code) {
        if (!b.free_(x)) { err = "two words closer than d"; return false; }
        b.add(x);
    }
    return true;
}

// Writes the sorted code, complemented back when needed, via path.tmp + rename.
static bool write_code(const char* path, const Cell& c, vector<u64> code, const string& header) {
    for (auto& x : code) if (c.comp) x = ~x & c.full;
    sort(code.begin(), code.end());
    string tmp = string(path) + ".tmp";
    FILE* f = fopen(tmp.c_str(), "w");
    if (!f) return false;
    fprintf(f, "# %s\n", header.c_str());
    string s(c.n, '0');
    for (u64 x : code) {
        for (int i = 0; i < c.n; i++) s[i] = (x >> i & 1) ? '1' : '0';
        fprintf(f, "%s\n", s.c_str());
    }
    fclose(f);
    return rename(tmp.c_str(), path) == 0;
}

// ---- conflict graph and maximum independent set ----

struct Graph {
    int V = 0;
    vector<int> off, adj;  // CSR, each list sorted
    int deg(int v) const { return off[v + 1] - off[v]; }
};

static Graph graph_from_edges(int V, vector<pair<int, int>>& e) {
    sort(e.begin(), e.end());
    e.erase(unique(e.begin(), e.end()), e.end());
    Graph g; g.V = V; g.off.assign(V + 1, 0);
    for (auto& p : e) { g.off[p.first + 1]++; g.off[p.second + 1]++; }
    for (int i = 0; i < V; i++) g.off[i + 1] += g.off[i];
    g.adj.resize(g.off[V]);
    vector<int> fill(g.off.begin(), g.off.end() - 1);
    for (auto& p : e) { g.adj[fill[p.first]++] = p.second; g.adj[fill[p.second]++] = p.first; }
    for (int v = 0; v < V; v++) sort(g.adj.begin() + g.off[v], g.adj.begin() + g.off[v + 1]);
    return g;
}

// Edges between words sharing >= t ones: by grouping equal t-subsets when that is cheaper, else all pairs.
static Graph build_graph(const Cell& c, const vector<u64>& K) {
    size_t V = K.size();
    double per = binom_d(c.w, c.t);
    vector<pair<int, int>> e;
    if (per * (double)V * 4 < (double)V * (double)V / 2 && per * (double)V <= 3e8) {
        vector<pair<u64, int>> ent;
        ent.reserve((size_t)(per * V));
        for (size_t i = 0; i < V; i++) for_subsets(K[i], c.t, [&](u64 s) { ent.push_back({s, (int)i}); return true; });
        sort(ent.begin(), ent.end());
        for (size_t a = 0; a < ent.size();) {
            size_t b = a;
            while (b < ent.size() && ent[b].first == ent[a].first) b++;
            for (size_t i = a; i < b; i++)
                for (size_t j = i + 1; j < b; j++) e.push_back({ent[i].second, ent[j].second});
            a = b;
        }
    } else {
        for (size_t i = 0; i < V; i++)
            for (size_t j = i + 1; j < V; j++)
                if (pc(K[i] & K[j]) >= c.t) e.push_back({(int)i, (int)j});
    }
    return graph_from_edges((int)V, e);
}

// Exact maximum independent set for at most 64 vertices (branch on a vertex of largest degree, bound by size).
static void mis_exact_rec(const vector<u64>& nb, u64 P, int size, u64 cur, int& best, u64& bestset) {
    if (P == 0) { if (size > best) { best = size; bestset = cur; } return; }
    if (size + pc(P) <= best) return;
    int v = -1, vd = -1;
    for (u64 q = P; q; q &= q - 1) {
        int u = __builtin_ctzll(q), du = pc(nb[u] & P);
        if (du > vd) { vd = du; v = u; }
    }
    if (vd == 0) { int s = size + pc(P); if (s > best) { best = s; bestset = cur | P; } return; }
    mis_exact_rec(nb, P & ~nb[v] & ~(1ULL << v), size + 1, cur | 1ULL << v, best, bestset);
    mis_exact_rec(nb, P & ~(1ULL << v), size, cur, best, bestset);
}
static vector<int> mis_exact(const Graph& g) {
    vector<u64> nb(g.V, 0);
    for (int v = 0; v < g.V; v++) for (int i = g.off[v]; i < g.off[v + 1]; i++) nb[v] |= 1ULL << g.adj[i];
    int best = -1; u64 bs = 0;
    u64 all = g.V == 64 ? ~0ULL : ((1ULL << g.V) - 1);
    mis_exact_rec(nb, all, 0, 0, best, bs);
    vector<int> out;
    for (int v = 0; v < g.V; v++) if (bs >> v & 1) out.push_back(v);
    return out;
}

// Iterated local search for maximum independent set: (1,2)-swaps (remove one solution vertex, insert two of its
// neighbours whose only solution neighbour it was) as local search, forced insertion of an old non-solution vertex as
// perturbation, and an undo log back to the best solution when the walk falls below it.
struct ILS {
    const Graph& g; mt19937_64& rng;
    vector<char> inS; vector<int> tight, sol, solPos, fr, frPos;
    vector<long long> age; long long clk = 0;
    vector<int> stack_; vector<char> inStack; vector<int> oneT;
    vector<int> mark; int stamp = 0;
    vector<pair<int, char>> log_; bool logging = false;
    int pickmode = 0; int picktries = 4; vector<int> pickscore; vector<int> fillscore; int filltries = 1; long long forceN = 0, forceRem = 0, forceScore = 0;
    ILS(const Graph& G, mt19937_64& R) : g(G), rng(R) {
        int V = g.V;
        inS.assign(V, 0); tight.assign(V, 0); solPos.assign(V, -1); frPos.assign(V, -1);
        age.assign(V, 0); inStack.assign(V, 0); mark.assign(V, 0);
        for (int v = 0; v < V; v++) addFree(v);
    }
    inline void addFree(int v) { if (frPos[v] < 0) { frPos[v] = fr.size(); fr.push_back(v); } }
    inline void delFree(int v) {
        int p = frPos[v]; if (p < 0) return;
        int l = fr.back(); fr[p] = l; frPos[l] = p; fr.pop_back(); frPos[v] = -1;
    }
    void insert(int v) {
        inS[v] = 1; delFree(v); solPos[v] = sol.size(); sol.push_back(v); age[v] = ++clk;
        for (int i = g.off[v]; i < g.off[v + 1]; i++) { int u = g.adj[i]; if (tight[u]++ == 0) delFree(u); }
        if (logging) log_.push_back({v, 1});
    }
    void remove(int v) {
        inS[v] = 0; int p = solPos[v], l = sol.back(); sol[p] = l; solPos[l] = p; sol.pop_back(); solPos[v] = -1;
        age[v] = ++clk;
        for (int i = g.off[v]; i < g.off[v + 1]; i++) {
            int u = g.adj[i];
            if (--tight[u] == 0) addFree(u); else if (tight[u] == 1) oneT.push_back(u);
        }
        if (tight[v] == 0) addFree(v);
        if (logging) log_.push_back({v, 0});
    }
    void push(int v) { if (inS[v] && !inStack[v]) { inStack[v] = 1; stack_.push_back(v); } }
    void fillFree() {
        while (!fr.empty()) {
            int v;
            if (filltries <= 1 || fillscore.empty()) v = fr[rng() % fr.size()];
            else {
                v = fr[rng() % fr.size()]; long long ties = 1;
                for (int z = 1; z < filltries && !fr.empty(); z++) {
                    int u = fr[rng() % fr.size()];
                    if (fillscore[u] > fillscore[v]) { v = u; ties = 1; }
                    else if (fillscore[u] == fillscore[v] && (rng() % ++ties) == 0) v = u;
                }
            }
            insert(v); push(v);
        }
    }
    void flushOneTight() {  // the solution neighbour of every vertex that just became 1-tight may now allow a swap
        for (int u : oneT) {
            if (inS[u] || tight[u] != 1) continue;
            for (int i = g.off[u]; i < g.off[u + 1]; i++) if (inS[g.adj[i]]) { push(g.adj[i]); break; }
        }
        oneT.clear();
    }
    bool trySwap(int x) {
        static thread_local vector<int> L; L.clear();
        for (int i = g.off[x]; i < g.off[x + 1]; i++) { int u = g.adj[i]; if (!inS[u] && tight[u] == 1) L.push_back(u); }
        if (L.size() < 2) return false;
        for (size_t a = 0; a + 1 < L.size(); a++) {
            int u = L[a]; ++stamp;
            for (int i = g.off[u]; i < g.off[u + 1]; i++) mark[g.adj[i]] = stamp;
            for (size_t b = a + 1; b < L.size(); b++) {
                int v = L[b];
                if (mark[v] == stamp) continue;
                remove(x); insert(u); insert(v); push(u); push(v);
                return true;
            }
        }
        return false;
    }
    void localSearch() {
        for (;;) {
            fillFree(); flushOneTight();
            if (stack_.empty()) return;
            int x = stack_.back(); stack_.pop_back(); inStack[x] = 0;
            if (inS[x]) trySwap(x);
        }
    }
    void forceInsert(int v) {
        int removed = 0;
        for (int i = g.off[v]; i < g.off[v + 1]; i++) if (inS[g.adj[i]]) { remove(g.adj[i]); removed++; }
        forceN++; forceRem += removed; if(!pickscore.empty()) forceScore += pickscore[v];
        insert(v); push(v);
    }
    int pickOld() {  // sample random non-solution vertices; mode 0 oldest, 1 least tight, 2 most tight, 3 high score, 4 low score
        int best = -1;
        int want = max(1, picktries);
        for (int k = 0, tries = 0; k < want && tries < 16 * want; tries++) {
            int v = rng() % g.V;
            if (inS[v]) continue;
            k++;
            if (best < 0) { best = v; continue; }
            if (pickmode == 1) {
                if (tight[v] < tight[best] || (tight[v] == tight[best] && age[v] < age[best])) best = v;
            } else if (pickmode == 2) {
                if (tight[v] > tight[best] || (tight[v] == tight[best] && age[v] < age[best])) best = v;
            } else if (pickmode == 3 && !pickscore.empty()) {
                if (pickscore[v] > pickscore[best] || (pickscore[v] == pickscore[best] && age[v] < age[best])) best = v;
            } else if (pickmode == 4 && !pickscore.empty()) {
                if (pickscore[v] < pickscore[best] || (pickscore[v] == pickscore[best] && age[v] < age[best])) best = v;
            } else if (age[v] < age[best]) best = v;
        }
        return best;
    }
    void undo() {
        logging = false;
        for (size_t i = log_.size(); i-- > 0;) {
            if (log_[i].second) remove(log_[i].first); else insert(log_[i].first);
        }
        log_.clear(); oneT.clear();
        for (int v : stack_) inStack[v] = 0;
        stack_.clear();
        logging = true;
    }
    // Starts from `start` (must be independent), runs `iters` perturbations, returns the best solution found.
    vector<int> run(const vector<int>& start, long long iters) {
        for (int v : start) if (!inS[v]) insert(v);
        for (int v : start) push(v);
        localSearch();
        logging = true; log_.clear();
        size_t best = sol.size();
        for (long long it = 0; it < iters && (int)sol.size() < g.V; it++) {
            int k = (rng() % 16 == 0) ? 2 + (int)(rng() % 3) : 1;
            for (int j = 0; j < k; j++) { int v = pickOld(); if (v >= 0) forceInsert(v); }
            localSearch();
            if (sol.size() >= best) { best = sol.size(); log_.clear(); continue; }
            size_t gap = best - sol.size();
            if (gap >= 2 || rng() % 2 == 0 || log_.size() > 200000) undo();
        }
        if (sol.size() < best) undo();
        logging = false;
        vector<int> out = sol; sort(out.begin(), out.end());
        return out;
    }
};

static vector<int> max_independent(const Graph& g, const vector<int>& start, mt19937_64& rng, long long iters) {
    if (g.V == 0) return {};
    if (g.V <= 64) return mis_exact(g);
    ILS s(g, rng);
    return s.run(start, iters);
}

static string arg_str(int argc, char** argv) {
    string s;
    for (int i = 0; i < argc; i++) { if (i) s += ' '; s += argv[i]; }
    return s;
}
