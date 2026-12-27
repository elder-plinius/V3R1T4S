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
struct CandidateState {
  uint32_t slot;
  uint16_t conflicts;
  uint8_t bucket_kind;
};
_Static_assert(sizeof(struct CandidateState) == 8, "Candidate metadata must be eight bytes");
static struct CandidateState *state;
static uint32_t *sol; static int ns; static long capsol;
static uint32_t *dirty; static long nd, capd;
static uint32_t *lg; static long nl, capl; static int logging;
static uint64_t rs;
#ifdef CWC_NATIVE_RANKS
enum { NEIGHBOR_BYTES = sizeof(uint32_t) };
#else
enum { NEIGHBOR_BYTES = 3 };
#endif
static uint8_t *neighbor_cache;
static size_t neighbor_count;
static uint32_t *word_of_rank;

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
static int gen_uncached(uint32_t x, uint8_t *buf) {
  uint32_t om[4096], zm[4096];
  int o[32], z[32], no = 0, nz = 0, c = 0;
  for (int i = 0; i < n; i++) if (x >> i & 1) o[no++] = i; else z[nz++] = i;
  for (int r = 1; r <= rmax; r++) {
    int a = subsets(o, no, r, om), b = subsets(z, nz, r, zm);
    for (int i = 0; i < a; ++i) {
      uint32_t y = x ^ om[i];
      for (int j = 0; j < b; ++j) {
        const uint32_t rank = rk(y | zm[j]);
        uint8_t *entry = buf + (size_t)c++ * NEIGHBOR_BYTES;
#ifdef CWC_NATIVE_RANKS
        memcpy(entry, &rank, sizeof rank);
#else
        entry[0] = (uint8_t)rank;
        entry[1] = (uint8_t)(rank >> 8);
        entry[2] = (uint8_t)(rank >> 16);
#endif
      }
    }
  }
  return c;
}

static const uint8_t *neighbors(uint32_t rank) {
  return neighbor_cache + (size_t)rank * neighbor_count * NEIGHBOR_BYTES;
}

static inline uint32_t neighbor_at(const uint8_t *row, size_t index) {
  const uint8_t *entry = row + index * NEIGHBOR_BYTES;
#if defined(CWC_NATIVE_RANKS)
  uint32_t value;
  memcpy(&value, entry, sizeof value);
  return value;
#elif __BYTE_ORDER__ == __ORDER_LITTLE_ENDIAN__
  // The cache has one trailing byte for the last unaligned load.
  uint32_t value;
  memcpy(&value, entry, sizeof value);
  return value & 0xffffffu;
#else
  return (uint32_t)entry[0] | (uint32_t)entry[1] << 8 | (uint32_t)entry[2] << 16;
#endif
}

static void push_dirty(uint32_t u) { if (nd == capd) { capd *= 2; dirty = realloc(dirty, capd * 4); } dirty[nd++] = u; }
static void push_log(uint32_t u) { if (nl == capl) { capl *= 2; lg = realloc(lg, capl * 4); } lg[nl++] = u; }

enum { BUCKET_LIMIT = 24, MEMBER = 255 };
static uint32_t *bucket[BUCKET_LIMIT + 1], bucket_size[BUCKET_LIMIT + 1];

static void set_bucket(uint32_t r, unsigned next) {
  unsigned old = state[r].bucket_kind;
  if (old == next) return;
  if (old) {
    uint32_t slot = state[r].slot;
    uint32_t replacement = bucket[old][--bucket_size[old]];
    bucket[old][slot] = replacement;
    state[replacement].slot = slot;
  }
  state[r].bucket_kind = next;
  if (next) {
    state[r].slot = bucket_size[next];
    bucket[next][bucket_size[next]++] = r;
  }
}

static void refresh_bucket(uint32_t r) {
  if (state[r].bucket_kind == MEMBER) return;
  const unsigned conflicts = state[r].conflicts;
  set_bucket(r, conflicts <= BUCKET_LIMIT ? conflicts : 0);
}

static void add(uint32_t x) {
  if (logging) push_log(x);
  if (ns == capsol) { capsol *= 2; sol = realloc(sol, capsol * 4); }
  uint32_t r = rk(x);
  set_bucket(r, 0);
  state[r].bucket_kind = MEMBER;
  state[r].slot = ns;
  sol[ns++] = x;
  const uint8_t *row = neighbors(r);
  for (size_t i = 0; i < neighbor_count; i++) {
    uint32_t neighbor = neighbor_at(row, i);
    state[neighbor].conflicts++;
    refresh_bucket(neighbor);
  }
}

static void rem(uint32_t x) {
  if (logging) push_log(x);
  uint32_t r = rk(x);
  int p = (int)state[r].slot;
  state[r].bucket_kind = 0;
  sol[p] = sol[--ns];
  if (p < ns) state[rk(sol[p])].slot = p;
  refresh_bucket(r);
  const uint8_t *row = neighbors(r);
  for (size_t i = 0; i < neighbor_count; i++) {
    uint32_t neighbor = neighbor_at(row, i);
    if (--state[neighbor].conflicts <= 1) push_dirty(neighbor);
    refresh_bucket(neighbor);
  }
}

static void local(void) {
  while (nd) {
    uint32_t ru = dirty[--nd];
    if (state[ru].bucket_kind == MEMBER) continue;
    if (state[ru].conflicts == 0) { add(word_of_rank[ru]); continue; }
    if (state[ru].conflicts != 1) continue;
    uint32_t u = word_of_rank[ru];
    const uint8_t *row = neighbors(ru);
    size_t i = 0;
    while (i < neighbor_count && state[neighbor_at(row, i)].bucket_kind != MEMBER) ++i;
    if (i == neighbor_count) continue;
    uint32_t rx = neighbor_at(row, i), x = word_of_rank[rx];
    row = neighbors(rx);
    for (i = 0; i < neighbor_count; ++i) {
      uint32_t ry = neighbor_at(row, i);
      if (ry == ru || state[ry].bucket_kind == MEMBER || state[ry].conflicts != 1) continue;
      uint32_t y = word_of_rank[ry];
      if (__builtin_popcount(u & y) <= t) { rem(x); add(u); add(y); break; }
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
  if (n > 28 || n < 2 || w < 1 || w >= n || rmax < 1 || rmax > 3) { fprintf(stderr, "bad parameters\n"); return 2; }
  init_rank();
  if (NV > (1u << 24)) { fprintf(stderr, "rank space exceeds the 24-bit cache\n"); return 2; }
  uint64_t D = 0; for (int r = 1; r <= rmax; r++) D += binom(w, r) * binom(n - w, r);
  neighbor_count = D;
  const size_t cache_bytes = NV * D * NEIGHBOR_BYTES;
  fprintf(stderr, "Building shared %u-bit cache: %zu bytes, %d workers\n", (unsigned)(8 * NEIGHBOR_BYTES), cache_bytes, workers);
  word_of_rank = malloc(NV * sizeof *word_of_rank);
  neighbor_cache = malloc(cache_bytes + 1);
  if (!neighbor_cache || !word_of_rank) { fprintf(stderr, "out of memory for neighbor cache\n"); return 2; }
  neighbor_cache[cache_bytes] = 0;
  #pragma omp parallel for num_threads(workers) schedule(static)
  for (uint32_t x = 0; x < (1u << n); x++) {
    if (__builtin_popcount(x) == w) {
      uint32_t rank = rk(x);
      word_of_rank[rank] = x;
      gen_uncached(x, neighbor_cache + (size_t)rank * D * NEIGHBOR_BYTES);
    }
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
  for (unsigned i = 1; i <= BUCKET_LIMIT; i++) {
    bucket[i] = malloc(NV * sizeof *bucket[i]);
    if (!bucket[i]) return 2;
  }
  state = calloc(NV, sizeof *state);
  if (!state) { fprintf(stderr, "out of memory\n"); return 2; }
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
    if (state[r].bucket_kind == MEMBER || state[r].conflicts) { fprintf(stderr, "start code is not a code at %08X\n", x); return 3; }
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
        if (state[r].bucket_kind != MEMBER && state[r].conflicts <= 1) { push_dirty(r); if (nd > 200000) local(); }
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
  time_t last_snapshot = t0;
  unsigned snapshot = 0;
  fprintf(stderr, "space %llu, %llu neighbours per word, start %d, after fill %d\n", (unsigned long long)NV, (unsigned long long)D, start, best);
  unsigned initial_minimum = 1;
  while (initial_minimum <= BUCKET_LIMIT && !bucket_size[initial_minimum])
    ++initial_minimum;
  fprintf(stderr, "worker %d initial minimum candidate conflicts %u\n", worker, initial_minimum);
  if (initial_minimum > BUCKET_LIMIT) return 2;
  const unsigned profile = (unsigned)worker % 3;
  const int minimum_budget = initial_minimum > 3 ? (int)initial_minimum + 2 : 3;
  const int budgets[] = {3, 6, 12};
  const unsigned accept_periods[] = {16, 8, 4};
  const long reset_periods[] = {32768, 16384, 8192};
  const int snapshot_losses[] = {0, 2, 4};
  const int drop_budget = budgets[profile] > minimum_budget ? budgets[profile] : minimum_budget;
  fprintf(stderr, "worker %d profile %u drop_budget %d accept_one_in %u reset_every %ld snapshot_loss %d\n",
          worker, profile, drop_budget, accept_periods[profile], reset_periods[profile], snapshot_losses[profile]);
#ifdef CWC_BENCHMARK_MOVES
  const clock_t search_cpu_start = clock();
#endif
  long forced_moves = 0;
  for (;; it++) {
#ifdef CWC_BENCHMARK_MOVES
    if (it >= CWC_BENCHMARK_MOVES) break;
#endif
    if ((it & 63) == 0) {
      time_t now = time(0);
      if (unsaved && difftime(now, tsave) >= 5) { save(outp, bestsol, best); unsaved = 0; tsave = now; }
      if (ns >= start - snapshot_losses[profile] && difftime(now, last_snapshot) >= 10.0) {
        char path[1024];
        int length = snprintf(path, sizeof path, "%s.snapshot.%03u", outp, snapshot);
        if (length < 0 || length >= (int)sizeof path) return 2;
        save(path, sol, ns);
        ++snapshot;
        last_snapshot = now;
      }
#ifndef CWC_BENCHMARK_MOVES
      if (difftime(now, t0) > tlim) break;
#endif
    }
    // Sample near the minimum available conflict count instead of spinning when
    // the seed has no candidate in the one-, two-, and three-conflict buckets.
    unsigned least = 1;
    while (least <= BUCKET_LIMIT && !bucket_size[least]) ++least;
    if (least > BUCKET_LIMIT) break;
    unsigned p = rnd() % 64;
    unsigned ty = least + (p < 2 ? 2 : p < 22 ? 1 : 0);
    if (ty > BUCKET_LIMIT || !bucket_size[ty]) ty = least;
    if (it && it % reset_periods[profile] == 0 && ns < best - 1) {
      while (ns) rem(sol[ns - 1]);
      nd = 0;
      for (int i = 0; i < best; ++i) add(bestsol[i]);
      cur = ns;
      least = 1;
      while (least <= BUCKET_LIMIT && !bucket_size[least]) ++least;
      if (least > BUCKET_LIMIT) break;
      ty = least;
    }
    ++forced_moves;
    uint32_t yr = bucket[ty][rnd() % bucket_size[ty]];
    uint32_t y = word_of_rank[yr];
    nl = 0; logging = 1;
    {
      const uint8_t *row = neighbors(yr);
      unsigned k = 0;
      uint32_t hit[BUCKET_LIMIT];
      for (size_t i = 0; i < neighbor_count && k < ty; ++i)
        if (state[neighbor_at(row, i)].bucket_kind == MEMBER) hit[k++] = word_of_rank[neighbor_at(row, i)];
      if (k != ty) return 3;
      for (unsigned i = 0; i < k; ++i) rem(hit[i]);
    }
    add(y);
    local(); logging = 0;
    if (ns > best) {
      if (ns > capbest) { capbest = capsol; bestsol = realloc(bestsol, capbest * 4); }
      best = ns; memcpy(bestsol, sol, (size_t)ns * 4); unsaved = 1;
      fprintf(stderr, "it %ld best %d (%.0f s)\n", it, best, difftime(time(0), t0));
    }
    if (ns >= cur) cur = ns;
    else if (ns >= best - drop_budget && rnd() % accept_periods[profile] == 0) cur = ns;
    else { for (long i = nl - 1; i >= 0; i--) { uint32_t v = lg[i]; if (state[rk(v)].bucket_kind == MEMBER) rem(v); else add(v); } nd = 0; }
  }
  if (best > start) save(outp, bestsol, best);
#ifdef CWC_BENCHMARK_MOVES
  printf("worker %d search_cpu_seconds %.6f\n", worker,
         (double)(clock() - search_cpu_start) / CLOCKS_PER_SEC);
  char final_path[1024];
  int final_length = snprintf(final_path, sizeof final_path, "%s.final.txt", outp);
  if (final_length < 0 || final_length >= (int)sizeof final_path) return 2;
  save(final_path, sol, ns);
#endif
  printf("start %d best %d iters %ld forced_moves %ld snapshots %u\n", start, best, it, forced_moves, snapshot);
  return 0;
}
