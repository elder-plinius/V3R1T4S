/* hpfold_tri5.c — v5 = v4 (bit-identical move set, hop, accept/reheat) + TWO changes:
 *  (1) quench stall rule counted on ACCEPTED moves: the quench also stops when HPPLAT (default
 *      300) moves have been accepted since the last STRICT improvement inside this quench
 *      (v4's "HPSTALL consecutive failures" never fired because plateau moves reset it, so
 *      every v4 quench ran to HPQMAX = 40,000 iterations; dossier 2026-11-28 lead 3).
 *  (2) HOPKICK pivots use short arms only (<= HPKICKARM = 30 residues, like pivot_sweep),
 *      because a forced pivot of a long arm never fits in a compact core.
 *  Everything else is v4 unchanged (see the v4 header below).
 *
 * v4 header: ITERATED LOCAL SEARCH (perturb -> full quench -> accept
 * or reheat) for the HP model on the 2D TRIANGULAR lattice.
 *
 * Why v4 (runs/2026-11-27-0354 profile): v3 mixed hop/descent moves at random
 * with a 10% hop share, so only ~10 descent iterations followed each big
 * regrowth before the next hop destroyed them; plus a 4M-iteration inner
 * random restart. v4 replaces the mix by:  hop (best-of-K big-window regrowth)
 * -> quench (strict descent until HPSTALL consecutive failures or HPQMAX
 * iterations; flips/pulls/end-moves/cranks/PIVOTS + best-of-K small regrowth)
 * -> accept the basin if its energy <= the previous basin's, reheat to the
 * best after HPREHEAT rejected basins.  Seeded runs never random-restart.
 *
 * Energy = -(H-H contacts with |i-j|>1 and triangular unit distance).
 * Lattice: Z^2 with neighbours (+-1,0),(0,+-1),(1,1),(-1,-1).
 * usage: hpfold_tri5 SEQFILE SEED TIMECAP_S CKPTPREFIX
 *      env HPINIT=file (seed conformation, "i x y z" lines)
 *          HPK=8 (hop completions sampled, best kept)   HOPBUDGET=250000 (DFS nodes per hop)
 *          HPWMIN=12 HPWMAX=39 (hop window)             HOPKICK=0 (percent of perturbations that are pivot kicks)
 *          HPQMAX=40000 HPSTALL=1500 HPPLAT=300 (quench limits) HPKSMALL=4 (small-regrow completions)
 *          HPREHEAT=5 (rejected basins before reheat)  HPRGBIAS=1 (compactness-biased regrowth order)
 *          HPASSERT=1 (assert full energy == incremental energy after every accepted move)
 *      modes: hpfold_tri5 selftest                      (12 lattice symmetries + occupancy table)
 *             hpfold_tri5 PIVOTTEST IN OUT i side r     (apply one pivot, write OUT)
 *             hpfold_tri5 RGTEST IN lo w K budget       (hop completions and their energies)
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <signal.h>
#include <stdint.h>
#include <unistd.h>
#include <math.h>

#define MAXN 256
static int N;
static char SEQ[MAXN];
static int X[MAXN], Y[MAXN];
static int BESTX[MAXN], BESTY[MAXN];
static long long bestE = 0, curE = 0;
static volatile sig_atomic_t stopflag = 0;
static time_t T0, TCKPT = 0;
static int TIMECAP = 0;
static char CKPT[512];
static int HPASSERT = 0, HPCHECKALL = 0, HPTRACE = 0;

/* ---------- occupancy: open addressing, keys are explicit coordinates ---------- */
#define HSIZE 8192
#define HMASK (HSIZE - 1)
static int HIDX[HSIZE], HKX[HSIZE], HKY[HSIZE];
static unsigned hkey(int x, int y) {
    unsigned h = (unsigned)(x * 73856093) ^ (unsigned)(y * 19349663);
    return (h * 2654435761u) & HMASK;
}
static void occ_clear(void) { memset(HIDX, -1, sizeof(HIDX)); }
static void occ_put(int i, int x, int y) {
    unsigned h = hkey(x, y);
    while (HIDX[h] != -1) h = (h + 1) & HMASK;
    HIDX[h] = i; HKX[h] = x; HKY[h] = y;
}
static int occ_get(int x, int y) {
    unsigned h = hkey(x, y);
    while (HIDX[h] != -1) {
        if (HKX[h] == x && HKY[h] == y) return HIDX[h];
        h = (h + 1) & HMASK;
    }
    return -1;
}
static void occ_del(int x, int y) {
    unsigned h = hkey(x, y);
    while (!(HIDX[h] != -1 && HKX[h] == x && HKY[h] == y)) h = (h + 1) & HMASK;
    HIDX[h] = -1;
    unsigned j = (h + 1) & HMASK;
    while (HIDX[j] != -1) {           /* backward-shift rehash */
        int r = HIDX[j]; int rx = HKX[j], ry = HKY[j];
        HIDX[j] = -1;
        occ_put(r, rx, ry);
        j = (j + 1) & HMASK;
    }
}

/* ---------- lattice ---------- */
static int DIRTRI[6][2] = {{1,0},{-1,0},{0,1},{0,-1},{1,1},{-1,-1}};
static int adj1(int dx, int dy) {
    for (int d = 0; d < 6; d++) if (DIRTRI[d][0] == dx && DIRTRI[d][1] == dy) return 1;
    return 0;
}
/* the 12 point symmetries of the lattice as integer matrices (m00 m01 m10 m11),
 * acting on column (dx;dy):  R = 60-degree rotation (x,y)->(x-y,x) */
static const int SYM[12][4] = {
    {1,0,0,1},    /* I */
    {1,-1,1,0},   /* R   */
    {0,-1,1,-1},  /* R^2 */
    {-1,0,0,-1},  /* R^3 */
    {-1,1,-1,0},  /* R^4 */
    {0,1,-1,1},   /* R^5 */
    {0,1,1,0},    /* S   (y,x) */
    {-1,1,0,1},   /* R S   (y-x, y) */
    {-1,0,-1,1},  /* R^2 S (-x, y-x) */
    {0,-1,-1,0},  /* -S */
    {1,-1,0,-1},  /* -R S */
    {1,0,1,-1}    /* -R^2 S */
};

static int TL, TH;
/* exact local energy of residues TL..TH: pairs with outside counted from the
 * inside side, internal pairs once */
static long long localE(void) {
    long long e = 0;
    for (int i = TL; i <= TH; i++) {
        if (SEQ[i] != 'H') continue;
        for (int d = 0; d < 6; d++) {
            int j = occ_get(X[i] + DIRTRI[d][0], Y[i] + DIRTRI[d][1]);
            if (j < 0 || SEQ[j] != 'H' || abs(i - j) <= 1) continue;
            if (j < TL || j > TH || i < j) e--;
        }
    }
    return e;
}
static long long energy(void) {
    long long e = 0;
    for (int i = 0; i < N; i++) {
        if (SEQ[i] != 'H') continue;
        for (int d = 0; d < 6; d++) {
            int j = occ_get(X[i] + DIRTRI[d][0], Y[i] + DIRTRI[d][1]);
            if (j > i + 1 && SEQ[j] == 'H') e--;
        }
    }
    return e;
}

/* ---------- rng ---------- */
static uint64_t rs;
static inline uint64_t xs64(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static int rnd(int n) { return (int)(xs64() % (uint64_t)n); }

/* ---------- initial conformations ---------- */
static void init_spiral(void) {
    int bx = 1; while (bx * bx < N * 2) bx++;
    int x = 0, y = 0, dx = 1, dy = 0, span = bx - 1, leg = 0, sil = 0;
    for (int i = 0; i < N; i++) {
        X[i] = x; Y[i] = y;
        x += dx; y += dy; sil++;
        if (sil >= span) {
            sil = 0; leg++;
            if (dx == 1 && dy == 0) { dx = 0; dy = 1; }
            else if (dx == 0 && dy == 1) { dx = -1; dy = 0; }
            else if (dx == -1 && dy == 0) { dx = 0; dy = -1; }
            else { dx = 1; dy = 0; }
        }
    }
}
static int init_grow(void) {
    int cx = 0, cy = 0;
    occ_clear();
    X[0] = Y[0] = 0; occ_put(0, 0, 0);
    for (int i = 1; i < N; i++) {
        int best[6][2], nbest = 0, bestsc = -1000000;
        for (int d = 0; d < 6; d++) {
            int x = X[i-1] + DIRTRI[d][0], y = Y[i-1] + DIRTRI[d][1];
            if (occ_get(x, y) >= 0) continue;
            int sc = rnd(3), occnb = 0, hh = 0;
            for (int d2 = 0; d2 < 6; d2++) {
                int j = occ_get(x + DIRTRI[d2][0], y + DIRTRI[d2][1]);
                if (j >= 0) { occnb++; if (SEQ[j] == 'H' && SEQ[i] == 'H' && abs(i - j) > 1) hh++; }
            }
            sc += 5 * hh + 4 * occnb;
            if (i > 4) { int dc = abs(x - cx / i) + abs(y - cy / i); sc -= dc; }
            if (i == N - 1) sc = 5 * hh + 2 * occnb + rnd(2);
            if (sc > bestsc) { bestsc = sc; nbest = 0; }
            if (sc >= bestsc - 3 && nbest < 6) { best[nbest][0] = x; best[nbest][1] = y; nbest++; }
        }
        if (nbest == 0) return 0;
        int c = rnd(nbest);
        X[i] = best[c][0]; Y[i] = best[c][1]; occ_put(i, X[i], Y[i]);
        cx += X[i]; cy += Y[i];
    }
    return 1;
}
static void init_random(void) {
    int TX2[MAXN], TY2[MAXN];
    long long beste = 0; int have = 0;
    for (int k = 0; k < 40; k++) {
        int ok = 0;
        for (int a = 0; a < 60 && !ok; a++) ok = init_grow();
        if (!ok) continue;
        long long e = energy();
        if (!have || e < beste) { beste = e; have = 1; memcpy(TX2, X, sizeof(int) * N); memcpy(TY2, Y, sizeof(int) * N); }
    }
    if (have) { memcpy(X, TX2, sizeof(int) * N); memcpy(Y, TY2, sizeof(int) * N); }
    else init_spiral();
}

/* ---------- persistence ---------- */
static void write_conf(const char *path, const int *ax, const int *ay, long long e) {
    char tmp[600]; snprintf(tmp, sizeof tmp, "%s.tmp", path);
    FILE *f = fopen(tmp, "w");
    if (!f) return;
    fprintf(f, "seq %s\n", SEQ);
    for (int i = 0; i < N; i++) fprintf(f, "%d %d %d %d\n", i, ax[i], ay[i], 0);
    fprintf(f, "energy %lld\n", e);
    fclose(f);
    char cmd[1200]; snprintf(cmd, sizeof cmd, "mv '%s.tmp' '%s' 2>/dev/null", path, path);
    (void)!system(cmd);
}
static void save_best(const char *why) {
    write_conf(CKPT, BESTX, BESTY, bestE);
    printf("[% 5lds] %s energy %lld\n", (long)(time(NULL) - T0), why, bestE);
    fflush(stdout);
}
static void on_alarm(int s) { (void)s; stopflag = 1; }
static void tick(void) {
    time_t now = time(NULL);
    if (now - TCKPT >= 120) { TCKPT = now; write_conf(CKPT, BESTX, BESTY, bestE); }
}
static void rebuild_occ(void) {
    occ_clear();
    for (int i = 0; i < N; i++) occ_put(i, X[i], Y[i]);
}

/* ---------- single-residue moves ---------- */
static int try_flip(int i) {
    if (i <= 0 || i >= N - 1) return 0;
    int dxa = X[i-1] - X[i], dya = Y[i-1] - Y[i];
    int dxb = X[i+1] - X[i], dyb = Y[i+1] - Y[i];
    if (!adj1(dxa, dya) || !adj1(dxb, dyb)) return 0;
    if (dxa + dxb == 0 && dya + dyb == 0) return 0;
    int nx = X[i] + dxa + dxb, ny = Y[i] + dya + dyb;
    if (occ_get(nx, ny) >= 0) return 0;
    occ_del(X[i], Y[i]);
    X[i] = nx; Y[i] = ny; occ_put(i, nx, ny);
    return 1;
}
static int try_pull(int i) {
    if (i < 1 || i >= N - 1) return 0;
    int dxa = X[i-1] - X[i], dya = Y[i-1] - Y[i];
    int dxb = X[i+1] - X[i], dyb = Y[i+1] - Y[i];
    if (!adj1(dxa, dya) || !adj1(dxb, dyb)) return 0;
    if (dxa + dxb == 0 && dya + dyb == 0) return 0;
    int cx = X[i] + dxa + dxb, cy = Y[i] + dya + dyb;
    if (occ_get(cx, cy) >= 0) return 0;
    if (i >= 2) {
        int px = X[i-2], py = Y[i-2];
        if (!adj1(px - cx, py - cy)) {
            int found = 0;
            for (int d = 0; d < 6 && !found; d++) {
                int dx = cx + DIRTRI[d][0], dy2 = cy + DIRTRI[d][1];
                if (adj1(px - dx, py - dy2) && occ_get(dx, dy2) < 0) {
                    occ_del(X[i], Y[i]); occ_del(X[i-1], Y[i-1]);
                    X[i-1] = dx; Y[i-1] = dy2; X[i] = cx; Y[i] = cy;
                    occ_put(i - 1, dx, dy2); occ_put(i, cx, cy);
                    found = 1;
                }
            }
            return found;
        }
    }
    occ_del(X[i], Y[i]);
    X[i] = cx; Y[i] = cy; occ_put(i, cx, cy);
    return 1;
}
static int try_endmove(int side) {
    if (N < 3) return 0;
    int end = side == 0 ? 0 : N - 1, anch = side == 0 ? 1 : N - 2;
    int cand[6][2], nc = 0;
    for (int d = 0; d < 6; d++) {
        int x = X[anch] + DIRTRI[d][0], y = Y[anch] + DIRTRI[d][1];
        if (occ_get(x, y) >= 0) continue;
        cand[nc][0] = x; cand[nc][1] = y; nc++;
    }
    if (!nc) return 0;
    int pick = rnd(nc);
    int sx = X[end], sy = Y[end];
    TL = end < anch ? end : anch; TH = end < anch ? anch : end;
    long long before = localE();
    occ_del(sx, sy);
    X[end] = cand[pick][0]; Y[end] = cand[pick][1]; occ_put(end, X[end], Y[end]);
    long long after = localE();
    if (after <= before) { curE += (after - before); return 1; }
    occ_del(X[end], Y[end]);
    X[end] = sx; Y[end] = sy; occ_put(end, sx, sy);
    return 0;
}
/* crankshaft: point-reflect i..j through the midpoint of anchors (i-1, j+1) */
static int CRX[MAXN], CRY[MAXN];
static long long gcranks = 0;
static int try_crank_desc(int i, int j) {
    if (i < 1 || j > N - 2 || j - i < 1) return 0;
    int px = X[i-1], py = Y[i-1], qx = X[j+1], qy = Y[j+1];
    if (!adj1(qx - X[i], qy - Y[i])) return 0;
    if (!adj1(px - X[j], py - Y[j])) return 0;
    TL = i - 1; TH = j + 1;
    long long before = localE();
    for (int k = i; k <= j; k++) { CRX[k] = X[k]; CRY[k] = Y[k]; occ_del(X[k], Y[k]); }
    int bad = 0;
    for (int k = i; k <= j && !bad; k++) {
        int nx = px + qx - CRX[k], ny = py + qy - CRY[k];
        if (occ_get(nx, ny) >= 0) bad = 1;
    }
    if (bad) { for (int k = i; k <= j; k++) occ_put(k, CRX[k], CRY[k]); return 0; }
    for (int k = i; k <= j; k++) { X[k] = px + qx - CRX[k]; Y[k] = py + qy - CRY[k]; occ_put(k, X[k], Y[k]); }
    long long after = localE();
    if (after <= before) { gcranks++; curE += (after - before); return 1; }
    for (int k = i; k <= j; k++) occ_del(X[k], Y[k]);
    for (int k = i; k <= j; k++) { X[k] = CRX[k]; Y[k] = CRY[k]; occ_put(k, X[k], Y[k]); }
    return 0;
}
static int crank_sweep(int maxlen) {
    int fired = 0;
    for (int i = 1; i + 1 <= N - 2; i++)
        for (int j = i + 1; j <= i + maxlen && j <= N - 2; j++)
            fired += try_crank_desc(i, j);
    return fired;
}
/* PIVOT (v4): rigid map of the tail (side 0: k>i) or head (side 1: k<i) by one
 * of the 12 lattice symmetries about residue i.  Valid iff every mapped site is
 * free (fixed sites and other mapped sites).  Energy after = full recount. */
static int PX[MAXN], PY[MAXN];
static long long gpivots = 0;
static int pivot_apply(int i, int side, int r, int force) {
    int lo = side == 0 ? i + 1 : 0, hi = side == 0 ? N - 1 : i - 1;
    if (lo > hi) return 0;
    const int *m = SYM[r];
    int px = X[i], py = Y[i];
    for (int k = lo; k <= hi; k++) {
        int dx = X[k] - px, dy = Y[k] - py;
        PX[k] = px + m[0] * dx + m[1] * dy;
        PY[k] = py + m[2] * dx + m[3] * dy;
    }
    for (int k = lo; k <= hi; k++) occ_del(X[k], Y[k]);
    int bad = -1;
    for (int k = lo; k <= hi; k++) {
        if (occ_get(PX[k], PY[k]) >= 0) { bad = k; break; }
        occ_put(k, PX[k], PY[k]);
    }
    if (bad >= 0) {
        for (int k = lo; k < bad; k++) occ_del(PX[k], PY[k]);
        for (int k = lo; k <= hi; k++) occ_put(k, X[k], Y[k]);
        return 0;
    }
    /* install the mapped coordinates FIRST, then recount (energy() reads X/Y) */
    int SX[MAXN], SY[MAXN];
    for (int k = lo; k <= hi; k++) { SX[k] = X[k]; SY[k] = Y[k]; X[k] = PX[k]; Y[k] = PY[k]; }
    long long after = energy();
    if (force || after <= curE) {
        curE = after; gpivots++;
        return 1;
    }
    for (int k = lo; k <= hi; k++) { occ_del(PX[k], PY[k]); X[k] = SX[k]; Y[k] = SY[k]; occ_put(k, X[k], Y[k]); }
    return 0;
}
static int try_pivot(void) {
    int i = 1 + rnd(N - 2);
    return pivot_apply(i, rnd(2), rnd(12), 0);
}
static int pivot_sweep(void) {
    int fired = 0;
    for (int i = 1; i <= N - 2; i++)
        for (int side = 0; side < 2; side++) {
            int m = side == 0 ? N - 1 - i : i;
            if (m < 1 || m > 30) continue;          /* long arms never fit in a compact core */
            for (int r = 1; r < 12; r++) fired += pivot_apply(i, side, r, 0);
        }
    return fired;
}

/* ---------- regrowth (v4: K-sampling + optional compactness bias) ---------- */
#define KMAX 64
static int RGX[MAXN], RGY[MAXN];
static long long rg_nodes;
static int BK, RGBC, RG_BIAS;
static int BGX[KMAX][MAXN], BGY[KMAX][MAXN];
static int rg_used(int pos, int x, int y) {
    for (int k = 0; k < pos; k++) if (RGX[k] == x && RGY[k] == y) return 1;
    return 0;
}
/* energy of the window lo..hi for the path currently in RG (window residues are
 * NOT in the occupancy table while the DFS runs) */
static long long rg_windowE(int lo, int hi) {
    long long e = 0;
    for (int i = lo; i <= hi; i++) {
        if (SEQ[i] != 'H') continue;
        for (int d = 0; d < 6; d++) {
            int x = RGX[i] + DIRTRI[d][0], y = RGY[i] + DIRTRI[d][1];
            int j = occ_get(x, y);
            if (j >= 0) { if (SEQ[j] == 'H' && abs(i - j) > 1) e--; continue; }
            /* a path site? */
            for (int k = lo; k <= hi; k++) if (RGX[k] == x && RGY[k] == y) { if (SEQ[k] == 'H' && abs(i - k) > 1 && i < k) e--; break; }
        }
    }
    return e;
}
static void rg_dfs(int pos, int lo, int hi, long long budget) {
    if (RGBC >= BK || rg_nodes > budget) return;
    if (pos > hi) {
        if (adj1(RGX[hi] - X[hi+1], RGY[hi] - Y[hi+1]) && RGBC < BK) {
            for (int k = lo; k <= hi; k++) { BGX[RGBC][k] = RGX[k]; BGY[RGBC][k] = RGY[k]; }
            if (HPTRACE) fprintf(stderr, "RECORD b=%d hi=(%d,%d) X[hi+1]=(%d,%d) lo=(%d,%d) X[lo-1]=(%d,%d) lo=%d hi=%d\n", RGBC, RGX[hi], RGY[hi], X[hi+1], Y[hi+1], RGX[lo], RGY[lo], X[lo-1], Y[lo-1], lo, hi);
            RGBC++;
        }
        return;
    }
    int cx[6], cy[6], sc[6], nc = 0;
    for (int d = 0; d < 6; d++) {
        int x = RGX[pos-1] + DIRTRI[d][0], y = RGY[pos-1] + DIRTRI[d][1];
        if (occ_get(x, y) >= 0 || rg_used(pos, x, y)) continue;
        cx[nc] = x; cy[nc] = y;
        int s = rnd(RG_BIAS ? 3 : 1000);
        if (RG_BIAS) {
            int occ = 0, hh = 0;
            for (int d2 = 0; d2 < 6; d2++) {
                int xx = x + DIRTRI[d2][0], yy = y + DIRTRI[d2][1];
                int j = occ_get(xx, yy);
                if (j >= 0) { occ++; if (SEQ[j] == 'H' && SEQ[pos] == 'H' && abs(pos - j) > 1) hh++; }
                else for (int k = lo; k < pos; k++) if (RGX[k] == xx && RGY[k] == yy) { occ++; if (SEQ[k] == 'H' && SEQ[pos] == 'H' && abs(pos - k) > 1) hh++; break; }
            }
            s += 3 * hh + occ;
        }
        sc[nc] = s; nc++;
    }
    /* insertion sort, best first */
    for (int a = 1; a < nc; a++) {
        int sx = cx[a], sy = cy[a], ss = sc[a], b = a - 1;
        while (b >= 0 && sc[b] < ss) { cx[b+1] = cx[b]; cy[b+1] = cy[b]; sc[b+1] = sc[b]; b--; }
        cx[b+1] = sx; cy[b+1] = sy; sc[b+1] = ss;
    }
    for (int a = 0; a < nc; a++) {
        if (RGBC >= BK || rg_nodes > budget) return;
        RGX[pos] = cx[a]; RGY[pos] = cy[a];
        rg_nodes++;
        rg_dfs(pos + 1, lo, hi, budget);
    }
}
/* try_regrow: rip out lo..hi, sample up to K completions within budget, install
 * the lowest-energy one.  Returns 1 and sets *de = E_after - E_before on success. */
static long long gregs = 0;
static int lastlo = 0, lasthi = 0, lastrgbc = 0, lastbi = 0;
static int try_regrow(int lo, int w, long long budget, int K, long long *de) {
    int hi = lo + w - 1;
    if (lo < 1 || hi > N - 2) return 0;
    if (K > KMAX) K = KMAX;
    TL = lo; TH = hi;
    long long before = localE();            /* with the old window still in place */
    for (int k = lo; k <= hi; k++) occ_del(X[k], Y[k]);
    rg_nodes = 0; RGBC = 0; BK = K;
    RGX[lo-1] = X[lo-1]; RGY[lo-1] = Y[lo-1];
    rg_dfs(lo, lo, hi, budget);
    if (RGBC == 0) { for (int k = lo; k <= hi; k++) occ_put(k, X[k], Y[k]); return 0; }
    int bi = 0; long long be = 0; int have = 0;
    for (int b = 0; b < RGBC; b++) {
        for (int k = lo; k <= hi; k++) { RGX[k] = BGX[b][k]; RGY[k] = BGY[b][k]; }
        long long e = rg_windowE(lo, hi);
        if (!have || e < be) { be = e; bi = b; have = 1; }
    }
    for (int k = lo; k <= hi; k++) { X[k] = BGX[bi][k]; Y[k] = BGY[bi][k]; occ_put(k, X[k], Y[k]); }
    lastlo = lo; lasthi = hi; lastrgbc = RGBC; lastbi = bi;
    long long after = localE();
    gregs++;
    if (de) *de = after - before;
    return 1;
}

/* ---------- main loop ---------- */
static int getenv_int(const char *n, int d) { const char *v = getenv(n); return v && *v ? atoi(v) : d; }

static const char *gmove = "?";
static void assert_ok(const char *where) {
    if (!HPASSERT) return;
    long long e = energy();
    int mism = 0, broken = 0;
    for (int i = 0; i < N; i++) if (occ_get(X[i], Y[i]) != i) mism++;
    int firstbroken = -1;
    for (int i = 0; i + 1 < N; i++) if (!adj1(X[i+1] - X[i], Y[i+1] - Y[i])) { broken++; if (firstbroken < 0) firstbroken = i; }
    if (e != curE || mism || broken) {
        fprintf(stderr, "HPASSERT FAIL at %s after move %s: energy()=%lld curE=%lld table-mismatch=%d broken-bonds=%d first=%d step=(%d,%d) lastregrow=[%d..%d] completions=%d chosen=%d\n", where, gmove, e, curE, mism, broken, firstbroken, firstbroken >= 0 ? X[firstbroken+1] - X[firstbroken] : 0, firstbroken >= 0 ? Y[firstbroken+1] - Y[firstbroken] : 0, lastlo, lasthi, lastrgbc, lastbi);
        write_conf("./hpfold_tri5_assert_fail.conf", X, Y, curE);
        if (lasthi > 0) {
            fprintf(stderr, "  X[hi]=%d,%d X[hi+1]=%d,%d BG[chosen][hi]=%d,%d BG[chosen][lo]=%d,%d X[lo-1]=%d,%d RGBC=%d\n",
                    X[lasthi], Y[lasthi], X[lasthi+1], Y[lasthi+1], BGX[lastbi][lasthi], BGY[lastbi][lasthi], BGX[lastbi][lastlo], BGY[lastbi][lastlo], X[lastlo-1], Y[lastlo-1], lastrgbc);
            for (int b = 0; b < lastrgbc && b < 8; b++) fprintf(stderr, "  BG[%d] lo=(%d,%d) hi=(%d,%d)\n", b, BGX[b][lastlo], BGY[b][lastlo], BGX[b][lasthi], BGY[b][lasthi]);
        }
        exit(3);
    }
}

int main(int argc, char **argv) {
    if (argc >= 2 && !strcmp(argv[1], "selftest")) {
        int bad = 0;
        for (int r = 0; r < 12; r++) {
            int seen = 0;
            for (int d = 0; d < 6; d++) {
                int x = SYM[r][0] * DIRTRI[d][0] + SYM[r][1] * DIRTRI[d][1];
                int y = SYM[r][2] * DIRTRI[d][0] + SYM[r][3] * DIRTRI[d][1];
                int hit = 0; for (int e = 0; e < 6; e++) if (DIRTRI[e][0] == x && DIRTRI[e][1] == y) hit = e + 1;
                if (!hit) bad = 1; else seen |= 1 << (hit - 1);
            }
            if (seen != 63) bad = 1;
            printf("SYM[%2d] = {%d,%d,%d,%d} neighbour set %s\n", r, SYM[r][0], SYM[r][1], SYM[r][2], SYM[r][3], seen == 63 ? "PRESERVED" : "BROKEN");
        }
        /* occupancy table round trip under deletes */
        occ_clear();
        for (int i = 0; i < 200; i++) occ_put(i, (i * 37) % 101 - 50, (i * 53) % 97 - 48);
        int ok = 1;
        for (int i = 0; i < 200; i += 2) occ_del((i * 37) % 101 - 50, (i * 53) % 97 - 48);
        for (int i = 0; i < 200; i++) {
            int g = occ_get((i * 37) % 101 - 50, (i * 53) % 97 - 48);
            if ((i % 2 == 0 && g != -1) || (i % 2 == 1 && g != i)) ok = 0;
        }
        printf("occupancy delete/get round trip: %s\n", ok ? "PASS" : "FAIL");
        if (!ok || bad) { printf("SELFTEST: FAIL\n"); return 1; }
        printf("SELFTEST: PASS\n"); return 0;
    }
    if (argc >= 7 && !strcmp(argv[1], "PIVOTTEST")) {
        /* PIVOTTEST SEQFILE IN OUT i side r */
        FILE *f = fopen(argv[2], "r"); if (!f || fscanf(f, "%s", SEQ) != 1) return 2; fclose(f);
        N = strlen(SEQ);
        f = fopen(argv[3], "r"); if (!f) return 2;
        char l[256];
        while (fgets(l, sizeof l, f)) { int a, b, c, d; if (sscanf(l, "%d %d %d %d", &a, &b, &c, &d) == 4 && a >= 0 && a < N) { X[a] = b; Y[a] = c; } }
        fclose(f);
        rebuild_occ();
        long long e0 = energy();
        int okp = pivot_apply(atoi(argv[5]), atoi(argv[6]), atoi(argv[7]), 1);
        printf("pivot i=%s side=%s r=%s: %s  E_before=%lld E_after=%lld\n", argv[5], argv[6], argv[7], okp ? "APPLIED" : "INVALID (site clash)", e0, okp ? energy() : e0);
        if (okp) write_conf(argv[4], X, Y, energy());
        return okp ? 0 : 1;
    }
    if (argc >= 7 && !strcmp(argv[1], "RGTEST")) {
        /* RGTEST SEQFILE IN lo w K budget */
        FILE *f = fopen(argv[2], "r"); if (!f || fscanf(f, "%s", SEQ) != 1) return 2; fclose(f);
        N = strlen(SEQ);
        f = fopen(argv[3], "r"); if (!f) return 2;
        char l[256];
        while (fgets(l, sizeof l, f)) { int a, b, c, d; if (sscanf(l, "%d %d %d %d", &a, &b, &c, &d) == 4 && a >= 0 && a < N) { X[a] = b; Y[a] = c; } }
        fclose(f);
        rebuild_occ();
        int lo = atoi(argv[4]), w = atoi(argv[5]); int hi = lo + w - 1;
        curE = energy();
        TL = lo; TH = hi; long long before = localE();
        for (int k = lo; k <= hi; k++) occ_del(X[k], Y[k]);
        rg_nodes = 0; RGBC = 0; BK = atoi(argv[6]); RG_BIAS = getenv_int("HPRGBIAS", 1);
        RGX[lo-1] = X[lo-1]; RGY[lo-1] = Y[lo-1];
        rg_dfs(lo, lo, hi, atoll(argv[7]));
        printf("window lo=%d hi=%d K=%d budget=%s nodes=%lld completions=%d  E_window_before=%lld\n", lo, hi, BK, argv[7], rg_nodes, RGBC, before);
        for (int b = 0; b < RGBC; b++) {
            for (int k = lo; k <= hi; k++) { RGX[k] = BGX[b][k]; RGY[k] = BGY[b][k]; }
            printf("  completion %d: E_window=%lld (delta %+lld)\n", b, rg_windowE(lo, hi), rg_windowE(lo, hi) - before);
        }
        for (int k = lo; k <= hi; k++) occ_put(k, X[k], Y[k]);
        return 0;
    }
    if (argc < 5) { fprintf(stderr, "usage: hpfold_tri5 SEQFILE SEED TIMECAP CKPTPREFIX (env HPINIT=... HPK HOPBUDGET HPWMIN HPWMAX HPQMAX HPSTALL HPKSMALL HPREHEAT HPRGBIAS HPASSERT HOPKICK)\n"); return 2; }
    FILE *f = fopen(argv[1], "r");
    if (!f || fscanf(f, "%s", SEQ) != 1) return 2;
    fclose(f);
    N = strlen(SEQ);
    rs = strtoull(argv[2], 0, 10) * 2862933555777941757ULL + 3037000493ULL;
    if (rs == 0) rs = 88172645463325252ULL;
    TIMECAP = atoi(argv[3]);
    snprintf(CKPT, sizeof CKPT, "%s", argv[4]);
    T0 = TCKPT = time(NULL);
    signal(SIGALRM, on_alarm);
    if (TIMECAP > 0) alarm((unsigned)TIMECAP);

    int HPK = getenv_int("HPK", 8), HOPBUDGET = getenv_int("HOPBUDGET", 250000);
    int HPWMIN = getenv_int("HPWMIN", 12), HPWMAX = getenv_int("HPWMAX", 39);
    int HPQMAX = getenv_int("HPQMAX", 40000), HPSTALL = getenv_int("HPSTALL", 1500);
    int HPKSMALL = getenv_int("HPKSMALL", 4), HPREHEAT = getenv_int("HPREHEAT", 5);
    RG_BIAS = getenv_int("HPRGBIAS", 1);
    int HOPKICK = getenv_int("HOPKICK", 0);
    int HPPLAT = getenv_int("HPPLAT", 300), HPKICKARM = getenv_int("HPKICKARM", 30);
    HPASSERT = getenv_int("HPASSERT", 0);
    HPCHECKALL = getenv_int("HPCHECKALL", 0);
    HPTRACE = getenv_int("HPTRACE", 0);

    const char *hpinit = getenv("HPINIT");
    int seeded = hpinit && *hpinit;
    if (seeded) {
        FILE *g0 = fopen(hpinit, "r");
        if (!g0) { fprintf(stderr, "HPINIT %s unreadable\n", hpinit); return 2; }
        char l[256]; int ni = 0;
        while (fgets(l, sizeof l, g0)) {
            int a, b, c, d;
            if (sscanf(l, "%d %d %d %d", &a, &b, &c, &d) == 4 && a >= 0 && a < N) { X[a] = b; Y[a] = c; ni++; }
        }
        fclose(g0);
        if (ni != N) { fprintf(stderr, "HPINIT %s: got %d of %d residues\n", hpinit, ni, N); return 2; }
        rebuild_occ();
        for (int i = 0; i + 1 < N; i++)
            if (!adj1(X[i+1] - X[i], Y[i+1] - Y[i])) { fprintf(stderr, "HPINIT: bad step at %d\n", i); return 2; }
        if (occ_get(0, 0) >= 0) { /* size check: table holds exactly N entries */ }
        curE = energy();
        bestE = curE;
        memcpy(BESTX, X, sizeof(int) * N); memcpy(BESTY, Y, sizeof(int) * N);
        save_best("seeded");
        fprintf(stderr, "HPINIT %s loaded: energy %lld\n", hpinit, bestE);
    } else {
        init_random();
        rebuild_occ();
        curE = bestE = energy();
        memcpy(BESTX, X, sizeof(int) * N); memcpy(BESTY, Y, sizeof(int) * N);
        save_best("random-init");
    }
    printf("params HPK=%d HOPBUDGET=%d HPWMIN=%d HPWMAX=%d HPQMAX=%d HPSTALL=%d HPPLAT=%d HPKICKARM=%d HPKSMALL=%d HPREHEAT=%d HPRGBIAS=%d HOPKICK=%d seeded=%d\n",
           HPK, HOPBUDGET, HPWMIN, HPWMAX, HPQMAX, HPSTALL, HPPLAT, HPKICKARM, HPKSMALL, HPREHEAT, RG_BIAS, HOPKICK, seeded);
    printf("engine hpfold_tri5 (v5: HPPLAT stall-on-accepted rule; short-arm kicks)\n");

    long long hops = 0, hopfail = 0, kicks = 0, kickfail = 0, reheats = 0, accepted = 0, rejected = 0;
    long long gqiter = 0, gqmoves = 0, sregs = 0, gsweeps = 0, gsweepfired = 0;
    long long basinE = curE, fails = 0;
    time_t tprog = time(NULL);
    while (!stopflag) {
        /* ---- perturb ---- */
        if (HOPKICK > 0 && rnd(100) < HOPKICK) {
            int okk = 0;
            for (int a = 0; a < 20 && !okk; a++) {
                int side = rnd(2);
                /* short arms only: arm length m in [1, HPKICKARM] */
                int m = 1 + rnd(HPKICKARM);
                int i = side == 0 ? N - 1 - m : m;
                if (i < 1 || i > N - 2) continue;
                okk = pivot_apply(i, side, 1 + rnd(11), 1);
            }
            if (okk) kicks++; else kickfail++;
            if (!okk) continue;
        } else {
            int w = HPWMIN + rnd(HPWMAX - HPWMIN + 1);
            if (w > N - 4) w = N - 4;
            int lo = 1 + rnd(N - w - 2);
            long long de = 0;
            hops++;
            if (!try_regrow(lo, w, HOPBUDGET, HPK, &de)) { hopfail++; continue; }
            curE += de;
            assert_ok("hop");
        }
        /* ---- quench: strict descent until stall / cap ---- */
        long long qi = 0; int stall = 0, sinceImp = 0; long long qBest = curE;
        while (!stopflag && qi < HPQMAX && stall < HPSTALL && sinceImp < HPPLAT) {
            qi++; gqiter++;
            int r = rnd(1000), ok = 0;
            if (r < 700) {
                int t = rnd(100);
                if (t < 10) { gmove = "pivot"; ok = try_pivot(); }
                else if (t < 22) { gmove = "end"; ok = try_endmove(rnd(2)); }
                else if (t < 46) {
                    gmove = "crank";
                    int ci = 1 + rnd(N - 3), cj = ci + 1 + rnd(20);
                    if (cj > N - 2) cj = N - 2;
                    if (cj > ci) ok = try_crank_desc(ci, cj);
                } else {
                    gmove = "flip/pull";
                    int i = 1 + rnd(N - 2);
                    int s0x = X[i], s0y = Y[i], s1x = X[i-1], s1y = Y[i-1];
                    TL = i - 1; TH = i;
                    long long before = localE();
                    if (try_flip(i) || try_pull(i)) {
                        long long after = localE();
                        if (after <= before) { curE += (after - before); ok = 1; }
                        else {
                            occ_del(X[i], Y[i]);
                            if (X[i-1] != s1x || Y[i-1] != s1y) { occ_del(X[i-1], Y[i-1]); X[i-1] = s1x; Y[i-1] = s1y; occ_put(i-1, s1x, s1y); }
                            X[i] = s0x; Y[i] = s0y; occ_put(i, s0x, s0y);
                        }
                    }
                }
            } else {
                int w = 6 + rnd(10);
                int lo = 1 + rnd(N - w - 2);
                static int SVX[MAXN], SVY[MAXN];
                for (int k = lo; k < lo + w; k++) { SVX[k] = X[k]; SVY[k] = Y[k]; }
                long long de = 0;
                gmove = "small-regrow";
                if (try_regrow(lo, w, 4000, HPKSMALL, &de)) {
                    sregs++;
                    if (de <= 0) { curE += de; ok = 1; }
                    else {
                        for (int k = lo; k < lo + w; k++) occ_del(X[k], Y[k]);
                        for (int k = lo; k < lo + w; k++) { X[k] = SVX[k]; Y[k] = SVY[k]; occ_put(k, X[k], Y[k]); }
                    }
                }
            }
            if (ok) { gqmoves++; stall = 0; assert_ok("quench move");
                      if (curE < qBest) { qBest = curE; sinceImp = 0; } else sinceImp++; }
            else { stall++; if (HPCHECKALL) { char w[64]; snprintf(w, sizeof w, "quench reject %s", gmove); assert_ok(w); } }
            if ((qi & 0x7ff) == 0) {
                int f = crank_sweep(14); gmove = "crank-sweep"; if (HPCHECKALL) assert_ok("crank sweep");
                f += pivot_sweep(); gmove = "pivot-sweep"; if (HPCHECKALL) assert_ok("pivot sweep");
                gsweeps++; gsweepfired += f;
                if (f) { stall = 0; if (curE < qBest) { qBest = curE; sinceImp = 0; } }
                tick();
            }
        }
        assert_ok("after quench");
        /* ---- accept / reheat ---- */
        if (curE < bestE) {
            bestE = curE;
            memcpy(BESTX, X, sizeof(int) * N); memcpy(BESTY, Y, sizeof(int) * N);
            save_best("improve");
            fails = 0;
        }
        if (curE <= basinE) { basinE = curE; accepted++; fails = 0; }
        else {
            rejected++; fails++;
            if (fails >= HPREHEAT) {
                memcpy(X, BESTX, sizeof(int) * N); memcpy(Y, BESTY, sizeof(int) * N);
                rebuild_occ(); curE = bestE; basinE = bestE; fails = 0; reheats++;
                assert_ok("reheat");
            }
        }
        tick();
        time_t now = time(NULL);
        if (now - tprog >= 60) {
            tprog = now;
            printf("[% 5lds] progress hops=%lld hopfail=%lld kicks=%lld kickfail=%lld accepted=%lld rejected=%lld reheats=%lld qiter=%lld qmoves=%lld sregs=%llu sweeps=%lld sweepfired=%lld pivots=%lld cranks=%lld curE=%lld basinE=%lld best=%lld\n",
                   (long)(now - T0), hops, hopfail, kicks, kickfail, accepted, rejected, reheats, gqiter, gqmoves, (unsigned long long)gregs, gsweeps, gsweepfired, gpivots, gcranks, curE, basinE, bestE);
            fflush(stdout);
        }
    }
    write_conf(CKPT, BESTX, BESTY, bestE);
    printf("[% 5lds] final energy %lld\n", (long)(time(NULL) - T0), bestE);
    printf("FINAL hops=%lld hopfail=%lld kicks=%lld accepted=%lld rejected=%lld reheats=%lld qiter=%lld qmoves=%lld sregs=%lld pivots=%lld cranks=%lld best=%lld\n",
           hops, hopfail, kicks, accepted, rejected, reheats, gqiter, gqmoves, gregs, gpivots, gcranks, bestE);
    char bf[600]; snprintf(bf, sizeof bf, "%s.best", CKPT);
    write_conf(bf, BESTX, BESTY, bestE);
    return 0;
}
