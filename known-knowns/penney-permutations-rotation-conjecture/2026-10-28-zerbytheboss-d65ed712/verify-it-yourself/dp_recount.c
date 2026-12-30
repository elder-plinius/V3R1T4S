/* Standalone exact integer consecutive-pattern DP verifier for Penney's game on permutations.
 * Reads lines of: k H s_0 ... s_{k-1} t_0 ... t_{k-1}
 * Writes lines of: A B R H_fact (exact decimal integers)
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef struct { uint64_t w[4]; } U256;

static inline int u256_is_zero(U256 a) {
    return (a.w[0] | a.w[1] | a.w[2] | a.w[3]) == 0;
}
static inline U256 u256_add(U256 a, U256 b) {
    U256 r;
    __uint128_t c = 0;
    for (int i = 0; i < 4; i++) {
        __uint128_t s = (__uint128_t)a.w[i] + b.w[i] + c;
        r.w[i] = (uint64_t)s;
        c = s >> 64;
    }
    return r;
}
static inline U256 u256_mul_u64(U256 a, uint64_t m) {
    U256 r;
    __uint128_t c = 0;
    for (int i = 0; i < 4; i++) {
        __uint128_t p = (__uint128_t)a.w[i] * m + c;
        r.w[i] = (uint64_t)p;
        c = p >> 64;
    }
    return r;
}
static void u256_print(U256 a) {
    if (u256_is_zero(a)) { putchar('0'); return; }
    char buf[128];
    int n = 0;
    while (!u256_is_zero(a)) {
        __uint128_t rem = 0;
        for (int i = 3; i >= 0; i--) {
            __uint128_t cur = (rem << 64) | a.w[i];
            a.w[i] = (uint64_t)(cur / 10);
            rem = cur % 10;
        }
        buf[n++] = (char)('0' + (int)rem);
    }
    for (int i = n - 1; i >= 0; i--) putchar(buf[i]);
}

static inline int match_pat(const int *w, const int *pat, int k) {
    for (int i = 0; i < k; i++) {
        int rk = 1;
        int wi = w[i];
        for (int j = 0; j < k; j++) {
            if (w[j] < wi || (w[j] == wi && j < i)) rk++;
        }
        if (rk != pat[i]) return 0;
    }
    return 1;
}

static void solve_k4(int H, const int sigma[4], const int tau[4]) {
    int stride = H + 2;
    size_t s2 = (size_t)stride * stride;
    size_t s3 = s2 * stride;
    U256 *counts = (U256*)calloc(s3, sizeof(U256));
    U256 *next_c = (U256*)calloc(s3, sizeof(U256));
    int *act = (int*)malloc(s3 * 3 * sizeof(int));
    int *nact = (int*)malloc(s3 * 3 * sizeof(int));
    int n_act = 0;
    int init3[6][3] = {{1,2,3},{1,3,2},{2,1,3},{2,3,1},{3,1,2},{3,2,1}};
    U256 one = {{1,0,0,0}};
    for (int i = 0; i < 6; i++) {
        size_t idx = (size_t)init3[i][0] + stride * init3[i][1] + s2 * init3[i][2];
        counts[idx] = one;
        act[n_act*3+0] = init3[i][0];
        act[n_act*3+1] = init3[i][1];
        act[n_act*3+2] = init3[i][2];
        n_act++;
    }
    U256 av_s[64], av_t[64], fact[64];
    memset(av_s, 0, sizeof(av_s));
    memset(av_t, 0, sizeof(av_t));
    fact[0] = one;
    for (int i = 1; i <= H; i++) fact[i] = u256_mul_u64(fact[i-1], (uint64_t)i);

    U256 R = {{0,0,0,0}};
    for (int m = 4; m <= H; m++) {
        U256 am = {{0,0,0,0}}, bm = {{0,0,0,0}};
        int n_nact = 0;
        for (int a = 0; a < n_act; a++) {
            int u1 = act[a*3+0], u2 = act[a*3+1], u3 = act[a*3+2];
            size_t idx = (size_t)u1 + stride * u2 + s2 * u3;
            U256 c = counts[idx];
            if (u256_is_zero(c)) continue;
            counts[idx] = (U256){{0,0,0,0}};
            for (int v = 1; v <= m; v++) {
                int w[4] = {u1 < v ? u1 : u1+1, u2 < v ? u2 : u2+1, u3 < v ? u3 : u3+1, v};
                if (match_pat(w, sigma, 4)) {
                    am = u256_add(am, c);
                } else if (match_pat(w, tau, 4)) {
                    bm = u256_add(bm, c);
                } else {
                    size_t nidx = (size_t)w[1] + stride * w[2] + s2 * v;
                    if (u256_is_zero(next_c[nidx])) {
                        nact[n_nact*3+0] = w[1];
                        nact[n_nact*3+1] = w[2];
                        nact[n_nact*3+2] = v;
                        n_nact++;
                    }
                    next_c[nidx] = u256_add(next_c[nidx], c);
                }
            }
        }
        av_s[m] = am;
        av_t[m] = bm;
        R = (U256){{0,0,0,0}};
        for (int a = 0; a < n_nact; a++) {
            size_t idx = (size_t)nact[a*3+0] + stride * nact[a*3+1] + s2 * nact[a*3+2];
            R = u256_add(R, next_c[idx]);
            counts[idx] = next_c[idx];
            next_c[idx] = (U256){{0,0,0,0}};
        }
        int *tmp = act; act = nact; nact = tmp;
        n_act = n_nact;
    }
    U256 A = {{0,0,0,0}}, B = {{0,0,0,0}};
    for (int j = 4; j <= H; j++) {
        U256 ta = av_s[j], tb = av_t[j];
        for (int x = j + 1; x <= H; x++) {
            ta = u256_mul_u64(ta, (uint64_t)x);
            tb = u256_mul_u64(tb, (uint64_t)x);
        }
        A = u256_add(A, ta);
        B = u256_add(B, tb);
    }
    u256_print(A); putchar(' ');
    u256_print(B); putchar(' ');
    u256_print(R); putchar(' ');
    u256_print(fact[H]); putchar('\n');
    free(counts); free(next_c); free(act); free(nact);
}

static void solve_k5(int H, const int sigma[5], const int tau[5]) {
    int stride = H + 2;
    size_t s2 = (size_t)stride * stride;
    size_t s3 = s2 * stride;
    size_t s4 = s3 * stride;
    uint64_t *counts = (uint64_t*)calloc(s4, sizeof(uint64_t));
    uint64_t *next_c = (uint64_t*)calloc(s4, sizeof(uint64_t));
    uint32_t *act = (uint32_t*)malloc(s4 * sizeof(uint32_t));
    uint32_t *nact = (uint32_t*)malloc(s4 * sizeof(uint32_t));
    int n_act = 0;
    for (int a=1;a<=4;a++) for (int b=1;b<=4;b++) if (b!=a)
    for (int c=1;c<=4;c++) if (c!=a && c!=b)
    for (int d=1;d<=4;d++) if (d!=a && d!=b && d!=c) {
        size_t idx = (size_t)a + stride*b + s2*c + s3*d;
        counts[idx] = 1;
        act[n_act++] = (uint32_t)(a | (b<<8) | (c<<16) | (d<<24));
    }
    uint64_t av_s[32] = {0}, av_t[32] = {0}, fact[32] = {0};
    fact[0] = 1;
    for (int i = 1; i <= H; i++) fact[i] = fact[i-1] * (uint64_t)i;
    uint64_t R = 0;
    for (int m = 5; m <= H; m++) {
        uint64_t am = 0, bm = 0;
        int n_nact = 0;
        for (int a = 0; a < n_act; a++) {
            uint32_t pk = act[a];
            int u1 = pk & 0xFF, u2 = (pk>>8)&0xFF, u3 = (pk>>16)&0xFF, u4 = (pk>>24)&0xFF;
            size_t idx = (size_t)u1 + stride*u2 + s2*u3 + s3*u4;
            uint64_t c = counts[idx];
            if (!c) continue;
            counts[idx] = 0;
            for (int v = 1; v <= m; v++) {
                int w[5] = {u1<v?u1:u1+1, u2<v?u2:u2+1, u3<v?u3:u3+1, u4<v?u4:u4+1, v};
                if (match_pat(w, sigma, 5)) {
                    am += c;
                } else if (match_pat(w, tau, 5)) {
                    bm += c;
                } else {
                    size_t nidx = (size_t)w[1] + stride*w[2] + s2*w[3] + s3*v;
                    if (!next_c[nidx]) {
                        nact[n_nact++] = (uint32_t)(w[1] | (w[2]<<8) | (w[3]<<16) | (v<<24));
                    }
                    next_c[nidx] += c;
                }
            }
        }
        av_s[m] = am;
        av_t[m] = bm;
        R = 0;
        for (int a = 0; a < n_nact; a++) {
            uint32_t pk = nact[a];
            int u1 = pk & 0xFF, u2 = (pk>>8)&0xFF, u3 = (pk>>16)&0xFF, u4 = (pk>>24)&0xFF;
            size_t idx = (size_t)u1 + stride*u2 + s2*u3 + s3*u4;
            uint64_t c = next_c[idx];
            R += c;
            counts[idx] = c;
            next_c[idx] = 0;
        }
        uint32_t *tmp = act; act = nact; nact = tmp;
        n_act = n_nact;
    }
    uint64_t A = 0, B = 0;
    for (int j = 5; j <= H; j++) {
        uint64_t mult = fact[H] / fact[j];
        A += av_s[j] * mult;
        B += av_t[j] * mult;
    }
    printf("%llu %llu %llu %llu\n", (unsigned long long)A, (unsigned long long)B, (unsigned long long)R, (unsigned long long)fact[H]);
    free(counts); free(next_c); free(act); free(nact);
}

int main(void) {
    int k, H;
    while (scanf("%d %d", &k, &H) == 2) {
        if (k == 4) {
            int s[4], t[4];
            for (int i = 0; i < 4; i++) if (scanf("%d", &s[i]) != 1) return 1;
            for (int i = 0; i < 4; i++) if (scanf("%d", &t[i]) != 1) return 1;
            solve_k4(H, s, t);
        } else if (k == 5) {
            int s[5], t[5];
            for (int i = 0; i < 5; i++) if (scanf("%d", &s[i]) != 1) return 1;
            for (int i = 0; i < 5; i++) if (scanf("%d", &t[i]) != 1) return 1;
            solve_k5(H, s, t);
        } else {
            return 2;
        }
    }
    return 0;
}
