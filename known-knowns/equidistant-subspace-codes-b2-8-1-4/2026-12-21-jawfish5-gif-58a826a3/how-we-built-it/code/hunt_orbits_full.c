
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

#define MAX_SUBSPACES 200787
#define MAX_EQ 6500
#define EQ_WORDS ((MAX_EQ + 63) / 64)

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
    while (HT_VAL[h] != -1) {
        if (HT_KEY[h] == key) return HT_VAL[h];
        h = (h + 1) & HT_MASK;
    }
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

typedef struct { uint8_t row[8]; } Mat8;
static Mat8 mat_id(void) { Mat8 I; for (int b=0;b<8;b++) I.row[b]=(uint8_t)(1u<<b); return I; }
static inline uint8_t apply_vec(const Mat8 *M, uint8_t v) {
    uint8_t out = 0;
    for (int b = 0; b < 8; b++) if ((v >> b) & 1) out ^= M->row[b];
    return out;
}
static Mat8 mat_mul(const Mat8 *A, const Mat8 *B) {
    Mat8 C; for (int b = 0; b < 8; b++) C.row[b] = apply_vec(B, A->row[b]); return C;
}
static int mat_eq(const Mat8 *A, const Mat8 *B) { return memcmp(A->row, B->row, 8) == 0; }
static Mat8 mat_pow(Mat8 A, int e) {
    Mat8 R = mat_id();
    while (e > 0) { if (e & 1) R = mat_mul(&R, &A); A = mat_mul(&A, &A); e >>= 1; }
    return R;
}

static int apply_subspace(const Mat8 *M, int sidx) {
    uint8_t r[4];
    for (int i = 0; i < 4; i++) r[i] = apply_vec(M, ALL[sidx].rref[i]);
    int row = 0;
    for (int col = 7; col >= 0 && row < 4; col--) {
        int piv = -1;
        for (int i = row; i < 4; i++) if ((r[i] >> col) & 1) { piv = i; break; }
        if (piv < 0) continue;
        uint8_t t = r[row]; r[row] = r[piv]; r[piv] = t;
        for (int i = 0; i < 4; i++) if (i != row && ((r[i] >> col) & 1)) r[i] ^= r[row];
        row++;
    }
    return ht_find(pack_rref(r));
}

#define MAXG 1024
static Mat8 GRP[MAXG];
static int generate_group(const Mat8 *gens, int ngens) {
    int gsz = 0;
    GRP[gsz++] = mat_id();
    for (int head = 0; head < gsz; head++) {
        for (int g = 0; g < ngens; g++) {
            Mat8 nxt = mat_mul(&GRP[head], &gens[g]);
            int seen = 0;
            for (int k = 0; k < gsz; k++) if (mat_eq(&GRP[k], &nxt)) { seen = 1; break; }
            if (!seen) { if (gsz >= MAXG) return -1; GRP[gsz++] = nxt; }
        }
    }
    return gsz;
}

typedef struct { uint64_t w[EQ_WORDS]; } EqBitset;
static EqBitset *E_ADJ;
static int E_WT[MAX_EQ];
static int E_ORB_START[MAX_EQ];
static int E_ORB_LEN[MAX_EQ];
static int ORB_ELEMS[MAX_SUBSPACES];
static uint8_t VISITED[MAX_SUBSPACES];

static int E_NV = 0, E_NW = 0;
static int BEST_W = 0, BEST_SET[256], BEST_SET_LEN = 0, CUR_SET[256];
static uint64_t W_NODES = 0, W_NODE_LIMIT = 2000000;
static int W_ABORT = 0;

static void bnb_wclique(const EqBitset *cand, int cur_w, int depth) {
    if (W_ABORT) return;
    if (++W_NODES > W_NODE_LIMIT) { W_ABORT = 1; return; }
    int rem_w = 0, n = 0;
    for (int i = 0; i < E_NW; i++) {
        uint64_t x = cand->w[i];
        while (x) {
            int b = __builtin_ctzll(x);
            rem_w += E_WT[(i << 6) + b];
            n++;
            x &= x - 1;
        }
    }
    if (n == 0) {
        if (cur_w > BEST_W) {
            BEST_W = cur_w;
            BEST_SET_LEN = depth;
            memcpy(BEST_SET, CUR_SET, depth * sizeof(int));
        }
        return;
    }
    if (cur_w + rem_w <= BEST_W) return;

    int order[MAX_EQ], ub[MAX_EQ], ord_n = 0;
    EqBitset rem = *cand;
    int col_sum = 0;
    while (ord_n < n) {
        EqBitset avail = rem;
        int max_w_in_col = 0;
        int col_start = ord_n;
        for (int i = 0; i < E_NW; i++) {
            while (avail.w[i]) {
                int b = __builtin_ctzll(avail.w[i]);
                int v = (i << 6) + b;
                if (E_WT[v] > max_w_in_col) max_w_in_col = E_WT[v];
                order[ord_n++] = v;
                rem.w[i] &= ~(1ULL << b);
                for (int j = i; j < E_NW; j++) avail.w[j] &= ~E_ADJ[v].w[j];
                avail.w[i] &= ~(1ULL << b);
            }
        }
        col_sum += max_w_in_col;
        for (int k = col_start; k < ord_n; k++) ub[k] = col_sum;
    }

    EqBitset p = *cand;
    for (int idx = ord_n - 1; idx >= 0; idx--) {
        if (cur_w + ub[idx] <= BEST_W) return;
        int v = order[idx];
        CUR_SET[depth] = v;
        int nw = cur_w + E_WT[v];
        EqBitset next_p;
        int any = 0;
        for (int j = 0; j < E_NW; j++) {
            next_p.w[j] = p.w[j] & E_ADJ[v].w[j];
            if (next_p.w[j]) any = 1;
        }
        if (any) {
            bnb_wclique(&next_p, nw, depth + 1);
            if (W_ABORT) return;
        } else if (nw > BEST_W) {
            BEST_W = nw;
            BEST_SET_LEN = depth + 1;
            memcpy(BEST_SET, CUR_SET, (depth + 1) * sizeof(int));
        }
        p.w[v >> 6] &= ~(1ULL << (v & 63));
    }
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

// Unrestricted exact extension of a code S[0..ns-1] over ALL 200,787 subspaces
static int extend_unrestricted(const int *S, int ns, int *out) {
    int cands[4096], nc = 0;
    for (int i = 0; i < N_ALL; i++) {
        int ok = 1;
        for (int j = 0; j < ns; j++) if (!compat(&ALL[i], &ALL[S[j]])) { ok = 0; break; }
        if (ok && nc < 4096) cands[nc++] = i;
    }
    memcpy(out, S, ns * sizeof(int));
    if (nc == 0) return ns;
    // Reuse E_ADJ with unit weights!
    E_NV = nc; E_NW = (nc + 63) / 64;
    for (int i = 0; i < nc; i++) { E_WT[i] = 1; memset(E_ADJ[i].w, 0, E_NW * sizeof(uint64_t)); }
    for (int i = 0; i < nc; i++)
        for (int j = i + 1; j < nc; j++)
            if (compat(&ALL[cands[i]], &ALL[cands[j]])) {
                E_ADJ[i].w[j >> 6] |= (1ULL << (j & 63));
                E_ADJ[j].w[i >> 6] |= (1ULL << (i & 63));
            }
    EqBitset init; memset(init.w, 0, E_NW * sizeof(uint64_t));
    for (int i = 0; i < nc; i++) init.w[i >> 6] |= (1ULL << (i & 63));
    BEST_W = 0; BEST_SET_LEN = 0; W_NODES = 0; W_ABORT = 0; W_NODE_LIMIT = 1000000;
    bnb_wclique(&init, 0, 0);
    for (int i = 0; i < BEST_SET_LEN; i++) out[ns + i] = cands[BEST_SET[i]];
    printf("   -> Unrestricted extension: cands=%d, +%d -> total=%d (ab=%d)\n", nc, BEST_SET_LEN, ns + BEST_SET_LEN, W_ABORT);
    return ns + BEST_SET_LEN;
}

static int GLOBAL_BEST = 0;

static void test_group(const char *name, const Mat8 *gens, int ngens) {
    int gsz = generate_group(gens, ngens);
    if (gsz <= 1) { printf("[%s] failed\n", name); return; }

    memset(VISITED, 0, N_ALL);
    int elem_pos = 0, n_orb = 0, n_eq = 0;
    static int eq_starts[32768], eq_lens[32768];
    int q[MAXG];
    for (int s = 0; s < N_ALL; s++) {
        if (VISITED[s]) continue;
        int qh = 0, qt = 0;
        VISITED[s] = 1; q[qt++] = s;
        while (qh < qt) {
            int u = q[qh++];
            for (int g = 0; g < ngens; g++) {
                int v = apply_subspace(&gens[g], u);
                if (!VISITED[v]) { VISITED[v] = 1; q[qt++] = v; }
            }
        }
        n_orb++;
        int is_eq = 1;
        for (int i = 1; i < qt; i++) if (!compat(&ALL[q[0]], &ALL[q[i]])) { is_eq = 0; break; }
        if (is_eq && n_eq < 32768) {
            eq_starts[n_eq] = elem_pos; eq_lens[n_eq] = qt;
            for (int i = 0; i < qt; i++) ORB_ELEMS[elem_pos++] = q[i];
            n_eq++;
        }
    }

    static int idx_ord[32768];
    int pos = 0;
    for (int w = gsz; w >= 1; w--)
        for (int i = 0; i < n_eq; i++) if (eq_lens[i] == w) idx_ord[pos++] = i;

    int nv = n_eq, truncated = 0;
    if (nv > MAX_EQ) { nv = MAX_EQ; truncated = 1; }
    E_NV = nv; E_NW = (nv + 63) / 64;
    for (int i = 0; i < nv; i++) {
        int oi = idx_ord[i];
        E_WT[i] = eq_lens[oi]; E_ORB_START[i] = eq_starts[oi]; E_ORB_LEN[i] = eq_lens[oi];
        memset(E_ADJ[i].w, 0, E_NW * sizeof(uint64_t));
    }
    int edges = 0;
    for (int i = 0; i < nv; i++) {
        const Subspace *rep_i = &ALL[ORB_ELEMS[E_ORB_START[i]]];
        for (int j = i + 1; j < nv; j++) {
            int ok = 1, st = E_ORB_START[j], ln = E_ORB_LEN[j];
            for (int k = 0; k < ln; k++) if (!compat(rep_i, &ALL[ORB_ELEMS[st + k]])) { ok = 0; break; }
            if (ok) {
                E_ADJ[i].w[j >> 6] |= (1ULL << (j & 63));
                E_ADJ[j].w[i >> 6] |= (1ULL << (i & 63));
                edges++;
            }
        }
    }
    EqBitset init; memset(init.w, 0, E_NW * sizeof(uint64_t));
    for (int i = 0; i < nv; i++) init.w[i >> 6] |= (1ULL << (i & 63));
    BEST_W = 0; BEST_SET_LEN = 0; W_NODES = 0; W_ABORT = 0; W_NODE_LIMIT = 2000000;
    bnb_wclique(&init, 0, 0);

    printf("[%-28s] |G|=%3d eq=%5d%s E=%7d -> bestW=%2d (ab=%d, nodes=%llu)\n",
           name, gsz, n_eq, truncated ? "+" : " ", edges, BEST_W, W_ABORT, (unsigned long long)W_NODES);
    fflush(stdout);

    if (BEST_W >= 32) {
        int code[256], csz = 0, ext[256];
        for (int i = 0; i < BEST_SET_LEN; i++) {
            int v = BEST_SET[i];
            for (int k = 0; k < E_ORB_LEN[v]; k++) code[csz++] = ORB_ELEMS[E_ORB_START[v] + k];
        }
        int tot = extend_unrestricted(code, csz, ext);
        if (tot > GLOBAL_BEST) {
            GLOBAL_BEST = tot;
            char fname[256];
            snprintf(fname, sizeof(fname), "out/best_record_%d.json", tot);
            save_code_json(fname, ext, tot);
            printf("   *** SAVED NEW GLOBAL BEST: %s (size %d) ***\n", fname, tot);
            fflush(stdout);
        }
    }
}

static void place_companion(Mat8 *M, int off, int d, uint32_t poly_low) {
    for (int i = 0; i < d - 1; i++) M->row[off + i] = (uint8_t)(1u << (off + i + 1));
    uint8_t last = 0;
    for (int j = 0; j < d; j++) if ((poly_low >> j) & 1) last |= (uint8_t)(1u << (off + j));
    M->row[off + d - 1] = last;
}
static Mat8 block_mat(const int *dims, const uint32_t *polys, int nb) {
    Mat8 M = mat_id(); int off = 0;
    for (int i = 0; i < nb; i++) { place_companion(&M, off, dims[i], polys[i]); off += dims[i]; }
    return M;
}

int main(void) {
    init_gr84();
    E_ADJ = (EqBitset *)calloc(MAX_EQ, sizeof(EqBitset));

    // 1. Full untruncated Block(3, 3d, 1, 1) C_7 (dual) — 5307 eq orbits!
    {
        int d[4] = {3, 3, 1, 1}; uint32_t pd[4] = {0x3, 0x5, 1, 1};
        Mat8 G7d = block_mat(d, pd, 4);
        test_group("Block(3,3d,1,1) C_7 FULL", &G7d, 1);

        // Also C_7 x C_2 (flipping the 2 fixed coords)
        Mat8 Sw2 = mat_id();
        Sw2.row[6] = (1u << 7); Sw2.row[7] = (1u << 6);
        Mat8 g14a[2] = {G7d, Sw2};
        test_group("Block(3,3d,1,1) C_7 x C_2", g14a, 2);

        // Also C_7 x C_2 (transvection on the 2 fixed coords)
        Mat8 Tr2 = mat_id();
        Tr2.row[6] = (1u << 6) | (1u << 7);
        Mat8 g14b[2] = {G7d, Tr2};
        test_group("Block(3,3d,1,1) C_7 x C_2(tr)", g14b, 2);

        // Also D_7: swap the two dual 3-blocks via reversal (which conjugates x^3+x+1 to x^3+x^2+1!)
        // Wait: let's check what swaps block 0 (x^3+x+1) and block 1 (x^3+x^2+1) inverting G7d:
        // If S * G7d * S = G7d^{-1}, we can find S by conjugating!
        // In block 0: e0->e1->e2->e0+e1; inverse: e1->e0, e2->e1, e0->e2+e0.
        // In block 1: f0->f1->f2->f0+f2.
        // Map e0->f2, e1->f1, e2->f0? Let's check: S*G7d*S on e2=f0: f0->f1->e1 (yes! e2->e1!).
        // On e1=f1: f1->f2->e0 (yes! e1->e0!). On e0=f2: f2->f0+f2->e2+e0 (YES!!).
        Mat8 S_d7 = mat_id();
        S_d7.row[0] = (1u << 5); S_d7.row[1] = (1u << 4); S_d7.row[2] = (1u << 3);
        S_d7.row[3] = (1u << 2); S_d7.row[4] = (1u << 1); S_d7.row[5] = (1u << 0);
        Mat8 g_d7[2] = {G7d, S_d7};
        test_group("Block(3,3d,1,1) D_7", g_d7, 2);

        // Also D_7 with swap on the 2-block
        Mat8 S_d7b = S_d7;
        S_d7b.row[6] = (1u << 7); S_d7b.row[7] = (1u << 6);
        Mat8 g_d7b[2] = {G7d, S_d7b};
        test_group("Block(3,3d,1,1) D_7+sw2", g_d7b, 2);

        // Also C_7 : C_3 (Frobenius on both 3-blocks!)
        // On block 0 (a^3 = a+1): a^0=1->1, a^1->a^2, a^2->a^4=a^2+a.
        // On block 1 (b^3 = b^2+1): b^0=1->1, b^1->b^2, b^2->b^4=b^2+b+1.
        Mat8 F3 = mat_id();
        F3.row[0] = (1u<<0); F3.row[1] = (1u<<2); F3.row[2] = (1u<<2)|(1u<<1);
        F3.row[3] = (1u<<3); F3.row[4] = (1u<<5); F3.row[5] = (1u<<5)|(1u<<4)|(1u<<3);
        Mat8 g_f21[2] = {G7d, F3};
        test_group("Block(3,3d,1,1) C_7:C_3", g_f21, 2);

        // Also C_7:C_3 with C_3 acting on the 2-block too!
        Mat8 F3b = F3;
        F3b.row[6] = (1u<<7); F3b.row[7] = (1u<<6)|(1u<<7);
        Mat8 g_f21b[2] = {G7d, F3b};
        test_group("Block(3,3d,2) C_7:C_3(all)", g_f21b, 2);
    }

    // 2. Full untruncated Block(3, 3, 1, 1) C_7 (same) — 6291 eq orbits!
    {
        int d[4] = {3, 3, 1, 1}; uint32_t ps[4] = {0x3, 0x3, 1, 1};
        Mat8 G7s = block_mat(d, ps, 4);
        test_group("Block(3,3,1,1) C_7 FULL", &G7s, 1);
    }

    // 3. Block(3, 1^5) C_7 (single 3-block!)
    {
        int d[6] = {3, 1, 1, 1, 1, 1}; uint32_t p[6] = {0x3, 1, 1, 1, 1, 1};
        Mat8 G7_1 = block_mat(d, p, 6);
        test_group("Block(3,1^5) C_7", &G7_1, 1);
    }

    // 4. Full untruncated Block(6, 1, 1) C_9 — 2817 eq orbits!
    {
        int d[3] = {6, 1, 1}; uint32_t p[3] = {0x9, 1, 1};
        Mat8 C9 = block_mat(d, p, 3);
        test_group("Block(6,1,1) C_9 FULL", &C9, 1);
    }

    // 5. Block(4, 3, 1) C_15, C_7, C_5, C_3? Let's test Block(4, 1^4) C_5 and Block(3, 3d, 2) C_14
    {
        int d[3] = {3, 3, 2}; uint32_t pd[3] = {0x3, 0x5, 1};
        Mat8 G7d = block_mat(d, pd, 3);
        // C_7 with Jordan(2) on the 2-block -> C_14!
        Mat8 G14 = G7d;
        G14.row[6] = (1u<<6)|(1u<<7); G14.row[7] = (1u<<7);
        test_group("Block(3,3d,J2) C_14", &G14, 1);
    }

    printf("\nOverall GLOBAL_BEST = %d\n", GLOBAL_BEST);
    return 0;
}
