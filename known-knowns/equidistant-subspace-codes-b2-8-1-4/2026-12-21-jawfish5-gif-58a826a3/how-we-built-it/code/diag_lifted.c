
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

#define MAX_SUBSPACES 200787
#define MAXV 4096
#define WORDS (MAXV / 64)

typedef struct {
    uint64_t m[4];
    uint8_t rref[4];
} Subspace;

typedef struct {
    uint64_t w[WORDS];
} Bitset;

static Subspace *ALL;
static int N_ALL = 0;
static uint8_t RANK4[65536];
static int LIFT_IDX[65536];
static uint16_t RK3_COMPAT_B1[65536];
static int N_RK3_B1 = 0;

static Bitset ADJ[MAXV];
static int NV = 0, NW = 0, BEST_SZ = 0;
static int BEST_CLQ[256], CUR_CLQ[256];
static uint64_t NODES = 0, NODE_LIMIT = 500000;
static int ABORTED = 0;

static uint64_t RNG = 0xdeadbeefcafebabeULL;
static inline uint64_t xorshift64(void) {
    uint64_t x = RNG;
    x ^= x << 13; x ^= x >> 7; x ^= x << 17;
    return RNG = x;
}

static inline void build_mask(const uint8_t r[4], uint64_t m[4]) {
    m[0] = m[1] = m[2] = m[3] = 0;
    uint8_t v[16]; v[0] = 0;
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
    uint8_t r[4] = {(uint8_t)((mat>>12)&0xF),(uint8_t)((mat>>8)&0xF),(uint8_t)((mat>>4)&0xF),(uint8_t)(mat&0xF)};
    int rk = 0;
    for (int col = 3; col >= 0; col--) {
        int piv = -1;
        for (int i = rk; i < 4; i++) if ((r[i] >> col) & 1) { piv = i; break; }
        if (piv < 0) continue;
        uint8_t t = r[rk]; r[rk] = r[piv]; r[piv] = t;
        for (int i = rk + 1; i < 4; i++) if ((r[i] >> col) & 1) r[i] ^= r[rk];
        rk++;
    }
    return (uint8_t)rk;
}

static void init_tables(void) {
    for (int m = 0; m < 65536; m++) { RANK4[m] = compute_rank4((uint16_t)m); LIFT_IDX[m] = -1; }
    ALL = (Subspace *)malloc((size_t)MAX_SUBSPACES * sizeof(Subspace));
    N_ALL = 0;
    for (int p0 = 7; p0 >= 3; p0--)
    for (int p1 = p0 - 1; p1 >= 2; p1--)
    for (int p2 = p1 - 1; p2 >= 1; p2--)
    for (int p3 = p2 - 1; p3 >= 0; p3--) {
        int fc[4][4], nf[4] = {0,0,0,0}, piv[4] = {p0,p1,p2,p3};
        for (int r = 0; r < 4; r++)
            for (int c = piv[r] - 1; c >= 0; c--)
                if (c != p0 && c != p1 && c != p2 && c != p3) fc[r][nf[r]++] = c;
        int is_lifted = (p0==7 && p1==6 && p2==5 && p3==4);
        for (int a0 = 0; a0 < (1<<nf[0]); a0++) {
            uint8_t r0 = (1u<<p0); for (int b=0;b<nf[0];b++) if((a0>>b)&1) r0 |= (1u<<fc[0][b]);
            for (int a1 = 0; a1 < (1<<nf[1]); a1++) {
                uint8_t r1 = (1u<<p1); for (int b=0;b<nf[1];b++) if((a1>>b)&1) r1 |= (1u<<fc[1][b]);
                for (int a2 = 0; a2 < (1<<nf[2]); a2++) {
                    uint8_t r2 = (1u<<p2); for (int b=0;b<nf[2];b++) if((a2>>b)&1) r2 |= (1u<<fc[2][b]);
                    for (int a3 = 0; a3 < (1<<nf[3]); a3++) {
                        uint8_t r3 = (1u<<p3); for (int b=0;b<nf[3];b++) if((a3>>b)&1) r3 |= (1u<<fc[3][b]);
                        int idx = N_ALL++;
                        ALL[idx].rref[0]=r0; ALL[idx].rref[1]=r1; ALL[idx].rref[2]=r2; ALL[idx].rref[3]=r3;
                        build_mask(ALL[idx].rref, ALL[idx].m);
                        if (is_lifted) {
                            uint16_t mat = (uint16_t)(((r0&0xF)<<12)|((r1&0xF)<<8)|((r2&0xF)<<4)|(r3&0xF));
                            LIFT_IDX[mat] = idx;
                        }
                    }
                }
            }
        }
    }
    uint16_t B1 = 0x8420;
    for (int m = 1; m < 65536; m++)
        if (m != B1 && RANK4[m] == 3 && RANK4[m ^ B1] == 3)
            RK3_COMPAT_B1[N_RK3_B1++] = (uint16_t)m;
}

static void bnb_clique(const Bitset *cand, int depth) {
    if (ABORTED) return;
    if (++NODES > NODE_LIMIT) { ABORTED = 1; return; }
    int n = 0;
    for (int i = 0; i < NW; i++) n += __builtin_popcountll(cand->w[i]);
    if (n == 0) {
        if (depth > BEST_SZ) { BEST_SZ = depth; memcpy(BEST_CLQ, CUR_CLQ, depth * sizeof(int)); }
        return;
    }
    if (depth + n <= BEST_SZ) return;
    int order[MAXV], color[MAXV], ord_n = 0, col = 0;
    Bitset rem = *cand;
    while (ord_n < n) {
        col++;
        Bitset avail = rem;
        for (int i = 0; i < NW; i++) {
            while (avail.w[i]) {
                int b = __builtin_ctzll(avail.w[i]);
                int v = (i << 6) + b;
                order[ord_n] = v; color[ord_n] = col; ord_n++;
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
        for (int j = 0; j < NW; j++) { next_p.w[j] = p.w[j] & ADJ[v].w[j]; if (next_p.w[j]) any = 1; }
        if (any) { bnb_clique(&next_p, depth + 1); if (ABORTED) return; }
        else if (depth + 1 > BEST_SZ) { BEST_SZ = depth + 1; memcpy(BEST_CLQ, CUR_CLQ, (depth + 1) * sizeof(int)); }
        p.w[v >> 6] &= ~(1ULL << (v & 63));
    }
}

static int extend_exact(const int *S, int ns, int *out, uint64_t node_lim, int *cand_count_out, int *aborted_out) {
    static int cands[MAXV];
    int nc = 0;
    for (int i = 0; i < N_ALL; i++) {
        int ok = 1;
        for (int j = 0; j < ns; j++) if (!compat(&ALL[i], &ALL[S[j]])) { ok = 0; break; }
        if (ok) { if (nc < MAXV) cands[nc] = i; nc++; }
    }
    if (cand_count_out) *cand_count_out = nc;
    if (nc == 0) { memcpy(out, S, ns * sizeof(int)); if (aborted_out) *aborted_out = 0; return ns; }
    if (nc > MAXV) nc = MAXV;
    NV = nc; NW = (NV + 63) / 64;
    for (int i = 0; i < NV; i++) memset(ADJ[i].w, 0, NW * sizeof(uint64_t));
    for (int i = 0; i < NV; i++)
        for (int j = i + 1; j < NV; j++)
            if (compat(&ALL[cands[i]], &ALL[cands[j]])) {
                ADJ[i].w[j >> 6] |= (1ULL << (j & 63));
                ADJ[j].w[i >> 6] |= (1ULL << (i & 63));
            }
    Bitset init; memset(init.w, 0, NW * sizeof(uint64_t));
    for (int i = 0; i < NV; i++) init.w[i >> 6] |= (1ULL << (i & 63));
    BEST_SZ = 0; NODES = 0; NODE_LIMIT = node_lim; ABORTED = 0;
    bnb_clique(&init, 0);
    if (aborted_out) *aborted_out = ABORTED;
    memcpy(out, S, ns * sizeof(int));
    for (int i = 0; i < BEST_SZ; i++) out[ns + i] = cands[BEST_CLQ[i]];
    return ns + BEST_SZ;
}

static void save_code_json(const char *path, const int *code, int sz) {
    FILE *f = fopen(path, "w");
    fprintf(f, "{\"n\":8,\"k\":4,\"t\":1,\"size\":%d,\"codewords\":[\n", sz);
    for (int i = 0; i < sz; i++) {
        Subspace *s = &ALL[code[i]];
        fprintf(f, "[");
        for (int r = 0; r < 4; r++) {
            fprintf(f, "[");
            for (int c = 7; c >= 0; c--) fprintf(f, "%d%s", (s->rref[r] >> c) & 1, c ? "," : "");
            fprintf(f, "]%s", r < 3 ? "," : "");
        }
        fprintf(f, "]%s\n", i + 1 < sz ? "," : "");
    }
    fprintf(f, "]}\n");
    fclose(f);
}

static int find_random_5dim_rk3(uint16_t basis[5]) {
    uint16_t B1 = 0x8420;
    basis[0] = B1;
    uint16_t B2 = RK3_COMPAT_B1[xorshift64() % N_RK3_B1];
    basis[1] = B2;
    uint16_t span2[4] = {0, B1, B2, (uint16_t)(B1 ^ B2)};
    static uint16_t cand3[40000];
    int n3 = 0;
    for (int i = 0; i < N_RK3_B1; i++) {
        uint16_t x = RK3_COMPAT_B1[i];
        if (x == B2 || x == (B1 ^ B2)) continue;
        if (RANK4[x ^ B2] == 3 && RANK4[x ^ B1 ^ B2] == 3) cand3[n3++] = x;
    }
    if (n3 == 0) return 0;
    for (int t3 = 0; t3 < 40; t3++) {
        uint16_t B3 = cand3[xorshift64() % n3];
        uint16_t span3[8];
        for (int k = 0; k < 4; k++) { span3[k] = span2[k]; span3[k+4] = span2[k] ^ B3; }
        static uint16_t cand4[8192];
        int n4 = 0;
        for (int i = 0; i < n3; i++) {
            uint16_t x = cand3[i];
            int ok = 1;
            for (int k = 4; k < 8; k++) if (RANK4[x ^ span3[k]] != 3) { ok = 0; break; }
            if (ok) cand4[n4++] = x;
        }
        if (n4 == 0) continue;
        int lim4 = n4 < 60 ? n4 : 60;
        for (int t4 = 0; t4 < lim4; t4++) {
            uint16_t B4 = (n4 < 60) ? cand4[t4] : cand4[xorshift64() % n4];
            uint16_t span4[16];
            for (int k = 0; k < 8; k++) { span4[k] = span3[k]; span4[k+8] = span3[k] ^ B4; }
            for (int i = 0; i < n4; i++) {
                uint16_t B5 = cand4[i];
                int ok = 1;
                for (int k = 8; k < 16; k++) if (RANK4[B5 ^ span4[k]] != 3) { ok = 0; break; }
                if (ok) { basis[2] = B3; basis[3] = B4; basis[4] = B5; return 1; }
            }
        }
    }
    return 0;
}

int main(void) {
    init_tables();
    struct timespec t0, t1;
    clock_gettime(CLOCK_MONOTONIC, &t0);

    int best_sz = 0, best_code[256];
    int hist_sz[64] = {0}, hist_nc[512] = {0};
    int max_nc = 0;

    int N_SAMPLES = 3000;
    for (int s = 1; s <= N_SAMPLES; s++) {
        uint16_t basis[5];
        if (!find_random_5dim_rk3(basis)) continue;
        int lifted[32];
        for (int mask = 0; mask < 32; mask++) {
            uint16_t mat = 0;
            for (int b = 0; b < 5; b++) if ((mask >> b) & 1) mat ^= basis[b];
            lifted[mask] = LIFT_IDX[mat];
        }
        int out[256], nc = 0, ab = 0;
        int sz = extend_exact(lifted, 32, out, 500000, &nc, &ab);
        if (sz < 64) hist_sz[sz]++;
        if (nc < 512) hist_nc[nc]++;
        if (nc > max_nc) max_nc = nc;
        if (sz > best_sz) {
            best_sz = sz;
            memcpy(best_code, out, sz * sizeof(int));
            printf("[Sample %d] NEW BEST size = %d (cands=%d, ab=%d)\n", s, sz, nc, ab);
            fflush(stdout);
            if (sz > 40) save_code_json("out/best_code_gt40.json", best_code, best_sz);
            else save_code_json("out/best_code_40.json", best_code, best_sz);
        }
    }
    clock_gettime(CLOCK_MONOTONIC, &t1);
    double dt = (t1.tv_sec - t0.tv_sec) + 1e-9 * (t1.tv_nsec - t0.tv_nsec);
    printf("Done %d samples in %.2fs. Max cands=%d, Best size=%d\n", N_SAMPLES, dt, max_nc, best_sz);
    printf("Size histogram:\n");
    for (int i = 32; i < 64; i++) if (hist_sz[i]) printf("  size %d: %d\n", i, hist_sz[i]);
    printf("Cand-count histogram:\n");
    for (int i = 0; i < 512; i++) if (hist_nc[i]) printf("  nc=%d: %d\n", i, hist_nc[i]);

    // Inspect the best size-40 code: check what happens when we keep ONLY the 8 extra codewords!
    if (best_sz == 40) {
        int extra[8];
        for (int i = 0; i < 8; i++) extra[i] = best_code[32 + i];
        int nc_ext = 0, ab_ext = 0, out_ext[256];
        // Count how many subspaces are compatible with the 8 extras
        int cnt = 0;
        for (int i = 0; i < N_ALL; i++) {
            int ok = 1;
            for (int j = 0; j < 8; j++) if (!compat(&ALL[i], &ALL[extra[j]])) { ok = 0; break; }
            if (ok) cnt++;
        }
        printf("\nSubspaces compatible with ONLY the 8 extra codewords: %d\n", cnt);
        // Also check keeping 16 lifted (a 4-dim subspace) + 8 extras = 24 codewords
        int sub24[24];
        for (int i = 0; i < 16; i++) sub24[i] = best_code[i]; // first 16 lifted (4-dim subspace!)
        for (int i = 0; i < 8; i++) sub24[16 + i] = best_code[32 + i];
        int sz24 = extend_exact(sub24, 24, out_ext, 500000, &nc_ext, &ab_ext);
        printf("Keeping 16-lifted + 8-extra (24): cands=%d, exact max clique total=%d (ab=%d)\n", nc_ext, sz24, ab_ext);

        // Also check keeping ONLY 16 lifted (4-dim subspace)
        int sz16 = extend_exact(best_code, 16, out_ext, 500000, &nc_ext, &ab_ext);
        printf("Keeping 16-lifted ONLY: cands=%d, exact max clique total=%d (ab=%d)\n", nc_ext, sz16, ab_ext);
    }
    return 0;
}
