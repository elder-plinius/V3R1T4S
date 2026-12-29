#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <omp.h>

static const double SIG[2][2] = {{1.0, 0.8}, {0.8, 0.88}};
static const double EPS[2][2] = {{1.0, 1.5}, {1.5, 0.5}};
static const double RC_FACTOR = 2.5;

typedef struct {
    int N;
    double H[3][3];
    double *s;
    int *type;
} Cell;

static void invert3x3(const double H[3][3], double inv[3][3], double *det_out) {
    double det = H[0][0]*(H[1][1]*H[2][2] - H[1][2]*H[2][1])
               - H[0][1]*(H[1][0]*H[2][2] - H[1][2]*H[2][0])
               + H[0][2]*(H[1][0]*H[2][1] - H[1][1]*H[2][0]);
    *det_out = det;
    double id = 1.0 / det;
    inv[0][0] =  (H[1][1]*H[2][2] - H[1][2]*H[2][1]) * id;
    inv[0][1] = -(H[0][1]*H[2][2] - H[0][2]*H[2][1]) * id;
    inv[0][2] =  (H[0][1]*H[1][2] - H[0][2]*H[1][1]) * id;
    inv[1][0] = -(H[1][0]*H[2][2] - H[1][2]*H[2][0]) * id;
    inv[1][1] =  (H[0][0]*H[2][2] - H[0][2]*H[2][0]) * id;
    inv[1][2] = -(H[0][0]*H[1][2] - H[0][2]*H[1][0]) * id;
    inv[2][0] =  (H[1][0]*H[2][1] - H[1][1]*H[2][0]) * id;
    inv[2][1] = -(H[0][0]*H[2][1] - H[0][1]*H[2][0]) * id;
    inv[2][2] =  (H[0][0]*H[1][1] - H[0][1]*H[1][0]) * id;
}

static int load_ascii(const char *path, Cell *c) {
    FILE *f = fopen(path, "r");
    if (!f) return -1;
    char line[1024];
    if (!fgets(line, sizeof(line), f)) { fclose(f); return -1; }
    c->N = atoi(line);
    double dxx, dyx, dyy, dzx, dzy, dzz;
    if (!fgets(line, sizeof(line), f)) { fclose(f); return -1; }
    sscanf(line, "%lf %lf %lf", &dxx, &dyx, &dyy);
    if (!fgets(line, sizeof(line), f)) { fclose(f); return -1; }
    sscanf(line, "%lf %lf %lf", &dzx, &dzy, &dzz);
    memset(c->H, 0, sizeof(c->H));
    c->H[0][0] = dxx; c->H[0][1] = dyx; c->H[0][2] = dzx;
    c->H[1][1] = dyy; c->H[1][2] = dzy; c->H[2][2] = dzz;
    double inv[3][3], det;
    invert3x3(c->H, inv, &det);
    c->s = (double*)malloc(3 * c->N * sizeof(double));
    c->type = (int*)malloc(c->N * sizeof(int));
    int idx = 0;
    while (idx < c->N && fgets(line, sizeof(line), f)) {
        char *p = line;
        while (*p == ' ' || *p == '\t') p++;
        if (*p == '#' || *p == '\n' || *p == '\0') continue;
        double x, y, z; char sp[16];
        if (sscanf(p, "%lf %lf %lf %15s", &x, &y, &z, sp) == 4) {
            double sx = inv[0][0]*x + inv[0][1]*y + inv[0][2]*z;
            double sy = inv[1][0]*x + inv[1][1]*y + inv[1][2]*z;
            double sz = inv[2][0]*x + inv[2][1]*y + inv[2][2]*z;
            c->s[3*idx+0] = sx - floor(sx);
            c->s[3*idx+1] = sy - floor(sy);
            c->s[3*idx+2] = sz - floor(sz);
            c->type[idx] = (sp[0] == 'B' || sp[0] == 'b') ? 1 : 0;
            idx++;
        }
    }
    fclose(f);
    return (idx == c->N) ? 0 : -1;
}

static void save_ascii(const char *path, const Cell *c, double e_per_atom) {
    FILE *f = fopen(path, "w");
    if (!f) return;
    fprintf(f, "%d\n", c->N);
    fprintf(f, "%.16f %.16f %.16f\n", c->H[0][0], c->H[0][1], c->H[1][1]);
    fprintf(f, "%.16f %.16f %.16f\n", c->H[0][2], c->H[1][2], c->H[2][2]);
    fprintf(f, "# Energy (SF, cutoff=2.5): %.12f\n", e_per_atom);
    for (int i = 0; i < c->N; i++) {
        double sx = c->s[3*i+0] - floor(c->s[3*i+0]);
        double sy = c->s[3*i+1] - floor(c->s[3*i+1]);
        double sz = c->s[3*i+2] - floor(c->s[3*i+2]);
        double x = c->H[0][0]*sx + c->H[0][1]*sy + c->H[0][2]*sz;
        double y = c->H[1][1]*sy + c->H[1][2]*sz;
        double z = c->H[2][2]*sz;
        fprintf(f, "%.16e %.16e %.16e %c\n", x, y, z, c->type[i] == 0 ? 'A' : 'B');
    }
    fclose(f);
}

static double eval_full(const Cell *c, double *grad_s, double grad_H[6],
                        double *maxf_out, double *maxs_out, double *rmin_out) {
    int N = c->N;
    double inv[3][3], det;
    invert3x3(c->H, inv, &det);
    double vol = fabs(det);
    if (vol < 1e-6 || c->H[0][0] <= 0.2 || c->H[1][1] <= 0.2 || c->H[2][2] <= 0.2) return 1e18;
    double *grad_r = (double*)calloc(3 * N, sizeof(double));
    double gH[3][3] = {{0}};
    double vir[3][3] = {{0}};
    double E = 0.0, rmin2 = 1e18;

    const double sr = 1.0 / RC_FACTOR;
    const double sr6 = sr*sr*sr*sr*sr*sr;
    const double sr12 = sr6*sr6;
    const double c2 = 6.0*sr12 - 3.0*sr6;
    const double c0 = -(7.0*sr12 - 4.0*sr6);

    double *sw = (double*)malloc(3 * N * sizeof(double));
    for (int i = 0; i < 3*N; i++) sw[i] = c->s[i] - floor(c->s[i]);

    double H22 = c->H[2][2], invH22 = 1.0 / H22;
    double H11 = c->H[1][1], H12 = c->H[1][2], invH11 = 1.0 / H11;
    double H00 = c->H[0][0], H01 = c->H[0][1], H02 = c->H[0][2], invH00 = 1.0 / H00;

    for (int i = 0; i < N; i++) {
        int ti = c->type[i];
        double si0 = sw[3*i+0], si1 = sw[3*i+1], si2 = sw[3*i+2];
        for (int j = i; j < N; j++) {
            int tj = c->type[j];
            double sig = SIG[ti][tj], eps = EPS[ti][tj];
            double rc = RC_FACTOR * sig, rc2 = rc * rc, sig2 = sig * sig, inv_rc2 = 1.0 / rc2;
            double ds0_base = sw[3*j+0] - si0;
            double ds1_base = sw[3*j+1] - si1;
            double ds2_base = sw[3*j+2] - si2;

            int nz_lo = (int)ceil(-rc * invH22 - ds2_base);
            int nz_hi = (int)floor(rc * invH22 - ds2_base);
            if (nz_lo > nz_hi) continue;
            for (int nz = nz_lo; nz <= nz_hi; nz++) {
                double ds2 = ds2_base + nz;
                double dz = H22 * ds2;
                double rem_yz2 = rc2 - dz*dz;
                if (rem_yz2 <= 0.0) continue;
                double rem_yz = sqrt(rem_yz2), y_off = H12 * ds2;
                int ny_lo = (int)ceil((-rem_yz - y_off) * invH11 - ds1_base);
                int ny_hi = (int)floor(( rem_yz - y_off) * invH11 - ds1_base);
                for (int ny = ny_lo; ny <= ny_hi; ny++) {
                    double ds1 = ds1_base + ny;
                    double dy = H11 * ds1 + y_off;
                    double rem_x2 = rem_yz2 - dy*dy;
                    if (rem_x2 <= 0.0) continue;
                    double rem_x = sqrt(rem_x2), x_off = H01 * ds1 + H02 * ds2;
                    int nx_lo = (int)ceil((-rem_x - x_off) * invH00 - ds0_base);
                    int nx_hi = (int)floor(( rem_x - x_off) * invH00 - ds0_base);
                    for (int nx = nx_lo; nx <= nx_hi; nx++) {
                        if (i == j && (nx < 0 || (nx == 0 && (ny < 0 || (ny == 0 && nz <= 0))))) continue;
                        double ds0 = ds0_base + nx;
                        double dx = H00 * ds0 + x_off;
                        double r2 = dx*dx + dy*dy + dz*dz;
                        if (r2 >= rc2) continue;
                        if (r2 < 1e-6) { free(grad_r); free(sw); return 1e18; }
                        if (r2 < rmin2) rmin2 = r2;
                        double inv_r2 = 1.0 / r2;
                        double u2 = sig2 * inv_r2, u6 = u2*u2*u2, u12 = u6*u6;
                        E += 4.0 * eps * (u12 - u6 + c2 * (r2 * inv_rc2) + c0);
                        double dphi_over_r = 4.0 * eps * ((-12.0 * u12 + 6.0 * u6) * inv_r2 + 2.0 * c2 * inv_rc2);
                        double fx = dphi_over_r * dx, fy = dphi_over_r * dy, fz = dphi_over_r * dz;
                        if (i != j) {
                            grad_r[3*i+0] -= fx; grad_r[3*i+1] -= fy; grad_r[3*i+2] -= fz;
                            grad_r[3*j+0] += fx; grad_r[3*j+1] += fy; grad_r[3*j+2] += fz;
                        }
                        gH[0][0] += fx * ds0; gH[0][1] += fx * ds1; gH[0][2] += fx * ds2;
                        gH[1][1] += fy * ds1; gH[1][2] += fy * ds2;
                        gH[2][2] += fz * ds2;
                        vir[0][0] += fx * dx; vir[0][1] += fx * dy; vir[0][2] += fx * dz;
                        vir[1][1] += fy * dy; vir[1][2] += fy * dz;
                        vir[2][2] += fz * dz;
                    }
                }
            }
        }
    }
    free(sw);
    if (grad_s) {
        for (int i = 0; i < N; i++) {
            double gx = grad_r[3*i+0], gy = grad_r[3*i+1], gz = grad_r[3*i+2];
            grad_s[3*i+0] = H00*gx;
            grad_s[3*i+1] = H01*gx + H11*gy;
            grad_s[3*i+2] = H02*gx + H12*gy + H22*gz;
        }
    }
    if (grad_H) {
        grad_H[0] = gH[0][0]; grad_H[1] = gH[0][1]; grad_H[2] = gH[1][1];
        grad_H[3] = gH[0][2]; grad_H[4] = gH[1][2]; grad_H[5] = gH[2][2];
    }
    if (maxf_out) {
        double maxf = 0;
        for (int i = 0; i < N; i++) {
            double fn = sqrt(grad_r[3*i]*grad_r[3*i] + grad_r[3*i+1]*grad_r[3*i+1] + grad_r[3*i+2]*grad_r[3*i+2]);
            if (fn > maxf) maxf = fn;
        }
        *maxf_out = maxf;
    }
    if (maxs_out) {
        vir[1][0] = vir[0][1]; vir[2][0] = vir[0][2]; vir[2][1] = vir[1][2];
        double maxs = 0;
        for (int a = 0; a < 3; a++) for (int b = 0; b < 3; b++) {
            double v = fabs(vir[a][b] / vol);
            if (v > maxs) maxs = v;
        }
        *maxs_out = maxs;
    }
    if (rmin_out) *rmin_out = sqrt(rmin2);
    free(grad_r);
    return E;
}

static double relax_lbfgs(Cell *c, int max_iter, double ftol, double stol) {
    int N = c->N, D = 3 * N + 6;
    const int M = 40;
    double *x = (double*)malloc(D * sizeof(double));
    double *g = (double*)malloc(D * sizeof(double));
    double *x_new = (double*)malloc(D * sizeof(double));
    double *g_new = (double*)malloc(D * sizeof(double));
    double *d = (double*)malloc(D * sizeof(double));
    double *q = (double*)malloc(D * sizeof(double));
    double *S = (double*)calloc(M * D, sizeof(double));
    double *Y = (double*)calloc(M * D, sizeof(double));
    double *rho = (double*)calloc(M, sizeof(double));
    double *alpha = (double*)calloc(M, sizeof(double));
    double *gs = (double*)malloc(3 * N * sizeof(double));
    double gH[6];

    double hscale = 1.0 / sqrt((double)N);
    double sscale[3] = { c->H[0][0], c->H[1][1], c->H[2][2] };
    for (int i = 0; i < N; i++) {
        x[3*i+0] = c->s[3*i+0] * sscale[0];
        x[3*i+1] = c->s[3*i+1] * sscale[1];
        x[3*i+2] = c->s[3*i+2] * sscale[2];
    }
    x[3*N+0] = c->H[0][0] / hscale; x[3*N+1] = c->H[0][1] / hscale; x[3*N+2] = c->H[1][1] / hscale;
    x[3*N+3] = c->H[0][2] / hscale; x[3*N+4] = c->H[1][2] / hscale; x[3*N+5] = c->H[2][2] / hscale;

    double maxf = 1e9, maxs = 1e9, rmin = 0;
    double f = eval_full(c, gs, gH, &maxf, &maxs, &rmin);
    for (int i = 0; i < N; i++) { g[3*i]=gs[3*i]/sscale[0]; g[3*i+1]=gs[3*i+1]/sscale[1]; g[3*i+2]=gs[3*i+2]/sscale[2]; }
    for (int k = 0; k < 6; k++) g[3*N+k] = gH[k] * hscale;

    int hist = 0, head = 0, fails = 0;
    for (int iter = 0; iter < max_iter; iter++) {
        if (maxf < ftol && maxs < stol) break;
        memcpy(q, g, D * sizeof(double));
        int count = hist < M ? hist : M;
        for (int k = 0; k < count; k++) {
            int idx = (head - 1 - k + M) % M;
            double dot = 0;
            for (int j = 0; j < D; j++) dot += S[idx*D + j] * q[j];
            alpha[k] = rho[idx] * dot;
            for (int j = 0; j < D; j++) q[j] -= alpha[k] * Y[idx*D + j];
        }
        double gamma = 0.01;
        if (count > 0) {
            int last = (head - 1 + M) % M;
            double sy = 0, yy = 0;
            for (int j = 0; j < D; j++) { sy += S[last*D+j]*Y[last*D+j]; yy += Y[last*D+j]*Y[last*D+j]; }
            if (yy > 1e-30 && sy > 0) gamma = sy / yy;
        } else {
            double gnorm = 0;
            for (int j = 0; j < D; j++) gnorm += g[j]*g[j];
            gnorm = sqrt(gnorm);
            if (gnorm > 1.0) gamma = 0.05 / gnorm;
        }
        for (int j = 0; j < D; j++) d[j] = -gamma * q[j];
        for (int k = count - 1; k >= 0; k--) {
            int idx = (head - 1 - k + M) % M;
            double dot = 0;
            for (int j = 0; j < D; j++) dot += Y[idx*D + j] * d[j];
            double beta = rho[idx] * dot;
            for (int j = 0; j < D; j++) d[j] += S[idx*D + j] * (alpha[k] - beta);
        }
        double dg = 0;
        for (int j = 0; j < D; j++) dg += d[j] * g[j];
        if (dg >= 0) {
            hist = 0;
            double gnorm = 0;
            for (int j = 0; j < D; j++) gnorm += g[j]*g[j];
            gnorm = sqrt(gnorm);
            double sc = gnorm > 1.0 ? 0.01 / gnorm : 0.01;
            for (int j = 0; j < D; j++) d[j] = -sc * g[j];
            dg = -sc * gnorm * gnorm;
        }
        double maxd = 0;
        for (int j = 0; j < D; j++) if (fabs(d[j]) > maxd) maxd = fabs(d[j]);
        double step = (maxd > 0.25) ? (0.25 / maxd) : 1.0;

        double f_new = 1e18;
        int ok = 0;
        for (int ls = 0; ls < 35; ls++) {
            for (int j = 0; j < D; j++) x_new[j] = x[j] + step * d[j];
            for (int i = 0; i < N; i++) {
                c->s[3*i+0] = x_new[3*i+0] / sscale[0];
                c->s[3*i+1] = x_new[3*i+1] / sscale[1];
                c->s[3*i+2] = x_new[3*i+2] / sscale[2];
            }
            c->H[0][0] = x_new[3*N+0] * hscale; c->H[0][1] = x_new[3*N+1] * hscale; c->H[1][1] = x_new[3*N+2] * hscale;
            c->H[0][2] = x_new[3*N+3] * hscale; c->H[1][2] = x_new[3*N+4] * hscale; c->H[2][2] = x_new[3*N+5] * hscale;
            f_new = eval_full(c, gs, gH, &maxf, &maxs, &rmin);
            if (f_new <= f + 1e-4 * step * dg) { ok = 1; break; }
            step *= 0.5;
        }
        if (!ok) {
            hist = 0;
            if (++fails > 20) break;
            continue;
        }
        fails = 0;
        for (int i = 0; i < N; i++) { g_new[3*i]=gs[3*i]/sscale[0]; g_new[3*i+1]=gs[3*i+1]/sscale[1]; g_new[3*i+2]=gs[3*i+2]/sscale[2]; }
        for (int k = 0; k < 6; k++) g_new[3*N+k] = gH[k] * hscale;
        double sy = 0;
        for (int j = 0; j < D; j++) {
            double sj = x_new[j] - x[j], yj = g_new[j] - g[j];
            S[head*D + j] = sj; Y[head*D + j] = yj; sy += sj * yj;
        }
        if (sy > 1e-28) { rho[head] = 1.0 / sy; head = (head + 1) % M; hist++; }
        memcpy(x, x_new, D * sizeof(double));
        memcpy(g, g_new, D * sizeof(double));
        f = f_new;
    }
    for (int i = 0; i < N; i++) {
        c->s[3*i+0] = x[3*i+0] / sscale[0]; c->s[3*i+1] = x[3*i+1] / sscale[1]; c->s[3*i+2] = x[3*i+2] / sscale[2];
    }
    c->H[0][0] = x[3*N+0] * hscale; c->H[0][1] = x[3*N+1] * hscale; c->H[1][1] = x[3*N+2] * hscale;
    c->H[0][2] = x[3*N+3] * hscale; c->H[1][2] = x[3*N+4] * hscale; c->H[2][2] = x[3*N+5] * hscale;
    free(x); free(g); free(x_new); free(g_new); free(d); free(q);
    free(S); free(Y); free(rho); free(alpha); free(gs);
    return f / N;
}

int main(int argc, char **argv) {
    #pragma omp parallel for schedule(dynamic)
    for (int k = 1; k < argc; k++) {
        Cell c;
        if (load_ascii(argv[k], &c) != 0) continue;
        double e = relax_lbfgs(&c, 12000, 1e-11, 1e-10);
        double maxf, maxs, rmin;
        eval_full(&c, NULL, NULL, &maxf, &maxs, &rmin);
        save_ascii(argv[k], &c, e);
        #pragma omp critical
        {
            printf("%-55s N=%3d E/N=%.12f max|F|=%.2e max|S|=%.2e rmin=%.4f\n",
                   argv[k], c.N, e, maxf, maxs, rmin);
            fflush(stdout);
        }
        free(c.s); free(c.type);
    }
    return 0;
}
