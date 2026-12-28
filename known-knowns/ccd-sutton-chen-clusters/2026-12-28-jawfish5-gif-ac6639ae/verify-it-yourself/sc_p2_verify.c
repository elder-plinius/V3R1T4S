/* Sutton-Chen p2 audit verifier (C99, libm only).
 *
 * Regenerates the audit table object/sc_p2_audit.csv from the CCD baselines downloaded
 * into the external cache and verified against pinned hashes
 * (three CCD table pages and the 234 posted point files) and, with --check, compares it
 * byte for byte with the packaged object and asserts the properties of the 2 failing files and the 1 format defect.
 *
 * Reading rules (documented on the CCD table pages: "The first line contains the values of the
 * parameters ... epsilon, c, a, n and m", followed by N lines of Cartesian coordinates):
 *   - a point file is read as consecutive blocks of (N + 1) non-blank lines: one header + N atoms;
 *   - "parsed" = block 1, the block a reader that loads one structure from the top of the file gets;
 *   - energies always use the true Doye-Wales 1998 parameters of the variant directory, never the
 *     header of the file (the header is recorded only to describe defects);
 *   - reproduced_1e-4 = |parsed_E - table_E| <= 1e-4;
 *   - drop_gt_1e-3 = table_E - polished_E > 1e-3, where polished_E is the lowest polished energy
 *     reached from any block of the file (analytic-gradient L-BFGS).
 *
 * Usage: sc_p2_verify BASE_DIR [--out FILE] [--check OBJECT_CSV] [--override VARIANT C]
 *        sc_p2_verify BASE_DIR --only VARIANT N [--out FILE] [--check OBJECT_CSV]
 *             regenerates one row with the same code and compares it with that row of OBJECT_CSV
 *             (used by the negative controls; the default full run remains the acceptance check)
 *        sc_p2_verify --compare REGENERATED_CSV OBJECT_CSV
 *             byte-for-byte comparison with a table regenerated earlier in the same run
 * Exit status 0 on success, 1 on any failed check.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <ctype.h>

typedef struct { int n, m; double c; } SCParams;
static const char *VARS[3] = {"12-6", "9-6", "10-8"};
static const SCParams TRUEP[3] = {{12, 6, 144.41}, {9, 6, 39.432}, {10, 8, 34.408}};

static double sc_eg(int N, const double *x, const SCParams *p, double *g) {
    double rho[80], isr[80];
    int n = p->n, m = p->m; double c = p->c, Erep = 0.0;
    for (int i = 0; i < N; i++) rho[i] = 0.0;
    if (g) memset(g, 0, sizeof(double) * 3 * N);
    for (int i = 0; i < N; i++) for (int j = i + 1; j < N; j++) {
        double dx = x[3*i]-x[3*j], dy = x[3*i+1]-x[3*j+1], dz = x[3*i+2]-x[3*j+2];
        double r2 = dx*dx+dy*dy+dz*dz, ir2 = 1.0/r2, rm, rn;
        if (m == 6) rm = ir2*ir2*ir2; else { double r4 = ir2*ir2; rm = r4*r4; }
        if (n == 12) rn = rm*rm;
        else if (n == 10) { double r4 = ir2*ir2; rn = r4*r4*ir2; }
        else rn = rm*ir2*sqrt(ir2);
        Erep += rn; rho[i] += rm; rho[j] += rm;
    }
    double Eatt = 0.0;
    for (int i = 0; i < N; i++) { double s = sqrt(rho[i]); Eatt += s; isr[i] = s > 0 ? 1.0/s : 0.0; }
    if (g) for (int i = 0; i < N; i++) for (int j = i + 1; j < N; j++) {
        double dx = x[3*i]-x[3*j], dy = x[3*i+1]-x[3*j+1], dz = x[3*i+2]-x[3*j+2];
        double r2 = dx*dx+dy*dy+dz*dz, ir2 = 1.0/r2, rm, rn;
        if (m == 6) rm = ir2*ir2*ir2; else { double r4 = ir2*ir2; rm = r4*r4; }
        if (n == 12) rn = rm*rm;
        else if (n == 10) { double r4 = ir2*ir2; rn = r4*r4*ir2; }
        else rn = rm*ir2*sqrt(ir2);
        double fac = (-n*rn + 0.5*c*m*(isr[i]+isr[j])*rm) * ir2;
        g[3*i] += fac*dx; g[3*i+1] += fac*dy; g[3*i+2] += fac*dz;
        g[3*j] -= fac*dx; g[3*j+1] -= fac*dy; g[3*j+2] -= fac*dz;
    }
    return Erep - c*Eatt;
}

static double gmax_of(int dim, const double *g) { double m = 0; for (int i = 0; i < dim; i++) if (fabs(g[i]) > m) m = fabs(g[i]); return m; }

/* L-BFGS (history 10) with Armijo backtracking; returns the final energy. */
static double lbfgs(int N, double *x, const SCParams *p, int max_iter, double gtol) {
    int dim = 3*N, M = 10;
    double *g = malloc(8*dim), *gn = malloc(8*dim), *xn = malloc(8*dim), *q = malloc(8*dim), *d = malloc(8*dim);
    double *S = calloc(M*dim, 8), *Y = calloc(M*dim, 8), *rm_ = calloc(M, 8), *al = calloc(M, 8);
    double f = sc_eg(N, x, p, g);
    int hist = 0, head = 0;
    for (int it = 0; it < max_iter; it++) {
        if (gmax_of(dim, g) < gtol) break;
        memcpy(q, g, 8*dim);
        for (int k = hist-1; k >= 0; k--) {
            int idx = (head - hist + k + M*100) % M;
            double dot = 0; for (int i = 0; i < dim; i++) dot += S[idx*dim+i]*q[i];
            al[k] = rm_[idx]*dot;
            for (int i = 0; i < dim; i++) q[i] -= al[k]*Y[idx*dim+i];
        }
        double gamma = 1.0;
        if (hist > 0) {
            int last = (head-1+M)%M; double sy = 0, yy = 0;
            for (int i = 0; i < dim; i++) { sy += S[last*dim+i]*Y[last*dim+i]; yy += Y[last*dim+i]*Y[last*dim+i]; }
            if (yy > 1e-30 && sy > 0) gamma = sy/yy;
        } else { double s = 0; for (int i = 0; i < dim; i++) s += g[i]*g[i]; gamma = 1.0/(sqrt(s)+1.0); }
        for (int i = 0; i < dim; i++) d[i] = gamma*q[i];
        for (int k = 0; k < hist; k++) {
            int idx = (head - hist + k + M*100) % M;
            double dot = 0; for (int i = 0; i < dim; i++) dot += Y[idx*dim+i]*d[i];
            double beta = rm_[idx]*dot;
            for (int i = 0; i < dim; i++) d[i] += S[idx*dim+i]*(al[k]-beta);
        }
        for (int i = 0; i < dim; i++) d[i] = -d[i];
        double dg = 0; for (int i = 0; i < dim; i++) dg += d[i]*g[i];
        if (dg >= 0) { for (int i = 0; i < dim; i++) d[i] = -g[i]; dg = 0; for (int i = 0; i < dim; i++) dg += d[i]*g[i]; hist = 0; }
        double md = gmax_of(dim, d);
        double step = md > 0.2 ? 0.2/md : 1.0;
        double fn = f; int acc = 0;
        for (int ls = 0; ls < 40; ls++) {
            for (int i = 0; i < dim; i++) xn[i] = x[i] + step*d[i];
            fn = sc_eg(N, xn, p, gn);
            if (isfinite(fn) && fn <= f + 1e-4*step*dg) { acc = 1; break; }
            step *= 0.5;
        }
        if (!acc) break;
        double sy = 0;
        for (int i = 0; i < dim; i++) { S[head*dim+i] = xn[i]-x[i]; Y[head*dim+i] = gn[i]-g[i]; sy += S[head*dim+i]*Y[head*dim+i]; }
        if (sy > 1e-30) { rm_[head] = 1.0/sy; head = (head+1)%M; if (hist < M) hist++; } else hist = 0;
        memcpy(x, xn, 8*dim); memcpy(g, gn, 8*dim); f = fn;
    }
    free(g); free(gn); free(xn); free(q); free(d); free(S); free(Y); free(rm_); free(al);
    return f;
}

static char *slurp(const char *path) {
    FILE *fp = fopen(path, "rb"); if (!fp) return NULL;
    size_t sz = 0, cap = 65536; char *all = malloc(cap);
    size_t r;
    while ((r = fread(all + sz, 1, cap - sz - 1, fp)) > 0) { sz += r; if (sz + 1 >= cap) { cap *= 2; all = realloc(all, cap); } }
    fclose(fp); all[sz] = 0; return all;
}

/* Table pages lay out two (N, energy) pairs per row; scan every cell for the integer N. */
static double table_energy(const char *path, int N) {
    char *all = slurp(path);
    if (!all) { fprintf(stderr, "cannot read table %s\n", path); exit(2); }
    char *p = NULL;
    for (char *td = strstr(all, "<TD"); td && !p; td = strstr(td + 3, "<TD")) {
        td = strchr(td, '>'); if (!td) break; td++;
        while (*td == ' ') td++;
        if (strncmp(td, "<A ", 3) == 0) { char *h = strstr(td, ">"); if (!h) break; td = h + 1; }
        char *e2; long v = strtol(td, &e2, 10);
        if (e2 != td && v == N && *e2 == '<') p = td;
        td--;
    }
    if (!p) { fprintf(stderr, "N %d not in %s\n", N, path); exit(2); }
    p = strstr(p, "</TD>");
    char *td = strstr(p, "<TD"); td = strchr(td, '>'); td++;
    double e = strtod(td, NULL); free(all); return e;
}

typedef struct { int nl; char **L; } Lines;
static Lines read_lines(const char *path) {
    Lines R = {0, NULL};
    char *all = slurp(path);
    if (!all) return R;
    int cap = 64; R.L = malloc(cap * sizeof(char*));
    char *s = all;
    while (*s) {
        char *e = strchr(s, '\n'); if (!e) e = s + strlen(s);
        int blank = 1; for (char *t = s; t < e; t++) if (!isspace((unsigned char)*t)) { blank = 0; break; }
        if (!blank) { if (R.nl == cap) { cap *= 2; R.L = realloc(R.L, cap*sizeof(char*)); } R.L[R.nl++] = s; }
        if (*e) { *e = 0; s = e + 1; } else break;
    }
    return R;
}

typedef struct {
    int lines, blocks, rem;
    double hc, hn, hm;           /* header of block 1: c, n, m */
    double firstE, firstP;       /* block 1 energy and its polished energy */
    double bestE; int bestEb;    /* lowest block energy */
    double bestP; int bestPb;    /* lowest polished energy over blocks */
    double hdrE_first;           /* block 1 energy with the header's own parameters (nan if n=0) */
    double altE[3];              /* block 1 energy under each variant's true parameters */
} FileRes;

static int audit_file(const char *base, int vi, int N, const SCParams *p, FileRes *R) {
    char fp[1024]; snprintf(fp, sizeof fp, "%s/points/%s/%d", base, VARS[vi], N);
    Lines Ls = read_lines(fp);
    if (!Ls.L) { fprintf(stderr, "cannot read %s\n", fp); return -1; }
    memset(R, 0, sizeof *R);
    R->lines = Ls.nl; R->blocks = Ls.nl / (N + 1); R->rem = Ls.nl % (N + 1);
    { double a, b; if (sscanf(Ls.L[0], "%lf %lf %lf %lf %lf", &a, &R->hc, &b, &R->hn, &R->hm) != 5) return -1; }
    R->firstE = R->firstP = NAN; R->bestE = R->bestP = INFINITY; R->bestEb = R->bestPb = -1;
    for (int b = 0; b < R->blocks; b++) {
        double x[3*80], xp[3*80]; int ok = 1;
        for (int i = 0; i < N; i++) if (sscanf(Ls.L[b*(N+1)+1+i], "%lf %lf %lf", &x[3*i], &x[3*i+1], &x[3*i+2]) != 3) ok = 0;
        if (!ok) { fprintf(stderr, "bad coordinate line in %s block %d\n", fp, b+1); return -1; }
        double E = sc_eg(N, x, p, NULL);
        memcpy(xp, x, sizeof x);
        double Ep = lbfgs(N, xp, p, 2000, 1e-12);
        if (Ep > E) Ep = E; /* a polish never reports a higher energy than its start */
        if (b == 0) {
            R->firstE = E; R->firstP = Ep;
            for (int w = 0; w < 3; w++) R->altE[w] = sc_eg(N, x, &TRUEP[w], NULL);
            R->hdrE_first = NAN;
            if (R->hn > 0 && R->hm > 0) { SCParams hp = {(int)llround(R->hn), (int)llround(R->hm), R->hc}; R->hdrE_first = sc_eg(N, x, &hp, NULL); }
        }
        if (E < R->bestE) { R->bestE = E; R->bestEb = b + 1; }
        if (Ep < R->bestP) { R->bestP = Ep; R->bestPb = b + 1; }
    }
    free(Ls.L);
    return R->blocks > 0 ? 0 : -1;
}

static int same_file(const char *a, const char *b) {
    char *x = slurp(a), *y = slurp(b);
    int r = x && y && strcmp(x, y) == 0;
    free(x); free(y); return r;
}

static int same_bytes(const char *path, const char *data, size_t len) {
    FILE *f = fopen(path, "rb");
    if (!f) return 0;
    unsigned char buf[4096]; size_t off = 0, n; int ok = 1;
    while ((n = fread(buf, 1, sizeof buf, f)) > 0) {
        if (off + n > len || memcmp(buf, data + off, n) != 0) { ok = 0; break; }
        off += n;
    }
    if (ferror(f)) ok = 0;
    fclose(f);
    return ok && off == len;
}

static int same_two_files(const char *a, const char *b) {
    FILE *f = fopen(a, "rb");
    if (!f) return 0;
    if (fseek(f, 0, SEEK_END) != 0) { fclose(f); return 0; }
    long n = ftell(f);
    if (n < 0 || fseek(f, 0, SEEK_SET) != 0) { fclose(f); return 0; }
    char *buf = malloc((size_t)n + 1);
    if (!buf) { fclose(f); return 0; }
    size_t got = fread(buf, 1, (size_t)n, f);
    fclose(f);
    int ok = got == (size_t)n && same_bytes(b, buf, got);
    free(buf);
    return ok;
}

/* Compare the single selected audit row with the row of the same key in the object. */
static int same_selected_row(const char *path, const char *csv, const char *v, int N) {
    FILE *f = fopen(path, "rb");
    if (!f) return 0;
    const char *want = strchr(csv, '\n');
    if (!want) { fclose(f); return 0; }
    want++;
    char prefix[64]; snprintf(prefix, sizeof prefix, "%s,%d,", v, N);
    char line[2048]; int matches = 0, ok = 1;
    while (fgets(line, sizeof line, f)) {
        if (!strncmp(line, prefix, strlen(prefix))) {
            matches++;
            if (strcmp(line, want) != 0) ok = 0;
        }
    }
    if (ferror(f)) ok = 0;
    fclose(f);
    return ok && matches == 1;
}

static int failures = 0;
static void check(int cond, const char *msg) {
    printf("  %s: %s\n", cond ? "ok" : "FAILED", msg);
    if (!cond) failures++;
}

int main(int argc, char **argv) {
    if (argc == 4 && !strcmp(argv[1], "--compare")) {
        int same = same_two_files(argv[2], argv[3]);
        printf("byte-for-byte comparison of regenerated table with %s: %s\n", argv[3], same ? "identical" : "DIFFERENT");
        printf(same ? "VERIFY: OK\n" : "VERIFY: FAIL (1 failed)\n");
        return same ? 0 : 1;
    }
    if (argc < 2) { fprintf(stderr, "usage: %s BASE_DIR [--out FILE] [--check OBJECT_CSV] [--override VARIANT C]\n", argv[0]); return 1; }
    const char *base = argv[1], *outp = NULL, *checkp = NULL, *ov = NULL; double ovc = 0;
    int calib_only = 0; const char *probe_v = NULL; int probe_n = 0;
    int only_vi = -1, only_n = 0;
    for (int i = 2; i < argc; i++) {
        if (!strcmp(argv[i], "--out") && i + 1 < argc) outp = argv[++i];
        else if (!strcmp(argv[i], "--check") && i + 1 < argc) checkp = argv[++i];
        else if (!strcmp(argv[i], "--override") && i + 2 < argc) { ov = argv[++i]; ovc = atof(argv[++i]); }
        else if (!strcmp(argv[i], "--calib-only")) calib_only = 1;
        else if (!strcmp(argv[i], "--only") && i + 2 < argc) {
            const char *v = argv[++i]; only_n = atoi(argv[++i]);
            for (int w = 0; w < 3; w++) if (!strcmp(v, VARS[w])) only_vi = w;
            if (only_vi < 0 || only_n < 3 || only_n > 80) { fprintf(stderr, "bad --only selection\n"); return 1; }
        }
        else if (!strcmp(argv[i], "--probe") && i + 2 < argc) { probe_v = argv[++i]; probe_n = atoi(argv[++i]); }
        else { fprintf(stderr, "bad argument %s\n", argv[i]); return 1; }
    }
    static double ET[3][81]; static FileRes FR[3][81];

    /* A selected-row control regenerates its row directly; calibration is part of the full run. */
    if (only_vi < 0) {
    /* calibration on unpolished block-1 energies: first 10 single-block files per variant whose header matches the variant */
    printf("calibration (true Doye-Wales 1998 parameters; >= 10 posted files per variant within 1e-4):\n");
    int calib_fail = 0;
    for (int vi = 0; vi < 3; vi++) {
        SCParams p = TRUEP[vi];
        if (ov && !strcmp(ov, VARS[vi])) p.c = ovc;
        char tp[1024]; snprintf(tp, sizeof tp, "%s/table.%s.html", base, VARS[vi]);
        int cnt = 0, good = 0; double worst = 0;
        for (int N = 3; N <= 80 && cnt < 10; N++) {
            char fp[1024]; snprintf(fp, sizeof fp, "%s/points/%s/%d", base, VARS[vi], N);
            Lines Ls = read_lines(fp);
            if (!Ls.L || Ls.nl != N + 1) { if (Ls.L) free(Ls.L); continue; }
            double a, hc, b, hn, hm;
            if (sscanf(Ls.L[0], "%lf %lf %lf %lf %lf", &a, &hc, &b, &hn, &hm) != 5) { free(Ls.L); continue; }
            if ((int)llround(hn) != TRUEP[vi].n || (int)llround(hm) != TRUEP[vi].m || fabs(hc - TRUEP[vi].c) > 1e-9) { free(Ls.L); continue; }
            double x[3*80]; int ok = 1;
            for (int i = 0; i < N; i++) if (sscanf(Ls.L[1+i], "%lf %lf %lf", &x[3*i], &x[3*i+1], &x[3*i+2]) != 3) ok = 0;
            free(Ls.L);
            if (!ok) continue;
            cnt++;
            double d = fabs(sc_eg(N, x, &p, NULL) - table_energy(tp, N));
            if (d <= 1e-4) good++;
            if (d > worst) worst = d;
        }
        printf("  %s (n=%d m=%d c=%g): %d/%d within 1e-4, max |E - table| = %.2e\n", VARS[vi], TRUEP[vi].n, TRUEP[vi].m,
               ov && !strcmp(ov, VARS[vi]) ? ovc : TRUEP[vi].c, good, cnt, worst);
        if (cnt < 10 || good < cnt) calib_fail++;
    }
    if (calib_fail) { printf("calibration FAILED\n"); return 1; }
    printf("calibration OK\n");
    }
    if (calib_only) return 0;
    if (probe_v) {
        int vi = -1; for (int w = 0; w < 3; w++) if (!strcmp(VARS[w], probe_v)) vi = w;
        if (vi < 0 || probe_n < 3 || probe_n > 80) { fprintf(stderr, "bad probe\n"); return 1; }
        char tp[1024]; snprintf(tp, sizeof tp, "%s/table.%s.html", base, VARS[vi]);
        double Et = table_energy(tp, probe_n); FileRes R;
        if (audit_file(base, vi, probe_n, &TRUEP[vi], &R)) return 1;
        int repro = fabs(R.firstE - Et) <= 1e-4, drop = (Et - R.bestP) > 1e-3;
        printf("probe %s %d: table %.4f parsed %.6f polished %.6f |parsed - table| %.3e reproduced_1e-4 %s drop_gt_1e-3 %s\n",
               VARS[vi], probe_n, Et, R.firstE, R.firstP, fabs(R.firstE - Et), repro ? "yes" : "no", drop ? "yes" : "no");
        return 0;
    }

    for (int vi = 0; vi < 3; vi++) {
        SCParams p = TRUEP[vi];
        if (ov && !strcmp(ov, VARS[vi])) p.c = ovc;
        char tp[1024]; snprintf(tp, sizeof tp, "%s/table.%s.html", base, VARS[vi]);
        for (int N = 3; N <= 80; N++) {
            if (only_vi >= 0 && (vi != only_vi || N != only_n)) continue;
            ET[vi][N] = table_energy(tp, N);
            if (audit_file(base, vi, N, &p, &FR[vi][N]) != 0) { fprintf(stderr, "audit failed for %s %d\n", VARS[vi], N); return 1; }
        }
    }

    /* build the CSV */
    size_t cap = 1 << 16, len = 0; char *csv = malloc(cap);
    len += snprintf(csv + len, cap - len, "variant,N,table_E,parsed_E,polished_E,reproduced_1e-4,drop_gt_1e-3,note\n");
    int nflag_repro = 0, nflag_drop = 0, nrows = 0;
    for (int vi = 0; vi < 3; vi++) for (int N = 3; N <= 80; N++) {
        if (only_vi >= 0 && (vi != only_vi || N != only_n)) continue;
        FileRes *R = &FR[vi][N]; double Et = ET[vi][N];
        int repro = fabs(R->firstE - Et) <= 1e-4;
        int drop = (Et - R->bestP) > 1e-3;
        char note[512] = "";
        int hdr_ok = (int)llround(R->hn) == TRUEP[vi].n && (int)llround(R->hm) == TRUEP[vi].m && fabs(R->hc - TRUEP[vi].c) < 1e-9;
        if (R->blocks == 1 && R->rem == 0 && hdr_ok && repro && !drop) {
            snprintf(note, sizeof note, "single block; header matches variant");
        } else if (!strcmp(VARS[vi], "9-6") && N == 23) {
            char other[1024]; snprintf(other, sizeof other, "%s/points/10-8/23", base);
            char me[1024]; snprintf(me, sizeof me, "%s/points/9-6/23", base);
            snprintf(note, sizeof note, "single block but header is 10-8 (c=%.3f n=%.0f m=%.0f); file byte-identical to 10-8/points/23 = %s; block 1 under 10-8 parameters E=%.6f equals the 10-8 N=23 table value; under true 9-6 parameters not reproduced (diff %+.4f); polish under 9-6 reaches %.6f (table reproduced after polish; no drop)",
                     R->hc, R->hn, R->hm, same_file(me, other) ? "yes" : "no", R->altE[2], R->firstE - Et, R->firstP);
        } else if (!strcmp(VARS[vi], "10-8") && N == 12) {
            snprintf(note, sizeof note, "%d blocks (%d lines); block 1 header n=%.0f m=%.0f (invalid); block 1 coordinates reproduce the table under true 10-8 parameters (diff %+.6f); best block %d E=%.6f; polished %.6f; format defect only; not flagged by p2 energy tests",
                     R->blocks, R->lines, R->hn, R->hm, R->firstE - Et, R->bestEb, R->bestE, R->bestP);
        } else if (!strcmp(VARS[vi], "10-8") && N == 21) {
            snprintf(note, sizeof note, "%d blocks (%d lines; optimization trajectory); block 1 header n=%.0f m=%.0f (invalid); block 1 not reproduced (diff %+.4f); best block %d E=%.6f reproduces the table; block 1 polish reaches %.6f (no drop)",
                     R->blocks, R->lines, R->hn, R->hm, R->firstE - Et, R->bestEb, R->bestE, R->firstP);
        } else {
            snprintf(note, sizeof note, "blocks=%d rem=%d header c=%.3f n=%.0f m=%.0f; best block %d E=%.6f; best polished %.6f",
                     R->blocks, R->rem, R->hc, R->hn, R->hm, R->bestEb, R->bestE, R->bestP);
        }
        if (len + 1024 > cap) { cap *= 2; csv = realloc(csv, cap); }
        len += snprintf(csv + len, cap - len, "%s,%d,%.4f,%.6f,%.6f,%s,%s,%s\n", VARS[vi], N, Et, R->firstE, R->firstP,
                        repro ? "yes" : "no", drop ? "yes" : "no", note);
        nrows++; if (!repro) nflag_repro++; if (drop) nflag_drop++;
    }
    if (only_vi >= 0) {
        if (outp) { FILE *f = fopen(outp, "wb"); if (!f) { perror(outp); free(csv); return 1; } fwrite(csv, 1, len, f); fclose(f); }
        int ok = 1;
        if (checkp) {
            ok = same_selected_row(checkp, csv, VARS[only_vi], only_n);
            printf("byte-for-byte comparison of regenerated row %s,%d with %s: %s\n", VARS[only_vi], only_n, checkp, ok ? "identical" : "DIFFERENT");
        }
        free(csv);
        printf(ok ? "VERIFY: OK (selected row)\n" : "VERIFY: FAIL (1 failed)\n");
        return ok ? 0 : 1;
    }
    printf("rows: %d; not reproduced within 1e-4 (block 1, true parameters): %d; polished drop > 1e-3: %d\n", nrows, nflag_repro, nflag_drop);
    if (outp) { FILE *f = fopen(outp, "wb"); if (!f) { perror(outp); return 1; } fwrite(csv, 1, len, f); fclose(f); }

    if (checkp) {
        int same = same_bytes(checkp, csv, len);
        printf("byte-for-byte comparison of regenerated table with %s: %s\n", checkp, same ? "identical" : "DIFFERENT");
        check(same, "regenerated audit table equals object/sc_p2_audit.csv byte for byte");
        check(nrows == 234, "234 point files audited (3 variants x N = 3..80)");
        /* defect assertions */
        FileRes *A = &FR[1][23]; double ta = ET[1][23];
        char me[1024], other[1024]; snprintf(me, sizeof me, "%s/points/9-6/23", base); snprintf(other, sizeof other, "%s/points/10-8/23", base);
        check(A->blocks == 1 && (int)llround(A->hn) == 10 && (int)llround(A->hm) == 8 && fabs(A->hc - 34.408) < 1e-9, "9-6/points/23: single block with a 10-8 header (c=34.408 n=10 m=8)");
        check(same_file(me, other), "9-6/points/23 is byte-identical to 10-8/points/23");
        check(fabs(A->firstE - ta) > 1e-4, "9-6/points/23: block 1 under true 9-6 parameters is NOT reproduced within 1e-4");
        check(fabs(A->altE[2] - ET[2][23]) <= 1e-4, "9-6/points/23: block 1 under 10-8 parameters reproduces the 10-8 N=23 table value");
        check(fabs(A->firstP - ta) <= 1e-4 && !(ta - A->bestP > 1e-3), "9-6/points/23: polish under 9-6 reaches the table value (no drop > 1e-3)");
        FileRes *B = &FR[2][12]; double tb = ET[2][12];
        check(B->lines == 26 && B->blocks == 2 && (int)llround(B->hn) == 0 && (int)llround(B->hm) == 0, "10-8/points/12: 26 lines = 2 blocks; block 1 header n=0 m=0");
        check(fabs(B->firstE - tb) <= 1e-4 && fabs(B->bestE - tb) <= 1e-4, "10-8/points/12: block 1 and best block both reproduce the table under true 10-8 parameters");
        FileRes *C = &FR[2][21]; double tc = ET[2][21];
        check(C->lines == 176 && C->blocks == 8 && (int)llround(C->hn) == 0 && (int)llround(C->hm) == 0, "10-8/points/21: 176 lines = 8 blocks; block 1 header n=0 m=0");
        check(fabs(C->firstE - tc) > 1e-4, "10-8/points/21: block 1 is NOT reproduced within 1e-4");
        check(fabs(C->bestE - tc) <= 1e-4 && C->bestEb >= 6, "10-8/points/21: a later block (6..8) reproduces the table");
        check(fabs(C->firstP - tc) <= 1e-4 && !(tc - C->bestP > 1e-3), "10-8/points/21: block 1 polish reaches the table value (no drop > 1e-3)");
        check(nflag_repro == 2 && nflag_drop == 0, "exactly 2 files fail reproduction (9-6 N=23, 10-8 N=21) and none drops by > 1e-3");
        int others_clean = 1;
        for (int vi = 0; vi < 3; vi++) for (int N = 3; N <= 80; N++) {
            FileRes *R = &FR[vi][N];
            int special = (vi == 1 && N == 23) || (vi == 2 && N == 12) || (vi == 2 && N == 21);
            if (!special && (R->blocks != 1 || R->rem || (int)llround(R->hn) != TRUEP[vi].n || (int)llround(R->hm) != TRUEP[vi].m)) others_clean = 0;
        }
        check(others_clean, "the other 231 files are single-block with their own variant's header");
    }
    free(csv);
    if (failures) { printf("VERIFY: FAIL (%d failed)\n", failures); return 1; }
    printf("VERIFY: OK\n");
    return 0;
}
