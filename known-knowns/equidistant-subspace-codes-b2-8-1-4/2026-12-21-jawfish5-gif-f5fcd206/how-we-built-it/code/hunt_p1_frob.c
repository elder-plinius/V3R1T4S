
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

// Group G = C_15 : C_4 of order 60: elements g^k * f^j (k=0..14, j=0..3)
static uint16_t G_TBL[60][1024];

static void init_g60(void) {
    Mat10 G = mat10_id();
    // Block 0 (bits 0..3): x^4 + x + 1 -> a^4 = a + 1
    G.row[0] = 1u<<1; G.row[1] = 1u<<2; G.row[2] = 1u<<3; G.row[3] = (1u<<0)|(1u<<1);
    // Block 1 (bits 4..7): x^4 + x^3 + 1 -> b^4 = b^3 + 1
    G.row[4] = 1u<<5; G.row[5] = 1u<<6; G.row[6] = 1u<<7; G.row[7] = (1u<<4)|(1u<<7);

    // Frobenius F: a^i -> a^{2i}, b^i -> b^{2i}
    // Block 0: 1->1, a->a^2, a^2->a^4=a+1, a^3->a^6=a^3+a^2
    // Block 1: 1->1, b->b^2, b^2->b^4=b^3+1, b^3->b^6=b^3+b^2+b+1? Let's compute via G^{2i}(e_0) and G^{2i}(e_4)!
    Mat10 F = mat10_id();
    for (int i = 0; i < 4; i++) {
        Mat10 P = mat10_pow(G, 2 * i);
        F.row[i] = apply10_slow(&P, 1u << 0);
        F.row[4 + i] = apply10_slow(&P, 1u << 4);
    }
    // Verify F^4 == I and F * G * F^{-1} == G^2
    Mat10 F4 = mat10_pow(F, 4);
    Mat10 I = mat10_id();
    if (memcmp(F4.row, I.row, sizeof(I.row)) != 0) { fprintf(stderr, "F^4 != I!\n"); exit(1); }
    Mat10 FG = mat10_mul(&F, &G);
    Mat10 G2 = mat10_mul(&G, &G);
    Mat10 G2F = mat10_mul(&G2, &F);
    // Note: apply_vec(A*B, v) = B(A(v)), so G2*F means first G2 then F, i.e., F(G^2(v)) = G(F(v))?
    // Wait: F(a * x) = a^2 * F(x), so (G followed by F) = (F followed by G^2)!
    // In row-vector convention: (v * G) * F = (v * F) * G^2 -> mat_mul(G, F) == mat_mul(F, G^2)!
    Mat10 GF = mat10_mul(&G, &F);
    Mat10 FG2 = mat10_mul(&F, &G2);
    if (memcmp(GF.row, FG2.row, sizeof(I.row)) != 0) { fprintf(stderr, "G*F != F*G^2!\n"); exit(1); }

    int idx = 0;
    for (int j = 0; j < 4; j++) {
        Mat10 Fj = mat10_pow(F, j);
        for (int k = 0; k < 15; k++) {
            Mat10 Gk = mat10_pow(G, k);
            Mat10 M = mat10_mul(&Gk, &Fj);
            for (int v = 0; v < 1024; v++) G_TBL[idx][v] = apply10_slow(&M, (uint16_t)v);
            idx++;
        }
    }
    printf("Group C_15 : C_4 (order 60) verified!\n");
}

#define MAX_ORBS 4096
#define EQ_W ((MAX_ORBS + 63) / 64)
typedef struct { uint64_t w[EQ_W]; } EqB;

static Sub10 *ORB_ELEMS;
static int ORB_START[MAX_ORBS], ORB_LEN[MAX_ORBS];
static int N_ORBS = 0, ELEM_POS = 0;

// Hash table of seen masks (simple 64-bit FNV hash) to avoid duplicate orbits
#define HSIZE (1 << 18)
#define HMASK (HSIZE - 1)
static uint64_t H_KEY[HSIZE];
static uint8_t H_USED[HSIZE];

static uint64_t mask_hash(const uint64_t m[16]) {
    uint64_t h = 14695981039346656037ULL;
    for (int i = 0; i < 16; i++) { h ^= m[i]; h *= 1099511628211ULL; }
    return h ? h : 1;
}
static int h_seen(uint64_t key) {
    uint32_t h = (uint32_t)key & HMASK;
    while (H_USED[h]) { if (H_KEY[h] == key) return 1; h = (h + 1) & HMASK; }
    return 0;
}
static void h_add(uint64_t key) {
    uint32_t h = (uint32_t)key & HMASK;
    while (H_USED[h]) { if (H_KEY[h] == key) return; h = (h + 1) & HMASK; }
    H_USED[h] = 1; H_KEY[h] = key;
}

static EqB *ADJ;
static int NV = 0, NW = 0, BEST_W = 0, BEST_SET[256], BEST_LEN = 0, CUR_SET[256];
static uint64_t NODES = 0, NODE_LIM = 2000000;
static int ABORT = 0;

static void bnb_w(const EqB *cand, int cur_w, int depth) {
    if (ABORT) return;
    if (++NODES > NODE_LIM) { ABORT = 1; return; }
    int rem_w = 0, n = 0;
    for (int i = 0; i < NW; i++) {
        uint64_t x = cand->w[i];
        while (x) { int b = __builtin_ctzll(x); rem_w += ORB_LEN[(i<<6)+b]; n++; x &= x - 1; }
    }
    if (n == 0) {
        if (cur_w > BEST_W) { BEST_W = cur_w; BEST_LEN = depth; memcpy(BEST_SET, CUR_SET, depth * sizeof(int)); }
        return;
    }
    if (cur_w + rem_w <= BEST_W) return;

    int order[MAX_ORBS], ub[MAX_ORBS], ord_n = 0, col_sum = 0;
    EqB rem = *cand;
    while (ord_n < n) {
        EqB avail = rem;
        int mw = 0, cs = ord_n;
        for (int i = 0; i < NW; i++) {
            while (avail.w[i]) {
                int b = __builtin_ctzll(avail.w[i]);
                int v = (i << 6) + b;
                if (ORB_LEN[v] > mw) mw = ORB_LEN[v];
                order[ord_n++] = v;
                rem.w[i] &= ~(1ULL << b);
                for (int j = i; j < NW; j++) avail.w[j] &= ~ADJ[v].w[j];
                avail.w[i] &= ~(1ULL << b);
            }
        }
        col_sum += mw;
        for (int k = cs; k < ord_n; k++) ub[k] = col_sum;
    }
    EqB p = *cand;
    for (int idx = ord_n - 1; idx >= 0; idx--) {
        if (cur_w + ub[idx] <= BEST_W) return;
        int v = order[idx];
        CUR_SET[depth] = v;
        int nw = cur_w + ORB_LEN[v];
        EqB np; int any = 0;
        for (int j = 0; j < NW; j++) { np.w[j] = p.w[j] & ADJ[v].w[j]; if (np.w[j]) any = 1; }
        if (any) { bnb_w(&np, nw, depth + 1); if (ABORT) return; }
        else if (nw > BEST_W) { BEST_W = nw; BEST_LEN = depth + 1; memcpy(BEST_SET, CUR_SET, (depth + 1) * sizeof(int)); }
        p.w[v >> 6] &= ~(1ULL << (v & 63));
    }
}

static void save_p1_json(const char *path, const Sub10 *u0) {
    int total = 1 + BEST_W;
    FILE *f = fopen(path, "w");
    fprintf(f, "{\"n\":10,\"k\":5,\"t\":1,\"size\":%d,\"codewords\":[\n", total);
    // U0 first
    int printed = 0;
    {
        uint16_t r[5]; memcpy(r, u0->rref, sizeof(r)); rref10(r);
        fprintf(f, "[");
        for (int row = 0; row < 5; row++) {
            fprintf(f, "[");
            for (int c = 9; c >= 0; c--) fprintf(f, "%d%s", (r[row] >> c) & 1, c ? "," : "");
            fprintf(f, "]%s", row < 4 ? "," : "");
        }
        fprintf(f, "]%s\n", (++printed < total) ? "," : "");
    }
    for (int i = 0; i < BEST_LEN; i++) {
        int oi = BEST_SET[i];
        int st = ORB_START[oi], ln = ORB_LEN[oi];
        for (int k = 0; k < ln; k++) {
            uint16_t r[5]; memcpy(r, ORB_ELEMS[st + k].rref, sizeof(r)); rref10(r);
            fprintf(f, "[");
            for (int row = 0; row < 5; row++) {
                fprintf(f, "[");
                for (int c = 9; c >= 0; c--) fprintf(f, "%d%s", (r[row] >> c) & 1, c ? "," : "");
                fprintf(f, "]%s", row < 4 ? "," : "");
            }
            fprintf(f, "]%s\n", (++printed < total) ? "," : "");
        }
    }
    fprintf(f, "]}\n");
    fclose(f);
}

int main(void) {
    struct timespec t0, t1;
    clock_gettime(CLOCK_MONOTONIC, &t0);
    init_g60();

    Sub10 U0;
    U0.rref[0] = 1u<<8; U0.rref[1] = 1u<<3; U0.rref[2] = 1u<<2; U0.rref[3] = 1u<<1; U0.rref[4] = 1u<<0;
    build_mask10(U0.rref, U0.m);

    ORB_ELEMS = (Sub10 *)malloc(250000 * sizeof(Sub10));
    const int comp_bits[5] = {9, 7, 6, 5, 4};
    uint16_t v0 = (1u << 8) | (1u << 0);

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

    // Scan all 31 * 65536 = 2,031,616 subspaces V with V ∩ U_0 = <e_8 + e_0>
    // Keep only those whose FULL C_15:C_4 orbit is equidistant!
    int total_eq = 0;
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
                        Sub10 s;
                        s.rref[0]=r0; s.rref[1]=r1; s.rref[2]=r2; s.rref[3]=r3; s.rref[4]=v0;
                        build_mask10(s.rref, s.m);
                        // Fast filter: check g(s) first!
                        Sub10 tmp;
                        for (int i = 0; i < 5; i++) tmp.rref[i] = G_TBL[1][s.rref[i]];
                        build_mask10(tmp.rref, tmp.m);
                        if (!compat10(&s, &tmp)) continue;
                        // Check full G-orbit!
                        uint64_t hk = mask_hash(s.m);
                        if (h_seen(hk)) continue;

                        Sub10 orb[60];
                        int olen = 0;
                        orb[olen++] = s;
                        int ok = 1;
                        for (int g = 1; g < 60; g++) {
                            Sub10 u;
                            for (int i = 0; i < 5; i++) u.rref[i] = G_TBL[g][s.rref[i]];
                            build_mask10(u.rref, u.m);
                            // Check if already in orb
                            int dup = 0;
                            for (int z = 0; z < olen; z++) if (sub10_eq(&orb[z], &u)) { dup = 1; break; }
                            if (dup) continue;
                            if (!compat10(&s, &u)) { ok = 0; break; }
                            orb[olen++] = u;
                        }
                        if (!ok) continue;
                        total_eq++;
                        for (int z = 0; z < olen; z++) h_add(mask_hash(orb[z].m));
                        if (N_ORBS < MAX_ORBS && ELEM_POS + olen <= 250000) {
                            ORB_START[N_ORBS] = ELEM_POS;
                            ORB_LEN[N_ORBS] = olen;
                            for (int z = 0; z < olen; z++) ORB_ELEMS[ELEM_POS++] = orb[z];
                            N_ORBS++;
                        }
                    }
                }
            }
        }
    }
    clock_gettime(CLOCK_MONOTONIC, &t1);
    double dt = (t1.tv_sec - t0.tv_sec) + 1e-9 * (t1.tv_nsec - t0.tv_nsec);
    printf("Scanned 2,031,616 subspaces in %.2fs -> %d equidistant C_15:C_4 orbits (stored %d)!\n",
           dt, total_eq, N_ORBS);
    fflush(stdout);

    // Sort orbits by length descending
    int ord_idx[MAX_ORBS];
    int pos = 0;
    for (int len = 60; len >= 1; len--)
        for (int i = 0; i < N_ORBS; i++) if (ORB_LEN[i] == len) ord_idx[pos++] = i;
    int new_start[MAX_ORBS], new_len[MAX_ORBS];
    for (int i = 0; i < N_ORBS; i++) { new_start[i] = ORB_START[ord_idx[i]]; new_len[i] = ORB_LEN[ord_idx[i]]; }
    memcpy(ORB_START, new_start, N_ORBS * sizeof(int));
    memcpy(ORB_LEN, new_len, N_ORBS * sizeof(int));

    NV = N_ORBS; NW = (NV + 63) / 64;
    ADJ = (EqB *)calloc(NV, sizeof(EqB));
    int edges = 0;
    for (int i = 0; i < NV; i++) {
        const Sub10 *ri = &ORB_ELEMS[ORB_START[i]];
        for (int j = i + 1; j < NV; j++) {
            int ok = 1, st = ORB_START[j], ln = ORB_LEN[j];
            for (int k = 0; k < ln; k++) if (!compat10(ri, &ORB_ELEMS[st + k])) { ok = 0; break; }
            if (ok) {
                ADJ[i].w[j >> 6] |= (1ULL << (j & 63));
                ADJ[j].w[i >> 6] |= (1ULL << (i & 63));
                edges++;
            }
        }
    }
    printf("C_15:C_4 orbit graph: V=%d, E=%d\n", NV, edges);
    EqB init; memset(init.w, 0, NW * sizeof(uint64_t));
    for (int i = 0; i < NV; i++) init.w[i >> 6] |= (1ULL << (i & 63));
    BEST_W = 0; BEST_LEN = 0; NODES = 0; ABORT = 0; NODE_LIM = 2000000;
    bnb_w(&init, 0, 0);
    int total = 1 + BEST_W;
    printf("EXACT MAX WEIGHT CLIQUE = %d (+ U_0 = %d)!! (ab=%d, nodes=%llu)\n",
           BEST_W, total, ABORT, (unsigned long long)NODES);
    for (int i = 0; i < BEST_LEN; i++) printf("  orb[%d] len=%d\n", i, ORB_LEN[BEST_SET[i]]);
    if (total > 76) {
        char fname[256];
        snprintf(fname, sizeof(fname), "out/p1_record_%d.json", total);
        save_p1_json(fname, &U0);
        printf("*** SAVED NEW PARTIAL WIN p1: %s (size %d) ***\n", fname, total);
    }
    return 0;
}
