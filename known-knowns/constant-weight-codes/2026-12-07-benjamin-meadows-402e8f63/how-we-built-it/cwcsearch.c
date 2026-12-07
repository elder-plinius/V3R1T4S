/* cwcsearch: local search for binary constant-weight codes A(n,d,w).
 * Build with -DNW=1 (n <= 64) or -DNW=2 (n <= 128). Deterministic: all
 * randomness comes from --seed; all limits are iteration counts; no clock.
 *
 * Modes
 *   exchange : pool = weight-w words of the code's GF(2) span (if its dimension
 *              is <= --span-maxdim) and of up to --cosets cosets span+e_i, plus
 *              all one-swap neighbours of code words. Repeats "remove k, add k+1"
 *              exchanges for k = 0, 1, 2 until none applies (or --rounds).
 *   tabu     : conflict-minimising tabu search with bit-swap moves (weight kept).
 *              Starts from --start (or empty), grows to the current size + 1 by
 *              adding least-conflict random words, and drives conflicts to 0.
 *              With --climb it keeps growing after each success.
 *
 * Common options
 *   n d w --mode exchange|tabu --seed S --out FILE [--start FILE] [--log FILE]
 * exchange: [--span-maxdim 24] [--cosets 64] [--no-neighbours] [--rounds 1000000]
 * tabu    : --iters N [--target M] [--climb] [--tenure 10] [--tenure-rand 10]
 *           [--noise-permille 0] [--add-samples 2000] [--log-every 1000000] [--scan 1]
 *           --scan K: best move over K conflicting words per iteration (all if fewer)
 * Start/output files: one word per line as a 0/1 string. Output is sorted. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#ifndef NW
#define NW 1
#endif
typedef struct { uint64_t b[NW]; } word;

static int n, d, w, T; /* T = max allowed |x & y| */
static FILE *logf_ = NULL;
#define LOG(...) do { fprintf(stderr, __VA_ARGS__); if (logf_) { fprintf(logf_, __VA_ARGS__); fflush(logf_); } } while (0)

/* ---- RNG: splitmix64 seeding xoshiro256** ---- */
static uint64_t rs[4];
static uint64_t sm64(uint64_t *x) { uint64_t z = (*x += 0x9e3779b97f4a7c15ULL); z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL; z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL; return z ^ (z >> 31); }
static void rseed(uint64_t s) { for (int i = 0; i < 4; i++) rs[i] = sm64(&s); }
static inline uint64_t rotl(uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }
static uint64_t rnext(void) { uint64_t r = rotl(rs[1] * 5, 7) * 9, t = rs[1] << 17; rs[2] ^= rs[0]; rs[3] ^= rs[1]; rs[1] ^= rs[2]; rs[0] ^= rs[3]; rs[2] ^= t; rs[3] = rotl(rs[3], 45); return r; }
static uint64_t rbelow(uint64_t k) { /* unbiased */ uint64_t lim = UINT64_MAX - UINT64_MAX % k, r; do r = rnext(); while (r >= lim); return r % k; }

/* ---- word helpers ---- */
static inline int getbit(const word *x, int i) { return x->b[i >> 6] >> (i & 63) & 1; }
static inline void flip(word *x, int i) { x->b[i >> 6] ^= 1ULL << (i & 63); }
static inline int inter(const word *x, const word *y) { int s = 0; for (int k = 0; k < NW; k++) s += __builtin_popcountll(x->b[k] & y->b[k]); return s; }
static inline int wt(const word *x) { int s = 0; for (int k = 0; k < NW; k++) s += __builtin_popcountll(x->b[k]); return s; }
static inline int weq(const word *x, const word *y) { for (int k = 0; k < NW; k++) if (x->b[k] != y->b[k]) return 0; return 1; }
static int wcmp(const void *a, const void *b) { const word *x = a, *y = b; for (int i = 0; i < n; i++) { int u = getbit(x, i), v = getbit(y, i); if (u != v) return v - u; } return 0; }
static uint64_t whash(const word *x) { uint64_t h = 0x12345678abcdefULL; for (int k = 0; k < NW; k++) { uint64_t s = h ^ x->b[k]; h = sm64(&s); } return h; }
static word randword(void) { word x; memset(&x, 0, sizeof x); int c = 0; while (c < w) { int i = (int)rbelow(n); if (!getbit(&x, i)) { flip(&x, i); c++; } } return x; }

/* ---- hash set of words ---- */
typedef struct { word *k; uint8_t *used; size_t cap, cnt; } hset;
static void hs_init(hset *h, size_t cap) { h->cap = 1; while (h->cap < 2 * cap + 16) h->cap <<= 1; h->k = calloc(h->cap, sizeof(word)); h->used = calloc(h->cap, 1); h->cnt = 0; }
static void hs_free(hset *h) { free(h->k); free(h->used); }
static int hs_add(hset *h, const word *x); 
static void hs_grow(hset *h) { hset g; hs_init(&g, h->cap); for (size_t i = 0; i < h->cap; i++) if (h->used[i]) hs_add(&g, &h->k[i]); hs_free(h); *h = g; }
static int hs_add(hset *h, const word *x) { /* returns 1 if newly added */
  if (2 * (h->cnt + 1) > h->cap) hs_grow(h);
  size_t i = whash(x) & (h->cap - 1);
  while (h->used[i]) { if (weq(&h->k[i], x)) return 0; i = (i + 1) & (h->cap - 1); }
  h->used[i] = 1; h->k[i] = *x; h->cnt++; return 1;
}

/* ---- I/O ---- */
static word *readcode(const char *fn, long *m) {
  FILE *f = fopen(fn, "r"); if (!f) { LOG("cannot open %s\n", fn); exit(2); }
  word *C = NULL; long cap = 0; *m = 0; char *buf = NULL; size_t bl = 0; ssize_t len; long line = 0;
  while ((len = getline(&buf, &bl, f)) >= 0) {
    line++;
    while (len > 0 && (buf[len-1] == '\n' || buf[len-1] == '\r' || buf[len-1] == ' ')) buf[--len] = 0;
    if (len == 0 || buf[0] == '#') continue;
    if (len != n) { LOG("%s line %ld: length %zd != n\n", fn, line, len); exit(2); }
    word x; memset(&x, 0, sizeof x);
    for (int i = 0; i < n; i++) { if (buf[i] == '1') flip(&x, i); else if (buf[i] != '0') { LOG("%s line %ld: bad char\n", fn, line); exit(2); } }
    if (wt(&x) != w) { LOG("%s line %ld: weight != w\n", fn, line); exit(2); }
    if (*m == cap) { cap = cap ? 2 * cap : 1024; C = realloc(C, cap * sizeof(word)); }
    C[(*m)++] = x;
  }
  fclose(f); free(buf); return C;
}
static void writecode(const char *fn, word *C, long m) {
  word *S = malloc((m ? m : 1) * sizeof(word)); memcpy(S, C, m * sizeof(word)); qsort(S, m, sizeof(word), wcmp);
  char tmp[4096]; snprintf(tmp, sizeof tmp, "%s.tmp", fn);
  FILE *f = fopen(tmp, "w"); if (!f) { LOG("cannot write %s\n", tmp); exit(2); }
  char *s = malloc(n + 2);
  for (long i = 0; i < m; i++) { for (int j = 0; j < n; j++) s[j] = '0' + getbit(&S[i], j); s[n] = '\n'; s[n+1] = 0; fputs(s, f); }
  fclose(f); rename(tmp, fn); free(s); free(S);
}
static int validcode(word *C, long m) { /* independent full check */
  for (long i = 0; i < m; i++) { if (wt(&C[i]) != w) return 0; for (long j = i + 1; j < m; j++) if (inter(&C[i], &C[j]) > T) return 0; }
  return 1;
}

/* =================== exchange mode =================== */
typedef struct { word x; int cnt; int bl[3]; int dirty; } pword;
static word *C; static long m, ccap; static uint8_t *alive;
static pword *P; static long np;

static void pool_add_span(int maxdim, int ncosets, hset *seen) {
  /* row-reduce the code words to a basis */
  word *B = malloc((n + 1) * sizeof(word)); int piv[NW * 64 + 1]; int k = 0;
  for (long i = 0; i < m && k < n; i++) {
    word x = C[i];
    for (int r = 0; r < k; r++) if (getbit(&x, piv[r])) for (int q = 0; q < NW; q++) x.b[q] ^= B[r].b[q];
    int p = -1; for (int j = 0; j < n; j++) if (getbit(&x, j)) { p = j; break; }
    if (p < 0) continue;
    for (int r = 0; r < k; r++) if (getbit(&B[r], p)) for (int q = 0; q < NW; q++) B[r].b[q] ^= x.b[q];
    B[k] = x; piv[k++] = p;
  }
  LOG("span dimension %d\n", k);
  if (k > maxdim) { LOG("span dimension %d > --span-maxdim %d: span/coset enumeration skipped\n", k, maxdim); free(B); return; }
  /* coset leaders: 0 and unit vectors e_j for non-pivot j (each gives a distinct coset) */
  int nlead = 1; int lead[NW * 64 + 1]; lead[0] = -1;
  for (int j = 0; j < n && nlead < 1 + ncosets; j++) { int isp = 0; for (int r = 0; r < k; r++) if (piv[r] == j) isp = 1; if (!isp) lead[nlead++] = j; }
  long added = 0;
  for (int c = 0; c < nlead; c++) {
    word x; memset(&x, 0, sizeof x); if (lead[c] >= 0) flip(&x, lead[c]);
    for (uint64_t g = 0; ; g++) { /* Gray code walk over 2^k combinations */
      if (wt(&x) == w && hs_add(seen, &x)) { P = realloc(P, (np + 1) * sizeof(pword)); P[np].x = x; P[np].cnt = 0; P[np].dirty = 1; np++; added++; }
      if (k == 0 || g + 1 == (1ULL << k)) break;
      int r = __builtin_ctzll(g + 1);
      for (int q = 0; q < NW; q++) x.b[q] ^= B[r].b[q];
    }
  }
  LOG("span+cosets: %d cosets enumerated, %ld new weight-%d pool words\n", nlead, added, w);
  free(B);
}
static void pool_add_neighbours(hset *seen) {
  long added = 0;
  for (long i = 0; i < m; i++) {
    int on[NW * 64], off[NW * 64], a = 0, b = 0;
    for (int j = 0; j < n; j++) { if (getbit(&C[i], j)) on[a++] = j; else off[b++] = j; }
    for (int p = 0; p < a; p++) for (int q = 0; q < b; q++) {
      word y = C[i]; flip(&y, on[p]); flip(&y, off[q]);
      if (hs_add(seen, &y)) { P = realloc(P, (np + 1) * sizeof(pword)); P[np].x = y; P[np].cnt = 0; P[np].dirty = 1; np++; added++; }
    }
  }
  LOG("one-swap neighbours: %ld new pool words\n", added);
}
static void recompute(pword *p) {
  p->cnt = 0;
  for (long i = 0; i < m; i++) if (alive[i] && inter(&p->x, &C[i]) > T) { if (p->cnt < 3) p->bl[p->cnt] = (int)i; p->cnt++; }
  p->dirty = 0;
}
static long csize(void) { long s = 0; for (long i = 0; i < m; i++) s += alive[i]; return s; }
static void apply(const int *rem, int k, word *add, int k1) {
  for (int r = 0; r < k; r++) alive[rem[r]] = 0;
  for (int a = 0; a < k1; a++) { if (m == ccap) { ccap *= 2; C = realloc(C, ccap * sizeof(word)); alive = realloc(alive, ccap); } C[m] = add[a]; alive[m] = 1; m++; }
  for (long i = 0; i < np; i++) {
    pword *p = &P[i]; if (p->cnt < 0) continue; /* cnt < 0: now in code */
    int isin = 0; for (int a = 0; a < k1; a++) if (weq(&p->x, &add[a])) isin = 1;
    if (isin) { p->cnt = -1; continue; }
    int lost = 0, gained = 0;
    for (int r = 0; r < k; r++) if (inter(&p->x, &C[rem[r]]) > T) lost++;
    for (int a = 0; a < k1; a++) if (inter(&p->x, &add[a]) > T) gained++;
    if (lost || gained) { p->cnt += gained - lost; if (p->cnt <= 3) p->dirty = 1; }
  }
  for (int r = 0; r < k; r++) { /* the removed words become pool words again */
    P = realloc(P, (np + 1) * sizeof(pword)); P[np].x = C[rem[r]]; P[np].cnt = 0; P[np].dirty = 1; np++;
  }
}
static int compat(const word *a, const word *b) { return inter(a, b) <= T; }
static void shuffle_idx(long *ix, long k) { for (long i = k - 1; i > 0; i--) { long j = (long)rbelow(i + 1), t = ix[i]; ix[i] = ix[j]; ix[j] = t; } }

static int try_k0(void) {
  long *ix = malloc(np * sizeof(long)); long c = 0;
  for (long i = 0; i < np; i++) { if (P[i].dirty && P[i].cnt >= 0) recompute(&P[i]); if (P[i].cnt == 0) ix[c++] = i; }
  shuffle_idx(ix, c); int done = 0;
  for (long t = 0; t < c; t++) { pword *p = &P[ix[t]]; if (p->dirty) recompute(p); if (p->cnt == 0) { word a = p->x; apply(NULL, 0, &a, 1); done++; } }
  free(ix); return done;
}
static int try_k1(void) {
  /* 1-tight words grouped by blocker */
  long *ix = malloc(np * sizeof(long)); long c = 0;
  for (long i = 0; i < np; i++) { if (P[i].dirty && P[i].cnt >= 0) recompute(&P[i]); if (P[i].cnt == 1) ix[c++] = i; }
  shuffle_idx(ix, c);
  /* sort indices by blocker (stable on shuffled order via counting) */
  long *cnt = calloc(m + 1, sizeof(long)), *ord = malloc((c ? c : 1) * sizeof(long));
  for (long t = 0; t < c; t++) cnt[P[ix[t]].bl[0] + 1]++;
  for (long i = 0; i < m; i++) cnt[i + 1] += cnt[i];
  long *pos = malloc((m + 1) * sizeof(long)); memcpy(pos, cnt, (m + 1) * sizeof(long));
  for (long t = 0; t < c; t++) ord[pos[P[ix[t]].bl[0]]++] = ix[t];
  int found = 0;
  for (long b = 0; b < m && !found; b++) {
    long s = cnt[b], e = cnt[b + 1]; if (e - s < 2) continue;
    for (long u = s; u < e && !found; u++) for (long v = u + 1; v < e && !found; v++)
      if (compat(&P[ord[u]].x, &P[ord[v]].x)) { int rem = (int)b; word add[2] = { P[ord[u]].x, P[ord[v]].x }; apply(&rem, 1, add, 2); found = 1; }
  }
  free(ix); free(cnt); free(ord); free(pos); return found;
}
static int try_k2(long maxgroup) {
  /* for each blocker pair {c1,c2} of a 2-tight word, gather words whose blockers lie in {c1,c2}; find 3 mutually compatible */
  long *two = malloc(np * sizeof(long)); long c2 = 0;
  for (long i = 0; i < np; i++) { if (P[i].dirty && P[i].cnt >= 0) recompute(&P[i]); if (P[i].cnt == 2) two[c2++] = i; }
  shuffle_idx(two, c2);
  /* index of 1-tight words by blocker */
  long *cnt = calloc(m + 1, sizeof(long)); long c1 = 0;
  for (long i = 0; i < np; i++) if (P[i].cnt == 1) { cnt[P[i].bl[0] + 1]++; c1++; }
  for (long i = 0; i < m; i++) cnt[i + 1] += cnt[i];
  long *one = malloc((c1 ? c1 : 1) * sizeof(long)), *pos = malloc((m + 1) * sizeof(long)); memcpy(pos, cnt, (m + 1) * sizeof(long));
  for (long i = 0; i < np; i++) if (P[i].cnt == 1) one[pos[P[i].bl[0]]++] = i;
  hset donepairs; hs_init(&donepairs, 1024);
  long *grp = malloc(maxgroup * sizeof(long)); int found = 0;
  for (long t = 0; t < c2 && !found; t++) {
    int a = P[two[t]].bl[0], b = P[two[t]].bl[1]; if (a > b) { int z = a; a = b; b = z; }
    word key; memset(&key, 0, sizeof key); key.b[0] = ((uint64_t)a << 32) | (uint64_t)b;
    if (!hs_add(&donepairs, &key)) continue;
    long g = 0;
    for (long u = t; u < c2 && g < maxgroup; u++) { int x = P[two[u]].bl[0], y = P[two[u]].bl[1]; if ((x == a && y == b) || (x == b && y == a)) grp[g++] = two[u]; }
    for (long u = cnt[a]; u < cnt[a + 1] && g < maxgroup; u++) grp[g++] = one[u];
    for (long u = cnt[b]; u < cnt[b + 1] && g < maxgroup; u++) grp[g++] = one[u];
    if (g < 3) continue;
    for (long i = 0; i < g && !found; i++) for (long j = i + 1; j < g && !found; j++) {
      if (!compat(&P[grp[i]].x, &P[grp[j]].x)) continue;
      for (long k = j + 1; k < g && !found; k++)
        if (compat(&P[grp[i]].x, &P[grp[k]].x) && compat(&P[grp[j]].x, &P[grp[k]].x)) {
          int rem[2] = { a, b }; word add[3] = { P[grp[i]].x, P[grp[j]].x, P[grp[k]].x };
          /* a 1-tight word blocked by a and another by b only: removal of both still valid */
          apply(rem, 2, add, 3); found = 1;
        }
    }
  }
  hs_free(&donepairs); free(two); free(cnt); free(one); free(pos); free(grp); return found;
}
static int run_exchange(const char *start, const char *out, int maxdim, int ncos, int neigh, long rounds) {
  C = readcode(start, &m); ccap = m + 1024; C = realloc(C, ccap * sizeof(word)); alive = malloc(ccap); memset(alive, 1, ccap);
  if (!validcode(C, m)) { LOG("start code is not a valid code\n"); return 2; }
  long m0 = m; LOG("start size %ld\n", m0);
  hset seen; hs_init(&seen, m * 64); for (long i = 0; i < m; i++) hs_add(&seen, &C[i]);
  pool_add_span(maxdim, ncos, &seen);
  if (neigh) pool_add_neighbours(&seen);
  LOG("pool size %ld\n", np);
  for (long r = 0; r < rounds; r++) {
    int a = try_k0(); if (a) { LOG("round %ld: k=0 added %d -> size %ld\n", r, a, csize()); continue; }
    if (try_k1()) { LOG("round %ld: remove 1 add 2 -> size %ld\n", r, csize()); continue; }
    if (try_k2(400)) { LOG("round %ld: remove 2 add 3 -> size %ld\n", r, csize()); continue; }
    LOG("round %ld: no exchange applies\n", r); break;
  }
  long k = 0; for (long i = 0; i < m; i++) if (alive[i]) C[k++] = C[i]; m = k;
  if (!validcode(C, m)) { LOG("INTERNAL ERROR: result invalid\n"); return 3; }
  writecode(out, C, m); LOG("final size %ld (start %ld) written to %s\n", m, m0, out);
  return 0;
}

/* =================== tabu mode =================== */
static int *cc; static long *clist, *cpos, nconf; static long totconf; static int32_t *tabu; static int *Iv;
static void cl_add(long i) { if (cpos[i] < 0) { cpos[i] = nconf; clist[nconf++] = i; } }
static void cl_del(long i) { if (cpos[i] >= 0) { long p = cpos[i], l = clist[--nconf]; clist[p] = l; cpos[l] = p; cpos[i] = -1; } }
static long M, Mcap;
static void tabu_alloc(long cap) {
  Mcap = cap; C = realloc(C, cap * sizeof(word)); cc = realloc(cc, cap * sizeof(int)); clist = realloc(clist, cap * sizeof(long));
  cpos = realloc(cpos, cap * sizeof(long)); tabu = realloc(tabu, (size_t)cap * n * sizeof(int32_t)); Iv = realloc(Iv, cap * sizeof(int));
}
static void tabu_rebuild(void) {
  totconf = 0; nconf = 0;
  for (long i = 0; i < M; i++) { cc[i] = 0; cpos[i] = -1; }
  for (long i = 0; i < M; i++) for (long j = i + 1; j < M; j++) if (inter(&C[i], &C[j]) > T) { cc[i]++; cc[j]++; totconf++; }
  for (long i = 0; i < M; i++) if (cc[i]) cl_add(i);
}
static void tabu_addword(long samples) {
  word best; memset(&best, 0, sizeof best); int bc = -1;
  for (long s = 0; s < samples; s++) {
    word x = randword(); int c = 0;
    for (long j = 0; j < M && (bc < 0 || c < bc); j++) if (inter(&x, &C[j]) > T) c++;
    if (bc < 0 || c < bc) { bc = c; best = x; if (c == 0) break; }
  }
  if (M == Mcap) tabu_alloc(2 * Mcap);
  C[M] = best; cc[M] = 0; cpos[M] = -1; for (int j = 0; j < n; j++) tabu[(size_t)M * n + j] = 0;
  for (long j = 0; j < M; j++) if (inter(&best, &C[j]) > T) { cc[M]++; cc[j]++; totconf++; cl_add(j); }
  if (cc[M]) cl_add(M);
  M++;
}
static long scan = 1;
/* best move (positions a in x -> b not in x) for word i; returns delta in *bd */
static void eval_word(long i, long it, int noise, int *ra, int *rb, int *rd) {
    word *x = &C[i];
    int on[NW * 64], off[NW * 64], na = 0, nb = 0, ia[NW * 64], ib[NW * 64];
    for (int j = 0; j < n; j++) { if (getbit(x, j)) { ia[j] = na; on[na++] = j; } else { ib[j] = nb; off[nb++] = j; } }
    static int *D = NULL; static int Dsz = 0; if (Dsz < na * nb) { Dsz = na * nb; D = realloc(D, Dsz * sizeof(int)); }
    memset(D, 0, na * nb * sizeof(int));
    for (long j = 0; j < M; j++) {
      if (j == i) continue;
      int I = inter(x, &C[j]);
      if (I == T || I == T + 1) {
        int A[NW * 64], Bv[NW * 64], ka = 0, kb = 0, sg = (I == T) ? 1 : -1;
        for (int q = 0; q < NW; q++) {
          uint64_t ua = (I == T) ? (x->b[q] & ~C[j].b[q]) : (x->b[q] & C[j].b[q]);
          uint64_t ub = (I == T) ? (~x->b[q] & C[j].b[q]) : (~x->b[q] & ~C[j].b[q]);
          while (ua) { int z = __builtin_ctzll(ua); ua &= ua - 1; A[ka++] = ia[q * 64 + z]; }
          while (ub) { int z = __builtin_ctzll(ub); ub &= ub - 1; if (q * 64 + z < n) Bv[kb++] = ib[q * 64 + z]; }
        }
        for (int p = 0; p < ka; p++) for (int r = 0; r < kb; r++) D[A[p] * nb + Bv[r]] += sg;
      }
    }
    int ba = -1, bb = -1, bd = 1 << 30; long ties = 0;
    if (noise > 0 && (int)rbelow(1000) < noise) { ba = (int)rbelow(na); bb = (int)rbelow(nb); bd = D[ba * nb + bb]; }
    else {
      for (int p = 0; p < na; p++) for (int r = 0; r < nb; r++) {
        int dl = D[p * nb + r];
        int istabu = tabu[(size_t)i * n + on[p]] >= it || tabu[(size_t)i * n + off[r]] >= it;
        if (istabu && totconf + dl > 0) continue;
        if (dl < bd) { bd = dl; ba = p; bb = r; ties = 1; }
        else if (dl == bd && rbelow(++ties) == 0) { ba = p; bb = r; }
      }
      if (ba < 0) { ba = (int)rbelow(na); bb = (int)rbelow(nb); bd = D[ba * nb + bb]; }
    }
    *ra = on[ba]; *rb = off[bb]; *rd = bd;
}
static int run_tabu(const char *start, const char *out, long iters, long target, int climb, int ten, int tenr, int noise, long samples, long logevery) {
  if (start) C = readcode(start, &M); else M = 0;
  if (start && !validcode(C, M)) { LOG("start code is not a valid code\n"); return 2; }
  long m0 = M; tabu_alloc(M + 1024); memset(tabu, 0, (size_t)Mcap * n * sizeof(int32_t));
  if (target <= 0) target = M + 1;
  LOG("start size %ld, target %ld%s\n", m0, target, climb ? " (climb)" : "");
  tabu_rebuild();
  long best = 0; word *bestC = NULL;
  if (totconf == 0 && M > 0) { best = M; bestC = malloc(M * sizeof(word)); memcpy(bestC, C, M * sizeof(word)); }
  while (M < target) tabu_addword(samples);
  long bestconf = totconf;
  for (long it = 1; it <= iters; it++) {
    if (totconf == 0) {
      if (!validcode(C, M)) { LOG("INTERNAL ERROR at iter %ld\n", it); return 3; }
      best = M; bestC = realloc(bestC, M * sizeof(word)); memcpy(bestC, C, M * sizeof(word));
      writecode(out, bestC, best); LOG("iter %ld: size %ld found, written to %s\n", it, best, out);
      if (!climb) break;
      tabu_addword(samples); bestconf = totconf; continue;
    }
    /* evaluate --scan K conflicting words (all if fewer); best non-tabu move over them */
    long bi = -1; int ba = -1, bb = -1, bd = 1 << 30; long ties = 0;
    int K = scan < nconf ? scan : (int)nconf;
    for (int sidx = 0; sidx < K; sidx++) {
      long i = (K == nconf && scan > 1) ? clist[sidx] : clist[rbelow(nconf)];
      int la, lb2, ld; eval_word(i, it, noise, &la, &lb2, &ld);
      if (ld < bd) { bd = ld; bi = i; ba = la; bb = lb2; ties = 1; }
      else if (ld == bd && rbelow(++ties) == 0) { bi = i; ba = la; bb = lb2; }
    }
    long i = bi; word *x = &C[i];
    for (long j = 0; j < M; j++) Iv[j] = (j == i) ? -1 : inter(x, &C[j]);
    int a = ba, b = bb;
    /* apply: update conflict counts using stored intersections */
    word nx = *x; flip(&nx, a); flip(&nx, b);
    for (long j = 0; j < M; j++) {
      if (j == i) continue;
      int I0 = Iv[j], I1 = I0 - getbit(&C[j], a) + getbit(&C[j], b);
      int c0 = I0 > T, c1 = I1 > T;
      if (c0 != c1) { if (c1) { cc[i]++; cc[j]++; totconf++; cl_add(j); } else { cc[i]--; cc[j]--; totconf--; if (!cc[j]) cl_del(j); } }
    }
    C[i] = nx; if (cc[i]) cl_add(i); else cl_del(i);
    int tt = ten + (tenr > 0 ? (int)rbelow(tenr + 1) : 0);
    tabu[(size_t)i * n + a] = (int32_t)(it + tt); tabu[(size_t)i * n + b] = (int32_t)(it + tt);
    if (totconf < bestconf) bestconf = totconf;
    if (logevery > 0 && it % logevery == 0) LOG("iter %ld: size %ld conflicts %ld (best %ld at this size)\n", it, M, totconf, bestconf);
  }
  if (best > 0 && best > m0) LOG("final: best size %ld (start %ld) in %s\n", best, m0, out);
  else { LOG("final: no code larger than start (%ld); least conflicts at size %ld was %ld\n", m0, M, bestconf); if (m0 > 0) writecode(out, bestC ? bestC : C, bestC ? best : m0); }
  return 0;
}

int main(int argc, char **argv) {
  if (argc < 4) { fprintf(stderr, "usage: see source header\n"); return 2; }
  n = atoi(argv[1]); d = atoi(argv[2]); w = atoi(argv[3]);
  if (n < 2 || n > NW * 64 || w < 1 || w >= n || d < 2) { fprintf(stderr, "bad n/d/w for NW=%d\n", NW); return 2; }
  T = w - (d + 1) / 2;
  const char *mode = NULL, *start = NULL, *out = NULL, *logfn = NULL; long seed = -1, iters = -1, target = 0, samples = 2000, logevery = 1000000, rounds = 1000000;
  int climb = 0, ten = 10, tenr = 10, noise = 0, maxdim = 24, ncos = 64, neigh = 1;
  for (int i = 4; i < argc; i++) {
    const char *a = argv[i]; const char *v = i + 1 < argc ? argv[i + 1] : NULL;
#define OPT(s) (!strcmp(a, s) && v && (i++, 1))
    if (OPT("--mode")) mode = v; else if (OPT("--start")) start = v; else if (OPT("--out")) out = v; else if (OPT("--log")) logfn = v;
    else if (OPT("--seed")) seed = atol(v); else if (OPT("--iters")) iters = atol(v); else if (OPT("--target")) target = atol(v);
    else if (OPT("--tenure")) ten = atoi(v); else if (OPT("--tenure-rand")) tenr = atoi(v); else if (OPT("--noise-permille")) noise = atoi(v);
    else if (OPT("--add-samples")) samples = atol(v); else if (OPT("--log-every")) logevery = atol(v); else if (OPT("--rounds")) rounds = atol(v); else if (OPT("--scan")) scan = atol(v);
    else if (OPT("--span-maxdim")) maxdim = atoi(v); else if (OPT("--cosets")) ncos = atoi(v);
    else if (!strcmp(a, "--climb")) climb = 1; else if (!strcmp(a, "--no-neighbours")) neigh = 0;
    else { fprintf(stderr, "bad option %s\n", a); return 2; }
  }
  if (!mode || !out || seed < 0) { fprintf(stderr, "--mode, --out and --seed are required\n"); return 2; }
  if (logfn) logf_ = fopen(logfn, "a");
  LOG("cwcsearch NW=%d n=%d d=%d w=%d mode=%s seed=%ld start=%s\n", NW, n, d, w, mode, seed, start ? start : "(empty)");
  rseed((uint64_t)seed);
  if (!strcmp(mode, "exchange")) { if (!start) { fprintf(stderr, "exchange needs --start\n"); return 2; } return run_exchange(start, out, maxdim, ncos, neigh, rounds); }
  if (!strcmp(mode, "tabu")) { if (iters < 0) { fprintf(stderr, "tabu needs --iters\n"); return 2; } return run_tabu(start, out, iters, target, climb, ten, tenr, noise, samples, logevery); }
  fprintf(stderr, "unknown mode\n"); return 2;
}
