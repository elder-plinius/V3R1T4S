/* Independent verifier (standalone C11, __int128 arithmetic) for the V3R1T4S partial win p1, cell A350858(7).
 *
 * Cell A350858(7): minimum permanent of a 7 x 7 matrix whose entries are the first 49 primes,
 * each used once. No bound for A350858(7) is published in the OEIS; partial win p1 asks for an explicit
 * matrix whose exact permanent is strictly smaller than the p1 reference value, obtained by putting
 * the first 49 primes into the rank pattern of the A350565 record matrix (the k-th smallest entry
 * is replaced by the k-th prime).
 *
 * Build:  gcc -std=c11 -O2 -Wall -Wextra verify_glynn.c -o verify_glynn
 * Usage:  ./verify_glynn <matrix file>
 * Input:  7 lines of 7 non-negative decimal integers (an optional leading line holding one integer,
 *         as in some search outputs, is ignored).
 * Checks: 7 x 7 shape; the 49 entries are exactly the first 49 primes (generated here by trial
 *         division); the reference matrix is rebuilt here from the embedded A350565 rank pattern;
 *         the permanent of the input and of the reference are both computed by Glynn's formula on
 *         __int128; the input permanent must be strictly smaller.
 * Exit:   0 = accepted, 1 = mathematical rejection (a line starting with "REJECT:"), 2 = usage error.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <ctype.h>

#define N 7
static const char *CELL = "A350858(7)";
static const char *DIRECTION = "min";
static const char *RANK_SEQ = "A350565";
static const char *FORMULA = "Glynn";

/* A350565 record matrix (7 x 7, entries 1..49), embedded from the OEIS entry. */
static const int RANK_PATTERN[N][N] = {
    {1, 2, 3, 4, 5, 6, 7},
    {8, 14, 19, 23, 29, 33, 36},
    {9, 15, 21, 26, 32, 37, 41},
    {10, 16, 22, 28, 35, 40, 44},
    {11, 17, 24, 30, 38, 43, 46},
    {12, 18, 25, 31, 39, 45, 48},
    {13, 20, 27, 34, 42, 47, 49},
};

typedef __int128 i128;

static void p128(i128 v, char *out) {
    char b[64];
    int i = 0, o = 0, neg = v < 0;
    unsigned __int128 u = neg ? (unsigned __int128)(-(v + 1)) + 1 : (unsigned __int128)v;
    if (u == 0) { strcpy(out, "0"); return; }
    while (u) { b[i++] = (char)('0' + (int)(u % 10)); u /= 10; }
    if (neg) out[o++] = '-';
    while (i) out[o++] = b[--i];
    out[o] = 0;
}

static void reject(const char *msg) {
    printf("REJECT: %s\n", msg);
    exit(1);
}

static void first_primes(int count, int *primes) {
    int got = 0, c = 2;
    while (got < count) {
        int is_p = 1;
        for (int d = 2; d * d <= c; d++) if (c % d == 0) { is_p = 0; break; }
        if (is_p) primes[got++] = c;
        c++;
    }
}

/* Glynn's formula: per(A) = 2^(1-n) * sum_delta prod_k delta_k * prod_i sum_j delta_j a_ij,
 * over delta in {+1,-1}^n with delta_1 = +1. */
static i128 glynn_permanent(int M[N][N]) {
    i128 total = 0;
    for (int mask = 0; mask < (1 << (N - 1)); mask++) {
        int delta[N];
        delta[0] = 1;
        i128 sign = 1;
        for (int j = 1; j < N; j++) {
            delta[j] = (mask >> (j - 1)) & 1 ? -1 : 1;
            sign *= delta[j];
        }
        i128 prod = 1;
        for (int i = 0; i < N; i++) {
            i128 s = 0;
            for (int j = 0; j < N; j++) s += (i128)delta[j] * M[i][j];
            prod *= s;
        }
        total += sign * prod;
    }
    i128 div = (i128)1 << (N - 1);
    if (total % div != 0) reject("internal error: Glynn sum is not divisible by 2^(n-1)");
    return total / div;
}

static int split_tokens(char *line, char **toks, int max) {
    int n = 0;
    char *p = line;
    while (*p) {
        while (*p && isspace((unsigned char)*p)) p++;
        if (!*p) break;
        if (n < max) toks[n] = p;
        n++;
        while (*p && !isspace((unsigned char)*p)) p++;
        if (*p) { *p = 0; p++; }
    }
    return n;
}

static int all_digits(const char *t) {
    if (!*t) return 0;
    for (; *t; t++) if (!isdigit((unsigned char)*t)) return 0;
    return 1;
}

int main(int argc, char **argv) {
    if (argc != 2) {
        printf("usage: verify_glynn <matrix file>\n");
        return 2;
    }
    FILE *f = fopen(argv[1], "r");
    if (!f) { printf("ERROR: cannot read input file\n"); return 2; }
    char lines[64][512];
    int nl = 0;
    char buf[512];
    while (fgets(buf, sizeof buf, f)) {
        char *toks[64];
        char tmp[512];
        memcpy(tmp, buf, sizeof tmp - 1); tmp[sizeof tmp - 1] = 0;
        if (split_tokens(tmp, toks, 64) == 0) continue;
        if (nl >= 64) { fclose(f); reject("wrong dimensions: too many lines"); }
        memcpy(lines[nl], buf, 511); lines[nl][511] = 0;
        nl++;
    }
    fclose(f);
    int start = 0;
    if (nl == N + 1) {
        char tmp[512]; char *toks[64];
        memcpy(tmp, lines[0], 511); tmp[511] = 0;
        if (split_tokens(tmp, toks, 64) == 1 && all_digits(toks[0])) start = 1;
    }
    int rows = nl - start;
    char msg[1024];
    if (rows != N) {
        snprintf(msg, sizeof msg, "wrong dimensions: expected 7 rows of 7 entries, found %d rows", rows);
        reject(msg);
    }
    int M[N][N];
    for (int i = 0; i < N; i++) {
        char tmp[512]; char *toks[64];
        memcpy(tmp, lines[start + i], 511); tmp[511] = 0;
        int nt = split_tokens(tmp, toks, 64);
        if (nt != N) {
            snprintf(msg, sizeof msg, "wrong dimensions: row %d has %d entries, expected 7", i + 1, nt);
            reject(msg);
        }
        for (int j = 0; j < N; j++) {
            if (!all_digits(toks[j]) || strlen(toks[j]) > 9) {
                snprintf(msg, sizeof msg, "malformed entry in row %d: '%s' is not a non-negative decimal integer", i + 1, toks[j]);
                reject(msg);
            }
            M[i][j] = atoi(toks[j]);
        }
    }

    int primes[N * N];
    first_primes(N * N, primes);
    int flat[N * N], k = 0;
    for (int i = 0; i < N; i++) for (int j = 0; j < N; j++) flat[k++] = M[i][j];
    for (int a = 0; a < N * N; a++) for (int b = a + 1; b < N * N; b++)
        if (flat[b] < flat[a]) { int t = flat[a]; flat[a] = flat[b]; flat[b] = t; }
    int same = 1;
    for (int a = 0; a < N * N; a++) if (flat[a] != primes[a]) same = 0;
    if (!same) {
        for (int i = 0; i < N; i++) for (int j = 0; j < N; j++) {
            int in = 0;
            for (int a = 0; a < N * N; a++) if (primes[a] == M[i][j]) in = 1;
            if (!in) {
                snprintf(msg, sizeof msg, "entry %d at row %d, column %d is not one of the first 49 primes", M[i][j], i + 1, j + 1);
                reject(msg);
            }
        }
        for (int a = 0; a < N * N; a++) {
            int cnt = 0;
            for (int b = 0; b < N * N; b++) if (flat[b] == primes[a]) cnt++;
            if (cnt != 1) {
                snprintf(msg, sizeof msg, "entries are not exactly the first 49 primes: prime %d occurs %d times", primes[a], cnt);
                reject(msg);
            }
        }
        reject("entries are not exactly the first 49 primes");
    }

    int ref[N][N];
    int rflat[N * N]; k = 0;
    for (int i = 0; i < N; i++) for (int j = 0; j < N; j++) {
        int v = RANK_PATTERN[i][j];
        if (v < 1 || v > N * N) reject("internal error: embedded rank pattern is not a permutation of 1..49");
        rflat[k++] = v;
        ref[i][j] = primes[v - 1];
    }
    for (int a = 0; a < N * N; a++) for (int b = a + 1; b < N * N; b++)
        if (rflat[b] < rflat[a]) { int t = rflat[a]; rflat[a] = rflat[b]; rflat[b] = t; }
    for (int a = 0; a < N * N; a++) if (rflat[a] != a + 1) reject("internal error: embedded rank pattern is not a permutation of 1..49");

    i128 pw = glynn_permanent(M);
    i128 pr = glynn_permanent(ref);
    char sw[64], sr[64], sd[64];
    p128(pw, sw); p128(pr, sr);
    if (strcmp(DIRECTION, "min") == 0) {
        if (!(pw < pr)) {
            snprintf(msg, sizeof msg, "witness permanent %s is not strictly smaller than the p1 reference permanent %s "
                     "(reference: primes in the rank pattern of the %s(7) record matrix)", sw, sr, RANK_SEQ);
            reject(msg);
        }
        p128(pr - pw, sd);
        printf("ACCEPT: p1 %s: 7x7 matrix whose 49 entries are exactly the first 49 primes; %s permanent %s "
               "vs p1 reference permanent %s (strictly smaller by %s; reference = primes in the rank pattern of the %s(7) record matrix)\n",
               CELL, FORMULA, sw, sr, sd, RANK_SEQ);
    } else {
        if (!(pw > pr)) {
            snprintf(msg, sizeof msg, "witness permanent %s is not strictly larger than the p1 reference permanent %s "
                     "(reference: primes in the rank pattern of the %s(7) record matrix)", sw, sr, RANK_SEQ);
            reject(msg);
        }
        p128(pw - pr, sd);
        printf("ACCEPT: p1 %s: 7x7 matrix whose 49 entries are exactly the first 49 primes; %s permanent %s "
               "vs p1 reference permanent %s (strictly larger by %s; reference = primes in the rank pattern of the %s(7) record matrix)\n",
               CELL, FORMULA, sw, sr, sd, RANK_SEQ);
    }
    return 0;
}
