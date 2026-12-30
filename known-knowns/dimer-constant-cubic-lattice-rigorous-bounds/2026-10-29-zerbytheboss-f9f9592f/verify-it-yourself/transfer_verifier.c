/*
 * Standalone exact-arithmetic transfer-matrix verifier for 3D (5,5) dimers.
 *
 * Reconstructs the diagonal-layer transfer operator T_{5,5} on the 5x5 torus
 * with displacement set D = {(0,0), (1,0), (0,1)} and 150-element symmetry
 * group G_{5,5} = V_{5,5} \rtimes K_{5,5} directly from the lattice definition.
 *
 * Computes exact integer matrix-vector products Y^{(k)} u and X^{(k)} (Y^{(k)} u)
 * across ALL 13 cardinality sectors k = 0..12 (covering all 2^25 = 33,554,432
 * states via T^2 block decomposition X^{(k)} Y^{(k)} <-> Y^{(k)} X^{(k)}) using
 * an exact, matrix-free 25-vertex frontier-DP sweep (~350 MB RAM, < 30s on 8 cores).
 *
 * Includes built-in equivalence self-tests comparing the frontier-DP operator
 * against direct brute-force injective matching enumeration (per A[U, V^c]) on
 * (2,2), (3,3), and spot-checked rows of (5,5) Sector 12.
 */

#include <assert.h>
#include <pthread.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

__extension__ typedef unsigned __int128 u128;

typedef struct {
    u128 hi;
    u128 lo;
} u256;

static u256 mul_u128(u128 a, u128 b) {
    uint64_t a0 = (uint64_t)a, a1 = (uint64_t)(a >> 64);
    uint64_t b0 = (uint64_t)b, b1 = (uint64_t)(b >> 64);
    u128 p00 = (u128)a0 * b0;
    u128 p01 = (u128)a0 * b1;
    u128 p10 = (u128)a1 * b0;
    u128 p11 = (u128)a1 * b1;
    u128 mid = (p00 >> 64) + (uint64_t)p01 + (uint64_t)p10;
    u128 lo = ((u128)(uint64_t)mid << 64) | (uint64_t)p00;
    u128 hi = p11 + (p01 >> 64) + (p10 >> 64) + (mid >> 64);
    u256 res = { hi, lo };
    return res;
}

static int u256_gt(u256 x, u256 y) {
    return (x.hi > y.hi) || (x.hi == y.hi && x.lo > y.lo);
}

static void print_u128(u128 v) {
    if (v == 0) {
        putchar('0');
        return;
    }
    char buf[64];
    int n = 0;
    while (v > 0) {
        buf[n++] = (char)('0' + (v % 10));
        v /= 10;
    }
    while (n > 0) putchar(buf[--n]);
}

static int parse_u128_strict(const char *s, u128 *out) {
    if (!s || *s < '0' || *s > '9') return 0;
    u128 v = 0;
    while (*s >= '0' && *s <= '9') {
        unsigned d = (unsigned)(*s - '0');
        u128 prev = v;
        v = v * 10 + d;
        if (v < prev) return 0;
        s++;
    }
    if (*s != '\0' && *s != '\n' && *s != '\r' && *s != ' ') return 0;
    *out = v;
    return 1;
}

/* ---------- Direct brute-force injective matching enumeration (reference definition) ---------- */

static void bt_enum(int idx, int nverts, const int *verts, const int d_maps[3][25],
                    uint32_t cur_img, uint32_t full_mask, const u128 *g_full, u128 *acc) {
    if (idx == nverts) {
        *acc += g_full[full_mask ^ cur_img];
        return;
    }
    int v = verts[idx];
    for (int d = 0; d < 3; d++) {
        int tv = d_maps[d][v];
        if (!((cur_img >> tv) & 1u)) {
            bt_enum(idx + 1, nverts, verts, d_maps, cur_img | (1u << tv), full_mask, g_full, acc);
        }
    }
}

/* Generic small-torus frontier-DP in exact u128 (for m x n self-tests) */
static void dp_small_torus(int m, int n, int k, const u128 *g_full,
                           const uint32_t *reps, int num_reps, u128 *out_reps) {
    const int N = m * n;
    const uint32_t total = 1u << N;
    const uint32_t full_mask = total - 1u;
    u128 *A = (u128 *)calloc(total, sizeof(u128));
    u128 *buf0 = (u128 *)calloc((size_t)(1u << (2 * n)), sizeof(u128));
    u128 *buf1 = (u128 *)calloc((size_t)(1u << (2 * n)), sizeof(u128));
    if (!A || !buf0 || !buf1) { fprintf(stderr, "OOM in dp_small_torus\n"); exit(2); }
    memset(out_reps, 0, (size_t)num_reps * sizeof(u128));

    for (int wr = 0; wr < (1 << n); wr++) {
        int wr_pc = __builtin_popcount((unsigned)wr);
        if (wr_pc > k) continue;
        int k_r = k - wr_pc;
        for (uint32_t mask = 0; mask < total; mask++) {
            if (__builtin_popcount(mask) == k_r && (mask & (uint32_t)wr) == 0u) {
                A[mask] = g_full[full_mask ^ (mask | (uint32_t)wr)];
            } else {
                A[mask] = 0;
            }
        }
        for (int x = 0; x < m - 1; x++) {
            int shift = x * n;
            int two_n = 2 * n;
            int inner_sz = 1 << two_n;
            int outer_cnt = 1 << (N - two_n);
            uint32_t low_mask = (1u << shift) - 1u;
            for (int om = 0; om < outer_cnt; om++) {
                uint32_t base = ((uint32_t)om & low_mask) | (((uint32_t)om & ~low_mask) << two_n);
                for (int s = 0; s < inner_sz; s++) buf0[s] = A[base | ((uint32_t)s << shift)];
                for (int s = 0; s < inner_sz; s += 2) { buf1[s] = buf0[s | 1]; buf1[s | 1] = 0; }
                for (int y = 0; y < n; y++) {
                    int bv = 1 << y, br = 1 << (y + 1), bd = 1 << (y + n);
                    for (int s = 0; s < inner_sz; s++) {
                        if (s & bv) continue;
                        u128 val = buf0[s];
                        if (!val) continue;
                        if (y < n - 1 && (s & br)) buf0[s ^ bv ^ br] += val;
                        if (s & bd) buf0[s ^ bv ^ bd] += val;
                    }
                }
                for (int y = 0; y < n - 1; y++) {
                    int bv = 1 << y, br = 1 << (y + 1), bd = 1 << (y + n);
                    for (int s = 0; s < inner_sz; s++) {
                        if (s & bv) continue;
                        u128 val = buf1[s];
                        if (!val) continue;
                        if (s & br) buf1[s ^ bv ^ br] += val;
                        if (s & bd) buf1[s ^ bv ^ bd] += val;
                    }
                }
                int blast = 1 << (n - 1);
                for (int s = 0; s < inner_sz; s++) {
                    if (!(s & blast)) buf0[s | blast] += buf1[s];
                }
                for (int s = 0; s < inner_sz; s++) A[base | ((uint32_t)s << shift)] = buf0[s];
            }
        }
        /* Last row x = m - 1 */
        {
            int shift = (m - 1) * n;
            int inner_sz = 1 << n;
            int outer_cnt = 1 << shift;
            int last_pre = (wr >> (n - 1)) & 1;
            for (int om = 0; om < outer_cnt; om++) {
                uint32_t base = (uint32_t)om;
                for (int s = 0; s < inner_sz; s++) buf0[s] = A[base | ((uint32_t)s << shift)];
                if (!last_pre) {
                    for (int s = 0; s < inner_sz; s += 2) { buf1[s] = buf0[s | 1]; buf1[s | 1] = 0; }
                }
                for (int y = 0; y < n; y++) {
                    int bv = 1 << y, br = 1 << (y + 1);
                    if ((wr >> y) & 1) {
                        for (int s = 0; s < inner_sz; s++)
                            if (!(s & bv)) { buf0[s | bv] = buf0[s]; buf0[s] = 0; }
                    } else if (y < n - 1) {
                        for (int s = 0; s < inner_sz; s++)
                            if (!(s & bv) && (s & br)) buf0[s ^ bv ^ br] += buf0[s];
                    }
                }
                if (!last_pre) {
                    for (int y = 0; y < n; y++) {
                        int bv = 1 << y, br = 1 << (y + 1);
                        if (y == n - 1 || ((wr >> y) & 1)) {
                            for (int s = 0; s < inner_sz; s++)
                                if (!(s & bv)) { buf1[s | bv] = buf1[s]; buf1[s] = 0; }
                        } else {
                            for (int s = 0; s < inner_sz; s++)
                                if (!(s & bv) && (s & br)) buf1[s ^ bv ^ br] += buf1[s];
                        }
                    }
                    for (int s = 0; s < inner_sz; s++) buf0[s] += buf1[s];
                }
                for (int s = 0; s < inner_sz; s++) A[base | ((uint32_t)s << shift)] = buf0[s];
            }
        }
        for (int r = 0; r < num_reps; r++) out_reps[r] += A[reps[r]];
    }
    free(A);
    free(buf0);
    free(buf1);
}

static int run_small_self_test(int m, int n) {
    int N = m * n;
    uint32_t total = 1u << N;
    uint32_t full_mask = total - 1u;
    int d_maps[3][25];
    int dx[3] = {0, 1, 0}, dy[3] = {0, 0, 1};
    for (int d = 0; d < 3; d++)
        for (int x = 0; x < m; x++)
            for (int y = 0; y < n; y++)
                d_maps[d][x * n + y] = ((x + dx[d]) % m) * n + ((y + dy[d]) % n);

    u128 *g = (u128 *)calloc(total, sizeof(u128));
    uint32_t *reps = (uint32_t *)malloc(total * sizeof(uint32_t));
    u128 *out = (u128 *)calloc(total, sizeof(u128));
    for (uint32_t mask = 0; mask < total; mask++) g[mask] = (u128)(mask * 2654435761u + 17u);

    int checked = 0;
    for (int k = 0; k <= N; k++) {
        int nr = 0;
        for (uint32_t mask = 0; mask < total; mask++)
            if (__builtin_popcount(mask) == k) reps[nr++] = mask;
        dp_small_torus(m, n, k, g, reps, nr, out);
        for (int r = 0; r < nr; r++) {
            uint32_t mask = reps[r];
            int verts[25], nv = 0;
            uint32_t tmp = mask;
            while (tmp) { int v = __builtin_ctz(tmp); tmp &= tmp - 1u; verts[nv++] = v; }
            u128 ref = 0;
            bt_enum(0, nv, verts, d_maps, 0, full_mask, g, &ref);
            if (ref != out[r]) {
                fprintf(stderr, "Self-test mismatch on (%d,%d) k=%d mask=%u\n", m, n, k, mask);
                free(g); free(reps); free(out);
                return 0;
            }
            checked++;
        }
    }
    free(g); free(reps); free(out);
    return checked;
}

/* ---------- High-speed 8-way cache-line-blocked (5,5) exact transfer engine ---------- */

static uint16_t e1_src[4][256], e1_dst[4][256];
static uint16_t e2_src[5][256], e2_dst[5][256];
static uint8_t  le1_src[4][8],  le1_dst[4][8];
static uint8_t  lpre_src[5][16], lpre_dst[5][16];

static void init_tables(void) {
    for (int y = 0; y < 4; y++) {
        int bv = 1 << y, br = 1 << (y + 1);
        int c = 0;
        for (int s = 0; s < 1024; s++)
            if (!(s & bv) && (s & br)) { e1_src[y][c] = (uint16_t)s; e1_dst[y][c] = (uint16_t)(s ^ bv ^ br); c++; }
        c = 0;
        for (int s = 0; s < 32; s++)
            if (!(s & bv) && (s & br)) { le1_src[y][c] = (uint8_t)s; le1_dst[y][c] = (uint8_t)(s ^ bv ^ br); c++; }
    }
    for (int y = 0; y < 5; y++) {
        int bv = 1 << y, bd = 1 << (y + 5);
        int c = 0;
        for (int s = 0; s < 1024; s++)
            if (!(s & bv) && (s & bd)) { e2_src[y][c] = (uint16_t)s; e2_dst[y][c] = (uint16_t)(s ^ bv ^ bd); c++; }
        c = 0;
        for (int s = 0; s < 32; s++)
            if (!(s & bv)) { lpre_src[y][c] = (uint8_t)s; lpre_dst[y][c] = (uint8_t)(s | bv); c++; }
    }
}

typedef struct {
    int n_threads;
    uint32_t k_mask;
    int wrap_r;
    int wr_pc;
    int row;
    uint64_t *A;
    uint64_t *g_by_k[26];
    const uint16_t *orbit_id;
    int mode; /* 0 = init, 1 = mid_row, 2 = last_row, 3 = exit */
    int next_idx;
    pthread_mutex_t mtx;
    pthread_cond_t cv_start;
    pthread_cond_t cv_done;
    int gen;
    int done_cnt;
} Pool64;

typedef struct { Pool64 *pool; int tid; } WorkerArg64;

static void do_init64(Pool64 *p) {
    const uint32_t total = 1u << 25;
    const uint32_t fm = total - 1u;
    const uint32_t wr = (uint32_t)p->wrap_r;
    const int wr_pc = p->wr_pc;
    const uint32_t k_mask = p->k_mask;
    uint64_t *A = p->A;
    const uint16_t *oid = p->orbit_id;
    const int step = 1 << 16;

    for (;;) {
        uint32_t start = (uint32_t)__sync_fetch_and_add(&p->next_idx, step);
        if (start >= total) break;
        uint32_t end = start + (uint32_t)step;
        if (end > total) end = total;
        for (uint32_t m = start; m < end; m++) {
            if ((m & wr) == 0u) {
                int k = __builtin_popcount(m) + wr_pc;
                if ((k_mask >> k) & 1u) {
                    A[m] = p->g_by_k[25 - k][oid[fm ^ (m | wr)]];
                    continue;
                }
            }
            A[m] = 0;
        }
    }
}

static void do_row0_64(Pool64 *p) {
    const int wr_pc = p->wr_pc;
    const uint32_t k_mask = p->k_mask;
    uint64_t *A = p->A;
    uint64_t buf1[1024];

    for (;;) {
        int start = __sync_fetch_and_add(&p->next_idx, 128);
        if (start >= 32768) break;
        int end = start + 128;
        if (end > 32768) end = 32768;
        for (int om = start; om < end; om++) {
            int fpc = __builtin_popcount((unsigned)om);
            if (!((k_mask >> (fpc + wr_pc)) & 0x7FFu)) continue;

            uint64_t * restrict b0 = A + ((uint32_t)om << 10);
            uint64_t any = 0;
            for (int s = 0; s < 1024; s++) any |= b0[s];
            if (!any) continue;

            uint64_t any1 = 0;
            for (int s = 0; s < 1024; s += 2) {
                uint64_t v = b0[s | 1];
                buf1[s] = v;
                buf1[s | 1] = 0;
                any1 |= v;
            }
            for (int y = 0; y < 5; y++) {
                if (y < 4) {
                    const uint16_t *src = e1_src[y], *dst = e1_dst[y];
                    for (int i = 0; i < 256; i++) b0[dst[i]] += b0[src[i]];
                }
                const uint16_t *src2 = e2_src[y], *dst2 = e2_dst[y];
                for (int i = 0; i < 256; i++) b0[dst2[i]] += b0[src2[i]];
            }
            if (any1) {
                for (int y = 0; y < 4; y++) {
                    const uint16_t *src = e1_src[y], *dst = e1_dst[y];
                    for (int i = 0; i < 256; i++) buf1[dst[i]] += buf1[src[i]];
                    const uint16_t *src2 = e2_src[y], *dst2 = e2_dst[y];
                    for (int i = 0; i < 256; i++) buf1[dst2[i]] += buf1[src2[i]];
                }
                for (int s = 0; s < 1024; s++)
                    if (!(s & 16)) b0[s | 16] += buf1[s];
            }
        }
    }
}

static void do_mid_row64(Pool64 *p) {
    const int x = p->row;
    const int shift = x * 5;
    const int low_cnt = 1 << shift;
    const int hi_cnt  = 1 << (15 - shift);
    const int blocks_per_hi = low_cnt / 8;
    const int num_blocks = hi_cnt * blocks_per_hi;
    const int wr_pc = p->wr_pc;
    const uint32_t k_mask = p->k_mask;
    uint64_t *A = p->A;

    uint64_t buf0[1024][8];
    uint64_t buf1[1024][8];

    for (;;) {
        int start = __sync_fetch_and_add(&p->next_idx, 32);
        if (start >= num_blocks) break;
        int end = start + 32;
        if (end > num_blocks) end = num_blocks;
        for (int blk = start; blk < end; blk++) {
            int hi = blk / blocks_per_hi;
            int lo8 = (blk % blocks_per_hi) * 8;
            uint32_t base = ((uint32_t)hi << (shift + 10)) | (uint32_t)lo8;

            int base_pc = __builtin_popcount((unsigned)hi) + __builtin_popcount((unsigned)lo8);
            uint32_t active = 0;
            for (int dp = 0; dp <= 3; dp++) {
                int sh = base_pc + dp + wr_pc;
                if (sh <= 25) active |= (k_mask >> sh) & 0x7FFu;
            }
            if (!active) continue;

            uint64_t any = 0;
            for (int s = 0; s < 1024; s++) {
                const uint64_t * restrict src = A + (base | ((uint32_t)s << shift));
                uint64_t * restrict dst = buf0[s];
                for (int l = 0; l < 8; l++) { uint64_t v = src[l]; dst[l] = v; any |= v; }
            }
            if (!any) continue;

            uint64_t any1 = 0;
            for (int s = 0; s < 1024; s += 2) {
                for (int l = 0; l < 8; l++) {
                    uint64_t v = buf0[s | 1][l];
                    buf1[s][l] = v;
                    buf1[s | 1][l] = 0;
                    any1 |= v;
                }
            }
            for (int y = 0; y < 5; y++) {
                if (y < 4) {
                    const uint16_t *src = e1_src[y], *dst = e1_dst[y];
                    for (int i = 0; i < 256; i++) {
                        uint64_t * restrict d = buf0[dst[i]];
                        const uint64_t * restrict s = buf0[src[i]];
                        for (int l = 0; l < 8; l++) d[l] += s[l];
                    }
                }
                const uint16_t *src2 = e2_src[y], *dst2 = e2_dst[y];
                for (int i = 0; i < 256; i++) {
                    uint64_t * restrict d = buf0[dst2[i]];
                    const uint64_t * restrict s = buf0[src2[i]];
                    for (int l = 0; l < 8; l++) d[l] += s[l];
                }
            }
            if (any1) {
                for (int y = 0; y < 4; y++) {
                    const uint16_t *src = e1_src[y], *dst = e1_dst[y];
                    for (int i = 0; i < 256; i++) {
                        uint64_t * restrict d = buf1[dst[i]];
                        const uint64_t * restrict s = buf1[src[i]];
                        for (int l = 0; l < 8; l++) d[l] += s[l];
                    }
                    const uint16_t *src2 = e2_src[y], *dst2 = e2_dst[y];
                    for (int i = 0; i < 256; i++) {
                        uint64_t * restrict d = buf1[dst2[i]];
                        const uint64_t * restrict s = buf1[src2[i]];
                        for (int l = 0; l < 8; l++) d[l] += s[l];
                    }
                }
                for (int s = 0; s < 1024; s++) {
                    if (!(s & 16)) {
                        uint64_t * restrict d = buf0[s | 16];
                        const uint64_t * restrict b = buf1[s];
                        for (int l = 0; l < 8; l++) d[l] += b[l];
                    }
                }
            }
            for (int s = 0; s < 1024; s++) {
                uint64_t * restrict dst = A + (base | ((uint32_t)s << shift));
                const uint64_t * restrict src = buf0[s];
                for (int l = 0; l < 8; l++) dst[l] = src[l];
            }
        }
    }
}

static void do_last_row64(Pool64 *p) {
    const int wrap_r = p->wrap_r;
    const int wr_pc = p->wr_pc;
    const uint32_t k_mask = p->k_mask;
    const int last_pre = (wrap_r >> 4) & 1;
    uint64_t *A = p->A;

    uint64_t buf0[32][8], buf1[32][8];
    const int num_blocks = (1 << 20) / 8;

    for (;;) {
        int start = __sync_fetch_and_add(&p->next_idx, 512);
        if (start >= num_blocks) break;
        int end = start + 512;
        if (end > num_blocks) end = num_blocks;
        for (int blk = start; blk < end; blk++) {
            uint32_t om = (uint32_t)(blk * 8);
            int base_pc = __builtin_popcount(om);
            uint32_t active = 0;
            for (int dp = 0; dp <= 3; dp++) {
                int sh = base_pc + dp + wr_pc;
                if (sh <= 25) active |= (k_mask >> sh) & 0x3Fu;
            }
            if (!active) continue;

            uint64_t any = 0;
            for (int s = 0; s < 32; s++) {
                const uint64_t * restrict src = A + (om | ((uint32_t)s << 20));
                uint64_t * restrict dst = buf0[s];
                for (int l = 0; l < 8; l++) { uint64_t v = src[l]; dst[l] = v; any |= v; }
            }
            if (!any) continue;

            uint64_t any1 = 0;
            if (!last_pre) {
                for (int s = 0; s < 32; s += 2) {
                    for (int l = 0; l < 8; l++) {
                        uint64_t v = buf0[s | 1][l];
                        buf1[s][l] = v;
                        buf1[s | 1][l] = 0;
                        any1 |= v;
                    }
                }
            }
            for (int y = 0; y < 5; y++) {
                if ((wrap_r >> y) & 1) {
                    for (int i = 0; i < 16; i++) {
                        uint8_t s = lpre_src[y][i], d = lpre_dst[y][i];
                        for (int l = 0; l < 8; l++) { buf0[d][l] = buf0[s][l]; buf0[s][l] = 0; }
                    }
                } else if (y < 4) {
                    for (int i = 0; i < 8; i++) {
                        uint64_t * restrict d = buf0[le1_dst[y][i]];
                        const uint64_t * restrict s = buf0[le1_src[y][i]];
                        for (int l = 0; l < 8; l++) d[l] += s[l];
                    }
                }
            }
            if (any1) {
                for (int y = 0; y < 5; y++) {
                    if (y == 4 || ((wrap_r >> y) & 1)) {
                        for (int i = 0; i < 16; i++) {
                            uint8_t s = lpre_src[y][i], d = lpre_dst[y][i];
                            for (int l = 0; l < 8; l++) { buf1[d][l] = buf1[s][l]; buf1[s][l] = 0; }
                        }
                    } else {
                        for (int i = 0; i < 8; i++) {
                            uint64_t * restrict d = buf1[le1_dst[y][i]];
                            const uint64_t * restrict s = buf1[le1_src[y][i]];
                            for (int l = 0; l < 8; l++) d[l] += s[l];
                        }
                    }
                }
                for (int s = 0; s < 32; s++)
                    for (int l = 0; l < 8; l++) buf0[s][l] += buf1[s][l];
            }
            for (int s = 0; s < 32; s++) {
                uint64_t * restrict dst = A + (om | ((uint32_t)s << 20));
                const uint64_t * restrict src = buf0[s];
                for (int l = 0; l < 8; l++) dst[l] = src[l];
            }
        }
    }
}

static void *worker_main64(void *arg) {
    WorkerArg64 *wa = (WorkerArg64 *)arg;
    Pool64 *p = wa->pool;
    int my_gen = 0;
    for (;;) {
        pthread_mutex_lock(&p->mtx);
        while (p->gen == my_gen) pthread_cond_wait(&p->cv_start, &p->mtx);
        my_gen = p->gen;
        int mode = p->mode;
        pthread_mutex_unlock(&p->mtx);

        if (mode == 3) {
            pthread_mutex_lock(&p->mtx);
            p->done_cnt++;
            if (p->done_cnt == p->n_threads) pthread_cond_signal(&p->cv_done);
            pthread_mutex_unlock(&p->mtx);
            break;
        }
        if (mode == 0) do_init64(p);
        else if (mode == 1) { if (p->row == 0) do_row0_64(p); else do_mid_row64(p); }
        else if (mode == 2) do_last_row64(p);

        pthread_mutex_lock(&p->mtx);
        p->done_cnt++;
        if (p->done_cnt == p->n_threads) pthread_cond_signal(&p->cv_done);
        pthread_mutex_unlock(&p->mtx);
    }
    return NULL;
}

static void pool64_dispatch(Pool64 *p, int mode) {
    pthread_mutex_lock(&p->mtx);
    p->mode = mode;
    p->next_idx = 0;
    p->done_cnt = 0;
    p->gen++;
    pthread_cond_broadcast(&p->cv_start);
    while (p->done_cnt < p->n_threads) pthread_cond_wait(&p->cv_done, &p->mtx);
    pthread_mutex_unlock(&p->mtx);
}

static void sweep_sectors64(Pool64 *p, uint32_t k_mask, uint32_t *reps[26],
                            const int norb[26], u128 *out_by_k[26]) {
    for (int k = 0; k <= 25; k++)
        if ((k_mask >> k) & 1u) memset(out_by_k[k], 0, (size_t)norb[k] * sizeof(u128));
    for (int wr = 0; wr < 32; wr++) {
        int wr_pc = __builtin_popcount((unsigned)wr);
        uint32_t eff_mask = k_mask & (~0u << wr_pc);
        if (!eff_mask) continue;
        p->wrap_r = wr;
        p->wr_pc = wr_pc;
        p->k_mask = eff_mask;
        pool64_dispatch(p, 0);
        for (int row = 0; row < 4; row++) { p->row = row; pool64_dispatch(p, 1); }
        p->row = 4; pool64_dispatch(p, 2);
        for (int k = wr_pc; k <= 25; k++) {
            if (!((eff_mask >> k) & 1u)) continue;
            for (int r = 0; r < norb[k]; r++) out_by_k[k][r] += (u128)p->A[reps[k][r]];
        }
    }
}

/* Exact 128-bit fallback for Sector 12 when supplied vector exceeds uint64_t safe bound */
static void sweep_single_u128(int k, const u128 *g_vec, const uint16_t *orbit_id,
                              const uint32_t *reps, int num_reps, u128 *out_reps) {
    const uint32_t total = 1u << 25;
    const uint32_t fm = total - 1u;
    u128 *A = (u128 *)calloc(total, sizeof(u128));
    if (!A) { fprintf(stderr, "OOM in sweep_single_u128\n"); exit(2); }
    memset(out_reps, 0, (size_t)num_reps * sizeof(u128));

    u128 buf0[1024], buf1[1024];
    for (int wr = 0; wr < 32; wr++) {
        int wr_pc = __builtin_popcount((unsigned)wr);
        if (wr_pc > k) continue;
        int k_r = k - wr_pc;
        for (uint32_t m = 0; m < total; m++) {
            if (__builtin_popcount(m) == k_r && (m & (uint32_t)wr) == 0u) {
                A[m] = g_vec[orbit_id[fm ^ (m | (uint32_t)wr)]];
            } else {
                A[m] = 0;
            }
        }
        for (int x = 0; x < 4; x++) {
            int shift = x * 5;
            uint32_t low_mask = (1u << shift) - 1u;
            for (int om = 0; om < 32768; om++) {
                int fpc = __builtin_popcount((unsigned)om);
                if (k_r - fpc < 0 || k_r - fpc > 10) continue;
                uint32_t base = ((uint32_t)om & low_mask) | (((uint32_t)om & ~low_mask) << 10);
                u128 any = 0;
                for (int s = 0; s < 1024; s++) { buf0[s] = A[base | ((uint32_t)s << shift)]; any |= buf0[s]; }
                if (!any) continue;
                u128 any1 = 0;
                for (int s = 0; s < 1024; s += 2) { buf1[s] = buf0[s | 1]; buf1[s | 1] = 0; any1 |= buf1[s]; }
                for (int y = 0; y < 5; y++) {
                    if (y < 4) for (int i = 0; i < 256; i++) buf0[e1_dst[y][i]] += buf0[e1_src[y][i]];
                    for (int i = 0; i < 256; i++) buf0[e2_dst[y][i]] += buf0[e2_src[y][i]];
                }
                if (any1) {
                    for (int y = 0; y < 4; y++) {
                        for (int i = 0; i < 256; i++) buf1[e1_dst[y][i]] += buf1[e1_src[y][i]];
                        for (int i = 0; i < 256; i++) buf1[e2_dst[y][i]] += buf1[e2_src[y][i]];
                    }
                    for (int s = 0; s < 1024; s++) if (!(s & 16)) buf0[s | 16] += buf1[s];
                }
                for (int s = 0; s < 1024; s++) A[base | ((uint32_t)s << shift)] = buf0[s];
            }
        }
        int last_pre = (wr >> 4) & 1;
        for (uint32_t om = 0; om < (1u << 20); om++) {
            int fpc = __builtin_popcount(om);
            if (k_r - fpc < 0 || k_r - fpc > 5) continue;
            u128 any = 0;
            for (int s = 0; s < 32; s++) { buf0[s] = A[om | ((uint32_t)s << 20)]; any |= buf0[s]; }
            if (!any) continue;
            u128 any1 = 0;
            if (!last_pre) for (int s = 0; s < 32; s += 2) { buf1[s] = buf0[s | 1]; buf1[s | 1] = 0; any1 |= buf1[s]; }
            for (int y = 0; y < 5; y++) {
                if ((wr >> y) & 1) {
                    for (int i = 0; i < 16; i++) { buf0[lpre_dst[y][i]] = buf0[lpre_src[y][i]]; buf0[lpre_src[y][i]] = 0; }
                } else if (y < 4) {
                    for (int i = 0; i < 8; i++) buf0[le1_dst[y][i]] += buf0[le1_src[y][i]];
                }
            }
            if (any1) {
                for (int y = 0; y < 5; y++) {
                    if (y == 4 || ((wr >> y) & 1)) {
                        for (int i = 0; i < 16; i++) { buf1[lpre_dst[y][i]] = buf1[lpre_src[y][i]]; buf1[lpre_src[y][i]] = 0; }
                    } else {
                        for (int i = 0; i < 8; i++) buf1[le1_dst[y][i]] += buf1[le1_src[y][i]];
                    }
                }
                for (int s = 0; s < 32; s++) buf0[s] += buf1[s];
            }
            for (int s = 0; s < 32; s++) A[om | ((uint32_t)s << 20)] = buf0[s];
        }
        for (int r = 0; r < num_reps; r++) out_reps[r] += A[reps[r]];
    }
    free(A);
}

/* ---------- Symmetry group G_{5,5} and canonical Gosper orbit table ---------- */

static void build_group_55(int perms[150][25]) {
    int np = 0;
    for (int a = 0; a < 5; a++) {
        for (int b = 0; b < 5; b++) {
            for (int phi = 0; phi < 6; phi++) {
                for (int x = 0; x < 5; x++) {
                    for (int y = 0; y < 5; y++) {
                        int px = 0, py = 0;
                        switch (phi) {
                            case 0: px = x; py = y; break;
                            case 1: px = y; py = x; break;
                            case 2: px = -x - y; py = y; break;
                            case 3: px = -x - y; py = x; break;
                            case 4: px = x; py = -x - y; break;
                            case 5: px = y; py = -x - y; break;
                        }
                        int imx = ((px + a) % 5 + 5) % 5;
                        int imy = ((py + b) % 5 + 5) % 5;
                        perms[np][x * 5 + y] = imx * 5 + imy;
                    }
                }
                np++;
            }
        }
    }
    assert(np == 150);

    /* Verify every group element preserves D = {(0,0),(1,0),(0,1)} up to translation */
    int d_idx[3] = { 0, 5, 1 };
    for (int g = 0; g < 150; g++) {
        int img[3] = { perms[g][d_idx[0]], perms[g][d_idx[1]], perms[g][d_idx[2]] };
        int ok = 0;
        for (int tx = 0; tx < 5 && !ok; tx++) {
            for (int ty = 0; ty < 5 && !ok; ty++) {
                int sh[3] = {
                    tx * 5 + ty,
                    ((tx + 1) % 5) * 5 + ty,
                    tx * 5 + ((ty + 1) % 5)
                };
                int hits = 0;
                for (int i = 0; i < 3; i++)
                    for (int j = 0; j < 3; j++)
                        if (img[i] == sh[j]) hits++;
                if (hits == 3) ok = 1;
            }
        }
        if (!ok) { fprintf(stderr, "Group element %d does not preserve D up to translation\n", g); exit(2); }
    }
}

static uint32_t apply_perm(uint32_t mask, const int *perm) {
    uint32_t res = 0;
    while (mask) {
        int v = __builtin_ctz(mask);
        mask &= mask - 1u;
        res |= 1u << perm[v];
    }
    return res;
}

int main(int argc, char **argv) {
    int n_threads = 4;
    if (argc >= 2) {
        n_threads = atoi(argv[1]);
        if (n_threads < 1) n_threads = 1;
        if (n_threads > 16) n_threads = 16;
    }

    init_tables();

    /* 1. Self-test frontier-DP against brute-force matching enumeration on (2,2) and (3,3) */
    int st22 = run_small_self_test(2, 2);
    int st33 = run_small_self_test(3, 3);
    if (st22 != 16 || st33 != 512) {
        fprintf(stderr, "Frontier-DP self-test failed\n");
        return 2;
    }
    printf("SELFTEST 2x2=%d 3x3=%d OK\n", st22, st33);

    /* 2. Read Sector 12 input from stdin:
     *    Line 1: num_orbits (must be 35070)
     *    Line 2: c_num (decimal)
     *    Line 3: c_den (decimal)
     *    Next 35070 lines: u_r (positive decimal integers)
     */
    char line[256];
    if (!fgets(line, sizeof(line), stdin)) { fprintf(stderr, "Missing header\n"); return 2; }
    int in_n = atoi(line);
    if (in_n != 35070) { fprintf(stderr, "Expected 35070 entries, got %d\n", in_n); return 2; }

    u128 c_num = 0, c_den = 0;
    if (!fgets(line, sizeof(line), stdin) || !parse_u128_strict(line, &c_num)) {
        fprintf(stderr, "Invalid or out-of-range c_num\n"); return 2;
    }
    if (!fgets(line, sizeof(line), stdin) || !parse_u128_strict(line, &c_den) || c_den == 0) {
        fprintf(stderr, "Invalid or zero c_den\n"); return 2;
    }

    u128 *u12_raw = (u128 *)malloc(35070 * sizeof(u128));
    u128 max_u12 = 0;
    for (int r = 0; r < 35070; r++) {
        if (!fgets(line, sizeof(line), stdin) || !parse_u128_strict(line, &u12_raw[r]) || u12_raw[r] == 0) {
            fprintf(stderr, "Invalid or non-positive test_vector[%d]\n", r);
            free(u12_raw);
            return 2;
        }
        if (u12_raw[r] > max_u12) max_u12 = u12_raw[r];
    }

    /* 3. Build symmetry group G_{5,5} and exact Gosper orbit partition for all 26 cardinalities */
    int perms[150][25];
    build_group_55(perms);

    const uint32_t total = 1u << 25;
    uint16_t *orbit_id = (uint16_t *)malloc(total * sizeof(uint16_t));
    if (!orbit_id) { fprintf(stderr, "OOM orbit_id\n"); return 2; }
    memset(orbit_id, 0xFF, total * sizeof(uint16_t));

    uint32_t *reps[26];
    int norb[26];
    uint64_t total_states_covered = 0;
    for (int k = 0; k <= 25; k++) {
        reps[k] = (uint32_t *)malloc(40000 * sizeof(uint32_t));
        norb[k] = 0;
        if (k == 0) {
            orbit_id[0] = 0;
            reps[0][0] = 0;
            norb[0] = 1;
            total_states_covered += 1;
            continue;
        }
        uint32_t mask = (1u << k) - 1u;
        while (mask < total) {
            if (orbit_id[mask] == 0xFFFFu) {
                uint16_t oid = (uint16_t)(norb[k]++);
                uint32_t min_m = mask;
                for (int g = 0; g < 150; g++) {
                    uint32_t im = apply_perm(mask, perms[g]);
                    if (orbit_id[im] == 0xFFFFu) {
                        orbit_id[im] = oid;
                        total_states_covered++;
                    }
                    if (im < min_m) min_m = im;
                }
                reps[k][oid] = min_m;
            }
            uint32_t c = mask & (~mask + 1u);
            uint32_t r = mask + c;
            mask = (((r ^ mask) >> 2) / c) | r;
        }
    }
    if (total_states_covered != (uint64_t)total || norb[12] != 35070 || norb[13] != 35070) {
        fprintf(stderr, "Orbit partition invariant failed: covered=%llu norb12=%d norb13=%d\n",
                (unsigned long long)total_states_covered, norb[12], norb[13]);
        return 2;
    }
    printf("ORBITS total_states=%llu s12=%d s13=%d OK\n",
           (unsigned long long)total_states_covered, norb[12], norb[13]);

    /* 4. Initialize thread pool */
    Pool64 pool;
    memset(&pool, 0, sizeof(pool));
    pool.n_threads = n_threads;
    pool.A = (uint64_t *)calloc(total, sizeof(uint64_t));
    if (!pool.A) { fprintf(stderr, "OOM pool.A\n"); return 2; }
    pool.orbit_id = orbit_id;
    pthread_mutex_init(&pool.mtx, NULL);
    pthread_cond_init(&pool.cv_start, NULL);
    pthread_cond_init(&pool.cv_done, NULL);

    u128 *out_by_k[26];
    for (int k = 0; k <= 25; k++) {
        pool.g_by_k[k] = (uint64_t *)calloc((size_t)norb[k], sizeof(uint64_t));
        out_by_k[k] = (u128 *)calloc((size_t)norb[k], sizeof(u128));
    }

    pthread_t th[16];
    WorkerArg64 wa[16];
    for (int t = 0; t < n_threads; t++) {
        wa[t].pool = &pool;
        wa[t].tid = t;
        pthread_create(&th[t], NULL, worker_main64, &wa[t]);
    }

    /* Mathematical overflow-free guard for uint64_t fast path on Sector 12:
     * Row sum of Y^{(12)} (size 13) <= 3^13 = 1,594,323.
     * Row sum of X^{(12)} (size 12) <= 3^12 = 531,441.
     * So if max_u12 <= UINT64_MAX / (3^25) = 21,771,500? Even sharper:
     * we check max_u12 <= UINT64_MAX / 1594323 before Y, and max(w12) <= UINT64_MAX / 531441 before X!
     */
    const uint64_t Y13_ROW_UB = 1594323ULL;
    const uint64_t X12_ROW_UB = 531441ULL;
    int s12_use_u128 = (max_u12 > (u128)(UINT64_MAX / Y13_ROW_UB));

    for (int k = 0; k <= 11; k++)
        for (int r = 0; r < norb[k]; r++) pool.g_by_k[k][r] = 1ULL;
    if (!s12_use_u128) {
        for (int r = 0; r < 35070; r++) pool.g_by_k[12][r] = (uint64_t)u12_raw[r];
    }

    /* Batch 1 Y-sweep (all 13 sectors, or 0..11 if Sector 12 uses u128 fallback) */
    uint32_t y_mask = 0;
    for (int k = (s12_use_u128 ? 14 : 13); k <= 25; k++) y_mask |= (1u << k);
    sweep_sectors64(&pool, y_mask, reps, norb, out_by_k);

    if (!s12_use_u128) {
        u128 max_w12 = 0;
        for (int r = 0; r < 35070; r++)
            if (out_by_k[13][r] > max_w12) max_w12 = out_by_k[13][r];
        if (max_w12 > (u128)(UINT64_MAX / X12_ROW_UB)) {
            s12_use_u128 = 1;
        }
    }

    for (int k = (s12_use_u128 ? 14 : 13); k <= 25; k++) {
        for (int r = 0; r < norb[k]; r++) {
            assert(out_by_k[k][r] <= (u128)(UINT64_MAX / X12_ROW_UB));
            pool.g_by_k[k][r] = (uint64_t)out_by_k[k][r];
        }
    }

    /* Batch 1 X-sweep */
    uint32_t x_mask = 0;
    for (int k = 0; k <= (s12_use_u128 ? 11 : 12); k++) x_mask |= (1u << k);
    sweep_sectors64(&pool, x_mask, reps, norb, out_by_k);

    /* If Sector 12 needed exact 128-bit fallback, run it now */
    if (s12_use_u128) {
        u128 *w12_128 = (u128 *)calloc(35070, sizeof(u128));
        sweep_single_u128(13, u12_raw, orbit_id, reps[13], 35070, w12_128);
        sweep_single_u128(12, w12_128, orbit_id, reps[12], 35070, out_by_k[12]);
        free(w12_128);
    } else {
        /* Spot-check 6 rows of Sector 12 X * w12 directly by brute-force matching enumeration! */
        int d_maps[3][25];
        int dx[3] = {0, 1, 0}, dy[3] = {0, 0, 1};
        for (int d = 0; d < 3; d++)
            for (int x = 0; x < 5; x++)
                for (int y = 0; y < 5; y++)
                    d_maps[d][x * 5 + y] = ((x + dx[d]) % 5) * 5 + ((y + dy[d]) % 5);

        /* Reconstruct w12 only on states needed by spot-check via orbit_id (no 512 MB alloc!) */
        int spot_rows[6] = { 0, 53, 1234, 17535, 18031, 35069 };
        for (int si = 0; si < 6; si++) {
            int r = spot_rows[si];
            uint32_t mask = reps[12][r];
            int verts[25], nv = 0;
            uint32_t tmp = mask;
            while (tmp) { int v = __builtin_ctz(tmp); tmp &= tmp - 1u; verts[nv++] = v; }
            /* Inline backtracking directly using orbit_id + pool.g_by_k[13] */
            u128 ref = 0;
            /* Small iterative stack for 12-vertex backtracking */
            int st_d[13];
            uint32_t st_img[13];
            int depth = 0;
            st_d[0] = 0;
            st_img[0] = 0;
            while (depth >= 0) {
                if (depth == nv) {
                    uint32_t tgt = (total - 1u) ^ st_img[depth];
                    ref += (u128)pool.g_by_k[13][orbit_id[tgt]];
                    depth--;
                    continue;
                }
                int d = st_d[depth]++;
                if (d >= 3) { depth--; continue; }
                int tv = d_maps[d][verts[depth]];
                if (!((st_img[depth] >> tv) & 1u)) {
                    st_img[depth + 1] = st_img[depth] | (1u << tv);
                    st_d[depth + 1] = 0;
                    depth++;
                }
            }
            if (ref != out_by_k[12][r]) {
                fprintf(stderr, "Brute-force spot-check MISMATCH at Sector 12 orbit %d\n", r);
                return 2;
            }
        }
        printf("SPOTCHECK_5x5_S12 rows=6 OK\n");
    }

    /* 5. Verify Sector 12 exact componentwise inequalities on ALL 35,070 orbits */
    int s12_fails = 0;
    int s12_first_fail = -1;
    int s12_ge_u_fails = 0;
    u128 s12_max_n = 0, s12_max_d = 1;
    u128 s12_min_n = 0, s12_min_d = 0;
    int s12_max_orbit = -1;

    for (int r = 0; r < 35070; r++) {
        u128 xy = out_by_k[12][r];
        u128 ur = u12_raw[r];
        if (xy < ur) s12_ge_u_fails++;
        if (u256_gt(mul_u128(xy, c_den), mul_u128(c_num, ur))) {
            if (s12_first_fail == -1) s12_first_fail = r;
            s12_fails++;
        }
        if (u256_gt(mul_u128(xy, s12_max_d), mul_u128(s12_max_n, ur))) {
            s12_max_n = xy;
            s12_max_d = ur;
            s12_max_orbit = r;
        }
        if (s12_min_d == 0 || u256_gt(mul_u128(s12_min_n, ur), mul_u128(xy, s12_min_d))) {
            s12_min_n = xy;
            s12_min_d = ur;
        }
    }

    printf("SECTOR 12 orbits=35070 iters=cert max_num=");
    print_u128(s12_max_n);
    printf(" max_den=");
    print_u128(s12_max_d);
    printf(" min_num=");
    print_u128(s12_min_n);
    printf(" min_den=");
    print_u128(s12_min_d);
    printf(" max_orbit=%d fails=%d first_fail=%d ge_u_fails=%d\n",
           s12_max_orbit, s12_fails, s12_first_fail, s12_ge_u_fails);
    fflush(stdout);

    /* Fail fast if supplied Sector 12 certificate violates componentwise inequality */
    if (s12_fails > 0 || s12_ge_u_fails > 0) {
        pool64_dispatch(&pool, 3);
        for (int t = 0; t < n_threads; t++) pthread_join(th[t], NULL);
        free(pool.A); free(orbit_id); free(u12_raw);
        for (int k = 0; k <= 25; k++) { free(reps[k]); free(pool.g_by_k[k]); free(out_by_k[k]); }
        return 1;
    }

    /* 6. Check Sectors 0..11; tighten any sector whose p=0 ratio exceeds Sector 12's certified ratio */
    u128 sec_max_n[12], sec_max_d[12], sec_min_n[12], sec_min_d[12];
    int sec_iters[12];
    int sec_ge_fails[12];
    uint32_t need_tighten = 0;

    for (int k = 0; k <= 11; k++) {
        u128 mn = 0, md = 1, ln = 0, ld = 0;
        int gf = 0;
        for (int r = 0; r < norb[k]; r++) {
            u128 xy = out_by_k[k][r];
            u128 ur = (u128)pool.g_by_k[k][r];
            if (xy < ur) gf++;
            if (u256_gt(mul_u128(xy, md), mul_u128(mn, ur))) { mn = xy; md = ur; }
            if (ld == 0 || u256_gt(mul_u128(ln, ur), mul_u128(xy, ld))) { ln = xy; ld = ur; }
        }
        sec_max_n[k] = mn; sec_max_d[k] = md;
        sec_min_n[k] = ln; sec_min_d[k] = ld;
        sec_iters[k] = 0;
        sec_ge_fails[k] = gf;
        if (u256_gt(mul_u128(mn, c_den), mul_u128(c_num, md))) {
            need_tighten |= (1u << k);
        }
    }

    /* Run exact scaled Collatz-Wielandt iterations (up to 3 rounds) on any sector still above c_num/c_den */
    for (int round = 1; round <= 3 && need_tighten != 0; round++) {
        uint32_t ym = 0, xm = 0;
        for (int k = 0; k <= 11; k++) {
            if (!((need_tighten >> k) & 1u)) continue;
            u128 mx = 0;
            for (int r = 0; r < norb[k]; r++)
                if (out_by_k[k][r] > mx) mx = out_by_k[k][r];
            u128 scale = mx / 1000000ULL;
            if (scale < 1) scale = 1;
            for (int r = 0; r < norb[k]; r++) {
                u128 q = out_by_k[k][r] / scale;
                pool.g_by_k[k][r] = (q < 1) ? 1ULL : (uint64_t)q;
            }
            ym |= (1u << (25 - k));
            xm |= (1u << k);
        }
        sweep_sectors64(&pool, ym, reps, norb, out_by_k);
        for (int k = 0; k <= 11; k++) {
            if (!((need_tighten >> k) & 1u)) continue;
            int kp = 25 - k;
            for (int r = 0; r < norb[kp]; r++) {
                assert(out_by_k[kp][r] <= (u128)(UINT64_MAX / X12_ROW_UB));
                pool.g_by_k[kp][r] = (uint64_t)out_by_k[kp][r];
            }
        }
        sweep_sectors64(&pool, xm, reps, norb, out_by_k);

        uint32_t still_need = 0;
        for (int k = 0; k <= 11; k++) {
            if (!((need_tighten >> k) & 1u)) continue;
            u128 mn = 0, md = 1, ln = 0, ld = 0;
            int gf = 0;
            for (int r = 0; r < norb[k]; r++) {
                u128 xy = out_by_k[k][r];
                u128 ur = (u128)pool.g_by_k[k][r];
                if (xy < ur) gf++;
                if (u256_gt(mul_u128(xy, md), mul_u128(mn, ur))) { mn = xy; md = ur; }
                if (ld == 0 || u256_gt(mul_u128(ln, ur), mul_u128(xy, ld))) { ln = xy; ld = ur; }
            }
            sec_max_n[k] = mn; sec_max_d[k] = md;
            sec_min_n[k] = ln; sec_min_d[k] = ld;
            sec_iters[k] = round;
            sec_ge_fails[k] = gf;
            if (u256_gt(mul_u128(mn, c_den), mul_u128(c_num, md))) {
                still_need |= (1u << k);
            }
        }
        need_tighten = still_need;
    }

    for (int k = 0; k <= 11; k++) {
        printf("SECTOR %d orbits=%d iters=p%d max_num=", k, norb[k], sec_iters[k]);
        print_u128(sec_max_n[k]);
        printf(" max_den=");
        print_u128(sec_max_d[k]);
        printf(" min_num=");
        print_u128(sec_min_n[k]);
        printf(" min_den=");
        print_u128(sec_min_d[k]);
        printf(" max_orbit=-1 fails=%d first_fail=-1 ge_u_fails=%d\n",
               u256_gt(mul_u128(sec_max_n[k], c_den), mul_u128(c_num, sec_max_d[k])) ? 1 : 0,
               sec_ge_fails[k]);
    }
    fflush(stdout);

    pool64_dispatch(&pool, 3);
    for (int t = 0; t < n_threads; t++) pthread_join(th[t], NULL);
    free(pool.A);
    free(orbit_id);
    free(u12_raw);
    for (int k = 0; k <= 25; k++) {
        free(reps[k]);
        free(pool.g_by_k[k]);
        free(out_by_k[k]);
    }
    return (need_tighten == 0) ? 0 : 1;
}
