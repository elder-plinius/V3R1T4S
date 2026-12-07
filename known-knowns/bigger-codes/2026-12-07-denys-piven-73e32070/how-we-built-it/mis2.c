// Iterated local search for maximum independent set (ARW-style: 1-swaps on a
// plateau, (1,2)-swaps, random forced insertions) on the conflict graph of a
// set of weight-15 words; two words are adjacent when distance < 12.
// Usage: mis2 words.txt n_init iters seed out.txt [t=9] [seconds]
// Words conflict when popcount(x & y) > t (t = w - d/2); words must be distinct.
// The first n_init words of words.txt are the starting (valid) code.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
static int T_; // conflict when popcount(x & y) > T_
static int N; static uint32_t *W; static int **adj, *deg;
static char *in; static int *tau; static int *sol, *pos, ns; // solution list
static uint64_t rs;
static uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static int *dirty, nd; static int *log_, nl; static int logging;
static void rem(int v) { in[v] = 0; int p = pos[v]; sol[p] = sol[--ns]; pos[sol[p]] = p; for (int i = 0; i < deg[v]; i++) { int u = adj[v][i]; if (--tau[u] <= 1) dirty[nd++] = u; } if (logging) log_[nl++] = v; }
static void add(int v) { if (logging) log_[nl++] = v; in[v] = 1; pos[v] = ns; sol[ns++] = v; for (int i = 0; i < deg[v]; i++) tau[adj[v][i]]++; }
static int adjq(int a, int b) { return __builtin_popcount(W[a] & W[b]) > T_; }
// try free insertions and (1,2)-swaps until none; returns 1 if anything improved
static int *cand;
static void local(void) {
  // dirty holds vertices whose tightness dropped to <= 1; also their S-neighbours are swap roots
  while (nd) {
    int u = dirty[--nd];
    if (in[u]) continue;
    if (tau[u] == 0) { add(u); continue; }
    if (tau[u] != 1) continue;
    int x = -1; for (int i = 0; i < deg[u]; i++) if (in[adj[u][i]]) { x = adj[u][i]; break; }
    int nc = 0;
    for (int i = 0; i < deg[x]; i++) { int w = adj[x][i]; if (!in[w] && tau[w] == 1) cand[nc++] = w; }
    for (int b = 0; b < nc; b++) if (cand[b] != u && !adjq(u, cand[b])) { int w = cand[b]; rem(x); add(u); add(w); break; }
  }
}
int main(int argc, char **argv) {
  FILE *f = fopen(argv[1], "r"); int cap = 1 << 16; W = malloc(cap * 4); char line[64];
  while (fgets(line, 64, f)) { if (line[0] == '$' || line[0] < '0') continue; uint32_t x = strtoul(line, 0, 16);
    if (N == cap) { cap *= 2; W = realloc(W, cap * 4); } W[N++] = x; }
  int n0 = atoi(argv[2]); long iters = atol(argv[3]); rs = atoll(argv[4]) * 2654435761ULL + 1; char *outp = argv[5]; T_ = argc > 6 ? atoi(argv[6]) : 9; double tlim = argc > 7 ? atof(argv[7]) : 1e18; time_t t0 = time(0);
  adj = malloc(N * sizeof(int *)); deg = calloc(N, 4);
  for (int a = 0; a < N; a++) for (int b = a + 1; b < N; b++) if (adjq(a, b)) { deg[a]++; deg[b]++; }
  long E = 0; for (int a = 0; a < N; a++) { adj[a] = malloc(deg[a] * 4 + 4); E += deg[a]; } int *d2 = calloc(N, 4);
  for (int a = 0; a < N; a++) for (int b = a + 1; b < N; b++) if (adjq(a, b)) { adj[a][d2[a]++] = b; adj[b][d2[b]++] = a; }
  fprintf(stderr, "N=%d edges=%ld\n", N, E / 2);
  in = calloc(N, 1); tau = calloc(N, 4); sol = malloc(N * 4); pos = malloc(N * 4); cand = malloc(N * 4); dirty = malloc(64L * N * 4); log_ = malloc(64L * N * 4);
  for (int v = 0; v < n0; v++) { if (tau[v] || in[v]) { fprintf(stderr, "init not independent at %d\n", v); return 1; } add(v); }
  for (int v = 0; v < N; v++) if (!in[v] && tau[v] <= 1) dirty[nd++] = v;
  local();
  int best = ns; char *bestin = malloc(N); memcpy(bestin, in, N);
  fprintf(stderr, "start %d\n", best);
  char *curin = malloc(N); int cur = ns; memcpy(curin, in, N);
  for (long it = 0; it < iters; it++) {
    if (ns == N || ((it & 4095) == 0 && difftime(time(0), t0) > tlim)) break;
    // perturb: force in 1 (rarely 2) random non-solution vertices
    nl = 0; logging = 1;
    int k = (rnd() % 8 == 0) ? 2 : 1;
    for (int t = 0; t < k; t++) {
      int v; do v = rnd() % N; while (in[v]);
      for (int i = 0; i < deg[v]; i++) if (in[adj[v][i]]) rem(adj[v][i]);
      add(v);
    }
    local(); logging = 0;
    if (ns > best) { best = ns; memcpy(bestin, in, N);
      fprintf(stderr, "it %ld best %d\n", it, best);
      FILE *o = fopen(outp, "w"); fprintf(o, "$BASE=16\n"); for (int v = 0; v < N; v++) if (in[v]) fprintf(o, "%08X\n", W[v]); fclose(o); }
    if (ns >= cur || (rnd() % (1 + 4 * (cur - ns) * (cur - ns))) == 0) { cur = ns; }
    else { // revert: undo logged ops in reverse
      for (int i = nl - 1; i >= 0; i--) { int v = log_[i]; if (in[v]) rem(v); else add(v); }
      nd = 0; cur = ns;
    }
    if (it % 2000000 == 0) fprintf(stderr, "it %ld cur %d best %d\n", it, cur, best);
  }
  { // final solution: current state if it is as large as the best (a plateau move), else best
    char *fin = ns >= best ? in : bestin; FILE *o = fopen(outp, "w"); fprintf(o, "$BASE=16\n");
    for (int v = 0; v < N; v++) if (fin[v]) fprintf(o, "%08X\n", W[v]); fclose(o); }
  printf("best %d\n", best);
}
