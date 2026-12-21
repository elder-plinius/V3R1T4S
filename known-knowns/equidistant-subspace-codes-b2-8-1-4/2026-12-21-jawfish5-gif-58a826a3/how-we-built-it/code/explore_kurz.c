
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

#define MAX_SUBSPACES 200787

typedef struct {
    uint64_t m[4];     // bitmask of 15 nonzero vectors in F_2^8 (bit 0 = 0)
    uint8_t rref[4];   // 4 rows in RREF
} Subspace;

static Subspace *ALL;
static int N_ALL = 0;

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
    m[0] &= ~1ULL; // clear zero vector
}

static inline int compat(const Subspace *a, const Subspace *b) {
    int c = __builtin_popcountll(a->m[0] & b->m[0])
          + __builtin_popcountll(a->m[1] & b->m[1])
          + __builtin_popcountll(a->m[2] & b->m[2])
          + __builtin_popcountll(a->m[3] & b->m[3]);
    return c == 1;
}

// Enumerate all 200,787 4-subspaces in RREF
static void enumerate_gr84(void) {
    ALL = (Subspace *)malloc((size_t)MAX_SUBSPACES * sizeof(Subspace));
    if (!ALL) { perror("malloc"); exit(1); }
    N_ALL = 0;
    // Choose 4 pivot columns 7 >= p0 > p1 > p2 > p3 >= 0
    for (int p0 = 7; p0 >= 3; p0--) {
        for (int p1 = p0 - 1; p1 >= 2; p1--) {
            for (int p2 = p1 - 1; p2 >= 1; p2--) {
                for (int p3 = p2 - 1; p3 >= 0; p3--) {
                    // Free columns for each row: columns < p_i excluding other pivots
                    int free_cols[4][4];
                    int nfree[4] = {0,0,0,0};
                    int piv[4] = {p0, p1, p2, p3};
                    for (int r = 0; r < 4; r++) {
                        for (int c = piv[r] - 1; c >= 0; c--) {
                            if (c == p0 || c == p1 || c == p2 || c == p3) continue;
                            free_cols[r][nfree[r]++] = c;
                        }
                    }
                    int lim0 = 1 << nfree[0];
                    int lim1 = 1 << nfree[1];
                    int lim2 = 1 << nfree[2];
                    int lim3 = 1 << nfree[3];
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
                                    Subspace *s = &ALL[N_ALL++];
                                    s->rref[0] = row0;
                                    s->rref[1] = row1;
                                    s->rref[2] = row2;
                                    s->rref[3] = row3;
                                    build_mask(s->rref, s->m);
                                }
                            }
                        }
                    }
                }
            }
        }
    }
}

// Fast bitset max-clique for graphs up to MAXV vertices
#define MAXV 2048
#define WORDS (MAXV / 64)

typedef struct {
    uint64_t w[WORDS];
} Bitset;

static Bitset ADJ[MAXV];
static int NV = 0;
static int BEST_SZ = 0;
static int BEST_CLQ[256];
static int CUR_CLQ[256];
static int NW = 0;
static uint64_t NODES = 0;

static void bnb_clique(const Bitset *cand, int depth) {
    NODES++;
    // Collect vertices in cand and greedy color bound
    int verts[MAXV];
    int n = 0;
    for (int i = 0; i < NW; i++) {
        uint64_t x = cand->w[i];
        while (x) {
            int b = __builtin_ctzll(x);
            verts[n++] = (i << 6) + b;
            x &= x - 1;
        }
    }
    if (n == 0) {
        if (depth > BEST_SZ) {
            BEST_SZ = depth;
            memcpy(BEST_CLQ, CUR_CLQ, depth * sizeof(int));
        }
        return;
    }
    if (depth + n <= BEST_SZ) return;

    // Greedy sequential coloring for upper bound + ordering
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
                // remove v and its neighbors from avail
                for (int j = i; j < NW; j++) avail.w[j] &= ~ADJ[v].w[j];
                avail.w[i] &= ~(1ULL << b);
            }
        }
    }

    // Branch from last to first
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
        } else if (depth + 1 > BEST_SZ) {
            BEST_SZ = depth + 1;
            memcpy(BEST_CLQ, CUR_CLQ, (depth + 1) * sizeof(int));
        }
        p.w[v >> 6] &= ~(1ULL << (v & 63));
    }
}

static int find_subspace_idx(const uint8_t rref[4]) {
    for (int i = 0; i < N_ALL; i++) {
        if (ALL[i].rref[0] == rref[0] && ALL[i].rref[1] == rref[1] &&
            ALL[i].rref[2] == rref[2] && ALL[i].rref[3] == rref[3]) return i;
    }
    return -1;
}

int main(void) {
    struct timespec t0, t1;
    clock_gettime(CLOCK_MONOTONIC, &t0);
    enumerate_gr84();
    clock_gettime(CLOCK_MONOTONIC, &t1);
    double dt = (t1.tv_sec - t0.tv_sec) + 1e-9 * (t1.tv_nsec - t0.tv_nsec);
    printf("Enumerated %d subspaces in %.3fs\n", N_ALL, dt);

    // Kurz's 5 basis matrices for 4x4 rank-3 linear code
    uint8_t basis[5][4] = {
        {0x0, 0xB, 0xF, 0x1}, // 0000, 1011, 1111, 0001
        {0x5, 0xE, 0x0, 0x2}, // 0101, 1110, 0000, 0010
        {0xB, 0xB, 0x5, 0x6}, // 1011, 1011, 0101, 0110
        {0x9, 0xB, 0xD, 0xB}, // 1001, 1011, 1101, 1011
        {0x6, 0x5, 0x9, 0xA}, // 0110, 0101, 1001, 1010
    };
    int kurz[32];
    for (int mask = 0; mask < 32; mask++) {
        uint8_t r[4] = {0x80, 0x40, 0x20, 0x10};
        for (int b = 0; b < 5; b++) {
            if ((mask >> b) & 1) {
                for (int i = 0; i < 4; i++) r[i] ^= basis[b][i];
            }
        }
        kurz[mask] = find_subspace_idx(r);
        if (kurz[mask] < 0) { fprintf(stderr, "Missing subspace!\n"); return 1; }
    }

    // Find all subspaces compatible with all 32 Kurz codewords
    int cands[MAXV];
    int nc = 0;
    for (int i = 0; i < N_ALL; i++) {
        int ok = 1;
        for (int j = 0; j < 32; j++) {
            if (!compat(&ALL[i], &ALL[kurz[j]])) { ok = 0; break; }
        }
        if (ok) {
            if (nc < MAXV) cands[nc] = i;
            nc++;
        }
    }
    printf("Candidates compatible with all 32 Kurz lifted codewords: %d\n", nc);

    if (nc <= MAXV) {
        NV = nc;
        NW = (NV + 63) / 64;
        for (int i = 0; i < NV; i++) {
            memset(&ADJ[i], 0, sizeof(Bitset));
        }
        int edges = 0;
        for (int i = 0; i < NV; i++) {
            for (int j = i + 1; j < NV; j++) {
                if (compat(&ALL[cands[i]], &ALL[cands[j]])) {
                    ADJ[i].w[j >> 6] |= (1ULL << (j & 63));
                    ADJ[j].w[i >> 6] |= (1ULL << (i & 63));
                    edges++;
                }
            }
        }
        printf("Candidate graph: V=%d, E=%d\n", NV, edges);
        Bitset init;
        memset(&init, 0, sizeof(init));
        for (int i = 0; i < NV; i++) init.w[i >> 6] |= (1ULL << (i & 63));
        BEST_SZ = 0;
        NODES = 0;
        bnb_clique(&init, 0);
        printf("Exact max clique in candidates: %d (total size = %d, nodes = %llu)\n",
               BEST_SZ, 32 + BEST_SZ, (unsigned long long)NODES);

        // Print the extra codewords' pivot patterns
        for (int i = 0; i < BEST_SZ; i++) {
            Subspace *s = &ALL[cands[BEST_CLQ[i]]];
            printf("  extra[%d]: %02x %02x %02x %02x\n", i, s->rref[0], s->rref[1], s->rref[2], s->rref[3]);
        }

        // Write JSON of the 32 + BEST_SZ code
        FILE *f = fopen("out/kurz_ext.json", "w");
        fprintf(f, "{\"n\":8,\"k\":4,\"t\":1,\"codewords\":[\n");
        int total = 32 + BEST_SZ;
        for (int i = 0; i < total; i++) {
            Subspace *s = (i < 32) ? &ALL[kurz[i]] : &ALL[cands[BEST_CLQ[i - 32]]];
            fprintf(f, "[");
            for (int r = 0; r < 4; r++) {
                fprintf(f, "[");
                for (int c = 7; c >= 0; c--) {
                    fprintf(f, "%d%s", (s->rref[r] >> c) & 1, c ? "," : "");
                }
                fprintf(f, "]%s", r < 3 ? "," : "");
            }
            fprintf(f, "]%s\n", i + 1 < total ? "," : "");
        }
        fprintf(f, "]}\n");
        fclose(f);
    }
    return 0;
}
