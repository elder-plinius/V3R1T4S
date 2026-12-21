
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

#define MAX_SUBSPACES 200787
#define MAX_EQ 8192
#define EQ_WORDS ((MAX_EQ + 63) / 64)

typedef struct { uint64_t m[4]; uint8_t rref[4]; } Subspace;
static Subspace *ALL;
static int N_ALL = 0;

#define HT_SIZE (1 << 20)
#define HT_MASK (HT_SIZE - 1)
static uint32_t HT_KEY[HT_SIZE];
static int HT_VAL[HT_SIZE];

static inline uint32_t pack_rref(const uint8_t r[4]) {
    return ((uint32_t)r[0]<<24)|((uint32_t)r[1]<<16)|((uint32_t)r[2]<<8)|(uint32_t)r[3];
}
static inline uint32_t hash32(uint32_t x) {
    x ^= x >> 16; x *= 0x7feb352dU; x ^= x >> 15; x *= 0x846ca68bU; x ^= x >> 16; return x;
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
    m[0]=m[1]=m[2]=m[3]=0; uint8_t v[16]; v[0]=0;
    for (int i=0;i<4;i++) {
        int step = 1<<i;
        for (int j=0;j<step;j++) { uint8_t x = v[j]^r[i]; v[step+j]=x; m[x>>6]|=(1ULL<<(x&63)); }
    }
    m[0] &= ~1ULL;
}
static inline int compat(const Subspace *a, const Subspace *b) {
    int c = __builtin_popcountll(a->m[0]&b->m[0]) + __builtin_popcountll(a->m[1]&b->m[1])
          + __builtin_popcountll(a->m[2]&b->m[2]) + __builtin_popcountll(a->m[3]&b->m[3]);
    return c == 1;
}

static void init_gr84(void) {
    memset(HT_VAL, -1, sizeof(HT_VAL));
    ALL = (Subspace *)malloc((size_t)MAX_SUBSPACES * sizeof(Subspace));
    N_ALL = 0;
    for (int p0=7;p0>=3;p0--) for (int p1=p0-1;p1>=2;p1--) for (int p2=p1-1;p2>=1;p2--) for (int p3=p2-1;p3>=0;p3--) {
        int fc[4][4], nf[4]={0,0,0,0}, piv[4]={p0,p1,p2,p3};
        for (int r=0;r<4;r++) for (int c=piv[r]-1;c>=0;c--)
            if (c!=p0 && c!=p1 && c!=p2 && c!=p3) fc[r][nf[r]++] = c;
        for (int a0=0;a0<(1<<nf[0]);a0++) {
            uint8_t r0=(1u<<p0); for (int b=0;b<nf[0];b++) if((a0>>b)&1) r0|=(1u<<fc[0][b]);
            for (int a1=0;a1<(1<<nf[1]);a1++) {
                uint8_t r1=(1u<<p1); for (int b=0;b<nf[1];b++) if((a1>>b)&1) r1|=(1u<<fc[1][b]);
                for (int a2=0;a2<(1<<nf[2]);a2++) {
                    uint8_t r2=(1u<<p2); for (int b=0;b<nf[2];b++) if((a2>>b)&1) r2|=(1u<<fc[2][b]);
                    for (int a3=0;a3<(1<<nf[3]);a3++) {
                        uint8_t r3=(1u<<p3); for (int b=0;b<nf[3];b++) if((a3>>b)&1) r3|=(1u<<fc[3][b]);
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
    uint8_t o=0; for (int b=0;b<8;b++) if((v>>b)&1) o^=M->row[b]; return o;
}
static Mat8 mat_mul(const Mat8 *A, const Mat8 *B) {
    Mat8 C; for (int b=0;b<8;b++) C.row[b] = apply_vec(B, A->row[b]); return C;
}
static int mat_eq(const Mat8 *A, const Mat8 *B) { return memcmp(A->row, B->row, 8) == 0; }
static Mat8 mat_pow(Mat8 A, int e) {
    Mat8 R = mat_id(); while (e>0) { if (e&1) R=mat_mul(&R,&A); A=mat_mul(&A,&A); e>>=1; } return R;
}

static int apply_subspace(const Mat8 *M, int sidx) {
    uint8_t r[4];
    for (int i=0;i<4;i++) r[i] = apply_vec(M, ALL[sidx].rref[i]);
    int row = 0;
    for (int col=7;col>=0 && row<4;col--) {
        int piv = -1; for (int i=row;i<4;i++) if ((r[i]>>col)&1) { piv=i; break; }
        if (piv < 0) continue;
        uint8_t t=r[row]; r[row]=r[piv]; r[piv]=t;
        for (int i=0;i<4;i++) if (i!=row && ((r[i]>>col)&1)) r[i]^=r[row];
        row++;
    }
    return ht_find(pack_rref(r));
}

#define MAXG 1024
static Mat8 GRP[MAXG];
static int generate_group(const Mat8 *gens, int ngens) {
    int gsz = 0; GRP[gsz++] = mat_id();
    for (int head=0;head<gsz;head++) {
        for (int g=0;g<ngens;g++) {
            Mat8 nxt = mat_mul(&GRP[head], &gens[g]);
            int seen = 0; for (int k=0;k<gsz;k++) if (mat_eq(&GRP[k], &nxt)) { seen=1; break; }
            if (!seen) { if (gsz>=MAXG) return -1; GRP[gsz++]=nxt; }
        }
    }
    return gsz;
}

typedef struct { uint64_t w[EQ_WORDS]; } EqBitset;
static EqBitset *E_ADJ;
static int E_WT[MAX_EQ], E_ORB_START[MAX_EQ], E_ORB_LEN[MAX_EQ];
static int ORB_ELEMS[MAX_SUBSPACES];
static uint8_t VISITED[MAX_SUBSPACES];
static int E_NV, E_NW, BEST_W, BEST_SET[256], BEST_SET_LEN, CUR_SET[256];
static uint64_t W_NODES, W_NODE_LIMIT = 1500000;
static int W_ABORT;

static void bnb_wclique(const EqBitset *cand, int cur_w, int depth) {
    if (W_ABORT) return;
    if (++W_NODES > W_NODE_LIMIT) { W_ABORT = 1; return; }
    int rem_w = 0, n = 0;
    for (int i=0;i<E_NW;i++) { uint64_t x=cand->w[i]; while (x) { int b=__builtin_ctzll(x); rem_w+=E_WT[(i<<6)+b]; n++; x&=x-1; } }
    if (n == 0) { if (cur_w > BEST_W) { BEST_W = cur_w; BEST_SET_LEN = depth; memcpy(BEST_SET, CUR_SET, depth*sizeof(int)); } return; }
    if (cur_w + rem_w <= BEST_W) return;
    int order[MAX_EQ], ub[MAX_EQ], ord_n = 0, col_sum = 0;
    EqBitset rem = *cand;
    while (ord_n < n) {
        EqBitset avail = rem; int mw = 0, cs = ord_n;
        for (int i=0;i<E_NW;i++) while (avail.w[i]) {
            int b = __builtin_ctzll(avail.w[i]); int v = (i<<6)+b;
            if (E_WT[v] > mw) mw = E_WT[v];
            order[ord_n++] = v;
            rem.w[i] &= ~(1ULL<<b);
            for (int j=i;j<E_NW;j++) avail.w[j] &= ~E_ADJ[v].w[j];
            avail.w[i] &= ~(1ULL<<b);
        }
        col_sum += mw;
        for (int k=cs;k<ord_n;k++) ub[k] = col_sum;
    }
    EqBitset p = *cand;
    for (int idx = ord_n - 1; idx >= 0; idx--) {
        if (cur_w + ub[idx] <= BEST_W) return;
        int v = order[idx]; CUR_SET[depth] = v; int nw = cur_w + E_WT[v];
        EqBitset np; int any = 0;
        for (int j=0;j<E_NW;j++) { np.w[j] = p.w[j] & E_ADJ[v].w[j]; if (np.w[j]) any = 1; }
        if (any) { bnb_wclique(&np, nw, depth+1); if (W_ABORT) return; }
        else if (nw > BEST_W) { BEST_W = nw; BEST_SET_LEN = depth+1; memcpy(BEST_SET, CUR_SET, (depth+1)*sizeof(int)); }
        p.w[v>>6] &= ~(1ULL<<(v&63));
    }
}

static void save_code_json(const char *path, const int *code, int sz) {
    FILE *f = fopen(path, "w");
    fprintf(f, "{\"n\":8,\"k\":4,\"t\":1,\"size\":%d,\"codewords\":[\n", sz);
    for (int i=0;i<sz;i++) {
        Subspace *s = &ALL[code[i]]; fprintf(f, "[");
        for (int r=0;r<4;r++) {
            fprintf(f, "[");
            for (int c=7;c>=0;c--) fprintf(f, "%d%s", (s->rref[r]>>c)&1, c?",":"");
            fprintf(f, "]%s", r<3?",":"");
        }
        fprintf(f, "]%s\n", i+1<sz?",":"");
    }
    fprintf(f, "]}\n"); fclose(f);
}

static int GLOBAL_BEST = 57;

static void test_group(const char *name, const Mat8 *gens, int ngens) {
    int gsz = generate_group(gens, ngens);
    if (gsz <= 1) { printf("[%s] failed\n", name); return; }
    memset(VISITED, 0, N_ALL);
    int elem_pos = 0, n_eq = 0;
    static int eq_starts[32768], eq_lens[32768];
    int q[MAXG];
    for (int s=0;s<N_ALL;s++) {
        if (VISITED[s]) continue;
        int qh=0, qt=0; VISITED[s]=1; q[qt++]=s;
        while (qh<qt) {
            int u = q[qh++];
            for (int g=0;g<ngens;g++) { int v=apply_subspace(&gens[g],u); if (!VISITED[v]) { VISITED[v]=1; q[qt++]=v; } }
        }
        int is_eq = 1;
        for (int i=1;i<qt;i++) if (!compat(&ALL[q[0]], &ALL[q[i]])) { is_eq=0; break; }
        if (is_eq && n_eq < 32768) {
            eq_starts[n_eq]=elem_pos; eq_lens[n_eq]=qt;
            for (int i=0;i<qt;i++) ORB_ELEMS[elem_pos++]=q[i];
            n_eq++;
        }
    }
    static int idx_ord[32768]; int pos = 0;
    for (int w=gsz;w>=1;w--) for (int i=0;i<n_eq;i++) if (eq_lens[i]==w) idx_ord[pos++]=i;
    int nv = n_eq, trunc = 0; if (nv > MAX_EQ) { nv = MAX_EQ; trunc = 1; }
    E_NV = nv; E_NW = (nv+63)/64;
    for (int i=0;i<nv;i++) {
        int oi = idx_ord[i]; E_WT[i]=eq_lens[oi]; E_ORB_START[i]=eq_starts[oi]; E_ORB_LEN[i]=eq_lens[oi];
        memset(E_ADJ[i].w, 0, E_NW*sizeof(uint64_t));
    }
    int edges = 0;
    for (int i=0;i<nv;i++) {
        const Subspace *ri = &ALL[ORB_ELEMS[E_ORB_START[i]]];
        for (int j=i+1;j<nv;j++) {
            int ok=1, st=E_ORB_START[j], ln=E_ORB_LEN[j];
            for (int k=0;k<ln;k++) if (!compat(ri, &ALL[ORB_ELEMS[st+k]])) { ok=0; break; }
            if (ok) { E_ADJ[i].w[j>>6]|=(1ULL<<(j&63)); E_ADJ[j].w[i>>6]|=(1ULL<<(i&63)); edges++; }
        }
    }
    EqBitset init; memset(init.w, 0, E_NW*sizeof(uint64_t));
    for (int i=0;i<nv;i++) init.w[i>>6]|=(1ULL<<(i&63));
    BEST_W=0; BEST_SET_LEN=0; W_NODES=0; W_ABORT=0;
    bnb_wclique(&init, 0, 0);
    printf("[%-28s] |G|=%3d eq=%5d%s E=%7d -> bestW=%2d (ab=%d, nodes=%llu)\n",
           name, gsz, n_eq, trunc?"+":" ", edges, BEST_W, W_ABORT, (unsigned long long)W_NODES);
    fflush(stdout);
    if (BEST_W > GLOBAL_BEST) {
        GLOBAL_BEST = BEST_W;
        int code[256], csz=0;
        for (int i=0;i<BEST_SET_LEN;i++) {
            int v = BEST_SET[i];
            for (int k=0;k<E_ORB_LEN[v];k++) code[csz++] = ORB_ELEMS[E_ORB_START[v]+k];
        }
        char fname[256];
        snprintf(fname, sizeof(fname), "out/best_record_%d.json", csz);
        save_code_json(fname, code, csz);
        printf("   *** NEW GLOBAL BEST SAVED: %s ***\n", fname);
    }
}

// Helper: given a 3x3 invertible matrix A (rows a0,a1,a2 in 3 bits), build (A, (A^{-1})^T, I_2) on F_2^8!
static Mat8 dual3_lift(uint8_t a0, uint8_t a1, uint8_t a2) {
    // Invert 3x3 A over GF(2)
    uint8_t A[3] = {a0, a1, a2};
    uint8_t inv[3] = {1, 2, 4};
    for (int col=0;col<3;col++) {
        int piv = -1; for (int r=col;r<3;r++) if ((A[r]>>col)&1) { piv=r; break; }
        uint8_t t=A[col]; A[col]=A[piv]; A[piv]=t;
        t=inv[col]; inv[col]=inv[piv]; inv[piv]=t;
        for (int r=0;r<3;r++) if (r!=col && ((A[r]>>col)&1)) { A[r]^=A[col]; inv[r]^=inv[col]; }
    }
    // Transpose of inv
    uint8_t invT[3] = {0,0,0};
    for (int r=0;r<3;r++) for (int c=0;c<3;c++) if ((inv[r]>>c)&1) invT[c] |= (1u<<r);
    Mat8 M = mat_id();
    M.row[0] = a0; M.row[1] = a1; M.row[2] = a2;
    M.row[3] = (uint8_t)(invT[0] << 3);
    M.row[4] = (uint8_t)(invT[1] << 3);
    M.row[5] = (uint8_t)(invT[2] << 3);
    return M;
}

int main(void) {
    init_gr84();
    E_ADJ = (EqBitset *)calloc(MAX_EQ, sizeof(EqBitset));

    // 1. GL(3, 2) acting as (A, (A^{-1})^T, I_2) on F_2^3 + (F_2^3)* + F_2^2 (order 168)
    {
        // Generators of GL(3,2): C_7 (a0=2, a1=4, a2=3) and a transvection (a0=3, a1=2, a2=4)
        Mat8 g1 = dual3_lift(2, 4, 3);
        Mat8 g2 = dual3_lift(3, 2, 4);
        Mat8 gens[2] = {g1, g2};
        test_group("GL(3,2) dual (V+V*+F2^2)", gens, 2);

        // S_4 subgroup of GL(3,2): stabilizer of a 1-space! Generated by (a0=1, a1=4, a2=2) and (a0=1, a1=2, a2=6) and (a0=1, a1=3, a2=4)
        Mat8 s1 = dual3_lift(1, 4, 2); // swap e1, e2 (ord 2)
        Mat8 s2 = dual3_lift(1, 2, 6); // e2 -> e1+e2 (ord 2) -> with s1 generates S_3
        Mat8 s3 = dual3_lift(1, 3, 4); // e1 -> e0+e1 (transvection) -> generates S_4 (ord 24)!
        Mat8 gs4[3] = {s1, s2, s3};
        test_group("S_4 < GL(3,2) dual", gs4, 3);

        // Same-action GL(3,2) on (V + V + F2^2)
        Mat8 h1 = mat_id(), h2 = mat_id();
        h1.row[0]=2; h1.row[1]=4; h1.row[2]=3; h1.row[3]=2<<3; h1.row[4]=4<<3; h1.row[5]=3<<3;
        h2.row[0]=3; h2.row[1]=2; h2.row[2]=4; h2.row[3]=3<<3; h2.row[4]=2<<3; h2.row[5]=4<<3;
        Mat8 hgens[2] = {h1, h2};
        test_group("GL(3,2) same (V+V+F2^2)", hgens, 2);
    }

    // 2. Block(4, 4d) with D_5 and C_5:C_4 (using x^4+x^3+x^2+x+1 = 0xF, self-dual!)
    {
        // Companion for x^4+x^3+x^2+x+1 (ord 5): e0->e1->e2->e3->e0+e1+e2+e3
        Mat8 G5 = mat_id();
        G5.row[0]=1<<1; G5.row[1]=1<<2; G5.row[2]=1<<3; G5.row[3]=0x0F;
        G5.row[4]=1<<5; G5.row[5]=1<<6; G5.row[6]=1<<7; G5.row[7]=0xF0;
        // Frobenius on F_{2^4} (x->x^2): e0->e0, e1->e2, e2->e0+e1+e2+e3, e3->e1? Wait: a^4=1+a+a^2+a^3, a^5=1, so a^6=a!
        Mat8 F4 = mat_id();
        F4.row[0]=1<<0; F4.row[1]=1<<2; F4.row[2]=0x0F; F4.row[3]=1<<1;
        F4.row[4]=1<<4; F4.row[5]=1<<6; F4.row[6]=0xF0; F4.row[7]=1<<5;
        Mat8 g20[2] = {G5, F4};
        test_group("Block(4,4) C_5:C_4 (ord 20)", g20, 2);
        Mat8 F2 = mat_mul(&F4, &F4);
        Mat8 g10[2] = {G5, F2};
        test_group("Block(4,4) D_5 (ord 10)", g10, 2);

        // Dual action (g, g^{-1}) with Frobenius!
        Mat8 G5d = G5;
        // Replace block 1 with G5^{-1} on bits 4..7
        Mat8 G5inv = mat_pow(G5, 4);
        for (int b=4;b<8;b++) G5d.row[b] = G5inv.row[b];
        Mat8 g20d[2] = {G5d, F4};
        test_group("Block(4,4d) C_5:C_4 (ord 20)", g20d, 2);
        Mat8 g10d[2] = {G5d, F2};
        test_group("Block(4,4d) D_5 (ord 10)", g10d, 2);
    }

    // 3. C_5 on Block(4, 1^4) with Frobenius C_4 and C_2
    {
        Mat8 G5 = mat_id();
        G5.row[0]=1<<1; G5.row[1]=1<<2; G5.row[2]=1<<3; G5.row[3]=0x0F;
        Mat8 F4 = mat_id();
        F4.row[0]=1<<0; F4.row[1]=1<<2; F4.row[2]=0x0F; F4.row[3]=1<<1;
        Mat8 g20[2] = {G5, F4};
        test_group("Block(4,1^4) C_5:C_4", g20, 2);
        Mat8 F2 = mat_mul(&F4, &F4);
        Mat8 g10[2] = {G5, F2};
        test_group("Block(4,1^4) D_5", g10, 2);
    }

    // 4. Elementary abelian 2-groups E_8 and E_16 (non-lifted / mixed blocks)
    {
        // E_8 acting as (I_4 + M) where M is 3-dim space of rank-2 matrices? Or 3 commuting involutions on 3 disjoint 2-blocks
        Mat8 i1 = mat_id(), i2 = mat_id(), i3 = mat_id(), i4 = mat_id();
        i1.row[0] |= 1<<1;
        i2.row[2] |= 1<<3;
        i3.row[4] |= 1<<5;
        i4.row[6] |= 1<<7;
        Mat8 e16[4] = {i1, i2, i3, i4};
        test_group("E_16 (4 transvections)", e16, 4);
        Mat8 e8[3] = {i1, i2, i3};
        test_group("E_8 (3 transvections)", e8, 3);
    }

    printf("\nGlobal best after extra groups: %d\n", GLOBAL_BEST);
    return 0;
}
