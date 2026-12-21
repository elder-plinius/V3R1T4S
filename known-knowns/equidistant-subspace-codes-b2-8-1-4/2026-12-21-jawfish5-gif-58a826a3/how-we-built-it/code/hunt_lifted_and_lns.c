
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

#define MAX_SUBSPACES 200787

typedef struct {
    uint64_t m[4];
    uint8_t rref[4];
} Subspace;

static Subspace *ALL;
static int N_ALL = 0;

// Map 4x4 matrix (16-bit int, rows 0..3 in nibbles 3..0) -> rank (0..4)
static uint8_t RANK4[65536];
// Map lifted 4x4 matrix (16-bit) -> index in ALL
static int LIFT_IDX[65536];

static uint64_t RNG = 0x123456789abcdef1ULL;
static inline uint64_t xorshift64(void) {
    uint64_t x = RNG;
    x ^= x << 13;
    x ^= x >> 7;
    x ^= x << 17;
    return RNG = x;
}

static inline void build_mask(const uint8_t r[4], uint64_t m[4]) {
    m[0] = m[1] = m[2] = m[3] = 0;
    uint8_t v[16];
    v[0] = 0;
    for (int i = 0; i < 4; i++) {
        int step = 1 << i;
        for (int j = 0; j < step; j++) {
            uint8_t x = v[j] ^ r[i];
            v[step + j] = x;
            m[x >> 6] |= (1ULL << (x & 63));
        }
    }
    m[0] &= ~1ULL;
}

static inline int compat(const Subspace *a, const Subspace *b) {
    int c = __builtin_popcountll(a->m[0] & b->m[0])
          + __builtin_popcountll(a->m[1] & b->m[1])
          + __builtin_popcountll(a->m[2] & b->m[2])
          + __builtin_popcountll(a->m[3] & b->m[3]);
    return c == 1;
}

static uint8_t compute_rank4(uint16_t mat) {
    uint8_t r[4] = {
        (uint8_t)((mat >> 12) & 0xF),
        (uint8_t)((mat >> 8) & 0xF),
        (uint8_t)((mat >> 4) & 0xF),
        (uint8_t)(mat & 0xF)
    };
    int rk = 0;
    for (int col = 3; col >= 0; col--) {
        int piv = -1;
        for (int i = rk; i < 4; i++) {
            if ((r[i] >> col) & 1) { piv = i; break; }
        }
        if (piv < 0) continue;
        uint8_t tmp = r[rk]; r[rk] = r[piv]; r[piv] = tmp;
        for (int i = rk + 1; i < 4; i++) {
            if ((r[i] >> col) & 1) r[i] ^= r[rk];
        }
        rk++;
    }
    return (uint8_t)rk;
}

static void init_tables(void) {
    for (int m = 0; m < 65536; m++) {
        RANK4[m] = compute_rank4((uint16_t)m);
        LIFT_IDX[m] = -1;
    }
    ALL = (Subspace *)malloc((size_t)MAX_SUBSPACES * sizeof(Subspace));
    if (!ALL) { perror("malloc"); exit(1); }
    N_ALL = 0;
    for (int p0 = 7; p0 >= 3; p0--) {
        for (int p1 = p0 - 1; p1 >= 2; p1--) {
            for (int p2 = p1 - 1; p2 >= 1; p2--) {
                for (int p3 = p2 - 1; p3 >= 0; p3--) {
                    int free_cols[4][4];
                    int nfree[4] = {0,0,0,0};
                    int piv[4] = {p0, p1, p2, p3};
                    for (int r = 0; r < 4; r++) {
                        for (int c = piv[r] - 1; c >= 0; c--) {
                            if (c == p0 || c == p1 || c == p2 || c == p3) continue;
                            free_cols[r][nfree[r]++] = c;
                        }
                    }
                    int lim0 = 1 << nfree[0], lim1 = 1 << nfree[1], lim2 = 1 << nfree[2], lim3 = 1 << nfree[3];
                    int is_lifted = (p0 == 7 && p1 == 6 && p2 == 5 && p3 == 4);
                    for (int a0 = 0; a0 < lim0; a0++) {
                        uint8_t row0 = (1u << p0);
                        for (int b = 0; b < nfree[0]; b++) if ((a0 >> b) & 1) row0 |= (1u << free_cols[0][b]);
                        for (int a1 = 0; a1 < lim1; a1++) {
                            uint8_t row1 = (1u << p1);
                            for (int b = 0; b < nfree[1]; b++) if ((a1 >> b) & 1) row1 |= (1u << free_cols[1][b]);
                            for (int a2 = 0; a2 < lim2; a2++) {
                                uint8_t row2 = (1u << p2);
                                for (int b = 0; b < nfree[2]; b++) if ((a2 >> b) & 1) row2 |= (1u << free_cols[2][b]);
                                for (int a3 = 0; a3 < lim3; a3++) {
                                    uint8_t row3 = (1u << p3);
                                    for (int b = 0; b < nfree[3]; b++) if ((a3 >> b) & 1) row3 |= (1u << free_cols[3][b]);
                                    int idx = N_ALL++;
                                    Subspace *s = &ALL[idx];
                                    s->rref[0] = row0; s->rref[1] = row1; s->rref[2] = row2; s->rref[3] = row3;
                                    build_mask(s->rref, s->m);
                                    if (is_lifted) {
                                        uint16_t mat = (uint16_t)(((row0 & 0xF) << 12) | ((row1 & 0xF) << 8) | ((row2 & 0xF) << 4) | (row3 & 0xF));
                                        LIFT_IDX[mat] = idx;
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
}

// Fast bitset max-clique up to MAXV vertices
#define MAXV 4096
#define WORDS (MAXV / 64)

typedef struct {
    uint64_t w[WORDS];
} Bitset;

static Bitset ADJ[MAXV];
static int NV = 0, NW = 0;
static int BEST_SZ = 0;
static int BEST_CLQ[256];
static int CUR_CLQ[256];
static uint64_t NODES = 0;
static uint64_t NODE_LIMIT = 500000;
static int ABORTED = 0;

static void bnb_clique(const Bitset *cand, int depth) {
    if (ABORTED) return;
    if (++NODES > NODE_LIMIT) { ABORTED = 1; return; }
    int n = 0;
    for (int i = 0; i < NW; i++) n += __builtin_popcountll(cand->w[i]);
    if (n == 0) {
        if (depth > BEST_SZ) {
            BEST_SZ = depth;
            memcpy(BEST_CLQ, CUR_CLQ, depth * sizeof(int));
        }
        return;
    }
    if (depth + n <= BEST_SZ) return;

    int order[MAXV], color[MAXV];
    int ord_n = 0;
    Bitset rem = *cand;
    int col = 0;
    while (ord_n < n) {
        col++;
        Bitset avail = rem;
        for (int i = 0; i < NW; i++) {
            while (avail.w[i]) {
                int b = __builtin_ctzll(avail.w[i]);
                int v = (i << 6) + b;
                order[ord_n] = v;
                color[ord_n] = col;
                ord_n++;
                rem.w[i] &= ~(1ULL << b);
                for (int j = i; j < NW; j++) avail.w[j] &= ~ADJ[v].w[j];
                avail.w[i] &= ~(1ULL << b);
            }
        }
    }

    Bitset p = *cand;
    for (int idx = ord_n - 1; idx >= 0; idx--) {
        if (depth + color[idx] <= BEST_SZ) return;
        int v = order[idx];
        CUR_CLQ[depth] = v;
        Bitset next_p;
        int any = 0;
        for (int j = 0; j < NW; j++) {
            next_p.w[j] = p.w[j] & ADJ[v].w[j];
            if (next_p.w[j]) any = 1;
        }
        if (any) {
            bnb_clique(&next_p, depth + 1);
            if (ABORTED) return;
        } else if (depth + 1 > BEST_SZ) {
            BEST_SZ = depth + 1;
            memcpy(BEST_CLQ, CUR_CLQ, (depth + 1) * sizeof(int));
        }
        p.w[v >> 6] &= ~(1ULL << (v & 63));
    }
}

// Compute exact max-clique of candidates compatible with S[0..ns-1]
// Returns total clique size (ns + best_ext) and writes full clique to out[0..total-1]
static int extend_exact(const int *S, int ns, int *out, uint64_t node_lim, int *cand_count_out, int *aborted_out) {
    static int cands[MAXV];
    int nc = 0;
    for (int i = 0; i < N_ALL; i++) {
        int ok = 1;
        for (int j = 0; j < ns; j++) {
            if (!compat(&ALL[i], &ALL[S[j]])) { ok = 0; break; }
        }
        if (ok) {
            if (nc < MAXV) cands[nc] = i;
            nc++;
        }
    }
    if (cand_count_out) *cand_count_out = nc;
    if (nc == 0) {
        memcpy(out, S, ns * sizeof(int));
        if (aborted_out) *aborted_out = 0;
        return ns;
    }
    if (nc > MAXV) {
        // Randomly subsample MAXV candidates
        // (or just truncate; better to avoid calling with > MAXV)
        nc = MAXV;
    }
    NV = nc;
    NW = (NV + 63) / 64;
    for (int i = 0; i < NV; i++) memset(ADJ[i].w, 0, NW * sizeof(uint64_t));
    for (int i = 0; i < NV; i++) {
        for (int j = i + 1; j < NV; j++) {
            if (compat(&ALL[cands[i]], &ALL[cands[j]])) {
                ADJ[i].w[j >> 6] |= (1ULL << (j & 63));
                ADJ[j].w[i >> 6] |= (1ULL << (i & 63));
            }
        }
    }
    Bitset init;
    memset(init.w, 0, NW * sizeof(uint64_t));
    for (int i = 0; i < NV; i++) init.w[i >> 6] |= (1ULL << (i & 63));
    BEST_SZ = 0;
    NODES = 0;
    NODE_LIMIT = node_lim;
    ABORTED = 0;
    bnb_clique(&init, 0);
    if (aborted_out) *aborted_out = ABORTED;
    memcpy(out, S, ns * sizeof(int));
    for (int i = 0; i < BEST_SZ; i++) out[ns + i] = cands[BEST_CLQ[i]];
    return ns + BEST_SZ;
}

static void save_code_json(const char *path, const int *code, int sz) {
    FILE *f = fopen(path, "w");
    if (!f) { perror("fopen"); return; }
    fprintf(f, "{\"n\":8,\"k\":4,\"t\":1,\"size\":%d,\"codewords\":[\n", sz);
    for (int i = 0; i < sz; i++) {
        Subspace *s = &ALL[code[i]];
        fprintf(f, "[");
        for (int r = 0; r < 4; r++) {
            fprintf(f, "[");
            for (int c = 7; c >= 0; c--) {
                fprintf(f, "%d%s", (s->rref[r] >> c) & 1, c ? "," : "");
            }
            fprintf(f, "]%s", r < 3 ? "," : "");
        }
        fprintf(f, "]%s\n", i + 1 < sz ? "," : "");
    }
    fprintf(f, "]}\n");
    fclose(f);
}

// Search for 5-dim constant-rank-3 spaces in F_2^{4x4} with B1 = diag(1,1,1,0) = 0x8420
static uint16_t RK3_COMPAT_B1[65536];
static int N_RK3_B1 = 0;

static int find_random_5dim_rk3(uint16_t basis[5]) {
    uint16_t B1 = 0x8420; // diag(1,1,1,0)
    basis[0] = B1;
    // Pick B2 randomly from RK3_COMPAT_B1
    uint16_t B2 = RK3_COMPAT_B1[xorshift64() % N_RK3_B1];
    basis[1] = B2;
    uint16_t span2[4] = {0, B1, B2, (uint16_t)(B1 ^ B2)};
    // Filter candidates compatible with span2
    static uint16_t cand3[40000];
    int n3 = 0;
    for (int i = 0; i < N_RK3_B1; i++) {
        uint16_t x = RK3_COMPAT_B1[i];
        if (x == B2 || x == (B1 ^ B2)) continue;
        if (RANK4[x ^ B2] == 3 && RANK4[x ^ B1 ^ B2] == 3) {
            cand3[n3++] = x;
        }
    }
    if (n3 == 0) return 0;
    // Try up to 40 random B3 choices
    for (int t3 = 0; t3 < 40; t3++) {
        uint16_t B3 = cand3[xorshift64() % n3];
        uint16_t span3[8];
        for (int k = 0; k < 4; k++) { span3[k] = span2[k]; span3[k+4] = span2[k] ^ B3; }
        static uint16_t cand4[8192];
        int n4 = 0;
        for (int i = 0; i < n3; i++) {
            uint16_t x = cand3[i];
            int ok = 1;
            for (int k = 4; k < 8; k++) {
                if (RANK4[x ^ span3[k]] != 3) { ok = 0; break; }
            }
            if (ok) cand4[n4++] = x;
        }
        if (n4 == 0) continue;
        // Try all or up to 60 random B4 choices
        int lim4 = n4 < 60 ? n4 : 60;
        for (int t4 = 0; t4 < lim4; t4++) {
            uint16_t B4 = (n4 < 60) ? cand4[t4] : cand4[xorshift64() % n4];
            uint16_t span4[16];
            for (int k = 0; k < 8; k++) { span4[k] = span3[k]; span4[k+8] = span3[k] ^ B4; }
            for (int i = 0; i < n4; i++) {
                uint16_t B5 = cand4[i];
                int ok = 1;
                for (int k = 8; k < 16; k++) {
                    if (RANK4[B5 ^ span4[k]] != 3) { ok = 0; break; }
                }
                if (ok) {
                    basis[2] = B3;
                    basis[3] = B4;
                    basis[4] = B5;
                    return 1;
                }
            }
        }
    }
    return 0;
}

int main(void) {
    struct timespec t0, t1;
    clock_gettime(CLOCK_MONOTONIC, &t0);
    init_tables();
    uint16_t B1 = 0x8420;
    for (int m = 1; m < 65536; m++) {
        if (m == B1) continue;
        if (RANK4[m] == 3 && RANK4[m ^ B1] == 3) {
            RK3_COMPAT_B1[N_RK3_B1++] = (uint16_t)m;
        }
    }
    printf("Init done. N_ALL=%d, N_RK3_B1=%d\n", N_ALL, N_RK3_B1);

    int global_best_sz = 0;
    int global_best[256];
    int hist[64];
    memset(hist, 0, sizeof(hist));

    int found_5dim = 0;
    int attempts = 0;
    // Phase A: Find 300 5-dim constant-rank-3 spaces and extend each exactly
    while (found_5dim < 300 && attempts < 20000) {
        attempts++;
        uint16_t basis[5];
        if (!find_random_5dim_rk3(basis)) continue;
        found_5dim++;
        int lifted[32];
        for (int mask = 0; mask < 32; mask++) {
            uint16_t mat = 0;
            for (int b = 0; b < 5; b++) if ((mask >> b) & 1) mat ^= basis[b];
            lifted[mask] = LIFT_IDX[mat];
        }
        int out[256];
        int nc = 0, ab = 0;
        int sz = extend_exact(lifted, 32, out, 500000, &nc, &ab);
        if (sz < 64) hist[sz]++;
        if (sz > global_best_sz) {
            global_best_sz = sz;
            memcpy(global_best, out, sz * sizeof(int));
            printf("[Phase A #%d] NEW BEST size = %d (cands=%d, aborted=%d)\n", found_5dim, sz, nc, ab);
            fflush(stdout);
            save_code_json("out/best_code.json", global_best, global_best_sz);
        }
    }
    printf("Phase A done: %d 5-dim spaces tested (in %d attempts). Size histogram:\n", found_5dim, attempts);
    for (int s = 32; s < 64; s++) if (hist[s]) printf("  size %d: %d\n", s, hist[s]);

    // Phase B: LNS with exact max-clique completion starting from global_best
    printf("\nStarting Phase B (LNS) from size %d...\n", global_best_sz);
    int cur[256];
    int cur_sz = global_best_sz;
    memcpy(cur, global_best, cur_sz * sizeof(int));

    int lns_iters = 800;
    for (int it = 1; it <= lns_iters; it++) {
        // Choose how many codewords to keep: between 14 and cur_sz - 6
        int keep_min = 14;
        int keep_max = cur_sz - 6;
        int keep = keep_min + (int)(xorshift64() % (keep_max - keep_min + 1));
        int perm[256];
        for (int i = 0; i < cur_sz; i++) perm[i] = cur[i];
        // Partial Fisher-Yates
        for (int i = 0; i < keep; i++) {
            int j = i + (int)(xorshift64() % (cur_sz - i));
            int tmp = perm[i]; perm[i] = perm[j]; perm[j] = tmp;
        }
        int out[256];
        int nc = 0, ab = 0;
        int sz = extend_exact(perm, keep, out, 200000, &nc, &ab);
        if (sz > global_best_sz) {
            global_best_sz = sz;
            memcpy(global_best, out, sz * sizeof(int));
            cur_sz = sz;
            memcpy(cur, out, sz * sizeof(int));
            printf("[Phase B iter %d] NEW BEST size = %d (keep=%d, cands=%d, ab=%d)\n", it, sz, keep, nc, ab);
            fflush(stdout);
            save_code_json("out/best_code.json", global_best, global_best_sz);
        } else if (sz >= cur_sz) {
            // Plateau walk!
            cur_sz = sz;
            memcpy(cur, out, sz * sizeof(int));
        } else if (it % 100 == 0) {
            clock_gettime(CLOCK_MONOTONIC, &t1);
            double dt = (t1.tv_sec - t0.tv_sec) + 1e-9 * (t1.tv_nsec - t0.tv_nsec);
            printf("[Phase B iter %d, %.1fs] best=%d cur=%d (last keep=%d cands=%d sz=%d ab=%d)\n",
                   it, dt, global_best_sz, cur_sz, keep, nc, sz, ab);
            fflush(stdout);
        }
    }

    clock_gettime(CLOCK_MONOTONIC, &t1);
    double dt = (t1.tv_sec - t0.tv_sec) + 1e-9 * (t1.tv_nsec - t0.tv_nsec);
    printf("Total time: %.2fs, final best size: %d\n", dt, global_best_sz);
    return 0;
}
