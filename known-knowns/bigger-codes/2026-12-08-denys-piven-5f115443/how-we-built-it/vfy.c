// vfy: full check of a binary constant weight code, fast for large codes.
// Every word must have length n and weight w, be distinct, and have no other code word at
// distance < d. Instead of comparing all pairs, each word's conflict neighbourhood (1..d/2-1
// swaps of a one with a zero) is generated and looked up in a hash set of the code.
// Usage: vfy n d w code.txt      prints "OK: M words ..." or "FAIL: ..."
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static uint32_t *H; static uint64_t hm; static uint8_t *U;
static uint64_t hs(uint32_t x) { uint64_t z = x * 0x9E3779B97F4A7C15ULL; return (z ^ (z >> 29)) & hm; }
static int has(uint32_t x) { for (uint64_t i = hs(x);; i = (i + 1) & hm) { if (!U[i]) return 0; if (H[i] == x) return 1; } }
static int put(uint32_t x) { for (uint64_t i = hs(x);; i = (i + 1) & hm) { if (!U[i]) { U[i] = 1; H[i] = x; return 1; } if (H[i] == x) return 0; } }
static int n, w, d;
static long checked;
// choose r ones to drop (from position list o) and r zeros to set, recursively
static int rec(uint32_t x, const int *o, int no, const int *z, int nz, int r, int io, int iz, int stage, uint32_t cur, int left) {
  if (stage == 0) { // dropping ones
    if (left == 0) return rec(x, o, no, z, nz, r, 0, 0, 1, cur, r);
    for (int i = io; i <= no - left; i++) if (rec(x, o, no, z, nz, r, i + 1, 0, 0, cur ^ (1u << o[i]), left - 1)) return 1;
    return 0;
  }
  if (left == 0) { checked++; return has(cur); }
  for (int i = iz; i <= nz - left; i++) if (rec(x, o, no, z, nz, r, 0, i + 1, 1, cur | (1u << z[i]), left - 1)) return 1;
  return 0;
}
int main(int argc, char **argv) {
  if (argc < 5) return 2;
  n = atoi(argv[1]); d = atoi(argv[2]); w = atoi(argv[3]);
  FILE *f = fopen(argv[4], "r"); if (!f) { printf("FAIL: cannot read file\n"); return 1; }
  long cap = 1 << 16, m = 0; uint32_t *C = malloc(cap * 4); char line[256];
  while (fgets(line, sizeof line, f)) {
    if (line[0] == '$' || line[0] == '#' || line[0] < '0') continue;
    if (m == cap) { cap *= 2; C = realloc(C, cap * 4); }
    C[m++] = (uint32_t)strtoul(line, 0, 16);
  }
  hm = 1; while (hm < (uint64_t)m * 3 + 16) hm <<= 1; H = malloc(hm * 4); U = calloc(hm, 1); hm--;
  for (long i = 0; i < m; i++) {
    if (__builtin_popcount(C[i]) != w) { printf("FAIL: word %08X has weight != %d\n", C[i], w); return 1; }
    if (n < 32 && C[i] >> n) { printf("FAIL: word %08X is longer than %d bits\n", C[i], n); return 1; }
    if (!put(C[i])) { printf("FAIL: duplicate word %08X\n", C[i]); return 1; }
  }
  // small codes: comparing all pairs is cheaper than generating neighbourhoods
  double D = 0; { double bo = 1, bz = 1; for (int r = 1; r <= d / 2 - 1; r++) { bo = bo * (w - r + 1) / r; bz = bz * (n - w - r + 1) / r; D += bo * bz; } }
  if ((double)m / 2 < D) {
    int t = w - d / 2;
    for (long i = 0; i < m; i++) for (long j = i + 1; j < m; j++)
      if (__builtin_popcount(C[i] & C[j]) > t) { printf("FAIL: words %08X and %08X are at distance %d\n", C[i], C[j], 2 * (w - __builtin_popcount(C[i] & C[j]))); return 1; }
    printf("OK: %ld words, length %d, weight %d, minimum distance >= %d (%ld pairs compared)\n", m, n, w, d, m * (m - 1) / 2);
    return 0;
  }
  for (long i = 0; i < m; i++) {
    int o[32], z[32], no = 0, nz = 0;
    for (int b = 0; b < n; b++) if (C[i] >> b & 1) o[no++] = b; else z[nz++] = b;
    for (int r = 1; r <= d / 2 - 1; r++)
      if (rec(C[i], o, no, z, nz, r, 0, 0, 0, C[i], r)) { printf("FAIL: word %08X has a code word at distance %d\n", C[i], 2 * r); return 1; }
  }
  printf("OK: %ld words, length %d, weight %d, minimum distance >= %d (%ld neighbours looked up)\n", m, n, w, d, checked);
  return 0;
}
