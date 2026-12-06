// spanswap: grow a binary constant-weight code by "remove k words, add k+1" swaps inside the GF(2) span of the code.
//
// usage: spanswap n d w codefile outfile [options]
//   codefile: one word per line, n characters 0/1 ('#' lines ignored); must be a valid (n,d,w) code.
//   outfile:  written (via outfile.tmp + rename) whenever the code grows past its starting size; holds the largest
//             code found, one 0/1 word per line, with a '#' header line.
// options:
//   --cap B        largest candidate space to enumerate, 2^B words (default 26)
//   --kmax K       largest number of words removed in one swap (default 4)
//   --time S       CPU-second budget (default 60)
//   --seed X       random seed (default 1)
//   --ext R        extension rounds after the plain span is exhausted: each adds random extra vectors of few
//                  conflicts to the basis, up to dimension B (default 3)
//   --plateau P    after an exhausted search, up to P "remove k, add k" moves (tabu on re-adding removed words)
//                  before giving up on the current candidate space (default 0)
//   --evals E      cap on removal sets evaluated per search pass (default 2000000)
//
// Candidate space: the weight-w words of span(C). When dim span(C) <= B they are enumerated by a Gray code over the
// basis. Otherwise, when C(n,w) <= 2^B, every weight-w word is enumerated and kept if it lies in the span. Otherwise
// (or when either space times the code size passes 3e10 distance tests) the candidates are the weight-w words at
// distance 2 from some code word (and at distance 4 when that set fits).
//
// For a candidate x outside the code, conf(x) is the set of code words closer than d to x. A swap removes a set S of
// code words (|S| <= K) and adds an independent set I (pairwise distance >= d) of candidates with conf(x) a subset of
// S for every x in I, |I| = |S| + 1. Removal sets are grown breadth first: level 1 is every code word that appears in
// some conf(x) with |conf(x)| <= K, level j+1 is S united with one conf(y) that meets S. Free candidates (empty conf)
// are added first. After every swap the search restarts from free candidates; it stops when a whole pass finds no
// swap (or the budget runs out).
//
// stdout: progress lines and a last line "RESULT start M0 best M dim k cand X cpu T".
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <ctime>
#include <fstream>
#include <iostream>
#include <random>
#include <set>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;
using u64 = unsigned long long;

static int n, d, w, CAPB = 26, KMAX = 4, EXT = 3, PLATEAU = 0;
static double TLIM = 60;
static long long EVALS = 2000000;
static u64 SEED = 1;
static mt19937_64 rng;
static const int CNTCAP = 12;  // conflict counts are exact below this, ">= CNTCAP" at it

static inline int pc(u64 x) { return __builtin_popcountll(x); }
static inline bool close_(u64 a, u64 b) { return pc(a ^ b) < d; }
static double cpu() {
    timespec t;
    clock_gettime(CLOCK_PROCESS_CPUTIME_ID, &t);
    return t.tv_sec + 1e-9 * t.tv_nsec;
}
static bool out_of_time() { return cpu() > TLIM; }

struct Conf {
    uint8_t k = 0;
    int id[8];
};

// state: every word the search knows (code words and candidates) is an index into X
static vector<u64> X;
static vector<char> inCode;
static vector<uint8_t> cnt;
static vector<int> tabuUntil;
static unordered_map<int, Conf> low;  // candidates with cnt <= KMAX, with their conflict lists
static vector<int> codeIds;
static int iterNo = 0;

static string bits(u64 x) {
    string s(n, '0');
    for (int j = 0; j < n; j++)
        if (x >> j & 1) s[j] = '1';
    return s;
}

static void rebuild_code_ids() {
    codeIds.clear();
    for (size_t i = 0; i < X.size(); i++)
        if (inCode[i]) codeIds.push_back((int)i);
}

static int count_conf(u64 x, int cap) {
    int c = 0;
    for (int id : codeIds)
        if (close_(x, X[id]) && ++c >= cap) return c;
    return c;
}

static Conf list_conf(u64 x) {
    Conf c;
    for (int id : codeIds)
        if (close_(x, X[id])) {
            c.id[c.k++] = id;
            if (c.k > KMAX) break;
        }
    return c;
}

static void full_conflicts() {
    rebuild_code_ids();
    cnt.assign(X.size(), 0);
    low.clear();
#pragma omp parallel for schedule(dynamic, 4096)
    for (long long i = 0; i < (long long)X.size(); i++)
        if (!inCode[i]) cnt[i] = (uint8_t)count_conf(X[i], CNTCAP);
    for (size_t i = 0; i < X.size(); i++)
        if (!inCode[i] && cnt[i] <= KMAX) low[(int)i] = list_conf(X[i]);
}

// apply: remove R from the code, add A; keeps cnt and low exact
static void apply_swap(const vector<int> &R, const vector<int> &A) {
    for (int r : R) inCode[r] = 0, tabuUntil[r] = iterNo + 50;
    for (int a : A) inCode[a] = 1, low.erase(a);
    rebuild_code_ids();
    vector<u64> RX, AX;
    for (int r : R) RX.push_back(X[r]);
    for (int a : A) AX.push_back(X[a]);
    vector<int> touched;
#pragma omp parallel
    {
        vector<int> mine;
#pragma omp for schedule(static) nowait
        for (long long i = 0; i < (long long)X.size(); i++) {
            if (inCode[i]) continue;
            u64 x = X[i];
            bool t = false;
            for (u64 y : RX) t |= close_(x, y);
            for (u64 y : AX) t |= close_(x, y);
            if (t) mine.push_back((int)i);
        }
#pragma omp critical
        touched.insert(touched.end(), mine.begin(), mine.end());
    }
    for (int r : R) touched.push_back(r);
    sort(touched.begin(), touched.end());
    touched.erase(unique(touched.begin(), touched.end()), touched.end());
    for (int i : touched) {
        cnt[i] = (uint8_t)count_conf(X[i], CNTCAP);
        if (cnt[i] <= KMAX) low[i] = list_conf(X[i]);
        else low.erase(i);
    }
}

static int code_size() { return (int)codeIds.size(); }

// ---- independent set of size t in a small pool (candidates pairwise at distance >= d) ----
// Each call to find_is from one_pass gets ISNODES search nodes; a pool that needs more is treated as having none.
static const long long ISNODES = 200000;
static long long isLeft;
static bool find_is(const vector<int> &pool, int t, vector<int> &chosen, size_t from, vector<int> &out) {
    if ((int)chosen.size() == t) { out = chosen; return true; }
    if (--isLeft < 0) return false;
    if ((int)(chosen.size() + pool.size() - from) < t) return false;
    for (size_t i = from; i < pool.size(); i++) {
        if ((int)(chosen.size() + pool.size() - i) < t) return false;
        u64 x = X[pool[i]];
        bool ok = true;
        for (int c : chosen)
            if (close_(x, X[c])) { ok = false; break; }
        if (!ok) continue;
        chosen.push_back(pool[i]);
        if (find_is(pool, t, chosen, i + 1, out)) return true;
        chosen.pop_back();
    }
    return false;
}

static vector<vector<int>> idx;  // code id -> low candidates whose conflict list contains it

static void build_index() {
    idx.assign(X.size(), {});
    for (auto &kv : low) {
        if (tabuUntil[kv.first] > iterNo) continue;
        for (int j = 0; j < kv.second.k; j++) idx[kv.second.id[j]].push_back(kv.first);
    }
}

static bool subset_of(const Conf &c, const vector<int> &S) {
    for (int j = 0; j < c.k; j++)
        if (!binary_search(S.begin(), S.end(), c.id[j])) return false;
    return true;
}

struct VecHash {
    size_t operator()(const vector<int> &v) const {
        size_t h = 1469598103934665603ULL;
        for (int x : v) h = (h ^ (size_t)x) * 1099511628211ULL;
        return h;
    }
};

// one pass: free candidates first, then removal sets level by level. Returns true when a swap (or, if allowPlateau,
// a plateau move) was applied.
static bool one_pass(bool allowPlateau, long long &evals) {
    // free candidates
    vector<int> fr;
    for (auto &kv : low)
        if (kv.second.k == 0 && tabuUntil[kv.first] <= iterNo) fr.push_back(kv.first);
    if (!fr.empty()) {
        shuffle(fr.begin(), fr.end(), rng);
        vector<int> A;
        for (int x : fr) {
            bool ok = true;
            for (int a : A)
                if (close_(X[x], X[a])) { ok = false; break; }
            if (ok) A.push_back(x);
        }
        apply_swap({}, A);
        return true;
    }
    build_index();
    vector<int> roots;
    for (int c : codeIds)
        if (!idx[c].empty()) roots.push_back(c);
    shuffle(roots.begin(), roots.end(), rng);
    vector<vector<int>> level;
    unordered_set<vector<int>, VecHash> seen;
    for (int c : roots) level.push_back({c}), seen.insert({c});
    vector<pair<vector<int>, vector<int>>> plateau;
    for (int k = 1; k <= KMAX && !level.empty(); k++) {
        vector<vector<int>> next;
        for (auto &S : level) {
            if (++evals > EVALS || (evals % 16 == 0 && out_of_time())) break;
            if (allowPlateau && plateau.size() >= 64) break;
            // pool: candidates whose conflicts all lie in S
            vector<int> pool;
            for (int c : S)
                for (int y : idx[c])
                    if (subset_of(low[y], S)) pool.push_back(y);
            sort(pool.begin(), pool.end());
            pool.erase(unique(pool.begin(), pool.end()), pool.end());
            vector<int> ch, I;
            isLeft = ISNODES;
            if ((int)pool.size() >= (int)S.size() + 1 && find_is(pool, (int)S.size() + 1, ch, 0, I)) {
                apply_swap(S, I);
                return true;
            }
            if (allowPlateau && plateau.size() < 64 && (int)pool.size() >= (int)S.size()) {
                ch.clear();
                isLeft = ISNODES;
                if (find_is(pool, (int)S.size(), ch, 0, I)) plateau.push_back({S, I});
            }
            if (k == KMAX) continue;
            // expansions: S united with the conflict list of a candidate that meets S
            for (int c : S)
                for (int y : idx[c]) {
                    const Conf &cf = low[y];
                    vector<int> T = S;
                    for (int j = 0; j < cf.k; j++) T.push_back(cf.id[j]);
                    sort(T.begin(), T.end());
                    T.erase(unique(T.begin(), T.end()), T.end());
                    if ((int)T.size() <= (int)S.size() || (int)T.size() > KMAX) continue;
                    if (seen.insert(T).second) next.push_back(T);
                }
        }
        if (evals > EVALS || (allowPlateau && plateau.size() >= 64)) break;
        level.swap(next);
    }
    if (allowPlateau && !plateau.empty()) {
        auto &p = plateau[rng() % plateau.size()];
        apply_swap(p.first, p.second);
        return true;
    }
    return false;
}

// ---- candidate spaces ----
static vector<u64> basis_of(const vector<u64> &vs, vector<u64> *ech = nullptr) {
    vector<u64> b;  // reduced so that each vector has a distinct leading bit
    for (u64 v : vs) {
        for (u64 x : b) v = min(v, v ^ x);
        if (v) {
            for (u64 &x : b) x = min(x, x ^ v);
            b.push_back(v);
        }
    }
    if (ech) *ech = b;
    return b;
}
static bool in_span(u64 v, const vector<u64> &b) {
    for (u64 x : b) v = min(v, v ^ x);
    return v == 0;
}
static double binom(int a, int b) {
    double r = 1;
    for (int i = 1; i <= b; i++) r = r * (a - b + i) / i;
    return r;
}

static vector<u64> enumerate_span(const vector<u64> &b) {
    vector<u64> out;
    u64 v = 0;
    u64 N = 1ULL << b.size();
    for (u64 i = 1; i < N; i++) {
        v ^= b[__builtin_ctzll(i)];
        if (pc(v) == w) out.push_back(v);
    }
    return out;
}

static vector<u64> enumerate_weight_in_span(const vector<u64> &b) {
    vector<u64> out;
    bool full = (int)b.size() == n;
    u64 v = (w == 0) ? 0 : ((1ULL << w) - 1);
    u64 lim = (n == 64) ? ~0ULL : (1ULL << n);
    while (v < lim && v != 0) {
        if (full || in_span(v, b)) out.push_back(v);
        u64 c = v & -v, r = v + c;
        if (r == 0) break;
        v = (((r ^ v) >> 2) / c) | r;
    }
    return out;
}

static vector<u64> near_shell(const vector<u64> &code) {
    vector<u64> out;
    double four = (double)code.size() * binom(w, 2) * binom(n - w, 2);
    bool use4 = four <= (double)(1ULL << CAPB) && four * code.size() <= 3e10;
    for (u64 c : code) {
        vector<int> one, zero;
        for (int j = 0; j < n; j++) (c >> j & 1 ? one : zero).push_back(j);
        for (int a : one)
            for (int z : zero) out.push_back(c ^ (1ULL << a) ^ (1ULL << z));
        if (use4)
            for (size_t a1 = 0; a1 < one.size(); a1++)
                for (size_t a2 = a1 + 1; a2 < one.size(); a2++)
                    for (size_t z1 = 0; z1 < zero.size(); z1++)
                        for (size_t z2 = z1 + 1; z2 < zero.size(); z2++)
                            out.push_back(c ^ (1ULL << one[a1]) ^ (1ULL << one[a2]) ^ (1ULL << zero[z1]) ^
                                          (1ULL << zero[z2]));
    }
    return out;
}

static void load_space(vector<u64> cand, const vector<u64> &code) {
    for (u64 c : code) cand.push_back(c);
    sort(cand.begin(), cand.end());
    cand.erase(unique(cand.begin(), cand.end()), cand.end());
    X.swap(cand);
    inCode.assign(X.size(), 0);
    tabuUntil.assign(X.size(), 0);
    for (u64 c : code) inCode[lower_bound(X.begin(), X.end(), c) - X.begin()] = 1;
    full_conflicts();
}

static vector<u64> current_code() {
    vector<u64> v;
    for (int id : codeIds) v.push_back(X[id]);
    return v;
}

static bool valid(const vector<u64> &c) {
    for (u64 x : c)
        if (pc(x) != w) return false;
    for (size_t i = 0; i < c.size(); i++)
        for (size_t j = i + 1; j < c.size(); j++)
            if (pc(c[i] ^ c[j]) < d) return false;
    return true;
}

static string outfile;
static int M0, bestM;
static void save_if_better(const string &how) {
    int M = code_size();
    if (M <= bestM) return;
    vector<u64> c = current_code();
    if (!valid(c)) {
        printf("INTERNAL ERROR: code of size %d failed the self check\n", M);
        exit(3);
    }
    bestM = M;
    string tmp = outfile + ".tmp";
    FILE *f = fopen(tmp.c_str(), "w");
    fprintf(f, "# A(%d,%d,%d) >= %d: grown from %d words by spanswap (%s)\n", n, d, w, M, M0, how.c_str());
    for (u64 x : c) fprintf(f, "%s\n", bits(x).c_str());
    fclose(f);
    rename(tmp.c_str(), outfile.c_str());
    printf("BEST %d cpu %.1f (%s)\n", M, cpu(), how.c_str());
    fflush(stdout);
}

static void search(const string &how) {
    long long evals = 0;
    int plateauLeft = PLATEAU;
    while (!out_of_time()) {
        iterNo++;
        evals = 0;
        if (one_pass(false, evals)) {
            save_if_better(how);
            continue;
        }
        if (out_of_time() || plateauLeft <= 0) break;
        evals = 0;
        if (!one_pass(true, evals)) break;
        plateauLeft--;
        save_if_better(how);
    }
}

int main(int argc, char **argv) {
    if (argc < 6) {
        fprintf(stderr, "usage: spanswap n d w codefile outfile [--cap B] [--kmax K] [--time S] [--seed X] [--ext R] "
                        "[--plateau P] [--evals E]\n");
        return 2;
    }
    n = atoi(argv[1]), d = atoi(argv[2]), w = atoi(argv[3]);
    string codefile = argv[4];
    outfile = argv[5];
    for (int i = 6; i + 1 < argc; i += 2) {
        string o = argv[i];
        if (o == "--cap") CAPB = atoi(argv[i + 1]);
        else if (o == "--kmax") KMAX = min(7, atoi(argv[i + 1]));
        else if (o == "--time") TLIM = atof(argv[i + 1]);
        else if (o == "--seed") SEED = strtoull(argv[i + 1], 0, 10);
        else if (o == "--ext") EXT = atoi(argv[i + 1]);
        else if (o == "--plateau") PLATEAU = atoi(argv[i + 1]);
        else if (o == "--evals") EVALS = atoll(argv[i + 1]);
        else { fprintf(stderr, "unknown option %s\n", o.c_str()); return 2; }
    }
    if (n < 2 || n > 64 || w < 1 || w >= n || d < 2) { fprintf(stderr, "bad n d w\n"); return 2; }
    rng.seed(SEED);
    vector<u64> code;
    ifstream in(codefile);
    if (!in) { fprintf(stderr, "cannot read %s\n", codefile.c_str()); return 2; }
    string line;
    while (getline(in, line)) {
        if (line.empty() || line[0] == '#') continue;
        while (!line.empty() && (line.back() == '\r' || line.back() == ' ')) line.pop_back();
        if ((int)line.size() != n) { fprintf(stderr, "word of length %zu\n", line.size()); return 2; }
        u64 x = 0;
        for (int j = 0; j < n; j++)
            if (line[j] == '1') x |= 1ULL << j;
        code.push_back(x);
    }
    sort(code.begin(), code.end());
    code.erase(unique(code.begin(), code.end()), code.end());
    if (code.size() < 2) { fprintf(stderr, "fewer than 2 words in %s\n", codefile.c_str()); return 2; }
    if (code.size() <= 20000 && !valid(code)) { fprintf(stderr, "input is not a valid code\n"); return 2; }
    M0 = bestM = (int)code.size();
    vector<u64> b = basis_of(code);
    int k = (int)b.size();
    double cnw = binom(n, w);
    string mode;
    vector<u64> cand;
    // conflict lists cost about (candidates x code size) distance tests; above WORK_MAX the distance-2/4 shell is used
    const double WORK_MAX = 3e10;
    if (k <= CAPB && (double)(1ULL << k) * M0 / 2 <= WORK_MAX) cand = enumerate_span(b), mode = "span";
    else if (cnw <= (double)(1ULL << CAPB) && cnw * M0 <= WORK_MAX)
        cand = enumerate_weight_in_span(b), mode = (k == n ? "all" : "weight-in-span");
    else cand = near_shell(code), mode = "near";
    printf("START M %d dim %d mode %s candidates %zu\n", M0, k, mode.c_str(), cand.size());
    fflush(stdout);
    load_space(cand, code);
    printf("SPACE words %zu low %zu cpu %.1f\n", X.size(), low.size(), cpu());
    search(mode);
    // extensions: add random extra vectors with few conflicts until the space is 2^CAPB
    for (int r = 0; r < EXT && k < CAPB && mode == "span" && !out_of_time(); r++) {
        vector<u64> cur = current_code();
        vector<u64> bb = basis_of(cur);
        int extra = CAPB - (int)bb.size();
        if (extra <= 0) break;
        vector<pair<int, u64>> pick;
        uniform_int_distribution<int> pos(0, n - 1);
        for (int s = 0; s < 200000 && !out_of_time(); s++) {
            u64 v = 0;
            while (pc(v) < w) v |= 1ULL << pos(rng);
            if (in_span(v, bb)) continue;
            pick.push_back({count_conf(v, CNTCAP), v});
        }
        sort(pick.begin(), pick.end());  // fewest conflicts first
        vector<u64> ebasis = bb;
        int added = 0;
        for (auto &p : pick) {
            if (added >= extra) break;
            if (in_span(p.second, ebasis)) continue;
            ebasis.push_back(p.second);
            ebasis = basis_of(ebasis);
            added++;
        }
        if (!added) break;
        string how = "span+" + to_string(added) + " ext round " + to_string(r + 1);
        vector<u64> c2 = enumerate_span(ebasis);
        printf("EXT round %d dim %zu candidates %zu\n", r + 1, ebasis.size(), c2.size());
        fflush(stdout);
        load_space(c2, cur);
        search(how);
    }
    printf("RESULT start %d best %d dim %d cand %zu cpu %.1f\n", M0, bestM, k, X.size(), cpu());
    return bestM > M0 ? 0 : 1;
}
