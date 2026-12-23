/* Sound canonical Brainfuck-constant enumerator, run 2026-12-09-0717.
 *
 * History: the 2026-12-08 evaluator stopped any program whose pointer passed cell 31 and filed it under
 * "illegal", the same bucket as moving left of origin. The page allows an unbounded right tape, so that
 * pruning made its certificate unsound. This program never drops a program for tape position.
 *
 * Design
 *   1. GENERATE THEN EVALUATE. Each complete program runs from a clean tape, so loop bodies may contain
 *      nested loops (the old body-pool design structurally could not).
 *   2. Sliding-window tape: 4096 cells plus a base offset, sliding left by 2048 when the pointer reaches
 *      the right edge. Dropped cells lie >= 2048 left of the pointer and a program of length <= 13 can
 *      move at most 13 cells left, so no dropped cell can ever be read again. This is exactly an
 *      unbounded right tape.
 *   3. Two exact divergence detectors, both without false positives up to a 2^-128 hash collision:
 *      (a) STATE REPEAT: Zobrist hash of the tape contents plus (pc, pointer) in an epoch-tagged table.
 *          A repeated state means the rest of the run is identical, so the program does not halt.
 *      (b) FRONTIER REPEAT: when the pointer enters never-touched territory, the window around it is a
 *          virgin-state iteration. If the same (pc, window) recurs at a later frontier crossing, the
 *          loop repeats the same translated iteration forever: it cannot halt. This decides the
 *          right-marching programs (`+[>+]` and family) that a state repeat never catches.
 *   4. Anything that reaches STEPCAP without halting and without a detector firing is written to CAPLOG
 *      and decided offline by exact_t.c. Nothing is silently dropped.
 *
 * Canonical form (WLOG for minimal length): a run of one character is emitted once (no equal adjacent
 * characters) and no adjacent cancelling pair (+-, -+, ><, <>) is emitted. Merging a repeated run, and
 * deleting a cancelling adjacent pair, each give a strictly shorter program with identical behaviour, so
 * a shortest program can always be taken canonical. Loops may appear anywhere, nested or not.
 *
 * usage: ./enum_sound LMAX wrap|nowrap [count_only|STEPCAP] [STEPCAP]
 * env CAPLOG=file appends one capped program per line.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <stdint.h>

#define WINDOW 4096
#define SHIFT  2048
#define NMAX   256
#define TEXTLEN 16
#define TBLBITS 20
#define TBLSIZE (1u << TBLBITS)

static int mode;
static long stepcap = 200000;

static unsigned char tape[WINDOW];
static unsigned char dirty[WINDOW];
static int  touched[WINDOW]; static int ntouched = 0;
static int  P = 0;
static long base = 0;

static char text[TEXTLEN + 1];
static int  used = 0;
static int  mt[TEXTLEN + 1];

static uint64_t Z[WINDOW][256];
static uint64_t h;
static long run_curmax = 0;   /* max absolute index reached by the program currently executing */

typedef struct { uint64_t h1, h2; int pc, p; unsigned epoch; } Ent;
static Ent *tbl;
static unsigned epoch = 0;

typedef struct { unsigned char w[27]; char ok; } FEnt;
static FEnt front[64];

static long nodes = 0, nhalt = 0, ncap = 0, nleft = 0, nloop_state = 0, nloop_front = 0, nleft_unavail = 0;
static long g_maxreal = 0, g_slides = 0, g_maxreal_halt = 0, cur_maxreal = 0;
static int  best[NMAX];
static char bestprog[NMAX][TEXTLEN + 1];
static double t0, wall = 1e18; static int aborted = 0, countmode = 0;
static FILE *caplog = NULL;

static double now(void) { struct timespec ts; clock_gettime(CLOCK_MONOTONIC, &ts); return ts.tv_sec + ts.tv_nsec/1e9; }

static uint64_t mix64(uint64_t x) { x += 0x9e3779b97f4a7c15ULL; x = (x ^ (x>>30)) * 0xbf58476d1ce4e5b9ULL; x = (x ^ (x>>27)) * 0x94d049bb133111ebULL; return x ^ (x>>31); }

static int run_ok(char last, char c)
{
    if (!last) return 1;
    if (c == last) return 0;
    if ((last=='+'&&c=='-')||(last=='-'&&c=='+')) return 0;
    if ((last=='>'&&c=='<')||(last=='<'&&c=='>')) return 0;
    return 1;
}

static void put(int idx, unsigned char v)
{
    unsigned char o = tape[idx];
    if (o) h ^= Z[idx][o];
    if (v) h ^= Z[idx][v];
    if (!dirty[idx]) { dirty[idx] = 1; if (ntouched < WINDOW) touched[ntouched++] = idx; }
    tape[idx] = v;
}

static void slide(void)
{
    g_slides++;
    for (int i = SHIFT; i < WINDOW; i++) if (tape[i]) { h ^= Z[i][tape[i]]; h ^= Z[i-SHIFT][tape[i]]; }
    memmove(tape, tape + SHIFT, WINDOW - SHIFT);
    memset(tape + (WINDOW - SHIFT), 0, SHIFT);
    memmove(dirty, dirty + SHIFT, WINDOW - SHIFT);
    memset(dirty + (WINDOW - SHIFT), 0, SHIFT);
    int w = 0;
    for (int i = 0; i < ntouched; i++) if (touched[i] >= SHIFT) touched[w++] = touched[i] - SHIFT;
    ntouched = w;
    P -= SHIFT; base += SHIFT;
}

static void clean(void)
{
    for (int i = 0; i < ntouched; i++) { if (tape[touched[i]]) h ^= Z[touched[i]][tape[touched[i]]]; tape[touched[i]] = 0; dirty[touched[i]] = 0; }
    ntouched = 0; P = 0; base = 0; h = 0;
}

static void record(int v, int len)
{
    if (v < 0 || v >= NMAX) return;
    if (len < best[v]) { best[v] = len; memcpy(bestprog[v], text, used); bestprog[v][used] = 0; }
}

/* returns 1 halted, 0 illegal, 2 capped, 3 state-repeat, 4 frontier-repeat */
static int execute(void)
{
    long steps = 0;
    int pc = 0;
    long maxidx = 0;
    run_curmax = 0;
    if (++epoch == 0) { memset(tbl, 0, sizeof(Ent) * TBLSIZE); epoch = 1; }
    memset(front, 0, sizeof front);

    while (pc < used) {
        char c = text[pc];
        if (c == '+') {
            if (mode == 1 && tape[P] == 255) return 0;
            put(P, (unsigned char)((tape[P]+1) & 255)); pc++;
        } else if (c == '-') {
            if (mode == 1 && tape[P] == 0) return 0;
            put(P, (unsigned char)((tape[P]-1) & 255)); pc++;
        } else if (c == '>') {
            if (P+1 >= WINDOW) slide();
            P++; pc++;
            long real = base + P;
            if (real > g_maxreal) g_maxreal = real;
            if (real > run_curmax) run_curmax = real;
            int frontier = (real > maxidx);
            if (frontier) maxidx = real;
            if (frontier && real > 26) {
                /* frontier crossing: compare the 27-cell window at this pc */
                if (P >= 13 && P + 13 < WINDOW && pc < 64) {
                    FEnt *f = &front[pc];
                    unsigned char w[27];
                    memcpy(w, tape + P - 13, 27);
                    if (f->ok && memcmp(f->w, w, 27) == 0) return 4;
                    memcpy(f->w, w, 27); f->ok = 1;
                }
            }
        } else if (c == '<') {
            if (base + P == 0) return 0;   /* genuinely left of origin: illegal per the page */
            if (P == 0) return 5;          /* window cannot extend left: undecided, excluded */
            P--; pc++;
        } else if (c == '[') {
            if (tape[P] == 0) pc = mt[pc];
            pc++;
        } else if (c == ']') {
            if (tape[P] != 0) pc = mt[pc];
            pc++;
        } else return 0;

        if (++steps > 8) {
            uint64_t k = h ^ (uint64_t)(pc * 1000003) ^ ((uint64_t)P << 40);
            uint64_t a = mix64(k), b = mix64(k ^ 0x5bf03635);
            unsigned i = (unsigned)(a & (TBLSIZE - 1));
            for (int probe = 0; probe < 8; probe++) {
                Ent *e = &tbl[(i + probe) & (TBLSIZE - 1)];
                if (e->epoch != epoch) { e->epoch = epoch; e->h1 = a; e->h2 = b; e->pc = pc; e->p = P; break; }
                if (e->h1 == a && e->h2 == b) return 3;
            }
        }
        if (steps > stepcap) return 2;
    }
    return 1;
}

static void evaluate(void)
{
    int stk[TEXTLEN+1], sp = 0, ok = 1;
    memset(mt, 0, sizeof mt);
    for (int i = 0; i < used; i++) {
        if (text[i] == '[') stk[sp++] = i;
        else if (text[i] == ']') { if (!sp) { ok = 0; break; } int j = stk[--sp]; mt[i] = j; mt[j] = i; }
    }
    if (sp) ok = 0;
    if (!ok) return;
    nodes++;
    if (countmode) return;
    clean();
    int r = execute();
    if (r == 1) { nhalt++; record(tape[P], used); if (run_curmax > g_maxreal_halt) g_maxreal_halt = run_curmax; }
    else if (r == 0) nleft++;
    else if (r == 3) nloop_state++;
    else if (r == 4) nloop_front++;
    else if (r == 5) nleft_unavail++;
    else { ncap++; if (caplog) { fwrite(text, 1, used, caplog); fputc('\n', caplog); } }
    if ((nodes & 0x3FFFF) == 0 && now() - t0 > wall) aborted = 1;
}

static void gen(int left, char last, int depth)
{
    if (aborted) return;
    if (left == 0) { if (depth == 0) evaluate(); return; }
    const char *chars = "+-<>";
    for (int i = 0; i < 4; i++) {
        char c = chars[i];
        if (!run_ok(last, c)) continue;
        for (int k = 1; k <= left; k++) {
            for (int q = 0; q < k; q++) text[used+q] = c;
            used += k;
            gen(left - k, c, depth);
            used -= k;
            if (aborted) return;
        }
    }
    if (depth > 0) { text[used++] = ']'; gen(left-1, ']', depth-1); used--; }
    if (left >= 2) { text[used++] = '['; gen(left-1, '[', depth+1); used--; }
}

int main(int argc, char **argv)
{
    if (argc < 3) { fprintf(stderr, "usage: enum_sound LMAX wrap|nowrap [count_only|STEPCAP] [STEPCAP]\n"); return 2; }
    int LMAX = atoi(argv[1]);
    mode = strcmp(argv[2], "nowrap") == 0;
    if (argc > 3) { if (strcmp(argv[3], "count_only") == 0) countmode = 1; else stepcap = atol(argv[3]); }
    if (argc > 4) stepcap = atol(argv[4]);
    { const char *ce = getenv("CAPLOG"); if (ce) { caplog = fopen(ce, "a"); if (!caplog) { perror(ce); return 4; } } }

    uint64_t s = 0x243F6A8885A308D3ULL;
    for (int i = 0; i < WINDOW; i++)
        for (int v = 0; v < 256; v++)
            Z[i][v] = mix64((uint64_t)(v + 1) * 0x9E3779B97F4A7C15ULL + (uint64_t)i * 6364136223846793005ULL + (s += 0x2545F4914F6CDD1DULL));
    tbl = calloc(TBLSIZE, sizeof(Ent));
    if (!tbl) { fprintf(stderr, "no table memory\n"); return 5; }

    for (int i = 0; i < NMAX; i++) best[i] = 1000;
    memset(text, 0, sizeof text);
    t0 = now();

    long tot = 0;
    for (int L = 0; L <= LMAX; L++) {
        used = 0;
        long before = nodes;
        gen(L, 0, 0);
        if (countmode) { printf("L %d programs %ld\n", L, nodes - before); tot += nodes - before; }
    }
    if (countmode) { printf("total programs length <= %d : %ld\n", LMAX, tot); return 0; }

    printf("mode %s LMAX %d stepcap %ld programs %ld halt %ld cap %ld loop_state %ld loop_front %ld left_illegal %ld left_unavail %ld maxreal %ld maxreal_halt %ld slides %ld seconds %.2f aborted %d\n",
           mode ? "nowrap" : "wrap", LMAX, stepcap, nodes, nhalt, ncap, nloop_state, nloop_front, nleft, nleft_unavail, g_maxreal, g_maxreal_halt, g_slides, now()-t0, aborted);
    for (int n = 0; n < NMAX; n++)
        if (best[n] < 1000) printf("n %d len %d prog %s\n", n, best[n], bestprog[n]);
    return 0;
}
