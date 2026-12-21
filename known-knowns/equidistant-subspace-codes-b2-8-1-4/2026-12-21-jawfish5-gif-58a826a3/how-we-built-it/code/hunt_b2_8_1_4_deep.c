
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

static Subspace *ALL;
static int N_ALL = 0;

#define HT_SIZE (1 << 20)
#define HT_MASK (HT_SIZE - 1)
static uint32_t HT_KEY[HT_SIZE];
static int HT_VAL[HT_SIZE];

static uint64_t RNG = 0x9e3779b97f4a7c15ULL;
static inline uint64_t xorshift64(void) {
    uint64_t x = RNG; x ^= x << 13; x ^= x >> 7; x ^= x << 17; return RNG = x;
}

static inline uint32_t pack_rref(const uint8_t r[4]) {
    return ((uint32_t)r[0] << 24) | ((uint32_t)r[1] << 16) | ((uint32_t)r[2] << 8) | (uint32_t)r[3];
}
static inline uint32_t hash32(uint32_t x) {
    x ^= x >> 16; x *= 0x7feb352dU; x ^= x >> 15; x *= 0x846ca68bU; x ^= x >> 16;
    return x;
}
static void ht_insert(uint32_t key, int val) {
    uint32_t h = hash32(key) & HT_MASK;
    while (HT_VAL[h] != -1) h = (h + 1) & HT_MASK;
    HT_KEY[h] = key; HT_VAL[h] = val;
}
static inline int ht_find(uint32_t key) {
    uint32_t h = hash32(key) & HT_MASK;
    while (HT_VAL[h] != -1) { if (HT_KEY[h] == key) return HT_VAL[h]; h = (h + 1) & HT_MASK; }
    return -1;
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

static void init_gr84(void) {
    memset(HT_VAL, -1, sizeof(HT_VAL));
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
                        ht_insert(pack_rref(ALL[idx].rref), idx);
                    }
                }
            }
        }
    }
}

typedef struct { uint64_t w[WORDS]; } Bitset;
static Bitset ADJ[MAXV];
static int NV = 0, NW = 0, BEST_SZ = 0, BEST_CLQ[256], CUR_CLQ[256];
static uint64_t NODES = 0, NODE_LIMIT = 400000;
static int ABORTED = 0;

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

static int extend_exact(const int *S, int ns, int *out, uint64_t node_lim, int *nc_out, int *ab_out) {
    static int cands[MAXV];
    int nc = 0;
    for (int i = 0; i < N_ALL; i++) {
        int ok = 1;
        for (int j = 0; j < ns; j++) if (!compat(&ALL[i], &ALL[S[j]])) { ok = 0; break; }
        if (ok) { if (nc < MAXV) cands[nc] = i; nc++; }
    }
    if (nc_out) *nc_out = nc;
    if (nc == 0) { memcpy(out, S, ns * sizeof(int)); if (ab_out) *ab_out = 0; return ns; }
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
    if (ab_out) *ab_out = ABORTED;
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

static int load_code_json(const char *path, int *code) {
    FILE *f = fopen(path, "r");
    if (!f) { perror("fopen"); return 0; }
    // Parse 4x8 binary matrices
    int sz = 0;
    char line[1024];
    while (fgets(line, sizeof(line), f)) {
        if (line[0] != '[') continue;
        // Extract 32 bits (0 or 1)
        int bits[32], nb = 0;
        for (char *p = line; *p && nb < 32; p++) {
            if (*p == '0' || *p == '1') bits[nb++] = *p - '0';
        }
        if (nb == 32) {
            uint8_t r[4];
            for (int i = 0; i < 4; i++) {
                uint8_t v = 0;
                for (int c = 0; c < 8; c++) v = (uint8_t)((v << 1) | bits[i*8 + c]);
                r[i] = v;
            }
            int idx = ht_find(pack_rref(r));
            if (idx >= 0) code[sz++] = idx;
        }
    }
    fclose(f);
    return sz;
}

int main(void) {
    init_gr84();
    int best[256], cur[256];
    int best_sz = load_code_json("out/best_record_57.json", best);
    printf("Loaded seed of size %d\n", best_sz);
    memcpy(cur, best, best_sz * sizeof(int));
    int cur_sz = best_sz;

    struct timespec t0, t1;
    clock_gettime(CLOCK_MONOTONIC, &t0);

    // 1. Systematic LNS from 57: try keeping various subsets (size 10..48)
    int distinct_57 = 0;
    for (int it = 1; it <= 1500; it++) {
        // Keep between 10 and cur_sz - 5
        int keep;
        if (it % 5 == 0) keep = 10 + (int)(xorshift64() % 10);       // aggressive destroy (keep 10..19)
        else if (it % 5 == 1) keep = 20 + (int)(xorshift64() % 15);  // medium destroy (keep 20..34)
        else keep = 35 + (int)(xorshift64() % (cur_sz - 38));        // light destroy (keep 35..cur_sz-4)

        int perm[256];
        for (int i = 0; i < cur_sz; i++) perm[i] = cur[i];
        for (int i = 0; i < keep; i++) {
            int j = i + (int)(xorshift64() % (cur_sz - i));
            int t = perm[i]; perm[i] = perm[j]; perm[j] = t;
        }
        int out[256], nc = 0, ab = 0;
        int sz = extend_exact(perm, keep, out, 300000, &nc, &ab);
        if (sz > best_sz) {
            best_sz = sz;
            memcpy(best, out, sz * sizeof(int));
            cur_sz = sz;
            memcpy(cur, out, sz * sizeof(int));
            char fname[256];
            snprintf(fname, sizeof(fname), "out/best_record_%d.json", best_sz);
            save_code_json(fname, best, best_sz);
            printf("[LNS iter %d] *** NEW RECORD SIZE %d *** (keep=%d, cands=%d, ab=%d)\n", it, best_sz, keep, nc, ab);
            fflush(stdout);
        } else if (sz >= cur_sz) {
            // Check if different from cur
            int same = 1;
            for (int i = 0; i < sz; i++) {
                int found = 0;
                for (int j = 0; j < cur_sz; j++) if (out[i] == cur[j]) { found = 1; break; }
                if (!found) { same = 0; break; }
            }
            if (!same) distinct_57++;
            cur_sz = sz;
            memcpy(cur, out, sz * sizeof(int));
        }
        if (it % 250 == 0) {
            clock_gettime(CLOCK_MONOTONIC, &t1);
            double dt = (t1.tv_sec - t0.tv_sec) + 1e-9 * (t1.tv_nsec - t0.tv_nsec);
            printf("[LNS iter %d, %.1fs] best=%d cur=%d plateau_moves=%d (last keep=%d cands=%d sz=%d ab=%d)\n",
                   it, dt, best_sz, cur_sz, distinct_57, keep, nc, sz, ab);
            fflush(stdout);
        }
    }

    // 2. Also try keeping ONLY the 49 lifted codewords (without the 8 extra) and checking ALL compatible
    // Actually let's check: drop the fixed codeword + orb7[1] (8 codewords), keep 49 -> already covered by LNS,
    // let's explicitly test keeping 10..15 codewords from random maximal cliques (no seed bias)
    printf("\nTesting 200 random-start unrestricted cliques...\n");
    int rnd_best = 0;
    for (int t = 0; t < 200; t++) {
        int clq[256], csz = 0;
        // Pick 6 random mutually compatible subspaces greedily
        clq[csz++] = (int)(xorshift64() % N_ALL);
        for (int step = 0; step < 8; step++) {
            int start = (int)(xorshift64() % N_ALL);
            int found = -1;
            for (int off = 0; off < N_ALL; off++) {
                int idx = (start + off) % N_ALL;
                int ok = 1;
                for (int j = 0; j < csz; j++) if (!compat(&ALL[idx], &ALL[clq[j]])) { ok = 0; break; }
                if (ok) { found = idx; break; }
            }
            if (found < 0) break;
            clq[csz++] = found;
        }
        int out[256], nc = 0, ab = 0;
        int sz = extend_exact(clq, csz, out, 100000, &nc, &ab);
        if (sz > rnd_best) {
            rnd_best = sz;
            printf("  [Random #%d] best random-start size = %d (seed=%d cands=%d ab=%d)\n", t, sz, csz, nc, ab);
            fflush(stdout);
        }
        if (sz > best_sz) {
            best_sz = sz;
            memcpy(best, out, sz * sizeof(int));
            char fname[256];
            snprintf(fname, sizeof(fname), "out/best_record_%d.json", best_sz);
            save_code_json(fname, best, best_sz);
        }
    }
    printf("Done. Final best_sz = %d (random-start best = %d)\n", best_sz, rnd_best);
    return 0;
}
