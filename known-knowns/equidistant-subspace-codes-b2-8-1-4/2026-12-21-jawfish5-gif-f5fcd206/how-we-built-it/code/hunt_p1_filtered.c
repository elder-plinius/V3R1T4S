
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

typedef struct {
    uint64_t m[16];
    uint16_t rref[5];
} Sub10;

static inline void build_mask10(const uint16_t r[5], uint64_t m[16]) {
    memset(m, 0, 16 * sizeof(uint64_t));
    uint16_t v[32]; v[0] = 0;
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

static inline int sub10_eq(const Sub10 *a, const Sub10 *b) {
    return memcmp(a->m, b->m, 16 * sizeof(uint64_t)) == 0;
}

typedef struct { uint16_t row[10]; } Mat10;
static Mat10 mat10_id(void) { Mat10 I; for (int i=0;i<10;i++) I.row[i]=(uint16_t)(1u<<i); return I; }
static uint16_t apply10_slow(const Mat10 *M, uint16_t v) {
    uint16_t o = 0;
    for (int b = 0; b < 10; b++) if ((v >> b) & 1) o ^= M->row[b];
    return o;
}
static Mat10 mat10_mul(const Mat10 *A, const Mat10 *B) {
    Mat10 C; for (int b = 0; b < 10; b++) C.row[b] = apply10_slow(B, A->row[b]); return C;
}
static Mat10 mat10_pow(Mat10 A, int e) {
    Mat10 R = mat10_id();
    while (e > 0) { if (e & 1) R = mat10_mul(&R, &A); A = mat10_mul(&A, &A); e >>= 1; }
    return R;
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

static uint16_t C15[15][1024];
static uint16_t F2_TBL[1024]; // Frobenius^2 (order 2)

static void init_c15(void) {
    Mat10 G = mat10_id();
    G.row[0] = 1u<<1; G.row[1] = 1u<<2; G.row[2] = 1u<<3; G.row[3] = (1u<<0)|(1u<<1);
    G.row[4] = 1u<<5; G.row[5] = 1u<<6; G.row[6] = 1u<<7; G.row[7] = (1u<<4)|(1u<<7);
    Mat10 F = mat10_id();
    for (int i = 0; i < 4; i++) {
        Mat10 P = mat10_pow(G, 2 * i);
        F.row[i] = apply10_slow(&P, 1u << 0);
        F.row[4 + i] = apply10_slow(&P, 1u << 4);
    }
    Mat10 F2 = mat10_mul(&F, &F);
    for (int v = 0; v < 1024; v++) F2_TBL[v] = apply10_slow(&F2, (uint16_t)v);
    for (int k = 0; k < 15; k++) {
        Mat10 Gk = mat10_pow(G, k);
        for (int v = 0; v < 1024; v++) C15[k][v] = apply10_slow(&Gk, (uint16_t)v);
    }
}

#define MAX_EQ 8192
#define EQ_W ((MAX_EQ + 63) / 64)
typedef struct { uint64_t w[EQ_W]; } EqB;

static Sub10 (*ORBS)[15];
static int N_ORBS = 0;
static EqB *ADJ;
static int NV = 0, NW = 0, BEST_SZ = 0, BEST_CLQ[256], CUR_CLQ[256];
static uint64_t NODES = 0, NODE_LIM = 2000000;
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

static void save_p1_json(const char *path, const Sub10 *u0, const Sub10 orb0[15], const int *clq, int nclq) {
    int total = 1 + 15 + 15 * nclq;
    FILE *f = fopen(path, "w");
    fprintf(f, "{\"n\":10,\"k\":5,\"t\":1,\"size\":%d,\"codewords\":[\n", total);
    int printed = 0;
    for (int idx = 0; idx < total; idx++) {
        uint16_t r[5];
        if (idx == 0) memcpy(r, u0->rref, sizeof(r));
        else if (idx <= 15) memcpy(r, orb0[idx - 1].rref, sizeof(r));
        else {
            int oi = clq[(idx - 16) / 15];
            int ok = (idx - 16) % 15;
            memcpy(r, ORBS[oi][ok].rref, sizeof(r));
        }
        rref10(r);
        fprintf(f, "[");
        for (int row = 0; row < 5; row++) {
            fprintf(f, "[");
            for (int c = 9; c >= 0; c--) fprintf(f, "%d%s", (r[row] >> c) & 1, c ? "," : "");
            fprintf(f, "]%s", row < 4 ? "," : "");
        }
        fprintf(f, "]%s\n", (++printed < total) ? "," : "");
    }
    fprintf(f, "]}\n");
    fclose(f);
}

int main(void) {
    init_c15();
    Sub10 U0;
    U0.rref[0] = 1u<<8; U0.rref[1] = 1u<<3; U0.rref[2] = 1u<<2; U0.rref[3] = 1u<<1; U0.rref[4] = 1u<<0;
    build_mask10(U0.rref, U0.m);

    const int comp_bits[5] = {9, 7, 6, 5, 4};
    uint16_t v0 = (1u << 8) | (1u << 0);

    // Step 1: Find ALL equidistant C_15-orbits with w = 0 (bit9 == 0, i.e., pivots {7,6,5,4})!
    // There are only 65536 subspaces with w = 0.
    static Sub10 W0_ORBS[2048][15];
    int n_w0 = 0;
    for (int a0 = 0; a0 < 16; a0++)
    for (int a1 = 0; a1 < 16; a1++)
    for (int a2 = 0; a2 < 16; a2++)
    for (int a3 = 0; a3 < 16; a3++) {
        Sub10 s;
        s.rref[0] = (1u<<7)|a0; s.rref[1] = (1u<<6)|a1; s.rref[2] = (1u<<5)|a2; s.rref[3] = (1u<<4)|a3; s.rref[4] = v0;
        build_mask10(s.rref, s.m);
        Sub10 orb[15]; orb[0] = s;
        int ok = 1;
        for (int k = 1; k <= 7; k++) {
            for (int i = 0; i < 5; i++) orb[k].rref[i] = C15[k][s.rref[i]];
            build_mask10(orb[k].rref, orb[k].m);
            if (!compat10(&s, &orb[k])) { ok = 0; break; }
        }
        if (!ok) continue;
        for (int k = 8; k < 15; k++) {
            for (int i = 0; i < 5; i++) orb[k].rref[i] = C15[k][s.rref[i]];
            build_mask10(orb[k].rref, orb[k].m);
        }
        if (n_w0 < 2048) memcpy(W0_ORBS[n_w0++], orb, sizeof(orb));
    }
    printf("Found %d equidistant C_15-orbits in hyperplane bit9=0 (w=0).\n", n_w0);

    // Precompute w4_basis for w = 1..30 (all 30 4-spaces NOT contained in bit9=0)
    uint16_t w4_basis[31][4];
    int nw4 = 0;
    for (int skip = 0; skip < 5; skip++) {
        int piv_idx[4], pi = 0;
        for (int i = 0; i < 5; i++) if (i != skip) piv_idx[pi++] = i;
        int nfree = skip;
        for (int mask = 0; mask < (1 << nfree); mask++) {
            for (int r = 0; r < 4; r++) {
                uint16_t row = (1u << comp_bits[piv_idx[r]]);
                if (piv_idx[r] < skip && ((mask >> piv_idx[r]) & 1)) row |= (1u << comp_bits[skip]);
                w4_basis[nw4][r] = row;
            }
            nw4++;
        }
    }

    ORBS = (Sub10 (*)[15])malloc((size_t)MAX_EQ * sizeof(*ORBS));
    ADJ = (EqB *)calloc(MAX_EQ, sizeof(EqB));

    // Try up to 16 distinct W0_ORBS (prioritizing ones invariant under F2!)
    int best_total = 0;
    int tried = 0;
    for (int w0_idx = 0; w0_idx < n_w0 && tried < 12; w0_idx++) {
        // Check if W0_ORBS[w0_idx][0] is fixed by F2 (just to prioritize symmetric ones first!)
        Sub10 f2s;
        for (int i = 0; i < 5; i++) f2s.rref[i] = F2_TBL[W0_ORBS[w0_idx][0].rref[i]];
        build_mask10(f2s.rref, f2s.m);
        if (!sub10_eq(&W0_ORBS[w0_idx][0], &f2s)) continue;
        tried++;

        N_ORBS = 0;
        int total_compat = 0;
        for (int w = 1; w < nw4; w++) {
            uint16_t b0 = w4_basis[w][0], b1 = w4_basis[w][1], b2 = w4_basis[w][2], b3 = w4_basis[w][3];
            for (int a0 = 0; a0 < 16; a0++) {
                uint16_t r0 = b0 | a0;
                for (int a1 = 0; a1 < 16; a1++) {
                    uint16_t r1 = b1 | a1;
                    for (int a2 = 0; a2 < 16; a2++) {
                        uint16_t r2 = b2 | a2;
                        for (int a3 = 0; a3 < 16; a3++) {
                            uint16_t r3 = b3 | a3;
                            Sub10 s;
                            s.rref[0]=r0; s.rref[1]=r1; s.rref[2]=r2; s.rref[3]=r3; s.rref[4]=v0;
                            build_mask10(s.rref, s.m);
                            // Fast check: compatible with W0_ORBS[w0_idx][0..14]!
                            int ok = 1;
                            for (int k = 0; k < 15; k++) {
                                if (!compat10(&s, &W0_ORBS[w0_idx][k])) { ok = 0; break; }
                            }
                            if (!ok) continue;
                            // Now check if C_15 orbit is equidistant!
                            Sub10 orb[15]; orb[0] = s;
                            for (int k = 1; k <= 7; k++) {
                                for (int i = 0; i < 5; i++) orb[k].rref[i] = C15[k][s.rref[i]];
                                build_mask10(orb[k].rref, orb[k].m);
                                if (!compat10(&s, &orb[k])) { ok = 0; break; }
                            }
                            if (!ok) continue;
                            for (int k = 8; k < 15; k++) {
                                for (int i = 0; i < 5; i++) orb[k].rref[i] = C15[k][s.rref[i]];
                                build_mask10(orb[k].rref, orb[k].m);
                            }
                            total_compat++;
                            if (N_ORBS < MAX_EQ) memcpy(ORBS[N_ORBS++], orb, sizeof(orb));
                        }
                    }
                }
            }
        }
        NV = N_ORBS; NW = (NV + 63) / 64;
        for (int i = 0; i < NV; i++) memset(ADJ[i].w, 0, NW * sizeof(uint64_t));
        int edges = 0;
        for (int i = 0; i < NV; i++) {
            const Sub10 *ri = &ORBS[i][0];
            for (int j = i + 1; j < NV; j++) {
                int ok = 1;
                for (int k = 0; k < 15; k++) if (!compat10(ri, &ORBS[j][k])) { ok = 0; break; }
                if (ok) {
                    ADJ[i].w[j >> 6] |= (1ULL << (j & 63));
                    ADJ[j].w[i >> 6] |= (1ULL << (i & 63));
                    edges++;
                }
            }
        }
        EqB init; memset(init.w, 0, NW * sizeof(uint64_t));
        for (int i = 0; i < NV; i++) init.w[i >> 6] |= (1ULL << (i & 63));
        BEST_SZ = 0; NODES = 0; ABORT = 0; NODE_LIM = 1000000;
        bnb(&init, 0);
        int tot = 1 + 15 + 15 * BEST_SZ;
        printf("[w0#%d] compat_orbs=%d, E=%d -> max_clq=%d -> TOTAL=%d (ab=%d, nodes=%llu)\n",
               w0_idx, total_compat, edges, BEST_SZ, tot, ABORT, (unsigned long long)NODES);
        fflush(stdout);
        if (tot > best_total) {
            best_total = tot;
            char fname[256];
            snprintf(fname, sizeof(fname), "out/p1_record_%d.json", tot);
            save_p1_json(fname, &U0, W0_ORBS[w0_idx], BEST_CLQ, BEST_SZ);
            printf("   *** SAVED NEW p1 RECORD: %s (size %d) ***\n", fname, tot);
        }
    }
    printf("Done. Best p1 total = %d\n", best_total);
    return 0;
}
