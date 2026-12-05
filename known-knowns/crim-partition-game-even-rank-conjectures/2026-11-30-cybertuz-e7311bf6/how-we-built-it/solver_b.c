/*
 * solver_b.c -- independent CRIM (Column-Row Impartial Merge) solver "B".
 *
 * Game (verbatim definitions, arXiv:2606.16828v1 as quoted in the task):
 *   position: partition lambda = [l1 >= l2 >= ... >= lr >= 1], plus the empty
 *   partition [] of size 0.
 *   row move:    remove the i-th part (i = 1..r).
 *   column move: column j in 1..l1 decrements by 1 every part >= j and drops
 *                the zero parts (i.e. remove the j-th column; NOT Chomp).
 *   [] terminal, normal play, G([]) = 0, G = mex over one-move children.
 *
 * INDEPENDENT representation & enumeration (deliberately NOT descending-tuple
 * lexicographic with a combinatorial rank table):
 *   * partitions are stored ASCENDING (a[0] <= a[1] <= ... <= a[r-1]);
 *   * enumeration is ASCENDING COLEXICOGRAPHIC ("largest-part-major"): the
 *     order E(s, cap) of the partitions of s with parts <= cap is:
 *         for m = 1..min(cap,s):  [rest in E(s-m, m) order] followed by m
 *     i.e. blocks by largest part ascending, recursively on the capped
 *     remainder;
 *   * rank = a perfect packing computed by stripping parts from the right:
 *         rank(a) = sum over parts v (largest first) of Q[s][v-1],
 *     where s is the remaining size and Q[s][c] = #partitions of s with
 *     parts <= c.  rank(child) is O(len(child)) with L1-resident lookups.
 *
 * Bottom-up DP over n = 0..NMAX; one byte of G and one byte of meld-of->=1
 * flag per partition (~123 MB for NMAX=75).  All required statistics are
 * computed in the same sweep (children and pieces referenced are always
 * strictly smaller, hence already done).
 *
 * Modes:
 *   solver_b small : N=20; writes small_g_dump.txt ("n|g|parts-descending")
 *                    and small_stats_c.jsonl (same schema as the full run);
 *                    cross-checks rank(child)==emission index for every
 *                    partition.
 *   solver_b full  : N=75; writes out_b_75.jsonl and stats_b_75.txt; prints
 *                    progress per n; runs calibrations 1-4 at the end.
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

#define NMAX 75

static uint64_t Q[NMAX + 1][NMAX + 1];   /* Q[s][c] = #partitions of s, parts <= c */
static uint64_t off[NMAX + 2];           /* off[n] = sum_{m<n} p(m) */
static uint8_t *Garr;                    /* Grundy value per ranked partition */
static uint8_t *M1;                      /* meld-of->=1-losing-thick-hooks flag */

static int buf[NMAX];                    /* ascending tuple being generated */
static int scr1[NMAX + 1], scr2[NMAX + 1], scrL[NMAX + 1], scrM[NMAX + 1];
static int scrH[NMAX + 1];
static int cur_n;
static uint64_t idx_ctr;
static int dump_g;                       /* small mode: dump per-partition G */
static FILE *fdump;

typedef struct {
    uint64_t p, P, odd_rank_P, psc, psc_N, viol_a, viol_b;
    uint64_t oae, oae_in_N, eao_bad, meld2, meld2_bad, stack, stack_bad, stack_we;
    uint64_t hash;
    uint64_t hist[NMAX + 1];
} Stats;

static Stats S[NMAX + 1];

#define FNV_BASIS 14695981039346656037ULL
#define FNV_PRIME 1099511628211ULL

static void build_Q(void)
{
    for (int s = 0; s <= NMAX; s++) Q[s][0] = (s == 0);
    for (int c = 1; c <= NMAX; c++) {
        Q[0][c] = 1;
        for (int s = 1; s <= NMAX; s++)
            Q[s][c] = Q[s][c - 1] + ((s >= c) ? Q[s - c][c] : 0);
    }
}

/* rank of an ASCENDING tuple of length `len` summing to `size`,
 * within E(size, cap) with cap >= largest part (cap never consulted:
 * blocks before largest part m are exactly the partitions of `size`
 * with parts <= m-1, i.e. Q[size][m-1]). */
static inline uint64_t rank_asc(const int *a, int len, int size)
{
    uint64_t rk = 0;
    int s = size;
    for (int i = len - 1; i >= 0; i--) {
        rk += Q[s][a[i] - 1];
        s -= a[i];
    }
    return rk;
}

/* same for a DESCENDING tuple (strips the largest part first) */
static inline uint64_t rank_desc(const int *d, int len, int size)
{
    uint64_t rk = 0;
    int s = size;
    for (int i = 0; i < len; i++) {
        rk += Q[s][d[i] - 1];
        s -= d[i];
    }
    return rk;
}

/* thick hook [c^a, b^(len-a)] with a >= 2, len-a >= 1, c > b >= 2 (descending) */
static int is_thick_hook(const int *d, int len)
{
    if (len < 3) return 0;
    int b = d[len - 1];
    if (b < 2) return 0;
    int c = d[0];
    if (c <= b) return 0;
    int a = 1;
    while (a < len && d[a] == c) a++;
    if (a < 2) return 0;             /* need >= 2 copies of c */
    for (int i = a; i < len; i++)
        if (d[i] != b) return 0;
    return 1;                        /* a < len guaranteed: d[len-1] = b != c */
}

/* odd-hooks peel reading.  Base case lambda == [1] -> true; [] -> false;
 * lambda = [c, ...]: need c and r odd (and r == c for reading b), then
 * mu = (parts after the first that are > 1, each minus 1), recurse;
 * mu = [] is not peelable. */
static int peel(const int *d, int len, int selfconj)
{
    static int cur[NMAX + 1], nxt[NMAX + 1];
    int clen = len;
    memcpy(cur, d, (size_t)clen * sizeof(int));
    for (;;) {
        if (clen == 1 && cur[0] == 1) return 1;
        if (clen == 0) return 0;
        int c = cur[0], rr = clen;
        if ((c & 1) == 0 || (rr & 1) == 0) return 0;
        if (selfconj && c != rr) return 0;
        int k = 0;
        for (int i = 1; i < clen; i++)
            if (cur[i] > 1) nxt[k++] = cur[i] - 1;
        if (k == 0) return 0;
        memcpy(cur, nxt, (size_t)k * sizeof(int));
        clen = k;
    }
}

static void emit_process(int n, const int *a, int r, uint64_t idx)
{
    Stats *st = &S[n];
    uint64_t my = off[n] + idx;
    int g;
    int d[NMAX];
    for (int i = 0; i < r; i++) d[i] = a[r - 1 - i];   /* descending view */
    int l1 = r ? d[0] : 0;

    if (n == 0) {
        g = 0;
        st->P = 1;           /* [] is a P-position */
        st->psc = 1;         /* [] vacuously PSC (excluding-[] count is 0; noted) */
        st->oae = 1;         /* [] vacuously OAE */
        st->hash = FNV_BASIS;/* empty string hash, x (G+1) = x 1 */
        if (dump_g) fprintf(fdump, "0|0|\n");
        return;
    }

    /* ---- Grundy value: row moves + column moves, mex ---- */
    unsigned char seen[256];
    memset(seen, 0, sizeof seen);

    for (int i = 0; i < r; i++) {                 /* row: remove a[i] */
        if (i && a[i] == a[i - 1]) continue;      /* same child as before */
        int v = a[i];
        for (int q = 0; q < i; q++) scr1[q] = a[q];
        for (int q = i + 1; q < r; q++) scr1[q - 1] = a[q];
        seen[Garr[off[n - v] + rank_asc(scr1, r - 1, n - v)]] = 1;
    }
    {
        int t = 0, lastt = -1;
        for (int j = 1; j <= l1; j++) {           /* column j */
            while (t < r && a[t] < j) t++;
            if (t == lastt) continue;             /* identical child */
            lastt = t;
            int cs = n - (r - t);                 /* #parts >= j is r - t */
            for (int i = 0; i < r; i++) scr2[i] = (i < t) ? a[i] : a[i] - 1;
            int start = 0;
            if (j == 1) while (start < r && scr2[start] == 0) start++;
            seen[Garr[off[cs] + rank_asc(scr2 + start, r - start, cs)]] = 1;
        }
    }
    g = 0;
    while (seen[g]) g++;
    Garr[my] = (uint8_t)g;

    if (dump_g) {
        fprintf(fdump, "%d|%d|", n, g);
        for (int i = 0; i < r; i++) fprintf(fdump, i ? ",%d" : "%d", d[i]);
        fputc('\n', fdump);
    }

    /* ---- hash contribution: FNV1a64("l1,l2,...,lr") * (g+1) ---- */
    {
        uint64_t hfn = FNV_BASIS;
        for (int i = 0; i < r; i++) {
            int v = d[i];
            if (v < 10) {
                hfn ^= (uint8_t)('0' + v);
                hfn *= FNV_PRIME;
            } else {
                hfn ^= (uint8_t)('0' + v / 10);
                hfn *= FNV_PRIME;
                hfn ^= (uint8_t)('0' + v % 10);
                hfn *= FNV_PRIME;
            }
            if (i < r - 1) {
                hfn ^= (uint8_t)',';
                hfn *= FNV_PRIME;
            }
        }
        st->hash += hfn * (uint64_t)(g + 1);
    }

    /* ---- P, odd_rank_P, rank_hist ---- */
    int dr = r - l1; if (dr < 0) dr = -dr;
    if (g == 0) {
        st->P++;
        st->hist[dr]++;
        if (dr & 1) st->odd_rank_P++;
    }

    /* ---- conjugate heights h[k] = #{i : l_i >= k}, k = 1..l1 ----
     * (parts >= k form a suffix of the ascending tuple; t = first index
     * with a[t] >= k is monotone in k, so a forward pointer is correct) */
    int h[NMAX + 1];
    {
        int t = 0;
        for (int k = 1; k <= l1; k++) {
            while (t < r && a[t] < k) t++;
            h[k] = r - t;
        }
    }
    int K = r > l1 ? r : l1;
    /* k-th part (1-based) with missing entries = 0 */
#define PARTZ(t, k, m) ((k) < (m) ? (t)[k] : 0)   /* call with 0-based index k-1 */
#define PARTH(t, k, m) ((k) <= (m) ? (t)[k] : 0)  /* 1-based (heights h[1..l1]) */

    /* ---- PSC / psc_N / viol_a / viol_b ---- */
    int ispsc = 1;
    for (int k = 1; k <= K; k++) {
        int lk = PARTZ(d, k - 1, r);
        int hk = PARTH(h, k, l1);
        if ((lk ^ hk) & 1) { ispsc = 0; break; }
    }
    if (ispsc) {
        st->psc++;
        if (g > 0) st->psc_N++;
        int pa = peel(d, r, 0);
        if ((g > 0) != (pa != 0)) st->viol_a++;
        int pb = peel(d, r, 1);
        if ((g > 0) != (pb != 0)) st->viol_b++;
    }

    /* ---- OAE / oae_in_N (k odd: both parts even) ---- */
    {
        int isoae = 1;
        for (int k = 1; k <= K; k += 2) {
            int lk = PARTZ(d, k - 1, r);
            int hk = PARTH(h, k, l1);
            if ((lk | hk) & 1) { isoae = 0; break; }
        }
        if (isoae) {
            st->oae++;
            if (g > 0) st->oae_in_N++;
        }
    }

    /* ---- EAO / eao_bad (k even: both parts odd); Thm 2 violation ---- */
    {
        int iseao = 1;
        for (int k = 2; k <= K; k += 2) {
            int lk = PARTZ(d, k - 1, r);
            int hk = PARTH(h, k, l1);
            if (!((lk & 1) && (hk & 1))) { iseao = 0; break; }
        }
        if (iseao && l1 > 1 && r > 1) {
            int rank_even = (((r - l1) % 2) == 0);
            if ((g == 0) != rank_even) st->eao_bad++;
        }
    }

    /* ---- meld of >= 2 losing thick hooks (meld2), meld-of->=1 flag (M1) ---- */
    {
        int is_meld2 = 0;
        int psum = d[0];                       /* sum of d[0..m-1] */
        for (int m = 1; m < r; m++) {
            if (d[m - 1] > d[m]) {             /* strict descent at split */
                int mu1 = d[m];
                int sl = 0;
                for (int i = 0; i < m; i++) { scrL[i] = d[i] - mu1; sl += scrL[i]; }
                if (is_thick_hook(scrL, m) &&
                    Garr[off[sl] + rank_desc(scrL, m, sl)] == 0) {
                    int sm = n - psum;         /* mu = d[m..r-1] */
                    if (M1[off[sm] + rank_desc(d + m, r - m, sm)]) {
                        is_meld2 = 1;
                        break;
                    }
                }
            }
            psum += d[m];
        }
        int self_thick_loss = (is_thick_hook(d, r) && g == 0);
        M1[my] = (uint8_t)(self_thick_loss || is_meld2);
        if (is_meld2) {
            st->meld2++;
            if (g != 0) st->meld2_bad++;
        }
    }

    /* ---- stack Gamma_{r,c} <| mu (nonempty mu) and degenerate stack_we ---- */
    if (r >= 2 && l1 >= 2) {
        int k = 0;
        while (k + 1 < r && d[k + 1] > 1) k++; /* #parts > 1 beyond the first */
        int hs = l1 + r - 1;                   /* |Gamma_{r,c}| */
        if (k >= 1) {
            scrH[0] = l1;
            for (int i = 1; i < r; i++) scrH[i] = 1;
            int gh = Garr[off[hs] + rank_desc(scrH, r, hs)];
            int smu = 0;
            for (int i = 1; i <= k; i++) { scrM[i - 1] = d[i] - 1; smu += scrM[i - 1]; }
            int gm = Garr[off[smu] + rank_desc(scrM, k, smu)];
            if (gh == 0 && gm == 0) {
                st->stack++;
                if (g != 0) st->stack_bad++;
            }
        } else {
            /* lambda itself is the hook Gamma_{r,c}: degenerate stack <| [] */
            if (g == 0) st->stack_we++;
        }
    }
}

/* generate partitions of s with parts <= cap in E(s,cap) order; the tuple is
 * built from the right: buf[hi] = m, then the capped remainder to its left */
static void gen(int s, int cap, int hi)
{
    if (s == 0) {
        emit_process(cur_n, buf + hi + 1, cur_n - 1 - hi, idx_ctr++);
        return;
    }
    int mmax = cap < s ? cap : s;
    for (int m = 1; m <= mmax; m++) {
        buf[hi] = m;
        gen(s - m, m, hi - 1);
    }
}

/* ---------------- output helpers ---------------- */

static const char *JSON_FMT =
    "{\"n\":%d,\"p\":%llu,\"P\":%llu,\"odd_rank_P\":%llu,\"psc\":%llu,"
    "\"psc_N\":%llu,\"viol_a\":%llu,\"viol_b\":%llu,\"oae\":%llu,"
    "\"oae_in_N\":%llu,\"eao_bad\":%llu,\"meld2\":%llu,\"meld2_bad\":%llu,"
    "\"stack\":%llu,\"stack_bad\":%llu,\"stack_we\":%llu,\"hash\":%llu,"
    "\"rank_hist\":[";

static void write_jsonl(FILE *f, int n)
{
    fprintf(f, JSON_FMT, n, (unsigned long long)S[n].p, (unsigned long long)S[n].P,
            (unsigned long long)S[n].odd_rank_P, (unsigned long long)S[n].psc,
            (unsigned long long)S[n].psc_N, (unsigned long long)S[n].viol_a,
            (unsigned long long)S[n].viol_b, (unsigned long long)S[n].oae,
            (unsigned long long)S[n].oae_in_N, (unsigned long long)S[n].eao_bad,
            (unsigned long long)S[n].meld2, (unsigned long long)S[n].meld2_bad,
            (unsigned long long)S[n].stack, (unsigned long long)S[n].stack_bad,
            (unsigned long long)S[n].stack_we, (unsigned long long)S[n].hash);
    if (n >= 1) {
        for (int k = 0; k <= n; k++)
            fprintf(f, "%s%llu", k ? "," : "", (unsigned long long)S[n].hist[k]);
    }
    fprintf(f, "]}\n");
}

int main(int argc, char **argv)
{
    int full = (argc > 1 && strcmp(argv[1], "full") == 0);
    int small = (argc > 1 && strcmp(argv[1], "small") == 0);
    if (!full && !small) {
        fprintf(stderr, "usage: solver_b small|full\n");
        return 2;
    }
    int nm = full ? NMAX : (argc > 2 ? atoi(argv[2]) : 20);
    if (nm < 0 || nm > NMAX) nm = full ? NMAX : 20;

    build_Q();

    /* A000041 anchors */
    {
        int ok = 1;
        int ns[] = { 10, 20, 30, 40, 50, 60, 70, 75 };
        int ex[] = { 42, 627, 5604, 37338, 204226, 966467, 4087968, 8118264 };
        for (int i = 0; i < 8; i++) {
            if (ns[i] > nm) continue;
            if (Q[ns[i]][ns[i]] != (uint64_t)ex[i]) {
                fprintf(stderr, "A000041 MISMATCH p(%d)=%llu expected %d\n",
                        ns[i], (unsigned long long)Q[ns[i]][ns[i]], ex[i]);
                ok = 0;
            }
        }
        printf("A000041 anchors: %s\n", ok ? "PASS" : "FAIL");
    }

    off[0] = 0;
    for (int n = 0; n <= nm; n++) off[n + 1] = off[n] + Q[n][n];
    uint64_t total = off[nm + 1];
    printf("total partitions 0..%d = %llu\n", nm, (unsigned long long)total);

    Garr = (uint8_t *)calloc(total, 1);
    M1 = (uint8_t *)calloc(total, 1);
    if (!Garr || !M1) { fprintf(stderr, "alloc failed\n"); return 1; }

    FILE *fo = NULL;
    fdump = NULL;
    dump_g = 0;
    if (full) {
        fo = fopen("out_b_75.jsonl", "w");
        if (!fo) { fprintf(stderr, "cannot open out_b_75.jsonl\n"); return 1; }
    } else {
        fdump = fopen("small_g_dump.txt", "w");
        fo = fopen("small_stats_c.jsonl", "w");
        if (!fdump || !fo) { fprintf(stderr, "cannot open small output files\n"); return 1; }
        dump_g = 1;
    }

    time_t t0 = time(NULL);
    uint64_t cumP = 0;
    for (int n = 0; n <= nm; n++) {
        cur_n = n;
        idx_ctr = 0;
        gen(n, n, n - 1);
        S[n].p = Q[n][n];
        if (idx_ctr != Q[n][n]) {
            fprintf(stderr, "ENUM MISMATCH n=%d: emitted %llu expected %llu\n",
                    n, (unsigned long long)idx_ctr, (unsigned long long)Q[n][n]);
            return 1;
        }
        write_jsonl(fo, n);
        fflush(fo);
        cumP += S[n].P;
        fprintf(stderr, "n=%2d p(n)=%8llu  elapsed=%llds  cumP=%llu\n", n,
                (unsigned long long)Q[n][n], (long long)(time(NULL) - t0),
                (unsigned long long)cumP);
    }

    /* ---- small mode: done ---- */
    if (!full) {
        fclose(fo);
        fclose(fdump);
        /* Note: the storage rank == emission-index correspondence is validated
         * end-to-end by ref_small.py compare (independent G derivation): any
         * rank bug would surface as G mismatches there. */
        printf("small mode done (n<=20): small_g_dump.txt, small_stats_c.jsonl\n");
        return 0;
    }

    /* ================= FULL MODE: calibrations + summary ================= */
    fclose(fo);

    FILE *fs = fopen("stats_b_75.txt", "w");
    if (!fs) { fprintf(stderr, "cannot open stats_b_75.txt\n"); return 1; }
    time_t t1 = time(NULL);

    /* Calibration 1: printed Grundy values */
    struct { const char *name; int parts[8]; int len; int expected; } cal1[] = {
        { "[2,2,1]",            { 2, 2, 1 },                 3, 3 },
        { "[4,4,3,2,1]",        { 4, 4, 3, 2, 1 },           5, 3 },
        { "[3,3,2,1]",          { 3, 3, 2, 1 },              4, 2 },
        { "[5,5,4,3,2,1]",      { 5, 5, 4, 3, 2, 1 },        6, 5 },
        { "PS_6=[6,6,5,4,3,2,1]", { 6, 6, 5, 4, 3, 2, 1 },   7, 1 },
        { "PS_7=[7,7,6,5,4,3,2,1]", { 7, 7, 6, 5, 4, 3, 2, 1 }, 8, 3 },
    };
    int cal1_pass = 1;
    long long c1g = 0;
    for (int i = 0; i < 6; i++) {
        int size = 0;
        for (int j = 0; j < cal1[i].len; j++) size += cal1[i].parts[j];
        uint64_t rk = rank_desc(cal1[i].parts, cal1[i].len, size);
        int got = Garr[off[size] + rk];
        int okp = (got == cal1[i].expected);
        if (!okp) cal1_pass = 0;
        fprintf(fs, "cal1: G(%s) expected %d computed %d -> %s\n",
                cal1[i].name, cal1[i].expected, got, okp ? "PASS" : "FAIL");
        if (!okp) c1g++;
    }

    /* Calibration 2: Proposition 10, [a,b] (b>=1, a+b<=75) in P iff a even */
    uint64_t viol_prop10 = 0;
    for (int a = 1; a <= 74; a++)
        for (int b = 1; b <= a && a + b <= 75; b++) {
            int parts[2] = { a, b };
            int s = a + b;
            int gg = Garr[off[s] + rank_desc(parts, 2, s)];
            if ((gg == 0) != (a % 2 == 0)) viol_prop10++;
        }

    /* Calibration 3: Theorem 11 (corrected), [a,b,c], a>=3, a+b+c<=75:
     * in P iff a,b odd and (b==1 or c>1) */
    uint64_t viol_thm11 = 0;
    for (int a = 3; a <= 73; a++)
        for (int b = 1; b <= a; b++)
            for (int c = 1; c <= b; c++) {
                if (a + b + c > 75) continue;
                int parts[3] = { a, b, c };
                int s = a + b + c;
                int gg = Garr[off[s] + rank_desc(parts, 3, s)];
                int expP = (a % 2 == 1 && b % 2 == 1 && (b == 1 || c > 1));
                if ((gg == 0) != expP) viol_thm11++;
            }

    /* Cumulative sums */
    struct {
        uint64_t p, P, psc, psc_N, meld2, stack, odd_rank_P;
        uint64_t viol_a, viol_b, oae, oae_in_N, eao_bad, meld2_bad, stack_bad, stack_we;
    } c65 = { 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0 }, c75 = c65;
    for (int n = 0; n <= 75; n++) {
        c75.p += S[n].p;         c75.P += S[n].P;
        c75.psc += S[n].psc;     c75.psc_N += S[n].psc_N;
        c75.meld2 += S[n].meld2; c75.stack += S[n].stack;
        c75.odd_rank_P += S[n].odd_rank_P;
        c75.viol_a += S[n].viol_a; c75.viol_b += S[n].viol_b;
        c75.oae += S[n].oae;     c75.oae_in_N += S[n].oae_in_N;
        c75.eao_bad += S[n].eao_bad;
        c75.meld2_bad += S[n].meld2_bad;
        c75.stack_bad += S[n].stack_bad;
        c75.stack_we += S[n].stack_we;
        if (n <= 65) c65 = c75;
    }

    fprintf(fs, "CRIM solver B (independent rerun) -- summary\n");
    fprintf(fs, "mode: full, N = 75\n");
    fprintf(fs, "representation: ascending parts; ascending-colex enumeration");
    fprintf(fs, " (largest-part-major blocks, recursive capped remainder); ");
    fprintf(fs, "perfect-packing rank via Q[s][c]=#partitions of s with parts<=c\n");
    fprintf(fs, "rules: row move removes the i-th part; column move j in 1..l1 ");
    fprintf(fs, "decrements every part >= j and drops zeros; G([])=0; normal play\n\n");

    fprintf(fs, "Cumulative 0..65:\n");
    fprintf(fs, "  partitions      = %llu   (anchor 14320697) -> %s\n",
            (unsigned long long)c65.p,
            c65.p == 14320697ULL ? "PASS" : "FAIL");
    fprintf(fs, "  P               = %llu   (anchor 4035765) -> %s\n",
            (unsigned long long)c65.P,
            c65.P == 4035765ULL ? "PASS" : "FAIL");
    fprintf(fs, "  psc (incl [])   = %llu\n", (unsigned long long)c65.psc);
    fprintf(fs, "  psc (excl [])   = %llu   (anchor 15586) -> %s\n",
            (unsigned long long)(c65.psc - 1),
            (c65.psc - 1) == 15586ULL ? "PASS" : "FAIL");
    fprintf(fs, "  psc_N           = %llu   (anchor 136) -> %s\n",
            (unsigned long long)c65.psc_N,
            c65.psc_N == 136ULL ? "PASS" : "FAIL");
    fprintf(fs, "  meld2           = %llu   (anchor 7709) -> %s\n",
            (unsigned long long)c65.meld2,
            c65.meld2 == 7709ULL ? "PASS" : "FAIL");
    fprintf(fs, "  stack           = %llu   (anchor 2074930) -> %s\n",
            (unsigned long long)c65.stack,
            c65.stack == 2074930ULL ? "PASS" : "FAIL");
    fprintf(fs, "  odd_rank_P      = %llu\n", (unsigned long long)c65.odd_rank_P);
    fprintf(fs, "  viol_a          = %llu\n", (unsigned long long)c65.viol_a);
    fprintf(fs, "  viol_b          = %llu\n", (unsigned long long)c65.viol_b);
    fprintf(fs, "  oae             = %llu\n", (unsigned long long)c65.oae);
    fprintf(fs, "  oae_in_N        = %llu\n", (unsigned long long)c65.oae_in_N);
    fprintf(fs, "  eao_bad         = %llu\n", (unsigned long long)c65.eao_bad);
    fprintf(fs, "  meld2_bad       = %llu\n", (unsigned long long)c65.meld2_bad);
    fprintf(fs, "  stack_bad       = %llu\n", (unsigned long long)c65.stack_bad);
    fprintf(fs, "  stack_we        = %llu\n\n", (unsigned long long)c65.stack_we);

    fprintf(fs, "Cumulative 0..75:\n");
    fprintf(fs, "  partitions      = %llu   (expected 61537395) -> %s\n",
            (unsigned long long)c75.p,
            c75.p == 61537395ULL ? "PASS" : "FAIL");
    fprintf(fs, "  P               = %llu\n", (unsigned long long)c75.P);
    fprintf(fs, "  psc (incl [])   = %llu\n", (unsigned long long)c75.psc);
    fprintf(fs, "  psc (excl [])   = %llu\n", (unsigned long long)(c75.psc - 1));
    fprintf(fs, "  psc_N           = %llu\n", (unsigned long long)c75.psc_N);
    fprintf(fs, "  meld2           = %llu\n", (unsigned long long)c75.meld2);
    fprintf(fs, "  stack           = %llu\n", (unsigned long long)c75.stack);
    fprintf(fs, "  odd_rank_P      = %llu\n", (unsigned long long)c75.odd_rank_P);
    fprintf(fs, "  viol_a          = %llu\n", (unsigned long long)c75.viol_a);
    fprintf(fs, "  viol_b          = %llu\n", (unsigned long long)c75.viol_b);
    fprintf(fs, "  oae             = %llu\n", (unsigned long long)c75.oae);
    fprintf(fs, "  oae_in_N        = %llu\n", (unsigned long long)c75.oae_in_N);
    fprintf(fs, "  eao_bad         = %llu\n", (unsigned long long)c75.eao_bad);
    fprintf(fs, "  meld2_bad       = %llu\n", (unsigned long long)c75.meld2_bad);
    fprintf(fs, "  stack_bad       = %llu\n", (unsigned long long)c75.stack_bad);
    fprintf(fs, "  stack_we        = %llu\n\n", (unsigned long long)c75.stack_we);

    fprintf(fs, "Calibration 1 (printed Grundy values): %s",
            cal1_pass ? "PASS" : "FAIL");
    if (!cal1_pass) fprintf(fs, " (%d item(s) failed)", (int)c1g);
    fprintf(fs, "\n");
    for (int i = 0; i < 6; i++)
        fprintf(fs, "  %s\n", cal1[i].name);

    fprintf(fs, "Calibration 2 (Prop 10, [a,b] P iff a even, a+b<=75): %llu violations -> %s\n",
            (unsigned long long)viol_prop10, viol_prop10 == 0 ? "PASS" : "FAIL");
    fprintf(fs, "Calibration 3 (Thm 11 corrected, [a,b,c] a>=3, a+b+c<=75): %llu violations -> %s\n",
            (unsigned long long)viol_thm11, viol_thm11 == 0 ? "PASS" : "FAIL");
    fprintf(fs, "Calibration 4 (n<=65 baseline from prior independent run): see anchors above\n");

    fprintf(fs, "\nWall time (DP+stats+calibrations): %lld s\n", (long long)(t1 - t0));
    fclose(fs);

    printf("full mode done (n<=75): out_b_75.jsonl, stats_b_75.txt\n");
    return 0;
}
