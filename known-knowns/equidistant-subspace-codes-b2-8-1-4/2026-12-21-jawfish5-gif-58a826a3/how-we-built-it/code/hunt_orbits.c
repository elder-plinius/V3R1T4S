
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

#define MAX_SUBSPACES 200787
#define MAX_EQ_ORBITS 16384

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
    HT_KEY[h] = key;
    HT_VAL[h] = val;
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

static Mat8 mat_id(void) {
    Mat8 I;
    for (int b = 0; b < 8; b++) I.row[b] = (uint8_t)(1u << b);
    return I;
}

static inline uint8_t apply_vec(const Mat8 *M, uint8_t v) {
    uint8_t out = 0;
    for (int b = 0; b < 8; b++) if ((v >> b) & 1) out ^= M->row[b];
    return out;
}

static Mat8 mat_mul(const Mat8 *A, const Mat8 *B) {
    Mat8 C;
    for (int b = 0; b < 8; b++) C.row[b] = apply_vec(B, A->row[b]);
    return C;
}

static int mat_eq(const Mat8 *A, const Mat8 *B) {
    return memcmp(A->row, B->row, 8) == 0;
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
static int G_SZ = 0;

static int generate_group(const Mat8 *gens, int ngens) {
    G_SZ = 0;
    GRP[G_SZ++] = mat_id();
    for (int head = 0; head < G_SZ; head++) {
        for (int g = 0; g < ngens; g++) {
            Mat8 nxt = mat_mul(&GRP[head], &gens[g]);
            int seen = 0;
            for (int k = 0; k < G_SZ; k++) if (mat_eq(&GRP[k], &nxt)) { seen = 1; break; }
            if (!seen) {
                if (G_SZ >= MAXG) return -1;
                GRP[G_SZ++] = nxt;
            }
        }
    }
    return G_SZ;
}

#define MAX_EQ 2048
#define EQ_WORDS (MAX_EQ / 64)
typedef struct { uint64_t w[EQ_WORDS]; } EqBitset;

static EqBitset E_ADJ[MAX_EQ];
static int E_WT[MAX_EQ];
static int E_ORB_START[MAX_EQ];
static int E_ORB_LEN[MAX_EQ];
static int ORB_ELEMS[MAX_SUBSPACES];
static uint8_t VISITED[MAX_SUBSPACES];

static int E_NV = 0, E_NW = 0;
static int BEST_W = 0;
static int BEST_SET[256], BEST_SET_LEN = 0;
static int CUR_SET[256];
static uint64_t W_NODES = 0, W_NODE_LIMIT = 400000;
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

static int GLOBAL_BEST = 0;

static void test_group(const char *name, const Mat8 *gens, int ngens) {
    int gsz = generate_group(gens, ngens);
    if (gsz <= 1) { printf("[%s] group generation failed or trivial\n", name); return; }

    memset(VISITED, 0, N_ALL);
    int elem_pos = 0;
    int n_orb = 0;
    static int eq_starts[MAX_EQ_ORBITS], eq_lens[MAX_EQ_ORBITS];
    int n_eq = 0;

    int q[MAXG];
    for (int s = 0; s < N_ALL; s++) {
        if (VISITED[s]) continue;
        int qh = 0, qt = 0;
        VISITED[s] = 1;
        q[qt++] = s;
        while (qh < qt) {
            int u = q[qh++];
            for (int g = 0; g < ngens; g++) {
                int v = apply_subspace(&gens[g], u);
                if (!VISITED[v]) {
                    VISITED[v] = 1;
                    q[qt++] = v;
                }
            }
        }
        n_orb++;
        int is_eq = 1;
        for (int i = 1; i < qt; i++) {
            if (!compat(&ALL[q[0]], &ALL[q[i]])) { is_eq = 0; break; }
        }
        if (is_eq && n_eq < MAX_EQ_ORBITS) {
            eq_starts[n_eq] = elem_pos;
            eq_lens[n_eq] = qt;
            for (int i = 0; i < qt; i++) ORB_ELEMS[elem_pos++] = q[i];
            n_eq++;
        }
    }

    static int idx_ord[MAX_EQ_ORBITS];
    for (int i = 0; i < n_eq; i++) idx_ord[i] = i;
    // Simple partial sort / bucket by weight descending
    int pos = 0;
    for (int w = gsz; w >= 1; w--) {
        for (int i = 0; i < n_eq; i++) {
            if (eq_lens[i] == w) idx_ord[pos++] = i;
        }
    }

    int nv = n_eq;
    int truncated = 0;
    if (nv > MAX_EQ) { nv = MAX_EQ; truncated = 1; }
    E_NV = nv;
    E_NW = (nv + 63) / 64;
    for (int i = 0; i < nv; i++) {
        int oi = idx_ord[i];
        E_WT[i] = eq_lens[oi];
        E_ORB_START[i] = eq_starts[oi];
        E_ORB_LEN[i] = eq_lens[oi];
        memset(E_ADJ[i].w, 0, E_NW * sizeof(uint64_t));
    }
    int max_orb_sz = (nv > 0) ? E_WT[0] : 0;

    int edges = 0;
    for (int i = 0; i < nv; i++) {
        const Subspace *rep_i = &ALL[ORB_ELEMS[E_ORB_START[i]]];
        for (int j = i + 1; j < nv; j++) {
            int ok = 1;
            int st = E_ORB_START[j], ln = E_ORB_LEN[j];
            for (int k = 0; k < ln; k++) {
                if (!compat(rep_i, &ALL[ORB_ELEMS[st + k]])) { ok = 0; break; }
            }
            if (ok) {
                E_ADJ[i].w[j >> 6] |= (1ULL << (j & 63));
                E_ADJ[j].w[i >> 6] |= (1ULL << (i & 63));
                edges++;
            }
        }
    }

    EqBitset init;
    memset(init.w, 0, E_NW * sizeof(uint64_t));
    for (int i = 0; i < nv; i++) init.w[i >> 6] |= (1ULL << (i & 63));
    BEST_W = 0; BEST_SET_LEN = 0; W_NODES = 0; W_ABORT = 0; W_NODE_LIMIT = 400000;
    bnb_wclique(&init, 0, 0);

    printf("[%-26s] |G|=%3d orbs=%5d eq=%5d%s maxO=%2d E=%7d -> bestW=%2d (ab=%d, nodes=%llu)\n",
           name, gsz, n_orb, n_eq, truncated ? "+" : " ", max_orb_sz, edges, BEST_W, W_ABORT, (unsigned long long)W_NODES);
    fflush(stdout);

    if (BEST_W > GLOBAL_BEST) {
        GLOBAL_BEST = BEST_W;
        int code[256], csz = 0;
        for (int i = 0; i < BEST_SET_LEN; i++) {
            int v = BEST_SET[i];
            for (int k = 0; k < E_ORB_LEN[v]; k++) code[csz++] = ORB_ELEMS[E_ORB_START[v] + k];
        }
        char fname[256];
        snprintf(fname, sizeof(fname), "out/orbit_best_%d.json", csz);
        save_code_json(fname, code, csz);
    }
}

// Companion matrix for polynomial p(x) = x^d + c_{d-1}x^{d-1} + ... + c_0 placed at bit offset off
static void place_companion(Mat8 *M, int off, int d, uint32_t poly_low) {
    for (int i = 0; i < d - 1; i++) M->row[off + i] = (uint8_t)(1u << (off + i + 1));
    uint8_t last = 0;
    for (int j = 0; j < d; j++) if ((poly_low >> j) & 1) last |= (uint8_t)(1u << (off + j));
    M->row[off + d - 1] = last;
}

static Mat8 block_mat(const int *dims, const uint32_t *polys, int nb) {
    Mat8 M = mat_id();
    int off = 0;
    for (int i = 0; i < nb; i++) {
        place_companion(&M, off, dims[i], polys[i]);
        off += dims[i];
    }
    return M;
}

static Mat8 mat_pow(Mat8 A, int e) {
    Mat8 R = mat_id();
    while (e > 0) {
        if (e & 1) R = mat_mul(&R, &A);
        A = mat_mul(&A, &A);
        e >>= 1;
    }
    return R;
}

int main(void) {
    init_gr84();
    printf("Gr_2(8,4) initialized (%d subspaces).\n", N_ALL);

    int d8[1] = {8}; uint32_t p255[1] = {0x1D};
    Mat8 S255 = block_mat(d8, p255, 1);
    Mat8 g;
    g = mat_pow(S255, 3);  test_group("Singer C_85", &g, 1);
    g = mat_pow(S255, 5);  test_group("Singer C_51", &g, 1);
    g = mat_pow(S255, 15); test_group("Singer C_17", &g, 1);
    g = mat_pow(S255, 17); test_group("Singer C_15", &g, 1);
    g = mat_pow(S255, 51); test_group("Singer C_5", &g, 1);

    Mat8 Frob8;
    for (int i = 0; i < 8; i++) {
        Mat8 P = mat_pow(S255, 2 * i);
        Frob8.row[i] = apply_vec(&P, 1);
    }
    {
        Mat8 gens[2] = { mat_pow(S255, 15), mat_pow(Frob8, 2) };
        test_group("C_17 : C_4 (ord 68)", gens, 2);
    }
    {
        Mat8 gens[2] = { mat_pow(S255, 15), mat_pow(Frob8, 4) };
        test_group("D_17 (ord 34)", gens, 2);
    }
    {
        Mat8 gens[2] = { mat_pow(S255, 17), mat_pow(Frob8, 2) };
        test_group("C_15 : C_4 (ord 60)", gens, 2);
    }
    {
        Mat8 gens[2] = { mat_pow(S255, 51), mat_pow(Frob8, 2) };
        test_group("C_5 : C_4 (ord 20)", gens, 2);
    }
    {
        Mat8 gens[2] = { mat_pow(S255, 51), mat_pow(Frob8, 4) };
        test_group("D_5 (ord 10)", gens, 2);
    }
    test_group("Frob8 C_8", &Frob8, 1);

    {
        int d[2] = {4, 4}; uint32_t p1[2] = {0x3, 0x3};
        Mat8 A = block_mat(d, p1, 2);
        test_group("Block(4,4) diag C_15", &A, 1);
        g = mat_pow(A, 3); test_group("Block(4,4) diag C_5", &g, 1);
        uint32_t p2[2] = {0x3, 0x9};
        Mat8 B = block_mat(d, p2, 2);
        test_group("Block(4,4) dual C_15", &B, 1);
        g = mat_pow(B, 3); test_group("Block(4,4) dual C_5", &g, 1);

        int d_41[5] = {4,1,1,1,1}; uint32_t p_41[5] = {0x3,1,1,1,1};
        Mat8 C1 = block_mat(d_41, p_41, 5);
        test_group("Block(4,1^4) C_15", &C1, 1);

        int d_422[3] = {4,2,2}; uint32_t p_422[3] = {0xF, 0x3, 0x3};
        Mat8 C2 = block_mat(d_422, p_422, 3);
        test_group("Block(4,2,2) C_15", &C2, 1);

        int d_44a[5] = {4,1,1,1,1}; uint32_t p_44a[5] = {0xF,1,1,1,1};
        Mat8 X1 = block_mat(d_44a, p_44a, 5);
        int d_44b[5] = {1,1,1,1,4}; uint32_t p_44b[5] = {1,1,1,1,0xF};
        Mat8 X2 = block_mat(d_44b, p_44b, 5);
        Mat8 gens25[2] = {X1, X2};
        test_group("C_5 x C_5 (ord 25)", gens25, 2);
        Mat8 X2_sq = mat_mul(&X2, &X2);
        Mat8 M12 = mat_mul(&X1, &X2_sq);
        test_group("Block(4,4) (g, g^2) C_5", &M12, 1);
    }

    {
        int d[3] = {3, 3, 2}; uint32_t p[3] = {0x3, 0x3, 0x3};
        Mat8 A = block_mat(d, p, 3);
        test_group("Block(3,3,2) C_21", &A, 1);
        g = mat_pow(A, 3); test_group("Block(3,3,2) C_7 (same)", &g, 1);
        uint32_t pd[3] = {0x3, 0x5, 0x3};
        Mat8 B = block_mat(d, pd, 3);
        test_group("Block(3,3d,2) C_21", &B, 1);
        g = mat_pow(B, 3); test_group("Block(3,3d,2) C_7 (dual)", &g, 1);

        int d53[2] = {5, 3}; uint32_t p53[2] = {0x5, 0x3};
        Mat8 C31 = mat_pow(block_mat(d53, p53, 2), 7);
        test_group("Block(5,3) C_31", &C31, 1);

        int d62[2] = {6, 2}; uint32_t p62[2] = {0x3, 0x3};
        Mat8 C63 = block_mat(d62, p62, 2);
        test_group("Block(6,2) C_63", &C63, 1);
        g = mat_pow(C63, 3); test_group("Block(6,2) C_21", &g, 1);
        g = mat_pow(C63, 7); test_group("Block(6,2) C_9", &g, 1);

        int d71[2] = {7, 1}; uint32_t p71[2] = {0x3, 0x1};
        Mat8 C127 = block_mat(d71, p71, 2);
        test_group("Block(7,1) C_127", &C127, 1);
    }

    {
        int d611[3] = {6, 1, 1}; uint32_t p69[3] = {0x9, 1, 1};
        Mat8 C9 = block_mat(d611, p69, 3);
        test_group("Block(6,1,1) C_9", &C9, 1);

        int d2[4] = {2,2,2,2}; uint32_t p2a[4] = {0x3,0x3,0x3,0x3};
        Mat8 T1 = block_mat(d2, p2a, 4);
        int d2b[6] = {2,2,1,1,1,1}; uint32_t p2b[6] = {0x3,0x3,1,1,1,1};
        Mat8 T2 = block_mat(d2b, p2b, 6);
        Mat8 gens9[2] = {T1, T2};
        test_group("C_3 x C_3 (2,2,2,2)", gens9, 2);
    }

    {
        Mat8 J8;
        for (int i = 0; i < 7; i++) J8.row[i] = (uint8_t)((1u << i) | (1u << (i + 1)));
        J8.row[7] = (uint8_t)(1u << 7);
        test_group("Jordan(8) C_8", &J8, 1);
        g = mat_pow(J8, 2); test_group("Jordan(8)^2 C_4", &g, 1);

        Mat8 J44 = mat_id();
        for (int i = 0; i < 3; i++) J44.row[i] |= (uint8_t)(1u << (i + 1));
        for (int i = 4; i < 7; i++) J44.row[i] |= (uint8_t)(1u << (i + 1));
        test_group("Jordan(4,4) C_4", &J44, 1);
    }

    printf("\nGlobal best from orbit search: %d\n", GLOBAL_BEST);
    return 0;
}
