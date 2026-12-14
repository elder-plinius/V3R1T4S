#include <omp.h>
#include <unistd.h>
#include <sys/wait.h>
// hunt: iterated local search for binary constant weight codes over the WHOLE word space.
//
// The conflict graph (all weight-w words of length n, two words adjacent when their distance
// is below d) is never stored: the neighbours of a word are generated on the fly (swap up to
// d/2-1 ones with zeros), and one counter per word of the space (tau = number of code words
// it conflicts with) is kept in memory. Moves: free insertions, (1,2)-swaps, and forced
// insertions of a low-conflict word (plateau walk), as in ARW iterated local search.
//
// Usage: hunt n d w code.txt out.txt seconds seed
//   code.txt  start code, one hex word per line (bit i = coordinate i); may be non-maximal
//   out.txt   best code found (written only when it is larger than the start)
// Prints: start <size> best <size> iters <count>
// Limits: n <= 32, C(n,w) entries of 6 bytes must fit in memory, d/2-1 swaps per neighbour.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

static int n, w, d, t, rmax;
static uint32_t base[65536];
static uint16_t rlow[65536];
static uint64_t NV;
static uint16_t *tau;
static int32_t *pos;
static uint32_t *sol; static int ns; static long capsol;
static uint32_t *B1, *B2;
static uint32_t *dirty; static long nd, capd;
static uint32_t *lg; static long nl, capl; static int logging;
static uint64_t rs;
static uint32_t *neighbor_cache;
static size_t neighbor_count;

static uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static inline uint32_t rk(uint32_t x) { return base[x >> 16] + rlow[x & 0xffff]; }
static uint64_t binom(int a, int b) { if (b < 0 || b > a) return 0; uint64_t r = 1; for (int i = 1; i <= b; i++) r = r * (a - b + i) / i; return r; }

static void init_rank(void) {
  static uint16_t cnt[17];
  for (uint32_t lo = 0; lo < 65536; lo++) rlow[lo] = cnt[__builtin_popcount(lo)]++;
  int hb = n > 16 ? n - 16 : 0, lb = n > 16 ? 16 : n; uint64_t acc = 0;
  for (uint32_t hi = 0; hi < (1u << hb); hi++) { base[hi] = (uint32_t)acc; acc += binom(lb, w - __builtin_popcount(hi)); }
  NV = acc;
}

// masks of all r-subsets of the positions in lst
static int subsets(const int *lst, int c, int r, uint32_t *out) {
  int idx[8], m = 0; if (r > c) return 0;
  for (int i = 0; i < r; i++) idx[i] = i;
  for (;;) {
    uint32_t mk = 0; for (int i = 0; i < r; i++) mk |= 1u << lst[idx[i]]; out[m++] = mk;
    int i = r - 1; while (i >= 0 && idx[i] == c - r + i) i--;
    if (i < 0) break;
    idx[i]++; for (int j = i + 1; j < r; j++) idx[j] = idx[j - 1] + 1;
  }
  return m;
}

// every word in conflict with x (1..rmax swaps of a one with a zero)
static int gen_uncached(uint32_t x, uint32_t *buf) {
  uint32_t om[1024], zm[1024];
  int o[32], z[32], no = 0, nz = 0, c = 0;
  for (int i = 0; i < n; i++) if (x >> i & 1) o[no++] = i; else z[nz++] = i;
  for (int r = 1; r <= rmax; r++) {
    int a = subsets(o, no, r, om), b = subsets(z, nz, r, zm);
    for (int i = 0; i < a; i++) { uint32_t y = x ^ om[i]; for (int j = 0; j < b; j++) buf[c++] = y | zm[j]; }
  }
  return c;
}

static int gen(uint32_t x, uint32_t *buf) {
  memcpy(buf, neighbor_cache + rk(x) * neighbor_count, neighbor_count * sizeof *buf);
  return (int)neighbor_count;
}

static void push_dirty(uint32_t u) { if (nd == capd) { capd *= 2; dirty = realloc(dirty, capd * 4); } dirty[nd++] = u; }
static void push_log(uint32_t u) { if (nl == capl) { capl *= 2; lg = realloc(lg, capl * 4); } lg[nl++] = u; }

static uint32_t *bucket[4], *bucket_position, bucket_size[4];
static uint8_t *bucket_kind;

static void refresh_bucket(uint32_t x) {
  uint32_t r = rk(x);
  unsigned old = bucket_kind[r];
  unsigned next = pos[r] < 0 && tau[r] <= 3 ? tau[r] : 0;
  if (old == next) return;
  if (old) {
    uint32_t slot = bucket_position[r];
    uint32_t replacement = bucket[old][--bucket_size[old]];
    bucket[old][slot] = replacement;
    bucket_position[rk(replacement)] = slot;
  }
  bucket_kind[r] = next;
  if (next) {
    bucket_position[r] = bucket_size[next];
    bucket[next][bucket_size[next]++] = x;
  }
}

static void add(uint32_t x) {
  if (logging) push_log(x);
  if (ns == capsol) { capsol *= 2; sol = realloc(sol, capsol * 4); }
  pos[rk(x)] = ns; sol[ns++] = x;
  refresh_bucket(x);
  int c = gen(x, B1);
  for (int i = 0; i < c; i++) {
    tau[rk(B1[i])]++;
    refresh_bucket(B1[i]);
  }
}
static void rem(uint32_t x) {
  if (logging) push_log(x);
  uint32_t r = rk(x); int p = pos[r]; pos[r] = -1; sol[p] = sol[--ns]; if (p < ns) pos[rk(sol[p])] = p;
  refresh_bucket(x);
  int c = gen(x, B1);
  for (int i = 0; i < c; i++) {
    if (--tau[rk(B1[i])] <= 1) push_dirty(B1[i]);
    refresh_bucket(B1[i]);
  }
}

// free insertions and (1,2)-swaps until the dirty list is empty
static void local(void) {
  while (nd) {
    uint32_t u = dirty[--nd], ru = rk(u);
    if (pos[ru] >= 0) continue;
    if (tau[ru] == 0) { add(u); continue; }
    if (tau[ru] != 1) continue;
    int c = gen(u, B2), found = 0; uint32_t x = 0;
    for (int i = 0; i < c; i++) if (pos[rk(B2[i])] >= 0) { x = B2[i]; found = 1; break; }
    if (!found) continue;
    c = gen(x, B2);
    for (int i = 0; i < c; i++) {
      uint32_t y = B2[i]; if (y == u) continue;
      uint32_t ry = rk(y);
      if (pos[ry] < 0 && tau[ry] == 1 && __builtin_popcount(u & y) <= t) { rem(x); add(u); add(y); break; }
    }
  }
}

static void save(const char *path, const uint32_t *c, int m) {
  char tmp[1024]; snprintf(tmp, sizeof tmp, "%s.tmp", path);
  FILE *o = fopen(tmp, "w"); if (!o) return;
  fprintf(o, "$BASE=16\n"); for (int i = 0; i < m; i++) fprintf(o, "%08X\n", c[i]);
  fclose(o); rename(tmp, path);
}

int main(int argc, char **argv) {
  if (argc != 9) { fprintf(stderr, "usage: hunt n d w code.txt out.txt seconds seed workers\n"); return 2; }
  n = atoi(argv[1]); d = atoi(argv[2]); w = atoi(argv[3]); t = w - d / 2; rmax = d / 2 - 1;
  char outp[1024];
  double tlim = atof(argv[6]);
  unsigned long long seed = strtoull(argv[7], 0, 10);
  int workers = atoi(argv[8]);
  if (workers < 1 || workers > 64) return 2;
  if (n > 27 || n < 2 || w < 1 || w >= n || rmax < 1 || rmax > 2) { fprintf(stderr, "bad parameters\n"); return 2; }
  init_rank();
  uint64_t D = 0; for (int r = 1; r <= rmax; r++) D += binom(w, r) * binom(n - w, r);
  neighbor_count = D;
  fprintf(stderr, "Building shared cache: %llu bytes, %d workers\n",
          (unsigned long long)(NV * D * sizeof *neighbor_cache), workers);
  neighbor_cache = malloc(NV * D * sizeof *neighbor_cache);
  if (!neighbor_cache) { fprintf(stderr, "out of memory for neighbor cache\n"); return 2; }
  #pragma omp parallel for num_threads(workers) schedule(static)
  for (uint32_t x = 0; x < (1u << n); x++) {
    if (__builtin_popcount(x) == w) gen_uncached(x, neighbor_cache + rk(x) * D);
  }
  if (omp_pause_resource_all(omp_pause_hard) != 0) return 2;
  int worker = 0;
  int child_status = 0;
  for (; worker < workers; ++worker) {
    pid_t child = fork();
    if (!child) break;
    if (child < 0) { child_status = 2; break; }
  }
  if (worker == workers || child_status) {
    int status;
    while (wait(&status) > 0)
      if (!WIFEXITED(status) || WEXITSTATUS(status)) child_status = 2;
    return child_status;
  }
  if (snprintf(outp, sizeof outp, "%s.%d", argv[5], worker) >= (int)sizeof outp) return 2;
  rs = (seed + worker) * 2654435761ULL + 88172645463325252ULL;
  fprintf(stderr, "Worker %d seed %llu output %s\n", worker, seed + worker, outp);
  bucket_kind = calloc(NV, sizeof *bucket_kind);
  bucket_position = malloc(NV * sizeof *bucket_position);
  for (unsigned i = 1; i < 4; i++) bucket[i] = malloc(NV * sizeof *bucket[i]);
  if (!bucket_kind || !bucket_position || !bucket[1] || !bucket[2] || !bucket[3]) return 2;
  tau = calloc(NV, 2); pos = malloc(NV * 4); B1 = malloc((D + 8) * 4); B2 = malloc((D + 8) * 4);
  if (!tau || !pos || !B1 || !B2) { fprintf(stderr, "out of memory\n"); return 2; }
  memset(pos, 0xff, NV * 4);
  capd = 1 << 20; dirty = malloc(capd * 4); capl = 1 << 20; lg = malloc(capl * 4);
  int cap = 1 << 16; capsol = 1 << 16; sol = malloc(capsol * 4);
  FILE *f = fopen(argv[4], "r"); if (!f) { fprintf(stderr, "cannot read %s\n", argv[4]); return 2; }
  char line[256]; uint32_t *init = malloc(cap * 4); int m = 0;
  while (fgets(line, sizeof line, f)) {
    if (line[0] == '$' || line[0] == '#' || line[0] < '0') continue;
    if (m == cap) { cap *= 2; init = realloc(init, cap * 4); }
    init[m++] = (uint32_t)strtoul(line, 0, 16);
  }
  fclose(f);
  for (int i = 0; i < m; i++) {
    uint32_t x = init[i];
    if (__builtin_popcount(x) != w || (n < 32 && x >> n)) { fprintf(stderr, "bad word %08X\n", x); return 3; }
    uint32_t r = rk(x);
    if (pos[r] >= 0 || tau[r]) { fprintf(stderr, "start code is not a code at %08X\n", x); return 3; }
    add(x);
  }
  free(init);
  // whole-space scan: add free words, queue words with one conflict
  { int hb = n > 16 ? n - 16 : 0, lb = n > 16 ? 16 : n;
    for (uint32_t hi = 0; hi < (1u << hb); hi++) {
      int k = w - __builtin_popcount(hi); if (k < 0 || k > lb) continue;
      uint32_t v = k ? (1u << k) - 1 : 0, lim = 1u << lb;
      for (;;) {
        uint32_t x = hi << 16 | v, r = rk(x);
        if (pos[r] < 0 && tau[r] <= 1) { push_dirty(x); if (nd > 200000) local(); }
        if (!v) break;
        uint32_t tt = v | (v - 1); v = (tt + 1) | (((~tt & -~tt) - 1) >> (__builtin_ctz(v) + 1));
        if (v >= lim) break;
      }
    }
    local();
  }
  int start = m, best = ns, cur = ns;
  long capbest = capsol; uint32_t *bestsol = malloc(capbest * 4); memcpy(bestsol, sol, (size_t)ns * 4);
  if (best > start) save(outp, bestsol, best);
  time_t t0 = time(0), tsave = t0; int unsaved = 0; long it = 0;
  fprintf(stderr, "space %llu, %llu neighbours per word, start %d, after fill %d\n", (unsigned long long)NV, (unsigned long long)D, start, best);
  for (;; it++) {
    if ((it & 63) == 0) {
      time_t now = time(0);
      if (unsaved && difftime(now, tsave) >= 5) { save(outp, bestsol, best); unsaved = 0; tsave = now; }
      if (difftime(now, t0) > tlim) break;
    }
    // forced insertion of a word with few conflicts, found next to a random code word
    unsigned p = rnd() % 64;
    unsigned ty = p < 2 ? 3 : p < 22 ? 2 : 1;
    if (!bucket_size[ty]) {
      for (ty = 1; ty <= 3 && !bucket_size[ty]; ++ty) {}
      if (ty > 3) continue;
    }
    uint32_t y = bucket[ty][rnd() % bucket_size[ty]];
    nl = 0; logging = 1;
    { int c = gen(y, B2); unsigned k = 0; uint32_t hit[8];
      for (int i = 0; i < c && k < ty; i++) if (pos[rk(B2[i])] >= 0) hit[k++] = B2[i];
      for (unsigned i = 0; i < k; i++) rem(hit[i]); }
    add(y);
    local(); logging = 0;
    if (ns > best) {
      if (ns > capbest) { capbest = capsol; bestsol = realloc(bestsol, capbest * 4); }
      best = ns; memcpy(bestsol, sol, (size_t)ns * 4); unsaved = 1;
      fprintf(stderr, "it %ld best %d (%.0f s)\n", it, best, difftime(time(0), t0));
    }
    if (ns >= cur) cur = ns;
    else if (ns >= best - 2 && rnd() % 32 == 0) cur = ns;
    else { for (long i = nl - 1; i >= 0; i--) { uint32_t v = lg[i]; if (pos[rk(v)] >= 0) rem(v); else add(v); } nd = 0; }
  }
  if (best > start) save(outp, bestsol, best);
  printf("start %d best %d iters %ld\n", start, best, it);
  return 0;
}
