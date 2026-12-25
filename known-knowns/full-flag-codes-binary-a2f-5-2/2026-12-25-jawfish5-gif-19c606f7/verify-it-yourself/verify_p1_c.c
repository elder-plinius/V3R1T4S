/* Standalone C11 verifier for partial win p1 of full-flag-codes-binary-a2f-5-2.
 *
 * usage: verify_p1_c SOLUTION_MASKS SOLUTION_BASES
 *
 * SOLUTION_MASKS: first line = number of flags M; then M lines of five decimal masks of W1..W5.
 *   Vector v of F_2^6 is the integer whose bit i (value 2^i) is coordinate i+1; bit v of a
 *   subspace mask is set iff v lies in the subspace.
 * SOLUTION_BASES: first line = M; then M lines of five vectors b1..b5.
 *
 * Checks from the definition: subspaces of dimensions 1..5, strict nesting, distinct flags,
 * every pair at injection distance sum_k (k - dim(W_k cap W'_k)) >= 6, M >= 225, and that
 * bases line j generates exactly the subspaces of masks line j.
 * Prints one ACCEPT line and exits 0, or REJECT lines and exits 1 (2 = usage/IO error).
 * Written independently of verify_p1_py.py.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define TARGET 225
#define MIND 6
#define MAXM 20000

typedef struct { uint64_t w[5]; } flag;

static int pc(uint64_t x) { return __builtin_popcountll(x); }
static int dim_mask(uint64_t m) { int c = pc(m), d = 0; while (c > 1) { c >>= 1; d++; } return d; }
static int is_subspace(uint64_t m) {
  if (!(m & 1)) return 0;
  for (int a = 0; a < 64; a++) {
    if (!((m >> a) & 1)) continue;
    for (int b = 0; b < 64; b++) {
      if (!((m >> b) & 1)) continue;
      if (!((m >> (a ^ b)) & 1)) return 0;
    }
  }
  return 1;
}
static uint64_t span_prefix(const unsigned long long *b, int k) {
  /* span of b[0..k-1] as a mask */
  uint64_t elems[64]; int n = 1; elems[0] = 0;
  for (int i = 0; i < k; i++) {
    int n0 = n;
    for (int j = 0; j < n0; j++) {
      uint64_t x = elems[j] ^ (uint64_t)b[i];
      int seen = 0;
      for (int t = 0; t < n; t++) if (elems[t] == x) { seen = 1; break; }
      if (!seen) elems[n++] = x;
    }
  }
  uint64_t m = 0;
  for (int j = 0; j < n; j++) m |= 1ULL << elems[j];
  return m;
}

/* read a file of rows of 5 integers; returns count or -1 on format error (msg set) */
static long read_rows(const char *path, unsigned long long rows[][5], const char **msg) {
  FILE *f = fopen(path, "r");
  if (!f) { *msg = "cannot open"; return -2; }
  long M;
  if (fscanf(f, "%ld", &M) != 1) { fclose(f); *msg = "first line is not a count"; return -1; }
  if (M < 0 || M > MAXM) { fclose(f); *msg = "count out of range"; return -1; }
  for (long i = 0; i < M; i++) {
    for (int k = 0; k < 5; k++) {
      if (fscanf(f, "%llu", &rows[i][k]) != 1) { fclose(f); *msg = "fewer data entries than the count"; return -1; }
    }
  }
  long extra;
  if (fscanf(f, "%ld", &extra) == 1) { fclose(f); *msg = "more data entries than the count"; return -1; }
  fclose(f);
  return M;
}

int main(int argc, char **argv) {
  if (argc != 3) { fprintf(stderr, "usage: %s SOLUTION_MASKS SOLUTION_BASES\n", argv[0]); return 2; }
  static unsigned long long RA[MAXM][5], RB[MAXM][5];
  const char *msg = "";
  long MA = read_rows(argv[1], RA, &msg);
  if (MA == -2) { fprintf(stderr, "cannot open masks file\n"); return 2; }
  int bad = 0, shown = 0;
  if (MA == -1) { printf("REJECT: masks file format: %s\n", msg); return 1; }
  long MB = read_rows(argv[2], RB, &msg);
  if (MB == -2) { fprintf(stderr, "cannot open bases file\n"); return 2; }
  if (MB == -1) { printf("REJECT: bases file format: %s\n", msg); return 1; }

  static flag A[MAXM];
  for (long i = 0; i < MA; i++) for (int k = 0; k < 5; k++) {
    if (RA[i][k] >= (1ULL << 63) && 0) { printf("REJECT: flag %ld position %d is not a %d-dimensional subspace\n", i + 1, k + 1, k + 1); bad++; }
    A[i].w[k] = (uint64_t)RA[i][k];
  }
  for (long i = 0; i < MA; i++) {
    for (int k = 0; k < 5; k++) {
      if (!is_subspace(A[i].w[k]) || dim_mask(A[i].w[k]) != k + 1) {
        if (shown++ < 20) printf("REJECT: flag %ld position %d is not a %d-dimensional subspace\n", i + 1, k + 1, k + 1);
        bad++;
      }
    }
    for (int k = 0; k < 4; k++) {
      if ((A[i].w[k] & A[i].w[k + 1]) != A[i].w[k] || A[i].w[k] == A[i].w[k + 1]) {
        if (shown++ < 20) printf("REJECT: flag %ld is not nested: W%d is not contained in W%d\n", i + 1, k + 1, k + 2);
        bad++;
      }
    }
  }
  for (long j = 0; j < MA; j++) {
    for (long i = 0; i < j; i++) {
      int same = 1;
      for (int k = 0; k < 5; k++) if (A[i].w[k] != A[j].w[k]) { same = 0; break; }
      if (same) {
        if (shown++ < 20) printf("REJECT: duplicate flag: lines %ld and %ld are identical\n", i + 1, j + 1);
        bad++;
        break;
      }
    }
  }
  int mind = -1; long below = 0; long bi = 0, bj = 0; int bd = 0;
  for (long i = 0; i < MA; i++) for (long j = i + 1; j < MA; j++) {
    int same = 1;
    for (int k = 0; k < 5; k++) if (A[i].w[k] != A[j].w[k]) { same = 0; break; }
    if (same) continue;
    int d = 0;
    for (int k = 0; k < 5; k++) d += (k + 1) - dim_mask(A[i].w[k] & A[j].w[k]);
    if (mind < 0 || d < mind) mind = d;
    if (d < MIND) { if (!below) { bi = i + 1; bj = j + 1; bd = d; } below++; }
  }
  if (below) { printf("REJECT: injection distance below 6: lines %ld and %ld are at distance %d (%ld pairs below 6)\n", bi, bj, bd, below); bad++; }
  if (MA < TARGET) { printf("REJECT: only %ld flags, fewer than %d\n", MA, TARGET); bad++; }

  if (MB != MA) { printf("REJECT: bases file lists %ld flags but masks file lists %ld\n", MB, MA); bad++; }
  else {
    for (long i = 0; i < MA; i++) {
      int ok = 1;
      for (int k = 0; k < 5; k++) if (RB[i][k] >= 64) ok = 0;
      if (ok) for (int k = 1; k <= 5; k++) if (span_prefix(RB[i], k) != A[i].w[k - 1]) { ok = 0; break; }
      if (!ok) {
        if (shown++ < 20) printf("REJECT: bases line %ld does not generate the subspaces of masks line %ld\n", i + 1, i + 1);
        bad++;
      }
    }
  }
  if (bad) return 1;
  printf("ACCEPT: %ld distinct full flags of F_2^6, minimum injection distance %d >= 6, %ld >= %d, bases reproduce all flags\n",
         MA, mind, MA, TARGET);
  return 0;
}
