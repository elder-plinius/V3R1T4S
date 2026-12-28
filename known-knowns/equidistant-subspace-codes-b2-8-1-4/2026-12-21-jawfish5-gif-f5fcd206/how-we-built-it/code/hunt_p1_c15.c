
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

// 5-subspace in F_2^10: 1024-bit mask (16 x uint64_t), bit 0 cleared
typedef struct {
    uint64_t m[16];
    uint16_t rref[5];
} Sub10;

static inline void build_mask10(const uint16_t r[5], uint64_t m[16]) {
    memset(m, 0, 16 * sizeof(uint64_t));
    uint16_t v[32];
    v[0] = 0;
    for (int i = 0; i < 5; i++) {
        int step = 1 << i;
        uint16_t ri = r[i];
        for (int j = 0; j < step; j++) {
            uint16_t x = v[j] ^ ri;
            v[step + j] = x;
            m[x >> 6] |= (1ULL << (x & 63));
        }
    }
    m[0] &= ~1ULL;
}

static inline int compat10(const Sub10 *a, const Sub10 *b) {
    int c = 0;
    for (int i = 0; i < 16; i++) {
        c += __builtin_popcountll(a->m[i] & b->m[i]);
        if (c > 1) return 0;
    }
    return c == 1;
}

// 10x10 binary matrix acting on 10-bit vectors
typedef struct { uint16_t row[10]; } Mat10;
static uint16_t APPLY_TBL[15][1024]; // precomputed g^k(v) for k=0..14, v=0..1023

static Mat10 mat10_id(void) { Mat10 I; for (int i=0;i<10;i++) I.row[i]=(uint16_t)(1u<<i); return I; }
static uint16_t apply10_slow(const Mat10 *M, uint16_t v) {
    uint16_t o = 0;
    for (int b = 0; b < 10; b++) if ((v >> b) & 1) o ^= M->row[b];
    return o;
}
static Mat10 mat10_mul(const Mat10 *A, const Mat10 *B) {
    Mat10 C; for (int b = 0; b < 10; b++) C.row[b] = apply10_slow(B, A->row[b]); return C;
}

static void rref10(uint16_t r[5]) {
    int row = 0;
    for (int col = 9; col >= 0 && row < 5; col--) {
        int piv = -1;
        for (int i = row; i < 5; i++) if ((r[i] >> col) & 1) { piv = i; break; }
        if (piv < 0) continue;
        uint16_t t = r[row]; r[row] = r[piv]; r[piv] = t;
        for (int i = 0; i < 5; i++) if (i != row && ((r[i] >> col) & 1)) r[i] ^= r[row];
        row++;
    }
}

static void init_c15(void) {
    // Bits 0..3: x^4 + x + 1 (0x3) -> ord 15
    // Bits 4..7: x^4 + x^3 + 1 (0x9) -> dual, ord 15
    // Bits 8..9: fixed 2-space
    Mat10 G = mat10_id();
    // Block 0 (bits 0..3): e0->e1->e2->e3->e0+e1
    G.row[0] = 1u<<1; G.row[1] = 1u<<2; G.row[2] = 1u<<3; G.row[3] = (1u<<0)|(1u<<1);
    // Block 1 (bits 4..7): f0->f1->f2->f3->f0+f3
    G.row[4] = 1u<<5; G.row[5] = 1u<<6; G.row[6] = 1u<<7; G.row[7] = (1u<<4)|(1u<<7);
    Mat10 P = mat10_id();
    for (int k = 0; k < 15; k++) {
        for (int v = 0; v < 1024; v++) APPLY_TBL[k][v] = apply10_slow(&P, (uint16_t)v);
        P = mat10_mul(&P, &G);
    }
    // Verify G^15 == I
    for (int v = 0; v < 1024; v++) {
        if (apply10_slow(&P, (uint16_t)v) != v) { fprintf(stderr, "G^15 != I!\n"); exit(1); }
    }
}

// Check if Sub10 s has an equidistant C_15 orbit of size 15
static int is_eq_c15_orbit(const Sub10 *s, Sub10 orb[15]) {
    orb[0] = *s;
    for (int k = 1; k <= 7; k++) {
        uint16_t r[5];
        for (int i = 0; i < 5; i++) r[i] = APPLY_TBL[k][s->rref[i]];
        build_mask10(r, orb[k].m);
        if (!compat10(s, &orb[k])) return 0;
        memcpy(orb[k].rref, r, sizeof(r));
    }
    for (int k = 8; k < 15; k++) {
        uint16_t r[5];
        for (int i = 0; i < 5; i++) r[i] = APPLY_TBL[k][s->rref[i]];
        build_mask10(r, orb[k].m);
        memcpy(orb[k].rref, r, sizeof(r));
    }
    return 1;
}

// Max-clique on equidistant orbits
#define MAX_EQ 8192
#define EQ_W ((MAX_EQ + 63) / 64)
typedef struct { uint64_t w[EQ_W]; } EqB;

static Sub10 (*ORBS)[15];
static int N_ORBS = 0;
static EqB *ADJ;
static int NV = 0, NW = 0, BEST_SZ = 0, BEST_CLQ[256], CUR_CLQ[256];
static uint64_t NODES = 0, NODE_LIM = 500000;
static int ABORT = 0;

static void bnb(const EqB *cand, int depth) {
    if (ABORT) return;
    if (++NODES > NODE_LIM) { ABORT = 1; return; }
    int n = 0;
    for (int i = 0; i < NW; i++) n += __builtin_popcountll(cand->w[i]);
    if (n == 0) {
        if (depth > BEST_SZ) { BEST_SZ = depth; memcpy(BEST_CLQ, CUR_CLQ, depth * sizeof(int)); }
        return;
    }
    if (depth + n <= BEST_SZ) return;
    int order[MAX_EQ], col[MAX_EQ], ord_n = 0, c = 0;
    EqB rem = *cand;
    while (ord_n < n) {
        c++;
        EqB avail = rem;
        for (int i = 0; i < NW; i++) {
            while (avail.w[i]) {
                int b = __builtin_ctzll(avail.w[i]);
                int v = (i << 6) + b;
                order[ord_n] = v; col[ord_n] = c; ord_n++;
                rem.w[i] &= ~(1ULL << b);
                for (int j = i; j < NW; j++) avail.w[j] &= ~ADJ[v].w[j];
                avail.w[i] &= ~(1ULL << b);
            }
        }
    }
    EqB p = *cand;
    for (int idx = ord_n - 1; idx >= 0; idx--) {
        if (depth + col[idx] <= BEST_SZ) return;
        int v = order[idx];
        CUR_CLQ[depth] = v;
        EqB np; int any = 0;
        for (int j = 0; j < NW; j++) { np.w[j] = p.w[j] & ADJ[v].w[j]; if (np.w[j]) any = 1; }
        if (any) { bnb(&np, depth + 1); if (ABORT) return; }
        else if (depth + 1 > BEST_SZ) { BEST_SZ = depth + 1; memcpy(BEST_CLQ, CUR_CLQ, (depth + 1) * sizeof(int)); }
        p.w[v >> 6] &= ~(1ULL << (v & 63));
    }
}

static void save_p1_json(const char *path, const Sub10 *u0, const int *clq, int nclq) {
    int total = 1 + 15 * nclq;
    FILE *f = fopen(path, "w");
    fprintf(f, "{\"n\":10,\"k\":5,\"t\":1,\"size\":%d,\"codewords\":[\n", total);
    // Write u0
    for (int idx = 0; idx < total; idx++) {
        uint16_t r[5];
        if (idx == 0) memcpy(r, u0->rref, sizeof(r));
        else {
            int oi = clq[(idx - 1) / 15];
            int ok = (idx - 1) % 15;
            memcpy(r, ORBS[oi][ok].rref, sizeof(r));
            rref10(r);
        }
        fprintf(f, "[");
        for (int row = 0; row < 5; row++) {
            fprintf(f, "[");
            for (int c = 9; c >= 0; c--) fprintf(f, "%d%s", (r[row] >> c) & 1, c ? "," : "");
            fprintf(f, "]%s", row < 4 ? "," : "");
        }
        fprintf(f, "]%s\n", idx + 1 < total ? "," : "");
    }
    fprintf(f, "]}\n");
    fclose(f);
}

int main(void) {
    struct timespec t0, t1;
    clock_gettime(CLOCK_MONOTONIC, &t0);
    init_c15();

    // Fixed 5-space U_0 = span(e_8, e_3, e_2, e_1, e_0)
    Sub10 U0;
    U0.rref[0] = 1u<<8; U0.rref[1] = 1u<<3; U0.rref[2] = 1u<<2; U0.rref[3] = 1u<<1; U0.rref[4] = 1u<<0;
    build_mask10(U0.rref, U0.m);

    ORBS = (Sub10 (*)[15])malloc((size_t)MAX_EQ * sizeof(*ORBS));
    if (!ORBS) { perror("malloc"); return 1; }

    // Enumerate ALL 5-subspaces V intersecting U_0 in <v0> where v0 = e_8 + e_0 (0x101)
    // Complementary coordinates to U_0 are bits {9, 7, 6, 5, 4} (5 bits!).
    // A 4-space in F_2^5 has 5 choices of missing pivot among {9, 7, 6, 5, 4}!
    // Wait: for each of the 31 4-spaces W in the 5 complementary bits {9,7,6,5,4},
    // its 4 RREF basis vectors can have arbitrary entries in the 4 remaining U_0 bits {3, 2, 1, 0}
    // (since bit 8 can be eliminated using v0 = e_8 + e_0!).
    // Wait: 31 * 2^(4*4) = 31 * 65536 = 2,031,616 subspaces!
    const int comp_bits[5] = {9, 7, 6, 5, 4};
    uint16_t v0 = (1u << 8) | (1u << 0); // e_8 + e_0

    // Enumerate all 31 4-subspaces of F_2^5 (in RREF over comp_bits)
    uint16_t w4_basis[31][4];
    int nw4 = 0;
    for (int skip = 0; skip < 5; skip++) {
        // Pivots are the 4 bits != skip. Free column (if any) is skip, for pivots > skip (i.e. index < skip)
        int piv_idx[4], pi = 0;
        for (int i = 0; i < 5; i++) if (i != skip) piv_idx[pi++] = i;
        int nfree = skip; // pivots at indices 0..skip-1 are higher than skip
        for (int mask = 0; mask < (1 << nfree); mask++) {
            for (int r = 0; r < 4; r++) {
                uint16_t row = (1u << comp_bits[piv_idx[r]]);
                if (piv_idx[r] < skip && ((mask >> piv_idx[r]) & 1)) row |= (1u << comp_bits[skip]);
                w4_basis[nw4][r] = row;
            }
            nw4++;
        }
    }
    printf("Enumerated %d 4-spaces in complementary 5-space.\n", nw4);

    // Scan all 31 * 65536 = 2,031,616 subspaces!
    int scanned = 0;
    for (int w = 0; w < nw4; w++) {
        uint16_t b0 = w4_basis[w][0], b1 = w4_basis[w][1], b2 = w4_basis[w][2], b3 = w4_basis[w][3];
        for (int a0 = 0; a0 < 16; a0++) {
            uint16_t r0 = b0 | a0;
            for (int a1 = 0; a1 < 16; a1++) {
                uint16_t r1 = b1 | a1;
                for (int a2 = 0; a2 < 16; a2++) {
                    uint16_t r2 = b2 | a2;
                    for (int a3 = 0; a3 < 16; a3++) {
                        uint16_t r3 = b3 | a3;
                        scanned++;
                        Sub10 s;
                        s.rref[0] = r0; s.rref[1] = r1; s.rref[2] = r2; s.rref[3] = r3; s.rref[4] = v0;
                        build_mask10(s.rref, s.m);
                        Sub10 orb[15];
                        if (is_eq_c15_orbit(&s, orb)) {
                            if (N_ORBS < MAX_EQ) {
                                memcpy(ORBS[N_ORBS], orb, sizeof(orb));
                                N_ORBS++;
                            }
                        }
                    }
                }
            }
        }
    }
    clock_gettime(CLOCK_MONOTONIC, &t1);
    double dt = (t1.tv_sec - t0.tv_sec) + 1e-9 * (t1.tv_nsec - t0.tv_nsec);
    printf("Scanned %d subspaces in %.2fs -> found %d equidistant C_15-orbits (of size 15) compatible with U_0!\n",
           scanned, dt, N_ORBS);
    fflush(stdout);

    if (N_ORBS > 0) {
        NV = N_ORBS; NW = (NV + 63) / 64;
        ADJ = (EqB *)calloc(NV, sizeof(EqB));
        int edges = 0;
        for (int i = 0; i < NV; i++) {
            const Sub10 *ri = &ORBS[i][0];
            for (int j = i + 1; j < NV; j++) {
                int ok = 1;
                for (int k = 0; k < 15; k++) {
                    if (!compat10(ri, &ORBS[j][k])) { ok = 0; break; }
                }
                if (ok) {
                    ADJ[i].w[j >> 6] |= (1ULL << (j & 63));
                    ADJ[j].w[i >> 6] |= (1ULL << (i & 63));
                    edges++;
                }
            }
        }
        printf("Orbit graph: V=%d, E=%d\n", NV, edges);
        EqB init; memset(init.w, 0, NW * sizeof(uint64_t));
        for (int i = 0; i < NV; i++) init.w[i >> 6] |= (1ULL << (i & 63));
        BEST_SZ = 0; NODES = 0; ABORT = 0; NODE_LIM = 1000000;
        bnb(&init, 0);
        int total = 1 + 15 * BEST_SZ;
        printf("Max clique = %d orbits -> TOTAL B_2(10,1;5) CODE SIZE = %d (ab=%d, nodes=%llu)!\n",
               BEST_SZ, total, ABORT, (unsigned long long)NODES);
        if (total >= 65) {
            char fname[256];
            snprintf(fname, sizeof(fname), "out/p1_record_%d.json", total);
            save_p1_json(fname, &U0, BEST_CLQ, BEST_SZ);
            printf("*** SAVED PARTIAL WIN p1: %s (size %d) ***\n", fname, total);
        }
    }
    return 0;
}
