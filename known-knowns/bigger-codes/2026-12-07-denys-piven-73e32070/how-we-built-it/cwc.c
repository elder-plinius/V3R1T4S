// Constant weight code tools for any n <= 32, weight w, distance d.
// Two words conflict when |x & y| > w - d/2 (distance < d).
// Usage: cwc n d w code.txt K out.txt
// Writes every weight-w word with <= K conflicts with the code (K=0: words that can be added),
// one per line as "HEX k". Prints counts per k.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <pthread.h>
static uint32_t C[1 << 20]; static int M, K, n, w, t; static FILE *out; static int nextp; static long cnt[64];
static pthread_mutex_t mu = PTHREAD_MUTEX_INITIALIZER;
static int TOP; // number of top bits used to split work
static void *work(void *u) {
  char buf[1 << 16]; int nb = 0; long lc[64] = {0};
  for (;;) {
    pthread_mutex_lock(&mu); int p = nextp++; pthread_mutex_unlock(&mu);
    if (p >= (1 << TOP)) break;
    int low = n - TOP, r = w - __builtin_popcount(p);
    if (r < 0 || r > low) continue;
    uint32_t hi = (uint32_t)p << low;
    uint64_t v = r ? (1ULL << r) - 1 : 0, lim = 1ULL << low;
    for (;;) {
      uint32_t x = hi | (uint32_t)v; int k = 0;
      for (int i = 0; i < M; i++) if (__builtin_popcount(x & C[i]) > t && C[i] != x) { if (++k > K) break; }
      int isc = 0; if (k <= K) for (int i = 0; i < M; i++) if (C[i] == x) { isc = 1; break; }
      if (k <= K && !isc) { lc[k]++; nb += sprintf(buf + nb, "%08X %d\n", x, k);
        if (nb > (1 << 16) - 64) { pthread_mutex_lock(&mu); fwrite(buf, 1, nb, out); pthread_mutex_unlock(&mu); nb = 0; } }
      if (v == 0) break;
      uint64_t tt = v | (v - 1); v = (tt + 1) | (((~tt & -~tt) - 1) >> (__builtin_ctzll(v) + 1));
      if (v >= lim) break;
    }
  }
  pthread_mutex_lock(&mu); fwrite(buf, 1, nb, out); for (int i = 0; i <= K; i++) cnt[i] += lc[i]; pthread_mutex_unlock(&mu);
  return 0;
}
int main(int argc, char **argv) {
  n = atoi(argv[1]); int d = atoi(argv[2]); w = atoi(argv[3]); t = w - d / 2;
  FILE *f = fopen(argv[4], "r"); char line[256];
  while (fgets(line, sizeof line, f)) { if (line[0] == '$' || line[0] < '0') continue; C[M++] = strtoul(line, 0, 16); }
  K = atoi(argv[5]); out = fopen(argv[6], "w"); TOP = n > 12 ? 8 : 2;
  pthread_t th[14]; for (int i = 0; i < 14; i++) pthread_create(&th[i], 0, work, 0); for (int i = 0; i < 14; i++) pthread_join(th[i], 0);
  fclose(out);
  printf("code %d words;", M); for (int i = 0; i <= K; i++) printf(" k=%d: %ld", i, cnt[i]); printf("\n");
}
