/* ppsearch: search for binary constant-weight codes in which two words share at
 * most one 1-position (pair packings: A(n, 2(w-1), w), e.g. d=16,w=9 and d=18,w=10).
 * n <= 128, w <= 16. Deterministic: all randomness from --seed, all limits are
 * iteration or node counts, no clock.
 *
 * Usage: ppsearch n w --mode exchange|tabu --seed S --out FILE [--start FILE] [--log FILE]
 *
 * exchange: exact remove-k / add-(k+1) local search, k = 0..--kmax (default 4).
 *   For the current code C, every weight-w word x not in C that clashes with at
 *   most k words of C (shares >= 2 positions with them) is enumerated by a
 *   depth-first search over supports. An improving exchange removes a set R of
 *   at most k code words and adds |R|+1 pairwise compatible enumerated words
 *   whose clash sets lie inside R; every R of size 1..k is examined. The step is
 *   exact (it finds an improving exchange whenever one exists among all weight-w
 *   words) unless the enumeration hits --node-cap or --cand-cap, which is logged
 *   as "capped". Applies exchanges until none exists, then writes the code.
 *   [--kmax 4] [--node-cap 400000000] [--cand-cap 3000000] [--rounds 100000]
 *
 * tabu: conflict-minimising tabu search. State: M words of weight w. Cost =
 *   sum over position pairs of C(cov,2), cov = number of words containing the
 *   pair; cost 0 means a valid code. Move: in one clashing word, replace one
 *   1-position a by a 0-position b (weight kept). Every clashing word is
 *   scanned and the best non-tabu move is taken (aspiration when it beats the
 *   best cost seen at this size). Starts from --start (or empty), adds greedy
 *   words up to --target (default start size + 1); with --climb, keeps adding a
 *   word after each success.
 *   --iters N [--target M] [--climb] [--tenure 7] [--tenure-rand 7] [--noise-permille 5]
 *   [--dump-cost C (default 1): dump states whose cost is 1..C (pair objective only)]
 *   [--log-every 1000000] [--scan K: best move over K randomly drawn clashing words, default all]
 *   [--dump-near PREFIX --dump-max K --dump-gap G]: write cost-1 states
 *   (one pair of words sharing 2 positions) to PREFIX_NNNN.txt, at least G iterations apart.
 *
 * tabuw: as tabu, but the cost is the number of word pairs sharing >= 2 positions (a pair sharing
 *   3 positions counts once), with the same moves, tabu rule (aspiration only when the move
 *   reaches cost 0), --scan, --dump-near and --climb.
 *
 * repair: --start FILE (may contain clashes) [--min-out S]. Removes both words of every
 *   clashing pair, then finds exactly a largest set of words that fit the rest; writes the
 *   result if larger than S.
 * Start/output files: one word per line as a 0/1 string. Output is sorted. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXN 128
#define MAXW 16
typedef struct { uint64_t b[2]; } word;

static int n, w;
static FILE *logf_ = NULL;
#define LOG(...) do { fprintf(stderr, __VA_ARGS__); if (logf_) { fprintf(logf_, __VA_ARGS__); fflush(logf_); } } while (0)

/* ---- RNG: splitmix64 seeding xoshiro256** ---- */
static uint64_t rs[4];
static uint64_t sm64(uint64_t *x) { uint64_t z = (*x += 0x9e3779b97f4a7c15ULL); z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL; z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL; return z ^ (z >> 31); }
static void rseed(uint64_t s) { for (int i = 0; i < 4; i++) rs[i] = sm64(&s); }
static inline uint64_t rotl(uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }
static uint64_t rnext(void) { uint64_t r = rotl(rs[1] * 5, 7) * 9, t = rs[1] << 17; rs[2] ^= rs[0]; rs[3] ^= rs[1]; rs[1] ^= rs[2]; rs[0] ^= rs[3]; rs[2] ^= t; rs[3] = rotl(rs[3], 45); return r; }
static uint64_t rbelow(uint64_t k) { uint64_t lim = UINT64_MAX - UINT64_MAX % k, r; do r = rnext(); while (r >= lim); return r % k; }

static inline int getbit(const word *x, int i) { return x->b[i >> 6] >> (i & 63) & 1; }
static inline void setbit(word *x, int i) { x->b[i >> 6] |= 1ULL << (i & 63); }
static inline void clrbit(word *x, int i) { x->b[i >> 6] &= ~(1ULL << (i & 63)); }
static inline int inter(const word *x, const word *y) { return __builtin_popcountll(x->b[0] & y->b[0]) + __builtin_popcountll(x->b[1] & y->b[1]); }
static inline int wt(const word *x) { return __builtin_popcountll(x->b[0]) + __builtin_popcountll(x->b[1]); }
static inline int weq(const word *x, const word *y) { return x->b[0] == y->b[0] && x->b[1] == y->b[1]; }
static int wcmp(const void *a, const void *b) { const word *x = a, *y = b; for (int i = 0; i < n; i++) { int u = getbit(x, i), v = getbit(y, i); if (u != v) return v - u; } return 0; }

static word *readcode(const char *fn, long *m) {
  FILE *f = fopen(fn, "r"); if (!f) { LOG("cannot open %s\n", fn); exit(2); }
  word *C = NULL; long cap = 0; *m = 0; char *buf = NULL; size_t bl = 0; ssize_t len; long line = 0;
  while ((len = getline(&buf, &bl, f)) >= 0) {
    line++;
    while (len > 0 && (buf[len-1] == '\n' || buf[len-1] == '\r' || buf[len-1] == ' ')) buf[--len] = 0;
    if (len == 0 || buf[0] == '#') continue;
    if (len != n) { LOG("%s line %ld: length %zd != n\n", fn, line, len); exit(2); }
    word x; memset(&x, 0, sizeof x);
    for (int i = 0; i < n; i++) { if (buf[i] == '1') setbit(&x, i); else if (buf[i] != '0') { LOG("%s line %ld: bad char\n", fn, line); exit(2); } }
    if (wt(&x) != w) { LOG("%s line %ld: weight != w\n", fn, line); exit(2); }
    if (*m == cap) { cap = cap ? 2 * cap : 256; C = realloc(C, cap * sizeof(word)); }
    C[(*m)++] = x;
  }
  fclose(f); free(buf); return C;
}
static void writecode(const char *fn, const word *C, long m) {
  word *S = malloc((m ? m : 1) * sizeof(word)); memcpy(S, C, m * sizeof(word)); qsort(S, m, sizeof(word), wcmp);
  char tmp[4096]; snprintf(tmp, sizeof tmp, "%s.tmp", fn);
  FILE *f = fopen(tmp, "w"); if (!f) { LOG("cannot write %s\n", tmp); exit(2); }
  char s[MAXN + 2];
  for (long i = 0; i < m; i++) { for (int j = 0; j < n; j++) s[j] = '0' + getbit(&S[i], j); s[n] = '\n'; s[n+1] = 0; fputs(s, f); }
  fclose(f); rename(tmp, fn); free(S);
}
static int validcode(const word *C, long m) { /* independent full check: weight w, distinct, share <= 1 */
  for (long i = 0; i < m; i++) { if (wt(&C[i]) != w) return 0; for (long j = i + 1; j < m; j++) if (inter(&C[i], &C[j]) > 1) return 0; }
  return 1;
}
static void supp(const word *x, int *p) { int k = 0; for (int i = 0; i < n; i++) if (getbit(x, i)) p[k++] = i; }

/* =================== exchange mode =================== */
static word *C; static long m;
static int blk[MAXN][MAXN];       /* index of the code word covering the pair, -1 if none */
typedef struct { word x; uint8_t nc; int conf[4]; } cand;
static cand *CA; static long nca, cacap;
static long nodes, nodecap, candcap; static int capped;
static int kcur;
static int cur[MAXW]; static int curconf[4]; static int ncur;

static void build_blk(void) {
  for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) blk[i][j] = -1;
  int p[MAXW];
  for (long b = 0; b < m; b++) { supp(&C[b], p); for (int i = 0; i < w; i++) for (int j = 0; j < w; j++) if (i != j) blk[p[i]][p[j]] = (int)b; }
}
static void dfs(int depth, int start) {
  if (capped) return;
  if (++nodes > nodecap) { capped = 1; return; }
  if (depth == w) {
    if (ncur == 1) { /* exclude existing code words: all pairs in one word means equal */
      int all = 1; for (int i = 0; i < w && all; i++) for (int j = i + 1; j < w; j++) if (blk[cur[i]][cur[j]] != curconf[0]) { all = 0; break; }
      if (all) return;
    }
    if (nca == candcap) { capped = 1; return; }
    if (nca == cacap) { cacap = cacap ? 2 * cacap : 4096; CA = realloc(CA, cacap * sizeof(cand)); }
    cand *c = &CA[nca++]; memset(&c->x, 0, sizeof(word)); for (int i = 0; i < w; i++) setbit(&c->x, cur[i]);
    c->nc = (uint8_t)ncur; for (int i = 0; i < ncur; i++) c->conf[i] = curconf[i];
    /* sort conf */
    for (int i = 1; i < c->nc; i++) for (int j = i; j > 0 && c->conf[j-1] > c->conf[j]; j--) { int t = c->conf[j]; c->conf[j] = c->conf[j-1]; c->conf[j-1] = t; }
    return;
  }
  for (int p = start; p <= n - (w - depth); p++) {
    int saved = ncur, ok = 1;
    for (int i = 0; i < depth; i++) {
      int b = blk[p][cur[i]]; if (b < 0) continue;
      int seen = 0; for (int j = 0; j < ncur; j++) if (curconf[j] == b) { seen = 1; break; }
      if (!seen) { if (ncur == kcur) { ok = 0; break; } curconf[ncur++] = b; }
    }
    if (ok) { cur[depth] = p; dfs(depth + 1, p + 1); }
    ncur = saved;
    if (capped) return;
  }
}
static void enumerate(int k) {
  nca = 0; nodes = 0; capped = 0; kcur = k; ncur = 0; dfs(0, 0);
}
/* hash map from conflict-set key -> list of candidate indices */
typedef struct { uint64_t key; long head; } hent;
static hent *HT; static long htcap; static long *nxt;
static uint64_t ckey(const int *c, int k) { uint64_t h = 1469598103934665603ULL; for (int i = 0; i < k; i++) { h ^= (uint64_t)(c[i] + 1); h *= 1099511628211ULL; } h ^= (uint64_t)k << 56; return h ? h : 1; }
static void ht_build(void) {
  htcap = 1; while (htcap < 2 * nca + 16) htcap <<= 1;
  free(HT); HT = calloc(htcap, sizeof(hent)); free(nxt); nxt = malloc((nca ? nca : 1) * sizeof(long));
  for (long i = 0; i < nca; i++) {
    uint64_t k = ckey(CA[i].conf, CA[i].nc); long h = (long)(k & (htcap - 1));
    while (HT[h].key && HT[h].key != k) h = (h + 1) & (htcap - 1);
    if (!HT[h].key) { HT[h].key = k; HT[h].head = -1; }
    nxt[i] = HT[h].head; HT[h].head = i;
  }
}
static long ht_get(const int *c, int k) {
  uint64_t key = ckey(c, k); long h = (long)(key & (htcap - 1));
  while (HT[h].key) { if (HT[h].key == key) return HT[h].head; h = (h + 1) & (htcap - 1); }
  return -1;
}
/* find s pairwise compatible candidates among E[0..ne) (all distinct words); returns 1 and fills pick */
static long *E; static long ecap;
static int clq(long *E_, long ne, int need, long *pick, int depth, long from) {
  if (depth == need) return 1;
  for (long i = from; i < ne && ne - i >= need - depth; i++) {
    int ok = 1; for (int j = 0; j < depth; j++) if (inter(&CA[E_[i]].x, &CA[pick[j]].x) > 1) { ok = 0; break; }
    if (!ok) continue;
    pick[depth] = E_[i];
    if (clq(E_, ne, need, pick, depth + 1, i + 1)) return 1;
  }
  return 0;
}
static int perm[4096];
static int try_k(int k, long *pickout, int *Rout) {
  /* examine every R of size k (in a seed-dependent order of code words) */
  int idx[4]; long pick[5];
  if (m < k) return 0;
  for (long i = 0; i < m; i++) perm[i] = (int)i;
  for (long i = m - 1; i > 0; i--) { long j = (long)rbelow(i + 1); int t = perm[i]; perm[i] = perm[j]; perm[j] = t; }
  for (int i = 0; i < k; i++) idx[i] = i;
  while (1) {
    int R[4]; for (int i = 0; i < k; i++) R[i] = perm[idx[i]];
    for (int i = 1; i < k; i++) for (int j = i; j > 0 && R[j-1] > R[j]; j--) { int t = R[j]; R[j] = R[j-1]; R[j-1] = t; }
    /* collect candidates with conf subset of R and nonempty, containing at least one element of R
       (subsets of R of every size 1..k) */
    long ne = 0; int needsfull = 1;
    for (int mask = 1; mask < (1 << k); mask++) {
      int s[4], ks = 0; for (int i = 0; i < k; i++) if (mask >> i & 1) s[ks++] = R[i];
      for (long c = ht_get(s, ks); c >= 0; c = nxt[c]) {
        if (CA[c].nc != ks) continue;
        int same = 1; for (int i = 0; i < ks; i++) if (CA[c].conf[i] != s[i]) { same = 0; break; }
        if (!same) continue;
        if (ne == ecap) { ecap = ecap ? 2 * ecap : 1024; E = realloc(E, ecap * sizeof(long)); }
        E[ne++] = c;
      }
    }
    (void)needsfull;
    if (ne >= k + 1 && clq(E, ne, k + 1, pick, 0, 0)) {
      for (int i = 0; i <= k; i++) pickout[i] = pick[i];
      for (int i = 0; i < k; i++) Rout[i] = R[i];
      return 1;
    }
    /* next combination */
    int i = k - 1; while (i >= 0 && idx[i] == (int)m - k + i) i--;
    if (i < 0) break;
    idx[i]++; for (int j = i + 1; j < k; j++) idx[j] = idx[j-1] + 1;
  }
  return 0;
}
static int run_exchange(const char *start, const char *out, int kmax, long rounds) {
  long m0; C = readcode(start, &m0); m = m0;
  if (!validcode(C, m)) { LOG("start code is not a valid code\n"); return 2; }
  LOG("start size %ld\n", m0);
  C = realloc(C, (m + 4096) * sizeof(word));
  int anycap = 0;
  for (long r = 0; r < rounds; r++) {
    build_blk(); int done = 0;
    for (int k = 0; k <= kmax && !done; k++) {
      enumerate(k);
      if (capped) anycap = 1;
      LOG("round %ld k=%d: %ld words clash with <= %d code words, %ld nodes%s\n", r, k, nca, k, nodes, capped ? " (capped: not exact)" : "");
      if (k == 0) {
        if (nca > 0) { long c = (long)rbelow(nca); C[m++] = CA[c].x; LOG("round %ld: k=0 added 1 -> size %ld\n", r, m); done = 1; }
        continue;
      }
      ht_build();
      long pick[5]; int R[4];
      if (try_k(k, pick, R)) {
        /* remove R (descending index order), add pick */
        word add[5]; for (int i = 0; i <= k; i++) add[i] = CA[pick[i]].x;
        int Rs[4]; for (int i = 0; i < k; i++) Rs[i] = R[i];
        for (int i = 0; i < k; i++) for (int j = i + 1; j < k; j++) if (Rs[j] > Rs[i]) { int t = Rs[i]; Rs[i] = Rs[j]; Rs[j] = t; }
        for (int i = 0; i < k; i++) { C[Rs[i]] = C[m - 1]; m--; }
        for (int i = 0; i <= k; i++) C[m++] = add[i];
        if (!validcode(C, m)) { LOG("INTERNAL ERROR after exchange\n"); return 3; }
        LOG("round %ld: remove %d add %d -> size %ld\n", r, k, k + 1, m); done = 1;
      }
    }
    if (!done) { LOG("round %ld: no improving exchange with k <= %d%s\n", r, kmax, anycap ? " among enumerated words (some enumerations capped)" : " (exact)"); break; }
  }
  if (!validcode(C, m)) { LOG("INTERNAL ERROR: result invalid\n"); return 3; }
  writecode(out, C, m); LOG("final size %ld (start %ld) written to %s%s\n", m, m0, out, anycap ? " [capped]" : " [exact]");
  return 0;
}

/* =================== tabu mode =================== */
static int B[512][MAXW]; static word BX[512]; static long M;
static int cov[MAXN][MAXN];
static int32_t tabu[512][MAXN];
static long cost;
static void add_block_cov(int i, int s) { for (int a = 0; a < w; a++) for (int b = a + 1; b < w; b++) { int x = B[i][a], y = B[i][b];
  if (s > 0) { cost += cov[x][y]; cov[x][y]++; cov[y][x]++; } else { cov[x][y]--; cov[y][x]--; cost -= cov[x][y]; } } }
static int blockconf(int i) { int c = 0; for (int a = 0; a < w; a++) for (int b = a + 1; b < w; b++) c += cov[B[i][a]][B[i][b]] - 1; return c; }
static void greedy_block(int i) {
  int inb[MAXN] = {0}; int k = 0;
  int p = (int)rbelow(n); B[i][k++] = p; inb[p] = 1;
  while (k < w) {
    int best = 1 << 30; long ties = 0; int bp = -1;
    for (int q = 0; q < n; q++) { if (inb[q]) continue; int s = 0; for (int j = 0; j < k; j++) s += cov[q][B[i][j]];
      if (s < best) { best = s; bp = q; ties = 1; } else if (s == best && rbelow(++ties) == 0) bp = q; }
    B[i][k++] = bp; inb[bp] = 1;
  }
  memset(&BX[i], 0, sizeof(word)); for (int j = 0; j < w; j++) setbit(&BX[i], B[i][j]);
  for (int q = 0; q < n; q++) tabu[i][q] = 0;
  add_block_cov(i, 1);
}
static const char *dumpnear = NULL; static long dumpmax = 0, dumpgap = 200000, dumpcost = 1, dumpedbest = 1L << 40;
static void tabu_dump(long it, long *ndump) {
  /* write the current state (cost <= --dump-cost clashing position pairs) as-is */
  char fn[4096]; snprintf(fn, sizeof fn, "%s_%04ld.txt", dumpnear, *ndump);
  word *W = malloc(M * sizeof(word)); for (long i = 0; i < M; i++) W[i] = BX[i];
  writecode(fn, W, M); free(W); LOG("iter %ld: state of %ld words with cost %ld written to %s\n", it, M, cost, fn); (*ndump)++;
}
static void tabu_save(const char *out) {
  word *W = malloc(M * sizeof(word)); for (long i = 0; i < M; i++) W[i] = BX[i];
  if (!validcode(W, M)) { LOG("INTERNAL ERROR: claimed solution invalid\n"); exit(3); }
  writecode(out, W, M); free(W);
}
static long scan = 0;
static int run_tabu(const char *start, const char *out, long iters, long target, int climb, int ten, int tenr, int noise, long logevery) {
  long m0 = 0;
  if (start) { word *S = readcode(start, &m0); if (!validcode(S, m0)) { LOG("start code is not a valid code\n"); return 2; }
    for (long i = 0; i < m0; i++) { BX[i] = S[i]; supp(&S[i], B[i]); } free(S); }
  M = m0; cost = 0; memset(cov, 0, sizeof cov); for (long i = 0; i < M; i++) add_block_cov((int)i, 1);
  if (target <= 0) target = M + 1;
  LOG("start size %ld, target %ld%s\n", m0, target, climb ? " (climb)" : "");
  long best = 0;
  while (M < target) { greedy_block((int)M); M++; }
  long bestcost = cost, laststall = 0, ndump = 0, lastdump = -1000000000L;
  int clist[512]; int nb = 0;
  for (long it = 1; it <= iters; it++) {
    if (cost == 0) {
      best = M; tabu_save(out); LOG("iter %ld: size %ld found, written to %s\n", it, best, out);
      if (!climb || M >= 511) break;
      greedy_block((int)M); M++; bestcost = cost; laststall = it; continue;
    }
    nb = 0; for (long i = 0; i < M; i++) if (blockconf((int)i) > 0) clist[nb++] = (int)i;
    int bi = -1, ba = -1, bb = -1; long bd = 1L << 40, ties = 0;
    if (noise > 0 && (int)rbelow(1000) < noise) {
      int i = clist[rbelow(nb)]; int a = (int)rbelow(w); int b; do b = (int)rbelow(n); while (getbit(&BX[i], b));
      bi = i; ba = a; bb = b;
    } else {
      int K = (scan > 0 && scan < nb) ? scan : nb;
      for (int t = 0; t < K; t++) {
        int i = (K < nb) ? clist[rbelow(nb)] : clist[t]; int R[MAXW]; long S[MAXN];
        for (int a = 0; a < w; a++) { int s = 0; for (int x = 0; x < w; x++) if (x != a) s += cov[B[i][a]][B[i][x]] - 1; R[a] = s; }
        for (int q = 0; q < n; q++) { if (getbit(&BX[i], q)) { S[q] = 0; continue; } long s = 0; for (int x = 0; x < w; x++) s += cov[q][B[i][x]]; S[q] = s; }
        for (int a = 0; a < w; a++) {
          int pa = B[i][a];
          for (int q = 0; q < n; q++) {
            if (getbit(&BX[i], q)) continue;
            long dl = -R[a] + S[q] - cov[pa][q];
            int istabu = tabu[i][pa] > it || tabu[i][q] > it;
            if (istabu && cost + dl >= bestcost) continue;
            if (dl < bd) { bd = dl; bi = i; ba = a; bb = q; ties = 1; }
            else if (dl == bd && rbelow(++ties) == 0) { bi = i; ba = a; bb = q; }
          }
        }
      }
      if (bi < 0) { int i = clist[rbelow(nb)]; int a = (int)rbelow(w); int b; do b = (int)rbelow(n); while (getbit(&BX[i], b)); bi = i; ba = a; bb = b; }
    }
    int pa = B[bi][ba];
    add_block_cov(bi, -1);
    B[bi][ba] = bb; clrbit(&BX[bi], pa); setbit(&BX[bi], bb);
    add_block_cov(bi, 1);
    int tt = ten + (tenr > 0 ? (int)rbelow(tenr + 1) : 0);
    tabu[bi][pa] = (int32_t)(it + tt); tabu[bi][bb] = (int32_t)(it + tt);
    if (cost < bestcost) { bestcost = cost; laststall = it; }
    if (dumpnear && cost >= 1 && cost <= dumpcost && ndump < dumpmax && (cost < dumpedbest || (cost == dumpedbest && it - lastdump >= dumpgap))) { tabu_dump(it, &ndump); lastdump = it; dumpedbest = cost; }
    if (logevery > 0 && it % logevery == 0) LOG("iter %ld: size %ld cost %ld (best %ld at this size)\n", it, M, cost, bestcost);
  }
  if (best > m0) LOG("final: best size %ld (start %ld) in %s\n", best, m0, out);
  else LOG("final: no code larger than start (%ld)\n", m0);
  LOG("final: least cost (clashing position pairs) at size %ld was %ld\n", M, bestcost);
  (void)laststall;
  return 0;
}


/* ---- tabu with the word-pair objective: cost = number of word pairs sharing >= 2 positions ---- */
static int ccw[512];
static long wcost_all(void) { long c = 0; for (long i = 0; i < M; i++) ccw[i] = 0;
  for (long i = 0; i < M; i++) for (long j = i + 1; j < M; j++) if (inter(&BX[i], &BX[j]) >= 2) { c++; ccw[i]++; ccw[j]++; } return c; }
static void greedy_block_w(int i) {
  /* least-clash word from 2000 random samples */
  long bc = 1L << 40; word best; memset(&best, 0, sizeof best);
  for (int s = 0; s < 2000; s++) {
    word x; memset(&x, 0, sizeof x); int c = 0; while (c < w) { int p = (int)rbelow(n); if (!getbit(&x, p)) { setbit(&x, p); c++; } }
    long k = 0; for (long j = 0; j < M && k < bc; j++) if (inter(&x, &BX[j]) >= 2) k++;
    if (k < bc) { bc = k; best = x; if (!k) break; }
  }
  BX[i] = best; supp(&best, B[i]); for (int q = 0; q < n; q++) tabu[i][q] = 0;
}
static int run_tabu_words(const char *start, const char *out, long iters, long target, int climb, int ten, int tenr, int noise, long logevery) {
  long m0 = 0;
  if (start) { word *S = readcode(start, &m0); if (!validcode(S, m0)) { LOG("start code is not a valid code\n"); return 2; }
    for (long i = 0; i < m0; i++) { BX[i] = S[i]; supp(&S[i], B[i]); } free(S); }
  M = m0; if (target <= 0) target = M + 1;
  LOG("start size %ld, target %ld%s (word-pair objective)\n", m0, target, climb ? " (climb)" : "");
  long best = 0;
  while (M < target) { greedy_block_w((int)M); M++; }
  long wc = wcost_all(), bestcost = wc, ndump = 0, lastdump = -1000000000L;
  int clist[512]; static int D[MAXW][MAXN];
  for (long it = 1; it <= iters; it++) {
    if (wc == 0) {
      best = M; tabu_save(out); LOG("iter %ld: size %ld found, written to %s\n", it, best, out);
      if (!climb || M >= 511) break;
      greedy_block_w((int)M); M++; wc = wcost_all(); bestcost = wc; continue;
    }
    int nb = 0; for (long i = 0; i < M; i++) if (ccw[i] > 0) clist[nb++] = (int)i;
    int bi = -1, ba = -1, bb = -1; long bd = 1L << 40, ties = 0;
    if (noise > 0 && (int)rbelow(1000) < noise) {
      int i = clist[rbelow(nb)]; int a = (int)rbelow(w); int b; do b = (int)rbelow(n); while (getbit(&BX[i], b)); bi = i; ba = a; bb = b;
    } else {
      int K = (scan > 0 && scan < nb) ? scan : nb;
      for (int t = 0; t < K; t++) {
        int i = (K < nb) ? clist[rbelow(nb)] : clist[t];
        int ia[MAXN]; for (int a = 0; a < w; a++) ia[B[i][a]] = a;
        for (int a = 0; a < w; a++) for (int q = 0; q < n; q++) D[a][q] = 0;
        for (long j = 0; j < M; j++) {
          if (j == i) continue;
          int I = inter(&BX[i], &BX[j]);
          if (I == 1) {
            for (int a = 0; a < w; a++) { if (getbit(&BX[j], B[i][a])) continue;
              for (int x = 0; x < w; x++) { int q = B[j][x]; if (!getbit(&BX[i], q)) D[a][q]++; } }
          } else if (I == 2) {
            for (int a = 0; a < w; a++) { if (!getbit(&BX[j], B[i][a])) continue;
              for (int q = 0; q < n; q++) if (!getbit(&BX[i], q) && !getbit(&BX[j], q)) D[a][q]--; }
          }
        }
        for (int a = 0; a < w; a++) { int pa = B[i][a];
          for (int q = 0; q < n; q++) {
            if (getbit(&BX[i], q)) continue;
            long dl = D[a][q];
            int istabu = tabu[i][pa] > it || tabu[i][q] > it;
            if (istabu && wc + dl > 0) continue;
            if (dl < bd) { bd = dl; bi = i; ba = a; bb = q; ties = 1; }
            else if (dl == bd && rbelow(++ties) == 0) { bi = i; ba = a; bb = q; }
          } }
        (void)ia;
      }
      if (bi < 0) { int i = clist[rbelow(nb)]; int a = (int)rbelow(w); int b; do b = (int)rbelow(n); while (getbit(&BX[i], b)); bi = i; ba = a; bb = b; }
    }
    int pa = B[bi][ba]; word nx = BX[bi]; clrbit(&nx, pa); setbit(&nx, bb);
    for (long j = 0; j < M; j++) { if (j == bi) continue;
      int c0 = inter(&BX[bi], &BX[j]) >= 2, c1 = inter(&nx, &BX[j]) >= 2;
      if (c0 != c1) { if (c1) { wc++; ccw[bi]++; ccw[j]++; } else { wc--; ccw[bi]--; ccw[j]--; } } }
    BX[bi] = nx; B[bi][ba] = bb;
    int tt = ten + (tenr > 0 ? (int)rbelow(tenr + 1) : 0);
    tabu[bi][pa] = (int32_t)(it + tt); tabu[bi][bb] = (int32_t)(it + tt);
    if (wc < bestcost) bestcost = wc;
    if (dumpnear && wc == 1 && ndump < dumpmax && it - lastdump >= dumpgap) { tabu_dump(it, &ndump); lastdump = it; }
    if (logevery > 0 && it % logevery == 0) LOG("iter %ld: size %ld clashing word pairs %ld (best %ld at this size)\n", it, M, wc, bestcost);
  }
  if (best > m0) LOG("final: best size %ld (start %ld) in %s\n", best, m0, out);
  else LOG("final: no code larger than start (%ld)\n", m0);
  LOG("final: least clashing word pairs at size %ld was %ld\n", M, bestcost);
  return 0;
}

/* =================== repair mode ===================
 * Reads a code that may contain clashes. Removes every word that is in a clashing pair,
 * then enumerates (exactly, capped by --node-cap/--cand-cap) all weight-w words that clash
 * with none of the remaining words, and finds a largest pairwise compatible set of them by
 * exhaustive branch and bound. Writes remaining + that set if it is larger than --min-out. */
static long *bestset, nbest; static long *curset; static uint64_t bbcap = 0; static int bbcapped = 0;
static uint64_t bbnodes;
static void maxclq(long *Cn, long nc, long depth) {
  bbnodes++; if (bbcap && bbnodes > bbcap) { bbcapped = 1; return; }
  if (depth > nbest) { nbest = depth; memcpy(bestset, curset, depth * sizeof(long)); }
  if (depth + nc <= nbest) return;
  long *nx = malloc((nc ? nc : 1) * sizeof(long));
  for (long i = 0; i < nc; i++) {
    if (depth + (nc - i) <= nbest) break;
    long v = Cn[i], k = 0;
    for (long j = i + 1; j < nc; j++) if (inter(&CA[v].x, &CA[Cn[j]].x) <= 1) nx[k++] = Cn[j];
    curset[depth] = v; maxclq(nx, k, depth + 1);
  }
  free(nx);
}

/* Exact maximum clique with a greedy-colouring bound (Tomita-style), bitset adjacency.
 * Vertex v ~ candidate CA[v]; edge iff the two candidate words share at most one position. */
static uint64_t *ADJ; static long NW;
static void colour_sort(const uint64_t *P, long *order, int *col, long *cnt) {
  uint64_t *U = malloc(NW * 8), *Q = malloc(NW * 8); memcpy(U, P, NW * 8);
  long k = 0; int c = 0;
  for (;;) { int any = 0; for (long i = 0; i < NW; i++) if (U[i]) { any = 1; break; } if (!any) break;
    c++; memcpy(Q, U, NW * 8);
    for (long i = 0; i < NW; i++) while (Q[i]) { int b = __builtin_ctzll(Q[i]); long v = i * 64 + b;
        U[i] &= ~(1ULL << b); Q[i] &= ~(1ULL << b);
        const uint64_t *A = ADJ + v * NW; for (long j = i; j < NW; j++) Q[j] &= ~A[j];
        order[k] = v; col[k] = c; k++; } }
  *cnt = k; free(U); free(Q);
}
static void expand(uint64_t *P, long depth) {
  bbnodes++; if (bbcap && bbnodes > bbcap) { bbcapped = 1; return; }
  long cnt; long *order = malloc((nca + 1) * sizeof(long)); int *col = malloc((nca + 1) * sizeof(int));
  colour_sort(P, order, col, &cnt);
  uint64_t *NP = malloc(NW * 8);
  for (long t = cnt - 1; t >= 0; t--) {
    if (depth + col[t] <= nbest) break;
    long v = order[t]; curset[depth] = v;
    const uint64_t *A = ADJ + v * NW; int any = 0;
    for (long i = 0; i < NW; i++) { NP[i] = P[i] & A[i]; any |= NP[i] != 0; }
    if (!any) { if (depth + 1 > nbest) { nbest = depth + 1; memcpy(bestset, curset, (depth + 1) * sizeof(long)); } }
    else expand(NP, depth + 1);
    if (bbcapped) break;
    P[v >> 6] &= ~(1ULL << (v & 63));
  }
  free(NP); free(order); free(col);
}
static void maxclq_colour(void) {
  NW = (nca + 63) / 64; if (NW == 0) NW = 1;
  ADJ = calloc((size_t)nca * NW, 8);
  for (long a = 0; a < nca; a++) for (long b = a + 1; b < nca; b++) if (inter(&CA[a].x, &CA[b].x) <= 1) {
    ADJ[a * NW + (b >> 6)] |= 1ULL << (b & 63); ADJ[b * NW + (a >> 6)] |= 1ULL << (a & 63); }
  uint64_t *P = calloc(NW, 8); for (long v = 0; v < nca; v++) P[v >> 6] |= 1ULL << (v & 63);
  expand(P, 0); free(P); free(ADJ);
}
static int dropshared = 0, droprand = 0, dropnear = 0;
static int run_repair(const char *start, const char *out, long minout) {
  long m0; word *S = readcode(start, &m0);
  uint8_t *bad = calloc(m0, 1); long nclash = 0;
  word dm; memset(&dm, 0, sizeof dm);
  for (long i = 0; i < m0; i++) for (long j = i + 1; j < m0; j++) if (inter(&S[i], &S[j]) > 1 || weq(&S[i], &S[j])) { bad[i] = bad[j] = 1; nclash++;
      if (dropshared) for (int q = 0; q < n; q++) if (getbit(&S[i], q) && getbit(&S[j], q)) setbit(&dm, q); }
  for (int r = 0; r < droprand; r++) setbit(&dm, (int)rbelow(n));
  if (dropnear > 0) { word cm; memset(&cm, 0, sizeof cm);
    for (long i = 0; i < m0; i++) if (bad[i]) { cm.b[0] |= S[i].b[0]; cm.b[1] |= S[i].b[1]; }
    long *nb = malloc(m0 * sizeof(long)), k = 0;
    for (long i = 0; i < m0; i++) if (!bad[i] && inter(&S[i], &cm) > 0) nb[k++] = i;
    for (long t = 0; t < dropnear && k > 0; t++) { long j = (long)rbelow(k); bad[nb[j]] = 1; nb[j] = nb[--k]; }
    LOG("drop-near: %d clean words near the clashes removed\n", dropnear); free(nb); }
  { long extra = 0; for (long i = 0; i < m0; i++) if (!bad[i] && inter(&S[i], &dm) > 0) { bad[i] = 1; extra++; }
    if (dropshared || droprand) LOG("drop: %ld clean words removed through %d positions\n", extra, inter(&dm, &dm)); }
  C = malloc((m0 + 64) * sizeof(word)); m = 0;
  for (long i = 0; i < m0; i++) if (!bad[i]) C[m++] = S[i];
  LOG("read %ld words, %ld clashing pairs, %ld words kept\n", m0, nclash, m);
  if (!validcode(C, m)) { LOG("INTERNAL ERROR: kept words invalid\n"); return 3; }
  build_blk(); enumerate(0);
  LOG("%ld words fit the kept code, %ld nodes%s\n", nca, nodes, capped ? " (capped: not exact)" : " (exact)");
  bestset = malloc((nca + 1) * sizeof(long)); curset = malloc((nca + 1) * sizeof(long)); nbest = 0;
  maxclq_colour();
  LOG("largest compatible set of fitting words: %ld (%llu branch nodes%s) -> total %ld\n", nbest, (unsigned long long)bbnodes, bbcapped ? ", capped: not exact" : "", m + nbest);
  for (long i = 0; i < nbest; i++) C[m++] = CA[bestset[i]].x;
  if (!validcode(C, m)) { LOG("INTERNAL ERROR: repaired code invalid\n"); return 3; }
  if (m > minout) { writecode(out, C, m); LOG("REPAIRED: %ld words written to %s\n", m, out); }
  else LOG("repair gives %ld words, not more than %ld; nothing written\n", m, minout);
  return 0;
}

int main(int argc, char **argv) {
  if (argc < 3) { fprintf(stderr, "usage: see source header\n"); return 2; }
  n = atoi(argv[1]); w = atoi(argv[2]);
  if (n < 2 || n > MAXN || w < 2 || w > MAXW || w >= n) { fprintf(stderr, "bad n/w\n"); return 2; }
  const char *mode = NULL, *start = NULL, *out = NULL, *logfn = NULL; long seed = -1, iters = -1, target = 0, logevery = 1000000, rounds = 100000;
  long minout = 0; int climb = 0, ten = 7, tenr = 7, noise = 5, kmax = 4; nodecap = 400000000L; candcap = 3000000L;
  for (int i = 3; i < argc; i++) {
    const char *a = argv[i]; const char *v = i + 1 < argc ? argv[i + 1] : NULL;
#define OPT(s) (!strcmp(a, s) && v && (i++, 1))
    if (OPT("--mode")) mode = v; else if (OPT("--start")) start = v; else if (OPT("--out")) out = v; else if (OPT("--log")) logfn = v;
    else if (OPT("--seed")) seed = atol(v); else if (OPT("--iters")) iters = atol(v); else if (OPT("--target")) target = atol(v);
    else if (OPT("--tenure")) ten = atoi(v); else if (OPT("--tenure-rand")) tenr = atoi(v); else if (OPT("--noise-permille")) noise = atoi(v);
    else if (OPT("--log-every")) logevery = atol(v); else if (OPT("--rounds")) rounds = atol(v); else if (OPT("--kmax")) kmax = atoi(v);
    else if (OPT("--node-cap")) nodecap = atol(v); else if (OPT("--cand-cap")) candcap = atol(v);
    else if (OPT("--dump-near")) dumpnear = v; else if (OPT("--dump-max")) dumpmax = atol(v); else if (OPT("--dump-gap")) dumpgap = atol(v); else if (OPT("--dump-cost")) dumpcost = atol(v);
    else if (OPT("--min-out")) minout = atol(v); else if (OPT("--scan")) scan = atol(v);
    else if (!strcmp(a, "--climb")) climb = 1; else if (!strcmp(a, "--drop-shared")) dropshared = 1;
    else if (OPT("--drop-rand")) droprand = atoi(v); else if (OPT("--drop-near")) dropnear = atoi(v); else if (OPT("--bb-cap")) bbcap = (uint64_t)atoll(v);
    else { fprintf(stderr, "bad option %s\n", a); return 2; }
  }
  if (!mode || !out || seed < 0) { fprintf(stderr, "--mode, --out and --seed are required\n"); return 2; }
  if (kmax < 0 || kmax > 4) { fprintf(stderr, "--kmax must be 0..4\n"); return 2; }
  if (logfn) logf_ = fopen(logfn, "a");
  LOG("ppsearch n=%d w=%d mode=%s seed=%ld start=%s\n", n, w, mode, seed, start ? start : "(empty)");
  rseed((uint64_t)seed);
  if (!strcmp(mode, "exchange")) { if (!start) { fprintf(stderr, "exchange needs --start\n"); return 2; } return run_exchange(start, out, kmax, rounds); }
  if (!strcmp(mode, "repair")) { if (!start) { fprintf(stderr, "repair needs --start\n"); return 2; } return run_repair(start, out, minout); }
  if (!strcmp(mode, "tabuw")) { if (iters < 0) { fprintf(stderr, "tabu needs --iters\n"); return 2; } return run_tabu_words(start, out, iters, target, climb, ten, tenr, noise, logevery); }
  if (!strcmp(mode, "tabu")) { if (iters < 0) { fprintf(stderr, "tabu needs --iters\n"); return 2; } return run_tabu(start, out, iters, target, climb, ten, tenr, noise, logevery); }
  fprintf(stderr, "unknown mode\n"); return 2;
}
