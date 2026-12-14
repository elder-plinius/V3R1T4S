// Simulated annealing for token networks, v2: memoised ideal counting, seeding, logging.
// usage: sa2 n seed iters restarts T0 T1 p3 p4 outfile [seedfile]
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
typedef unsigned __int128 u128;

static u64 rs[2];
static inline u64 rng() {
    u64 s1 = rs[0], s0 = rs[1];
    rs[0] = s0; s1 ^= s1 << 23;
    rs[1] = s1 ^ s0 ^ (s1 >> 17) ^ (s0 >> 26);
    return rs[1] + s0;
}
static inline double urand() { return (rng() >> 11) * (1.0 / 9007199254740992.0); }
static inline int irand(int m) { return (int)(rng() % (u64)m); }

int n, L;
struct Op { int k; int w[6]; };
double p3 = 0.15, p4 = 0.03, pnop = 0.05;

Op randomOp() {
    Op o; double r = urand();
    if (r < pnop) { o.k = 0; return o; }
    r = urand();
    int k = 2;
    if (r < p4 && n >= 4) k = 4; else if (r < p4 + p3 && n >= 3) k = 3;
    o.k = k;
    for (int i = 0; i < k; i++) {
        while (true) {
            int x = irand(n); bool ok = true;
            for (int j = 0; j < i; j++) if (o.w[j] == x) ok = false;
            if (ok) { o.w[i] = x; break; }
        }
    }
    return o;
}

struct Decoded { int m; Op ops[130]; };

// ---------- memoised ideal counting ----------
static const int HB = 20;
static const u64 HSIZE = 1ULL << HB;
static u128* hkey; static u64* hval; static unsigned* hgen; static unsigned curgen = 0;
static u128 UP[130];

static inline int lowbit(u128 S) {
    u64 lo = (u64)S; return lo ? __builtin_ctzll(lo) : 64 + __builtin_ctzll((u64)(S >> 64));
}
static inline u64 hashm(u128 S) {
    u64 a = (u64)S, b = (u64)(S >> 64);
    u64 h = a * 0x9E3779B97F4A7C15ULL ^ (b + 0x7F4A7C15ULL) * 0xC2B2AE3D27D4EB4FULL;
    h ^= h >> 29; h *= 0xBF58476D1CE4E5B9ULL; h ^= h >> 32;
    return h & (HSIZE - 1);
}
static u64 cnt(u128 S) {
    if (S == 0) return 1;
    if ((S & (S - 1)) == 0) return 2;
    u64 h = hashm(S);
    while (hgen[h] == curgen) { if (hkey[h] == S) return hval[h]; h = (h + 1) & (HSIZE - 1); }
    int x = lowbit(S);
    u128 A = S & ~(((u128)1) << x);
    u128 B = S & ~UP[x];
    u64 r = (A == B) ? 2 * cnt(A) : cnt(A) + cnt(B);
    // re-probe (table may have changed)
    h = hashm(S);
    while (hgen[h] == curgen) h = (h + 1) & (HSIZE - 1);
    hgen[h] = curgen; hkey[h] = S; hval[h] = r;
    return r;
}

u64 evaluate(const vector<Op>& word, Decoded* dec = nullptr) {
    int tok[20]; unsigned vis[20]; int last[20];
    for (int i = 0; i < n; i++) { tok[i] = i; vis[i] = 1u << i; last[i] = -1; }
    static int preds[130][6]; static int npred[130];
    static Op applied[130];
    int m = 0;
    for (const Op& o : word) {
        if (o.k < 2) continue;
        bool ok = true;
        for (int i = 0; i < o.k; i++) {
            int t = tok[o.w[(i + 1) % o.k]];
            if (vis[o.w[i]] >> t & 1) { ok = false; break; }
        }
        if (!ok) continue;
        int nt[6];
        for (int i = 0; i < o.k; i++) nt[i] = tok[o.w[(i + 1) % o.k]];
        npred[m] = 0;
        for (int i = 0; i < o.k; i++) {
            int w = o.w[i];
            tok[w] = nt[i]; vis[w] |= 1u << nt[i];
            if (last[w] >= 0) {
                bool dup = false;
                for (int j = 0; j < npred[m]; j++) if (preds[m][j] == last[w]) dup = true;
                if (!dup) preds[m][npred[m]++] = last[w];
            }
            last[w] = m;
        }
        applied[m] = o;
        m++;
        if (m >= 126) break;
    }
    if (dec) { dec->m = m; for (int i = 0; i < m; i++) dec->ops[i] = applied[i]; }
    for (int i = 0; i < m; i++) UP[i] = ((u128)1) << i;
    for (int x = m - 1; x >= 0; x--) for (int j = 0; j < npred[x]; j++) UP[preds[x][j]] |= UP[x];
    u128 full = (m == 128) ? ~(u128)0 : ((((u128)1) << m) - 1);
    curgen++;
    if (curgen == 0) { memset(hgen, 0, sizeof(unsigned) * HSIZE); curgen = 1; }
    return cnt(full);
}

void printWord(FILE* f, const vector<Op>& word, u64 val, const char* tag) {
    Decoded d; evaluate(word, &d);
    fprintf(f, "%s n=%d count=%llu ops=%d :", tag, n, (unsigned long long)val, d.m);
    for (int i = 0; i < d.m; i++) {
        fprintf(f, " (");
        for (int j = 0; j < d.ops[i].k; j++) fprintf(f, j ? ",%d" : "%d", d.ops[i].w[j]);
        fprintf(f, ")");
    }
    fprintf(f, "\n"); fflush(f);
}

vector<Op> parseOps(const string& s) {
    vector<Op> res; size_t p = 0;
    while ((p = s.find('(', p)) != string::npos) {
        size_t q = s.find(')', p); string in = s.substr(p + 1, q - p - 1);
        Op o; o.k = 0; stringstream ss(in); string t;
        while (getline(ss, t, ',')) o.w[o.k++] = atoi(t.c_str());
        res.push_back(o); p = q + 1;
    }
    return res;
}

int main(int argc, char** argv) {
    n = atoi(argv[1]);
    u64 seed = argc > 2 ? strtoull(argv[2], 0, 10) : 1;
    double iters = argc > 3 ? atof(argv[3]) : 2e6;
    int restarts = argc > 4 ? atoi(argv[4]) : 10;
    double T0 = argc > 5 ? atof(argv[5]) : 0.12;
    double T1 = argc > 6 ? atof(argv[6]) : 0.004;
    if (argc > 7) p3 = atof(argv[7]);
    if (argc > 8) p4 = atof(argv[8]);
    const char* outname = argc > 9 ? argv[9] : nullptr;
    const char* seedfile = argc > 10 ? argv[10] : nullptr;
    rs[0] = seed * 0x9E3779B97F4A7C15ULL + 1; rs[1] = seed ^ 0xD1B54A32D192ED03ULL;
    for (int i = 0; i < 20; i++) rng();
    hkey = (u128*)malloc(sizeof(u128) * HSIZE); hval = (u64*)malloc(sizeof(u64) * HSIZE);
    hgen = (unsigned*)calloc(HSIZE, sizeof(unsigned));
    L = n * (n - 1) / 2 + n;
    if (L > 124) L = 124;
    u64 globalBest = 0;
    FILE* out = (outname && strcmp(outname, "-")) ? fopen(outname, "a") : stdout;
    vector<Op> seedWord;
    if (seedfile) {
        ifstream f(seedfile); string line, lastline;
        while (getline(f, line)) if (line.find('(') != string::npos) lastline = line;
        seedWord = parseOps(lastline.substr(lastline.find(':') == string::npos ? 0 : lastline.find(':')));
    }
    for (int r = 0; r < restarts; r++) {
        vector<Op> cur(L);
        for (auto& o : cur) o = randomOp();
        if (seedfile) {
            // spread seed ops over the slots, keep NOPs elsewhere
            for (auto& o : cur) o.k = 0;
            int ms = seedWord.size();
            for (int i = 0; i < ms && i < L; i++) cur[(long long)i * L / max(ms, 1)] = seedWord[i];
        }
        u64 curv = evaluate(cur);
        u64 bestv = curv; vector<Op> best = cur;
        double lcur = log((double)curv);
        long long N = (long long)iters;
        for (long long it = 0; it < N; it++) {
            double T = T0 * pow(T1 / T0, (double)it / N);
            int mv = irand(100);
            int i = irand(L), j = irand(L);
            Op oi = cur[i], oj = cur[j];
            vector<Op> backup; bool useBackup = false;
            if (mv < 50) { cur[i] = randomOp(); }
            else if (mv < 65) {
                if (cur[i].k >= 2) {
                    int pos = irand(cur[i].k);
                    for (int tries = 0; tries < 10; tries++) {
                        int x = irand(n); bool ok = true;
                        for (int q = 0; q < cur[i].k; q++) if (cur[i].w[q] == x) ok = false;
                        if (ok) { cur[i].w[pos] = x; break; }
                    }
                } else cur[i] = randomOp();
            }
            else if (mv < 80) { swap(cur[i], cur[j]); }
            else {
                backup = cur; useBackup = true;
                Op o = cur[i];
                cur.erase(cur.begin() + i);
                cur.insert(cur.begin() + j, o);
            }
            u64 v = evaluate(cur);
            double lv = log((double)v);
            if (v >= curv || urand() < exp((lv - lcur) / T)) {
                curv = v; lcur = lv;
                if (v > bestv) { bestv = v; best = cur; }
            } else {
                if (useBackup) cur = backup; else { cur[i] = oi; cur[j] = oj; }
            }
        }
        if (bestv > globalBest) globalBest = bestv;
        printWord(out, best, bestv, "RESTART");
    }
    fprintf(out, "GLOBAL n=%d best=%llu\n", n, (unsigned long long)globalBest);
    return 0;
}
