// hunt: iterated local search for binary constant weight codes over the WHOLE word space.
//
// The conflict graph (all weight-w words of length n, two words adjacent when their distance
// is below d) is never stored: the neighbours of a word are generated on the fly (swap up to
// d/2-1 ones with zeros), and one counter per word of the space (tau = number of code words
// it conflicts with) is kept in memory. Moves: free insertions, (1,2)-swaps, and forced
// insertions of a low-conflict word (plateau walk), as in ARW iterated local search.
//
// On top of the earlier hunt.c (removed; see search/README.md):
//  - candidate buckets: every word outside the code with 1..KB conflicts sits in a bucket by its
//    conflict count, so a forced insertion draws uniformly from the cheapest words of the whole
//    space (idea from Masoud's hunt_cached_buckets.c) -- kept here without the full adjacency
//    table, so memory stays at 10 bytes per word of the space;
//  - optional neighbour cache when C(n,w) * neighbours * 8 bytes fits in CACHE_GB (default 4);
//  - search profiles (how deep a plateau walk may sink before it is undone, periodic return to
//    the best code);
//  - optional plateau snapshots for a later exact repair (SNAP=prefix, one file every SNAP_SECS).
//
// Usage: hunt3 n d w code.txt out.txt seconds seed [profile 0..3]
//   code.txt  start code, one hex word per line (bit i = coordinate i); may be non-maximal
//   out.txt   best code found (written only when it is larger than the start)
// Prints: start <size> best <size> iters <count>
// Limits: n <= 64, C(n,w) below 2^32 with about 10 bytes per word of the space in memory.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

typedef uint64_t W;  // a word: bit i = coordinate i, n <= 64

static int n, w, d, t, rmax;
static W base[65536];
static uint16_t rlow[65536];
static uint64_t NV;
static uint16_t *tau;
enum { KB = 6 };
static uint32_t *bslot; static W *bk[KB + 1]; static long bn[KB + 1], bcap[KB + 1];
static W *cache; static uint64_t D;
static int32_t *pos;
static W *sol; static int ns; static long capsol;
static W *B1, *B2;
static W *dirty; static long nd, capd;
static W *lg; static long nl, capl; static int logging;
static uint64_t rs;

static uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static uint64_t binom(int a, int b) { if (b < 0 || b > a) return 0; unsigned __int128 r = 1; for (int i = 1; i <= b; i++) r = r * (a - b + i) / i; return r >> 64 ? UINT64_MAX : (uint64_t)r; }

// Rank of a word among all weight-w words. Up to 32 bits: two table lookups. Longer words: the
// colex rank sum C(p_i, i+1) over the positions p_i of the ones, taken a byte at a time.
static uint32_t (*TB)[256][34]; static uint8_t pc8[256];
static inline W rk(W x) {
  if (n <= 32) return base[x >> 16] + rlow[x & 0xffff];
  uint32_t acc = 0; int k = 0;
  for (int c = 0; c < 8; c++) { unsigned b = x >> (8 * c) & 255; acc += TB[c][b][k]; k += pc8[b]; }
  return acc;
}

static void init_rank(void) {
  NV = binom(n, w);
  if (n <= 32) {
    static uint16_t cnt[17];
    for (W lo = 0; lo < 65536; lo++) rlow[lo] = cnt[__builtin_popcountll(lo)]++;
    int hb = n > 16 ? n - 16 : 0, lb = n > 16 ? 16 : n; uint64_t acc = 0;
    for (W hi = 0; hi < ((W)1 << hb); hi++) { base[hi] = (W)acc; acc += binom(lb, w - __builtin_popcountll(hi)); }
    return;
  }
  TB = calloc(8, sizeof *TB);
  for (int b = 0; b < 256; b++) pc8[b] = (uint8_t)__builtin_popcount(b);
  for (int c = 0; c < 8; c++) for (int b = 0; b < 256; b++) for (int k = 0; k <= w && k < 34; k++) {
    uint64_t v = 0; int i = 0;
    for (int j = 0; j < 8; j++) if (b >> j & 1) { v += binom(8 * c + j, k + i + 1); i++; }
    TB[c][b][k] = (uint32_t)v;
  }
}

static W *om, *zm;
// masks of all r-subsets of the positions in lst
static int subsets(const int *lst, int c, int r, W *out) {
  int idx[8], m = 0; if (r > c) return 0;
  for (int i = 0; i < r; i++) idx[i] = i;
  for (;;) {
    W mk = 0; for (int i = 0; i < r; i++) mk |= (W)1 << lst[idx[i]]; out[m++] = mk;
    int i = r - 1; while (i >= 0 && idx[i] == c - r + i) i--;
    if (i < 0) break;
    idx[i]++; for (int j = i + 1; j < r; j++) idx[j] = idx[j - 1] + 1;
  }
  return m;
}

// every word in conflict with x (1..rmax swaps of a one with a zero)
static int gen(W x, W *buf) {
  int o[64], z[64], no = 0, nz = 0, c = 0;
  for (int i = 0; i < n; i++) if (x >> i & 1) o[no++] = i; else z[nz++] = i;
  for (int r = 1; r <= rmax; r++) {
    int a = subsets(o, no, r, om), b = subsets(z, nz, r, zm);
    for (int i = 0; i < a; i++) { W y = x ^ om[i]; for (int j = 0; j < b; j++) buf[c++] = y | zm[j]; }
  }
  return c;
}

static inline const W *nbr(W x, W *buf) { if (cache) return cache + (uint64_t)rk(x) * D; gen(x, buf); return buf; }

static inline void bk_add(int k, W x, W r) {
  if (bn[k] == bcap[k]) { bcap[k] = bcap[k] ? bcap[k] * 2 : 1 << 16; bk[k] = realloc(bk[k], bcap[k] * sizeof(W)); }
  bslot[r] = (uint32_t)bn[k]; bk[k][bn[k]++] = x;
}
static inline void bk_del(int k, W r) {
  uint32_t s = bslot[r]; W last = bk[k][--bn[k]];
  bk[k][s] = last; bslot[rk(last)] = s;
}

static void push_dirty(W u) { if (nd == capd) { capd *= 2; dirty = realloc(dirty, capd * sizeof(W)); } dirty[nd++] = u; }
static void push_log(W u) { if (nl == capl) { capl *= 2; lg = realloc(lg, capl * sizeof(W)); } lg[nl++] = u; }

static void add(W x) {
  if (logging) push_log(x);
  if (ns == capsol) { capsol *= 2; sol = realloc(sol, capsol * sizeof(W)); }
  pos[rk(x)] = ns; sol[ns++] = x;
  const W *nb = nbr(x, B1);
  for (uint64_t i = 0; i < D; i++) {
    W y = nb[i], r = rk(y); int o = tau[r]++;
    if (o <= KB) { if (o) bk_del(o, r); if (o < KB) bk_add(o + 1, y, r); }
  }
}
static void rem(W x) {
  if (logging) push_log(x);
  W r = rk(x); int p = pos[r]; pos[r] = -1; sol[p] = sol[--ns]; if (p < ns) pos[rk(sol[p])] = p;
  const W *nb = nbr(x, B1);
  for (uint64_t i = 0; i < D; i++) {
    W y = nb[i], r = rk(y); int o = tau[r]--;
    if (o <= KB + 1) { if (o <= KB) bk_del(o, r); if (o > 1) bk_add(o - 1, y, r); if (o <= 2) push_dirty(y); }
  }
}

// free insertions and (1,2)-swaps until the dirty list is empty
static void local(void) {
  while (nd) {
    W u = dirty[--nd], ru = rk(u);
    if (pos[ru] >= 0) continue;
    if (tau[ru] == 0) { add(u); continue; }
    if (tau[ru] != 1) continue;
    const W *nb = nbr(u, B2); int found = 0; W x = 0;
    for (uint64_t i = 0; i < D; i++) if (pos[rk(nb[i])] >= 0) { x = nb[i]; found = 1; break; }
    if (!found) continue;
    nb = nbr(x, B2);
    for (uint64_t i = 0; i < D; i++) {
      W y = nb[i]; if (y == u) continue;
      W ry = rk(y);
      if (pos[ry] < 0 && tau[ry] == 1 && __builtin_popcountll(u & y) <= t) { rem(x); add(u); add(y); break; }
    }
  }
}

static W random_neighbour(W x) {
  int o[64], z[64], no = 0, nz = 0;
  for (int i = 0; i < n; i++) if (x >> i & 1) o[no++] = i; else z[nz++] = i;
  int r = rmax; if (rmax > 1 && rnd() % 4 == 0) r = 1 + rnd() % rmax;
  if (r > no) r = no; if (r > nz) r = nz;
  for (int i = 0; i < r; i++) {
    int a = i + rnd() % (no - i), b = i + rnd() % (nz - i), s;
    s = o[i]; o[i] = o[a]; o[a] = s; s = z[i]; z[i] = z[b]; z[b] = s;
    x ^= ((W)1 << o[i]) | ((W)1 << z[i]);
  }
  return x;
}

static void save(const char *path, const W *c, int m) {
  char tmp[1024]; snprintf(tmp, sizeof tmp, "%s.tmp", path);
  FILE *o = fopen(tmp, "w"); if (!o) return;
  fprintf(o, "$BASE=16\n"); for (int i = 0; i < m; i++) fprintf(o, "%0*llX\n", (n + 3) / 4 < 8 ? 8 : (n + 3) / 4, (unsigned long long)c[i]);
  fclose(o); rename(tmp, path);
}

int main(int argc, char **argv) {
  if (argc < 8) { fprintf(stderr, "usage: hunt3 n d w code.txt out.txt seconds seed [profile 0..3]\n"); return 2; }
  n = atoi(argv[1]); d = atoi(argv[2]); w = atoi(argv[3]); t = w - d / 2; rmax = d / 2 - 1;
  const char *outp = argv[5]; double tlim = atof(argv[6]); rs = strtoull(argv[7], 0, 10) * 2654435761ULL + 88172645463325252ULL;
  if (n > 64 || n < 2 || w < 1 || w >= n || rmax < 1 || rmax > 6) { fprintf(stderr, "bad parameters\n"); return 2; }
  init_rank();
  if (NV >> 32) { fprintf(stderr, "space too large: C(n,w) must be below 2^32\n"); return 2; }
  { uint64_t mx = 1; for (int r = 1; r <= rmax; r++) { if (binom(w, r) > mx) mx = binom(w, r); if (binom(n - w, r) > mx) mx = binom(n - w, r); }
    om = malloc((mx + 1) * sizeof(W)); zm = malloc((mx + 1) * sizeof(W)); }
  D = 0; for (int r = 1; r <= rmax; r++) D += binom(w, r) * binom(n - w, r);
  int profile = argc > 8 ? atoi(argv[8]) : 0; if (profile < 0 || profile > 3) profile = 0;
  static const int P_DROP[] = {1, 3, 6, 12}, P_ACC[] = {16, 16, 8, 4}; static const long P_RESET[] = {0, 32768, 16384, 8192};
  const char *snap = getenv("SNAP"); double snap_secs = getenv("SNAP_SECS") ? atof(getenv("SNAP_SECS")) : 10; int snap_loss = profile ? 2 * (profile - 1) : 0, nsnap = 0;
  bslot = malloc(NV * 4);
  tau = calloc(NV, 2); pos = malloc(NV * 4); B1 = malloc((D + 8) * sizeof(W)); B2 = malloc((D + 8) * sizeof(W));
  if (!tau || !pos || !B1 || !B2 || !bslot) { fprintf(stderr, "out of memory\n"); return 2; }
  memset(pos, 0xff, NV * 4);
  { double gb = getenv("CACHE_GB") ? atof(getenv("CACHE_GB")) : 4;
    if ((double)NV * D * sizeof(W) <= gb * 1073741824.0 && (cache = malloc(NV * D * sizeof(W)))) {
      W *row = cache, v = ((W)1 << w) - 1; cache = 0;
      for (uint64_t c = 0; c < NV; c++) {
        gen(v, row + (uint64_t)rk(v) * D);
        W tt = v | (v - 1); v = (tt + 1) | (((~tt & -~tt) - 1) >> (__builtin_ctzll(v) + 1));
      }
      cache = row;
    } }
  capd = 1 << 20; dirty = malloc(capd * sizeof(W)); capl = 1 << 20; lg = malloc(capl * sizeof(W));
  int cap = 1 << 16; capsol = 1 << 16; sol = malloc(capsol * sizeof(W));
  FILE *f = fopen(argv[4], "r"); if (!f) { fprintf(stderr, "cannot read %s\n", argv[4]); return 2; }
  char line[256]; W *init = malloc(cap * sizeof(W)); int m = 0;
  while (fgets(line, sizeof line, f)) {
    if (line[0] == '$' || line[0] == '#' || line[0] < '0') continue;
    if (m == cap) { cap *= 2; init = realloc(init, cap * sizeof(W)); }
    init[m++] = (W)strtoull(line, 0, 16);
  }
  fclose(f);
  for (int i = 0; i < m; i++) {
    W x = init[i];
    if (__builtin_popcountll(x) != w || (n < 64 && x >> n)) { fprintf(stderr, "bad word %llX\n", (unsigned long long)x); return 3; }
    W r = rk(x);
    if (pos[r] >= 0 || tau[r]) { fprintf(stderr, "start code is not a code at %llX\n", (unsigned long long)x); return 3; }
    add(x);
  }
  free(init);
  // whole-space scan: add free words, queue words with one conflict
  { W v = ((W)1 << w) - 1;
    for (uint64_t c = 0; c < NV; c++) {
      W r = rk(v);
      if (pos[r] < 0 && tau[r] <= 1) { push_dirty(v); if (nd > 200000) local(); }
      W tt = v | (v - 1); v = (tt + 1) | (((~tt & -~tt) - 1) >> (__builtin_ctzll(v) + 1));
    }
    local();
  }
  int start = m, best = ns, cur = ns;
  long capbest = capsol; W *bestsol = malloc(capbest * sizeof(W)); memcpy(bestsol, sol, (size_t)ns * sizeof(W));
  if (best > start) save(outp, bestsol, best);
  time_t t0 = time(0), tsave = t0, tsnap = t0; int unsaved = 0; long it = 0;
  fprintf(stderr, "space %llu, %llu neighbours per word, start %d, after fill %d, profile %d, cache %s\n", (unsigned long long)NV, (unsigned long long)D, start, best, profile, cache ? "on" : "off");
  for (;; it++) {
    if ((it & 63) == 0) {
      time_t now = time(0);
      if (unsaved && difftime(now, tsave) >= 5) { save(outp, bestsol, best); unsaved = 0; tsave = now; }
      if (snap && ns >= best - snap_loss && difftime(now, tsnap) >= snap_secs) {
        char path[1100]; snprintf(path, sizeof path, "%s.%04d", snap, nsnap++); save(path, sol, ns); tsnap = now;
      }
      if (difftime(now, t0) > tlim) break;
    }
    if (P_RESET[profile] && it && it % P_RESET[profile] == 0 && ns < best - 1) {
      while (ns) rem(sol[ns - 1]);
      nd = 0;
      for (int i = 0; i < best; i++) add(bestsol[i]);
      cur = ns;
    }
    // forced insertion: a word from the cheapest non-empty bucket (sometimes one or two above it);
    // when every word outside the code has more than KB conflicts, probe next to random code words
    W y = 0; int ty = 1 << 30;
    { int least = 1; while (least <= KB && !bn[least]) least++;
      if (least <= KB) {
        unsigned p = rnd() % 64; int k = least + (p < 2 ? 2 : p < 22 ? 1 : 0);
        if (k > KB || !bn[k]) k = least;
        ty = k; y = bk[k][rnd() % bn[k]];
      } else {
        for (int tries = 0; tries < 400; tries++) {
          W c = random_neighbour(sol[rnd() % ns]), rc = rk(c);
          if (pos[rc] >= 0) continue;
          if (tau[rc] < ty) { ty = tau[rc]; y = c; }
        }
        if (ty > 24) continue;
      } }
    nl = 0; logging = 1;
    { const W *nb = nbr(y, B2); int k = 0; W hit[32];
      for (uint64_t i = 0; i < D && k < ty; i++) if (pos[rk(nb[i])] >= 0) hit[k++] = nb[i];
      for (int i = 0; i < k; i++) rem(hit[i]); }
    add(y);
    local(); logging = 0;
    if (ns > best) {
      if (ns > capbest) { capbest = capsol; bestsol = realloc(bestsol, capbest * sizeof(W)); }
      best = ns; memcpy(bestsol, sol, (size_t)ns * sizeof(W)); unsaved = 1;
      fprintf(stderr, "it %ld best %d (%.0f s)\n", it, best, difftime(time(0), t0));
    }
    if (ns >= cur) cur = ns;
    else if (ns >= best - P_DROP[profile] && rnd() % P_ACC[profile] == 0) cur = ns;
    else { for (long i = nl - 1; i >= 0; i--) { W v = lg[i]; if (pos[rk(v)] >= 0) rem(v); else add(v); } nd = 0; }
  }
  if (best > start) save(outp, bestsol, best);
  printf("start %d best %d iters %ld\n", start, best, it);
  return 0;
}
