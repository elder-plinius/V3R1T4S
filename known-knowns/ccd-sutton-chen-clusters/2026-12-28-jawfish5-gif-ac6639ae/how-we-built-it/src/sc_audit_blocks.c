/* Sutton-Chen p2 audit: re-evaluate and re-polish every posted CCD point file.
 * Usage: sc_audit BASE_DIR [override_variant override_c]
 * BASE_DIR holds table.<v>.html and points/<v>/<N>.
 * Output: one line per file:
 *   variant N table_E nblocks first_E first_pol_E best_E best_block best_pol_E best_pol_block first_hdr(c/n/m) gmax_first_pol
 * Energies always use the TRUE Doye-Wales 1998 parameters of the variant directory.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <ctype.h>

typedef struct { int n, m; double c; } SCParams;

static double sc_eg(int N, const double *x, const SCParams *p, double *g) {
    double *rho = calloc(N, sizeof(double));
    double *isr = malloc(N * sizeof(double));
    int n = p->n, m = p->m; double c = p->c, Erep = 0.0;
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
    free(rho); free(isr);
    return Erep - c*Eatt;
}

static double gmax_of(int dim, const double *g) { double m = 0; for (int i = 0; i < dim; i++) if (fabs(g[i]) > m) m = fabs(g[i]); return m; }

static double lbfgs(int N, double *x, const SCParams *p, int max_iter, double gtol, double *out_gmax) {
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
    if (out_gmax) *out_gmax = gmax_of(dim, g);
    free(g); free(gn); free(xn); free(q); free(d); free(S); free(Y); free(rm_); free(al);
    return f;
}

/* read whole file into lines (non-blank) */
static int read_lines(const char *path, char ***out) {
    FILE *fp = fopen(path, "r"); if (!fp) return -1;
    char buf[4096]; int cap = 64, n = 0; char **L = malloc(cap*sizeof(char*));
    while (fgets(buf, sizeof buf, fp)) {
        int blank = 1; for (char *s = buf; *s; s++) if (!isspace((unsigned char)*s)) { blank = 0; break; }
        if (blank) continue;
        if (n == cap) { cap *= 2; L = realloc(L, cap*sizeof(char*)); }
        L[n++] = strdup(buf);
    }
    fclose(fp); *out = L; return n;
}

static double table_energy(const char *path, int N) {
    FILE *fp = fopen(path, "r"); if (!fp) { fprintf(stderr, "no table %s\n", path); exit(2); }
    char *all = NULL; size_t sz = 0, cap = 0; char buf[8192];
    while (fgets(buf, sizeof buf, fp)) { size_t l = strlen(buf); if (sz+l+1 > cap) { cap = (sz+l+1)*2; all = realloc(all, cap); } memcpy(all+sz, buf, l+1); sz += l; }
    fclose(fp);
    char *p = NULL;
    for (char *td = strstr(all, "<TD"); td && !p; td = strstr(td + 3, "<TD")) {
        td = strchr(td, '>'); if (!td) break; td++;
        while (*td == ' ') td++;
        if (strncmp(td, "<A ", 3) == 0) { char *h = strstr(td, ">"); if (!h) break; td = h + 1; }
        char *e2; long v = strtol(td, &e2, 10);
        if (e2 != td && v == N && (*e2 == '<' )) { p = td; }
        td--;
    }
    if (!p) { fprintf(stderr, "N %d not in %s\n", N, path); exit(2); }
    p = strstr(p, "</TD>");
    p = strchr(p, '>'); /* first > after </TD> is inside next TD? find next <TD */
    char *td = strstr(p, "<TD"); td = strchr(td, '>'); td++;
    double e = strtod(td, NULL); free(all); return e;
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage\n"); return 1; }
    const char *base = argv[1];
    const char *ov = argc >= 4 ? argv[2] : NULL; double ovc = argc >= 4 ? atof(argv[3]) : 0;
    const char *vars[3] = {"12-6", "9-6", "10-8"};
    SCParams P[3] = {{12, 6, 144.41}, {9, 6, 39.432}, {10, 8, 34.408}};
    for (int vi = 0; vi < 3; vi++) {
        SCParams p = P[vi];
        if (ov && strcmp(ov, vars[vi]) == 0) p.c = ovc;
        char tp[1024]; snprintf(tp, sizeof tp, "%s/table.%s.html", base, vars[vi]);
        for (int N = 3; N <= 80; N++) {
            double Et = table_energy(tp, N);
            char fp[1024]; snprintf(fp, sizeof fp, "%s/points/%s/%d", base, vars[vi], N);
            char **L; int nl = read_lines(fp, &L);
            if (nl < 0) { printf("ERR %s %d\n", vars[vi], N); continue; }
            int nb = nl / (N + 1);
            int rem = nl % (N + 1);
            double hc, hn, hm; { double a, b; sscanf(L[0], "%lf %lf %lf %lf %lf", &a, &hc, &b, &hn, &hm); }
            double firstE = NAN, firstP = NAN, gfirst = NAN;
            double bestE = INFINITY, bestP = INFINITY; int bestEb = -1, bestPb = -1;
            for (int b = 0; b < nb; b++) {
                double x[3*80], xp[3*80]; int ok = 1;
                for (int i = 0; i < N; i++) if (sscanf(L[b*(N+1)+1+i], "%lf %lf %lf", &x[3*i], &x[3*i+1], &x[3*i+2]) != 3) ok = 0;
                if (!ok) continue;
                double E = sc_eg(N, x, &p, NULL);
                memcpy(xp, x, sizeof x);
                double gm; double Ep = lbfgs(N, xp, &p, 2000, 1e-12, &gm);
                if (b == 0) { firstE = E; firstP = Ep; gfirst = gm; }
                if (E < bestE) { bestE = E; bestEb = b + 1; }
                if (Ep < bestP) { bestP = Ep; bestPb = b + 1; }
            }
            printf("%s %d %.4f lines=%d blocks=%d rem=%d hdr=%.3f/%.0f/%.0f first=%.10f firstpol=%.10f gmax=%.2e best=%.10f bestblk=%d bestpol=%.10f bestpolblk=%d\n",
                   vars[vi], N, Et, nl, nb, rem, hc, hn, hm, firstE, firstP, gfirst, bestE, bestEb, bestP, bestPb);
        }
    }
    return 0;
}
