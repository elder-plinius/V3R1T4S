/* svdphist: side-0 short part of method D by a degree-histogram DP (see below); arithmetic (fold, addto, mulsmall,
   mulmod, canon, inv) copied from svdp.c, modulo the Mersenne prime 2^E-1, NL limbs.
   usage: svdphist D 0 N E < shifts   (stdin: K, then K lines of D ints)  ->  K lines, value in hex, like svdp. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <sys/resource.h>
#include <time.h>
typedef unsigned __int128 u128;
#ifndef NL
#define NL 10
#endif
typedef struct { uint64_t l[NL]; } mp;
static int E, TOPB, TOPL; /* bits of top limb */
static void fold(mp *a) { /* value = low E bits + (value >> E), repeated (2^E == 1 mod P); input < 2^(64*NL) */
  for (;;) { mp hi; int nz = 0;
    for (int i = 0; i < NL; i++) { int bit = E + 64 * i, w = bit / 64, s = bit % 64; uint64_t v = 0;
      if (w < NL) { v = a->l[w] >> s; if (s && w + 1 < NL) v |= a->l[w + 1] << (64 - s); } hi.l[i] = v; nz |= v != 0; }
    if (!nz) return;
    a->l[TOPL] &= ((uint64_t)1 << TOPB) - 1; for (int i = TOPL + 1; i < NL; i++) a->l[i] = 0;
    u128 c = 0; for (int i = 0; i < NL; i++) { c += (u128)a->l[i] + hi.l[i]; a->l[i] = (uint64_t)c; c >>= 64; } } }
static void addto(mp *a, const mp *b) { u128 c = 0; for (int i = 0; i < NL; i++) { c += (u128)a->l[i] + b->l[i]; a->l[i] = (uint64_t)c; c >>= 64; } fold(a); }
static void mulsmall(mp *r, const mp *a, uint64_t s) { /* a < 2^E */
  u128 c = 0; mp t; for (int i = 0; i < NL; i++) { c += (u128)a->l[i] * s; t.l[i] = (uint64_t)c; c >>= 64; }
  uint64_t ex = (uint64_t)c; fold(&t); /* t < 2^E; ex sits at bit 64*NL == bit (64*NL - E) mod P */
  if (ex) { int sh = 64 * NL - E; mp u; memset(&u, 0, sizeof u); u.l[sh / 64] = ex << (sh % 64); if (sh % 64) u.l[sh / 64 + 1] = ex >> (64 - sh % 64);
    u128 cc = 0; for (int i = 0; i < NL; i++) { cc += (u128)t.l[i] + u.l[i]; t.l[i] = (uint64_t)cc; cc >>= 64; } fold(&t); }
  *r = t; }
static void mulmod(mp *r, const mp *a, const mp *b) {
  uint64_t p[2 * NL + 1]; memset(p, 0, sizeof p);
  for (int i = 0; i < NL; i++) { if (!a->l[i]) continue; u128 c = 0;
    for (int j = 0; j < NL; j++) { c += (u128)a->l[i] * b->l[j] + p[i + j]; p[i + j] = (uint64_t)c; c >>= 64; }
    p[i + NL] += (uint64_t)c; }
  /* r = low E bits + (p >> E) */
  mp lo, hi; memset(&lo, 0, sizeof lo); memset(&hi, 0, sizeof hi);
  for (int i = 0; i <= TOPL; i++) lo.l[i] = p[i]; lo.l[TOPL] &= ((uint64_t)1 << TOPB) - 1;
  for (int i = 0; i < NL; i++) { int bit = E + 64 * i, w = bit / 64, s = bit % 64;
    uint64_t v = p[w] >> s; if (s && w + 1 < 2 * NL + 1) v |= p[w + 1] << (64 - s); hi.l[i] = v; }
  addto(&lo, &hi); *r = lo; }
static void canon(mp *a) { fold(a); /* if a == P (all E bits set) -> 0 */
  int all = 1; for (int i = 0; i < TOPL; i++) if (a->l[i] != ~(uint64_t)0) all = 0;
  if (a->l[TOPL] != (((uint64_t)1 << TOPB) - 1)) all = 0; if (all) memset(a, 0, sizeof *a); }
static void inv(mp *r, uint64_t x) { /* x^(P-2), P-2 = 2^E - 3: bits: E-1..2 ones, bit1 = 0, bit0 = 1 */
  mp b; memset(&b, 0, sizeof b); b.l[0] = x; mp acc; memset(&acc, 0, sizeof acc); acc.l[0] = 1;
  for (int i = E - 1; i >= 0; i--) { mulmod(&acc, &acc, &acc); if (i != 1) mulmod(&acc, &acc, &b); }
  canon(&acc); *r = acc; }


/* ---- svdphist (run 2026-11-26-0141): side-0 short part by a degree-histogram DP (Howroyd's GraphsByDegreeSeq,
   OEIS A295193), same interface and output as `svdp D 0 n E` (formula: histref.py, checked there == svdp per shift).
   Stage 1: add the n fixed points one at a time; state = histogram h (h_t vertices of current degree t <= D), value =
   labeled graphs with that histogram mod 2^E-1. States whose final deficiency must exceed Wmax are pruned.
   Stage 2: S(s) = prod s_j! sum_h G(h) [y^s] prod_t P_t(y)^{h_t}; the h are visited in lexicographic order (a trie),
   the partial product per class kept on a stack, and only the K requested shift coefficients are read at a leaf. */
static int D, NV, K, Wmax, cap[8], rad[8], Y;
static int sh[4096][8];
static mp invf[64];
#define KB 5
static inline int hget(uint64_t k, int t) { return (int)((k >> (KB * (D - t))) & 31); }
static inline uint64_t hone(int t) { return (uint64_t)1 << (KB * (D - t)); }
typedef struct { uint64_t *k; mp *v; size_t cap, n; } tab;
static void oom(void) { fprintf(stderr, "svdphist: out of memory\n"); exit(3); }
static void t_init(tab *h, size_t c) { h->cap = c; h->n = 0; h->k = calloc(c, 8); h->v = malloc(c * sizeof(mp)); if (!h->k || !h->v) oom(); }
static inline size_t hs(uint64_t k, size_t c) { k ^= k >> 33; k *= 0xff51afd7ed558ccdULL; k ^= k >> 33; return (size_t)(k & (c - 1)); }
static void t_add(tab *h, uint64_t key, const mp *v);
static void t_grow(tab *h) { tab g; t_init(&g, h->cap * 2);
  for (size_t i = 0; i < h->cap; i++) if (h->k[i]) t_add(&g, h->k[i] - 1, &h->v[i]);
  free(h->k); free(h->v); *h = g; }
static void t_add(tab *h, uint64_t key, const mp *v) {
  if (2 * (h->n + 1) > h->cap) t_grow(h);
  size_t i = hs(key, h->cap);
  while (h->k[i] && h->k[i] != key + 1) i = (i + 1) & (h->cap - 1);
  if (!h->k[i]) { h->k[i] = key + 1; h->v[i] = *v; h->n++; } else addto(&h->v[i], v); }
static long rss_mb(void) { struct rusage ru; getrusage(RUSAGE_SELF, &ru); return ru.ru_maxrss / 1024; }
static int minW(uint64_t key, int r) { /* lower bound on the final deficiency of any completion of this state */
  int cd = 0, amax = 0; for (int t = 0; t < D; t++) { int c = hget(key, t); cd += c * (D - t); amax += c * ((D - t) < r ? (D - t) : r); }
  int best = 0, rr = r * (r - 1) / 2;
  for (int a = 0; a <= amax && a <= D * r; a++) { int b = (D * r - a) / 2; if (b > rr) b = rr; if (a + b > best) best = a + b; }
  return cd + D * r - 2 * best; }
/* stage 1 */
static tab cur, nxt; static uint64_t ntrans; static mp curval; static uint64_t curkey; static int kk[8];
static uint64_t binom[32][32];
static void enum_k(int t, int e, uint64_t w, uint64_t key2) {
  if (t == D) { uint64_t k = key2 + hone(e); mp v; mulsmall(&v, &curval, w); t_add(&nxt, k, &v); ntrans++; return; }
  int c = hget(curkey, t);
  for (int k = 0; k <= c && e + k <= D; k++) enum_k(t + 1, e + k, w * binom[c][k], key2 - k * hone(t) + k * hone(t + 1)); }
/* stage 2 */
typedef struct { int n; int off[64]; int cidx[64][8]; mp coef[64]; } plist;
static plist PT[8];
static mp *stk; /* (D+1) polys of Y */
static void pmul(mp *dst, const mp *src, const plist *p) { /* dst = src * p, truncated at caps */
  memset(dst, 0, sizeof(mp) * Y);
  for (int z = 0; z < Y; z++) { const mp *a = &src[z]; uint64_t nz = 0; for (int q = 0; q < NL; q++) nz |= a->l[q]; if (!nz) continue;
    int zc[8], q = z; for (int j = 0; j < D; j++) { zc[j] = q % rad[j]; q /= rad[j]; }
    for (int i = 0; i < p->n; i++) { int ok = 1; for (int j = 0; j < D; j++) if (zc[j] + p->cidx[i][j] > cap[j]) { ok = 0; break; }
      if (!ok) continue; mp m; mulmod(&m, a, &p->coef[i]); addto(&dst[z + p->off[i]], &m); } } }
static int cmpk(const void *a, const void *b) { uint64_t x = *(const uint64_t *)a, y = *(const uint64_t *)b; return x < y ? -1 : x > y; }
static void units(int t, int j, int rem, int *c) { /* unit vectors c with sum (j+1) c_j == D - t, c_j <= cap_j */
  if (j == D) { if (rem) return; plist *p = &PT[t]; if (p->n >= 64) { fprintf(stderr, "plist full\n"); exit(2); }
    int off = 0, m = 1; mp cf; memset(&cf, 0, sizeof cf); cf.l[0] = 1;
    for (int q = 0; q < D; q++) { p->cidx[p->n][q] = c[q]; off += c[q] * m; m *= rad[q]; mulmod(&cf, &cf, &invf[c[q]]); }
    p->off[p->n] = off; p->coef[p->n] = cf; p->n++; return; }
  for (int x = 0; x <= cap[j] && x * (j + 1) <= rem; x++) { c[j] = x; units(t, j + 1, rem - x * (j + 1), c); } c[j] = 0; }

int main(int argc, char **argv) {
  if (argc < 5) { fprintf(stderr, "usage: svdphist D SIDE N E < shifts\n"); return 2; }
  D = atoi(argv[1]); int side = atoi(argv[2]); NV = atoi(argv[3]); E = atoi(argv[4]);
  if (side != 0 || D > 7 || NV > 31 || E > 64 * NL || 64 * NL - E < 1) { fprintf(stderr, "svdphist: side 0, D <= 7, N <= 31, E <= %d only\n", 64 * NL); return 2; }
  TOPL = (E - 1) / 64; TOPB = E - 64 * TOPL;
  int stats = getenv("SVDP_STATS") != NULL; clock_t t0 = clock();
  if (scanf("%d", &K) != 1 || K > 4096) return 2;
  Wmax = 0; for (int j = 0; j < D; j++) cap[j] = 0;
  for (int i = 0; i < K; i++) { int w = 0; for (int j = 0; j < D; j++) { if (scanf("%d", &sh[i][j]) != 1) return 2; if (sh[i][j] > cap[j]) cap[j] = sh[i][j]; w += (j + 1) * sh[i][j]; } if (w > Wmax) Wmax = w; }
  for (int i = 0; i < 32; i++) { binom[i][0] = 1; for (int j = 1; j <= i; j++) binom[i][j] = binom[i - 1][j - 1] + (j < i ? binom[i - 1][j] : 0); }
  memset(invf, 0, sizeof invf); invf[0].l[0] = 1;
  for (int i = 1; i < 64; i++) { mp iv; inv(&iv, i); mulmod(&invf[i], &invf[i - 1], &iv); canon(&invf[i]); }
  /* stage 1 */
  t_init(&cur, 1024); mp one; memset(&one, 0, sizeof one); one.l[0] = 1; t_add(&cur, (uint64_t)0, &one);
  for (int v = 0; v < NV; v++) {
    t_init(&nxt, 1024); ntrans = 0; size_t pruned = 0;
    for (size_t i = 0; i < cur.cap; i++) if (cur.k[i]) { curkey = cur.k[i] - 1; curval = cur.v[i]; enum_k(0, 0, 1, curkey); }
    free(cur.k); free(cur.v);
    /* prune states that cannot end with deficiency <= Wmax */
    tab kept; t_init(&kept, 1024);
    for (size_t i = 0; i < nxt.cap; i++) if (nxt.k[i]) { if (minW(nxt.k[i] - 1, NV - v - 1) > Wmax) pruned++; else t_add(&kept, nxt.k[i] - 1, &nxt.v[i]); }
    free(nxt.k); free(nxt.v); cur = kept;
    if (stats) fprintf(stderr, "step n=%d states=%zu pruned=%zu transitions=%llu rss=%ldMB t=%.2fs\n", v + 1, cur.n, pruned, (unsigned long long)ntrans, rss_mb(), (double)(clock() - t0) / CLOCKS_PER_SEC);
  }
  /* stage 2 */
  Y = 1; for (int j = 0; j < D; j++) { rad[j] = cap[j] + 1; Y *= rad[j]; }
  for (int t = 0; t < D; t++) { int c[8] = {0}; PT[t].n = 0; units(t, 0, D - t, c); }
  uint64_t *keys = malloc(cur.n * 8); mp *vals = malloc(cur.n * sizeof(mp)); size_t nk = 0;
  for (size_t i = 0; i < cur.cap; i++) if (cur.k[i]) keys[nk++] = cur.k[i] - 1;
  qsort(keys, nk, 8, cmpk);
  for (size_t i = 0; i < nk; i++) { size_t q = hs(keys[i], cur.cap); while (cur.k[q] != keys[i] + 1) q = (q + 1) & (cur.cap - 1); vals[i] = cur.v[q]; }
  free(cur.k); free(cur.v);
  int sidx[4096]; for (int i = 0; i < K; i++) { int z = 0, m = 1; for (int j = 0; j < D; j++) { z += sh[i][j] * m; m *= rad[j]; } sidx[i] = z; }
  int sw[4096]; for (int i = 0; i < K; i++) { sw[i] = 0; for (int j = 0; j < D; j++) sw[i] += (j + 1) * sh[i][j]; }
  /* stk[t] = poly after classes 0..t-1 (stk[0] = 1); tmp for repeated multiplication */
  stk = calloc((size_t)(D + 2) * Y, sizeof(mp)); mp *tmp = calloc(Y, sizeof(mp)); if (!stk || !tmp || !keys || !vals) oom();
  stk[0].l[0] = 1; mp *acc = calloc(K, sizeof(mp)); uint64_t prev = ~(uint64_t)0; uint64_t nmul = 0, leaves = 0;
  for (size_t i = 0; i < nk; i++) {
    uint64_t k = keys[i]; int cd = 0; for (int t = 0; t < D; t++) cd += hget(k, t) * (D - t);
    int any = 0; for (int s = 0; s < K; s++) if (sw[s] == cd) { any = 1; break; } if (!any) continue;
    int t0c = 0; if (prev != ~(uint64_t)0) while (t0c < D && hget(k, t0c) == hget(prev, t0c)) t0c++;
    for (int t = t0c; t < D; t++) { int c = hget(k, t); mp *src = &stk[(size_t)t * Y], *dst = &stk[(size_t)(t + 1) * Y];
      if (c == 0) { memcpy(dst, src, sizeof(mp) * Y); continue; }
      if (PT[t].n == 0) { memset(dst, 0, sizeof(mp) * Y); continue; }
      pmul(dst, src, &PT[t]); nmul++;
      for (int r = 1; r < c; r++) { memcpy(tmp, dst, sizeof(mp) * Y); pmul(dst, tmp, &PT[t]); nmul++; } }
    prev = k; leaves++;
    mp *fin = &stk[(size_t)D * Y];
    for (int s = 0; s < K; s++) if (sw[s] == cd) { mp m; mulmod(&m, &vals[i], &fin[sidx[s]]); addto(&acc[s], &m); } }
  for (int s = 0; s < K; s++) { mp v = acc[s]; for (int j = 0; j < D; j++) for (int x = 2; x <= sh[s][j]; x++) mulsmall(&v, &v, x);
    canon(&v); int top = NL - 1; while (top > 0 && !v.l[top]) top--; printf("%llx", (unsigned long long)v.l[top]);
    for (int i = top - 1; i >= 0; i--) printf("%016llx", (unsigned long long)v.l[i]); printf("\n"); }
  if (stats) fprintf(stderr, "stage2 histograms=%zu leaves=%llu polymuls=%llu Y=%d rss=%ldMB t=%.2fs\n", nk, (unsigned long long)leaves, (unsigned long long)nmul, Y, rss_mb(), (double)(clock() - t0) / CLOCKS_PER_SEC);
  return 0; }
