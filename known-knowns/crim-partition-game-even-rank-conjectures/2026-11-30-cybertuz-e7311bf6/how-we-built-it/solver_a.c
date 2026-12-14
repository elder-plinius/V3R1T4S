/* Solver A for CRIM (Column-Row Impartial Merge), normal play, exhaustive sweep to n = 75.
 *
 * Representation: partitions of each size n in LEXICOGRAPHIC order by descending part
 * tuple; one contiguous index space (cumulative offsets). Grundy values as bytes.
 * Rank of an arbitrary partition via combinatorial counting over a P(k, <= m) table.
 *
 * Everything here references only strictly smaller sizes, so a single ascending pass
 * over sizes suffices: Grundy, meld-of->=1 flag (C7), stack checks (C8), PSC peel (C9).
 *
 * Lens: extender. Written independently of solver B (different context, representation
 * and conjecture-check code by design).
 *
 * Build: gcc -O2 -o solver_a solver_a.c
 * Run:   ./solver_a 75 out_a.jsonl > stats_a.txt
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define NMAX 75

static long long g_cum[NMAX + 2];   /* g_cum[n] = #partitions of size < n */
static unsigned char *G;            /* Grundy per partition (global index) */
static unsigned char *F1;           /* meld of >= 1 losing thick hooks */
static long long g_total;

static long long Ptab[NMAX + 1][NMAX + 1]; /* Ptab[k][m] = #partitions of k, parts <= m */

static void init_P(void) {
    for (int m = 0; m <= NMAX; m++) Ptab[0][m] = 1;
    for (int k = 1; k <= NMAX; k++) {
        Ptab[k][0] = 0;
        for (int m = 1; m <= NMAX; m++) {
            Ptab[k][m] = Ptab[k][m - 1];
            if (k >= m) Ptab[k][m] += Ptab[k - m][m];
        }
    }
}

static long long rank_lex(const int *parts, int r, int n) {
    long long rank = 0;
    int k = n, m = n;
    for (int i = 0; i < r; i++) {
        int a = parts[i];
        for (int b = m; b > a; b--)
            if (k - b >= 0) rank += Ptab[k - b][b];
        k -= a; m = a;
        if (k == 0) break;
    }
    return rank;
}

static long long idx_of(const int *parts, int r, int n) {
    return g_cum[n] + rank_lex(parts, r, n);
}

static uint64_t fnv_tuple(const int *parts, int r) {
    uint64_t h = 14695981039346656037ULL;
    char buf[8];
    for (int i = 0; i < r; i++) {
        if (i > 0) { h ^= ','; h *= 1099511628211ULL; }
        int len = snprintf(buf, sizeof buf, "%d", parts[i]);
        for (int j = 0; j < len; j++) { h ^= (uint64_t)(unsigned char)buf[j]; h *= 1099511628211ULL; }
    }
    return h;
}

/* conj[k] = #{i : parts[i] >= k}, k = 1..parts[0]; fill by intervals:
 * #{parts >= k} = i+1 exactly for k in (parts[i+1], parts[i]] (parts[r] treated as 0). */
static void conj_of(const int *parts, int r, int *conj) {
    int lam1 = parts[0];
    int lo = 1;
    for (int i = r - 1; i >= 0; i--) {
        int hi_k = parts[i];
        if (hi_k > lam1) hi_k = lam1;
        for (int k = lo; k <= hi_k; k++) conj[k] = i + 1;
        lo = hi_k + 1;
        if (lo > lam1) break;
    }
}

static int is_psc(const int *parts, int r, const int *conj) {
    int lam1 = parts[0];
    int K = lam1 > r ? lam1 : r;
    for (int k = 1; k <= K; k++) {
        int a = (k <= r) ? parts[k - 1] : 0;
        int b = (k <= lam1) ? conj[k] : 0;
        if ((a & 1) != (b & 1)) return 0;
    }
    return 1;
}

static int is_oae(const int *parts, int r, const int *conj) {
    int lam1 = parts[0];
    int K = lam1 > r ? lam1 : r;
    for (int k = 1; k <= K; k += 2) {
        int a = (k <= r) ? parts[k - 1] : 0;
        int b = (k <= lam1) ? conj[k] : 0;
        if ((a & 1) || (b & 1)) return 0;
    }
    return 1;
}

static int is_eao(const int *parts, int r, const int *conj) {
    int lam1 = parts[0];
    int K = lam1 > r ? lam1 : r;
    for (int k = 2; k <= K; k += 2) {
        int a = (k <= r) ? parts[k - 1] : 0;
        int b = (k <= lam1) ? conj[k] : 0;
        if (!(a & 1) || !(b & 1)) return 0;
    }
    return 1;
}

/* C9 peel: lam = Gamma_{r,c} <| mu with c = lam1, r = len(lam) (both must be odd),
 * mu = (parts[1..k]) - 1 where k = #parts > 1 beyond the first; base case [1].
 * require_sc: additionally demand the odd hook be self-conjugate (r == c). */
static int peel_odd_hooks(const int *parts, int r, int require_sc) {
    if (r == 1 && parts[0] == 1) return 1;
    if (r == 0) return 0;
    int c = parts[0];
    if (c < 2) return 0;
    if (!(r & 1) || !(c & 1)) return 0;
    if (require_sc && r != c) return 0;
    int m = 1;
    while (m < r && parts[m] > 1) m++;
    int k = m - 1;
    int mu[NMAX + 1];
    for (int i = 0; i < k; i++) mu[i] = parts[1 + i] - 1;
    return peel_odd_hooks(mu, k, require_sc);
}

/* thick hook structure: [c^a, b^{r-a}], r > a >= 2, c > b >= 2 */
static int is_thick_hook_parts(const int *x, int s) {
    if (s < 3) return 0;
    int c = x[0], b = x[s - 1];
    if (x[0] != x[1]) return 0;
    if (c <= b || b < 2) return 0;
    for (int i = 0; i < s; i++)
        if (x[i] != c && x[i] != b) return 0;
    return 1;
}

/* ---------------- per-partition processing ---------------- */

typedef struct {
    long long p_count, odd_rank_P, psc, psc_N, oae, oae_in_N, eao_bad;
    long long viol_a, viol_b;          /* C9 violations under readings (a) odd-hooks, (b) +self-conj */
    long long meld2_count, meld2_bad;  /* C7 */
    long long stack_count, stack_bad, stack_with_empty; /* C8 */
    uint64_t hash;
    long long rank_hist[NMAX + 1];
} Stats;

static Stats g_agg;                    /* running aggregate over all sizes */
static Stats g_cur;                    /* current size's own stats (per-n deltas) */
static FILE *g_out;
static int g_n_cur;

static void process_partition(const int *parts, int r) {
    int n = g_n_cur;
    long long idx = idx_of(parts, r, n);
    Stats *st = &g_cur;

    /* Grundy: mex over all row and column moves */
    unsigned char seen[256];
    memset(seen, 0, sizeof seen);
    int out[NMAX + 2];
    for (int i = 0; i < r; i++) {
        int t = 0;
        for (int j = 0; j < r; j++) if (j != i) out[t++] = parts[j];
        seen[G[idx_of(out, r - 1, n - parts[i])]] = 1;
    }
    for (int j = 1; j <= parts[0]; j++) {
        int t = 0, dec = 0;
        for (int i = 0; i < r; i++) {
            int v = parts[i];
            if (v >= j) { v--; dec++; }
            if (v > 0) out[t++] = v;
        }
        seen[G[idx_of(out, t, n - dec)]] = 1;
    }
    int g = 0;
    while (seen[g]) g++;
    G[idx] = (unsigned char)g;

    st->hash += fnv_tuple(parts, r) * (uint64_t)(g + 1);

    int rank = r - parts[0]; if (rank < 0) rank = -rank;
    if (g == 0) {
        st->p_count++;
        if (rank & 1) st->odd_rank_P++;
        st->rank_hist[rank]++;
    }

    int conj[NMAX + 1];
    conj_of(parts, r, conj);
    int psc = is_psc(parts, r, conj);
    if (psc) {
        st->psc++;
        if (g > 0) st->psc_N++;
        int pa = peel_odd_hooks(parts, r, 0);
        int pb = peel_odd_hooks(parts, r, 1);
        if ((g > 0) != (pa != 0)) st->viol_a++;
        if ((g > 0) != (pb != 0)) st->viol_b++;
    }
    if (is_oae(parts, r, conj)) { st->oae++; if (g > 0) st->oae_in_N++; }
    if (is_eao(parts, r, conj) && parts[0] > 1 && r > 1) {
        int rk = r - parts[0]; if (rk < 0) rk = -rk;
        if ((g == 0) != (rk % 2 == 0)) st->eao_bad++;
    }

    /* C7: lam is a meld of >= 2 losing thick hooks iff some split
     * lam = mu <> lam' with lam' a losing thick hook and F1[mu] (meld of >= 1). */
    int f1 = 0, f2 = 0;
    if (is_thick_hook_parts(parts, r) && g == 0) f1 = 1;
    for (int s = 1; s < r && !f2; s++) {
        int mu1 = parts[s];
        if (parts[s - 1] <= mu1) continue;      /* lam' parts must stay >= 1 */
        int lam2[NMAX + 1];
        for (int i = 0; i < s; i++) lam2[i] = parts[i] - mu1;
        if (!is_thick_hook_parts(lam2, s)) continue;
        int sz2 = 0, szm = 0;
        for (int i = 0; i < s; i++) sz2 += lam2[i];
        for (int i = s; i < r; i++) szm += parts[i];
        long long idx2 = idx_of(lam2, s, sz2);
        if (G[idx2] != 0) continue;
        if (!f1) {
            long long idxm = idx_of(parts + s, r - s, szm);
            if (F1[idxm]) f1 = 1;
        }
        long long idxm = idx_of(parts + s, r - s, szm);
        if (F1[idxm]) f2 = 1;
    }
    F1[idx] = (unsigned char)f1;
    if (f2) {
        st->meld2_count++;
        if (g != 0) {
            st->meld2_bad++;
            fprintf(stderr, "C7 VIOLATION: meld [");
            for (int i = 0; i < r; i++) fprintf(stderr, "%d%s", parts[i], i + 1 < r ? "," : "");
            fprintf(stderr, "] size %d G=%d\n", n, g);
        }
    }

    /* C8: lam = Gamma_{r,c} <| mu with hook Gamma_{r,c} = [c, 1^{r-1}], c = lam1,
     * r = len(lam) >= 2, c >= 2; mu = parts[1..k] - 1, k = #parts > 1 beyond first.
     * mu = [] (lam itself a hook) is the degenerate stack Gamma <| []. */
    if (r >= 2 && parts[0] >= 2) {
        int c = parts[0];
        int hookp[NMAX + 1];
        hookp[0] = c;
        for (int i = 1; i < r; i++) hookp[i] = 1;
        long long idxh = idx_of(hookp, r, c + r - 1);
        if (G[idxh] == 0) {
            int m0 = 1;
            while (m0 < r && parts[m0] > 1) m0++;
            int k = m0 - 1;
            if (k == 0) {
                st->stack_with_empty++;
            } else {
                int mup[NMAX + 1], szm = 0;
                for (int i = 0; i < k; i++) { mup[i] = parts[1 + i] - 1; szm += mup[i]; }
                long long idxm = idx_of(mup, k, szm);
                if (G[idxm] == 0) {
                    st->stack_count++;
                    if (g != 0) {
                        st->stack_bad++;
                        fprintf(stderr, "C8 VIOLATION: stack Gamma_{%d,%d}<|[", r, c);
                        for (int i = 0; i < k; i++) fprintf(stderr, "%d%s", mup[i], i + 1 < k ? "," : "");
                        fprintf(stderr, "] = [");
                        for (int i = 0; i < r; i++) fprintf(stderr, "%d%s", parts[i], i + 1 < r ? "," : "");
                        fprintf(stderr, "] size %d G=%d\n", n, g);
                    }
                }
            }
        }
    }
}

static int parts_rec[NMAX + 1];

static void rec_gen(int pos, int rem, int maxp) {
    if (rem == 0) { process_partition(parts_rec, pos); return; }
    int hi = rem < maxp ? rem : maxp;
    for (int a = hi; a >= 1; a--) { parts_rec[pos] = a; rec_gen(pos + 1, rem - a, a); }
}

/* ---------------- calibration ---------------- */
static long long calib_fails = 0;
static int g_nmax_run = NMAX;

static void calib_rectair(const char *name, int r, int c, int k, int expect) {
    int parts[NMAX + 2];
    int t = 0;
    for (int i = 0; i < r - k; i++) parts[t++] = c;
    for (int i = 1; i <= k; i++) parts[t++] = c - i;
    int n = 0;
    for (int i = 0; i < t; i++) n += parts[i];
    long long idx = idx_of(parts, t, n);
    int g = G[idx];
    int ok = (g == expect);
    printf("CALIB %s = G([", name);
    for (int i = 0; i < t; i++) printf("%d%s", parts[i], i + 1 < t ? "," : "");
    printf("]) = %d expect %d %s\n", g, expect, ok ? "OK" : "FAIL");
    if (!ok) calib_fails++;
}

static void calib_prop10(void) {
    long long bad = 0;
    for (int a = 1; a + 1 <= g_nmax_run; a++)
        for (int b = 1; b <= a && a + b <= g_nmax_run; b++) {
            int parts[2] = {a, b};
            long long idx = idx_of(parts, 2, a + b);
            int isP = (G[idx] == 0);
            int pred = (a % 2 == 0);
            if (isP != pred) bad++;
        }
    printf("CALIB Prop10 (2-part, all a<=75): mismatches %lld %s\n", bad, bad == 0 ? "OK" : "FAIL");
    calib_fails += bad;
}

static void calib_thm11(void) {
    long long bad = 0;
    for (int a = 3; a + 2 <= g_nmax_run; a++)
        for (int b = 1; b <= a && a + b + 1 <= g_nmax_run; b++)
            for (int c = 1; c <= b && a + b + c <= g_nmax_run; c++) {
                int parts[3] = {a, b, c};
                long long idx = idx_of(parts, 3, a + b + c);
                int isP = (G[idx] == 0);
                int hook = (b == 1);   /* 3-part [a,b,c] is a hook iff b == 1 */
                int pred = ((a & 1) && (b & 1) && (hook || c > 1));
                if (isP != pred) bad++;
            }
    printf("CALIB Thm11 (3-part, l1 in 3..75): mismatches %lld %s\n", bad, bad == 0 ? "OK" : "FAIL");
    calib_fails += bad;
}

int main(int argc, char **argv) {
    int nmax = argc > 1 ? atoi(argv[1]) : 75;
    const char *outpath = argc > 2 ? argv[2] : "out_a.jsonl";
    g_nmax_run = nmax;
    init_P();
    g_total = 0;
    for (int n = 0; n <= nmax; n++) { g_cum[n] = g_total; g_total += Ptab[n][n]; }
    fprintf(stderr, "partitions 0..%d: %lld\n", nmax, g_total);
    G = calloc((size_t)g_total + 1, 1);
    F1 = calloc((size_t)g_total + 1, 1);
    if (!G || !F1) { fprintf(stderr, "OOM\n"); return 3; }

    g_out = fopen(outpath, "w");
    if (!g_out) { perror("fopen"); return 3; }

    /* n = 0: [] terminal, G = 0; PSC and OAE hold vacuously; peel fails (not [1]) */
    fprintf(g_out, "{\"n\":0,\"p\":1,\"P\":1,\"odd_rank_P\":0,\"psc\":1,\"psc_N\":0,\"viol_a\":0,\"viol_b\":0,\"oae\":1,\"oae_in_N\":0,\"eao_bad\":0,\"hash\":%llu}\n",
            (unsigned long long)14695981039346656037ULL);
    g_agg.p_count += 1; g_agg.psc += 1; g_agg.oae += 1;  /* [] is P; counted PSC/OAE vacuously */

    for (g_n_cur = 1; g_n_cur <= nmax; g_n_cur++) {
        memset(parts_rec, 0, sizeof parts_rec);
        memset(&g_cur, 0, sizeof g_cur);
        rec_gen(0, g_n_cur, g_n_cur);
        Stats *st = &g_cur;
        fprintf(g_out, "{\"n\":%d,\"p\":%lld,\"P\":%lld,\"odd_rank_P\":%lld,\"psc\":%lld,\"psc_N\":%lld,\"viol_a\":%lld,\"viol_b\":%lld,\"oae\":%lld,\"oae_in_N\":%lld,\"eao_bad\":%lld,\"meld2\":%lld,\"meld2_bad\":%lld,\"stack\":%lld,\"stack_bad\":%lld,\"stack_we\":%lld,\"hash\":%llu,\"rank_hist\":[",
                g_n_cur, Ptab[g_n_cur][g_n_cur], st->p_count, st->odd_rank_P, st->psc, st->psc_N,
                st->viol_a, st->viol_b, st->oae, st->oae_in_N, st->eao_bad,
                st->meld2_count, st->meld2_bad, st->stack_count, st->stack_bad, st->stack_with_empty,
                (unsigned long long)st->hash);
        for (int k = 0; k <= g_n_cur; k++)
            fprintf(g_out, "%lld%s", st->rank_hist[k], k < g_n_cur ? "," : "");
        fprintf(g_out, "]}\n");
        if (g_n_cur % 10 == 0) { fflush(g_out); fprintf(stderr, "n=%d done\n", g_n_cur); }
        g_agg.p_count += st->p_count; g_agg.odd_rank_P += st->odd_rank_P;
        g_agg.psc += st->psc; g_agg.psc_N += st->psc_N; g_agg.viol_a += st->viol_a;
        g_agg.viol_b += st->viol_b; g_agg.oae += st->oae; g_agg.oae_in_N += st->oae_in_N;
        g_agg.eao_bad += st->eao_bad; g_agg.meld2_count += st->meld2_count;
        g_agg.meld2_bad += st->meld2_bad; g_agg.stack_count += st->stack_count;
        g_agg.stack_bad += st->stack_bad; g_agg.stack_with_empty += st->stack_with_empty;
        if (g_n_cur == 65) {
            printf("BASELINE n<=65: partitions %lld (expect 14320697) P %lld (expect 4035765) psc %lld (expect 15586) psc_N %lld (expect 136) oae %lld oae_in_N %lld eao_bad %lld odd_rank_P %lld meld2 %lld (expect 7709?) stack %lld (expect 2074930?) viol_a %lld viol_b %lld\n",
                   g_cum[66], g_agg.p_count, g_agg.psc, g_agg.psc_N, g_agg.oae, g_agg.oae_in_N, g_agg.eao_bad,
                   g_agg.odd_rank_P, g_agg.meld2_count, g_agg.stack_count, g_agg.viol_a, g_agg.viol_b);
        }
    }
    fclose(g_out); fprintf(stderr, "MARK after fclose\n");
    {
        Stats *st = &g_agg;
        printf("TOTALS 0..%d: P %lld odd_rank_P %lld psc %lld psc_N %lld viol_a %lld viol_b %lld oae %lld oae_in_N %lld eao_bad %lld meld2 %lld meld2_bad %lld stack %lld stack_bad %lld stack_we %lld\n",
               nmax, st->p_count, st->odd_rank_P, st->psc, st->psc_N, st->viol_a, st->viol_b,
               st->oae, st->oae_in_N, st->eao_bad, st->meld2_count, st->meld2_bad,
               st->stack_count, st->stack_bad, st->stack_with_empty);
    }

    fprintf(stderr, "MARK before calib\n"); calib_rectair("R^1_{3,2}", 3, 2, 1, 3); fprintf(stderr, "MARK calib1 done\n");
    calib_rectair("R^3_{5,4}", 5, 4, 3, 3);
    calib_rectair("R^2_{4,3}", 4, 3, 2, 2);
    calib_rectair("R^4_{6,5}", 6, 5, 4, 5);
    fprintf(stderr, "MARK before prop10\n"); calib_prop10(); fprintf(stderr, "MARK prop10 done\n");
    fprintf(stderr, "MARK before thm11\n"); calib_thm11(); fprintf(stderr, "MARK thm11 done\n");
    printf("CALIB-FAILS: %lld\n", calib_fails);
    return 0;
}
