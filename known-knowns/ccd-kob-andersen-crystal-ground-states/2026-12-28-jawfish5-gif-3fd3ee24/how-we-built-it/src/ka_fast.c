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
    if (vol < 1e-6 || c->H[0][0] <= 0.2 || c->H[1][1] <= 0.2 || c->H[2][2] <= 0.2) {
        return 1e18;
    }
    double rc_max = 2.5;
    int nmax[3];
    for (int k = 0; k < 3; k++) {
        double rnorm = sqrt(inv[k][0]*inv[k][0] + inv[k][1]*inv[k][1] + inv[k][2]*inv[k][2]);
        nmax[k] = (int)ceil(rc_max * rnorm) + 1;
        if (nmax[k] > 10) return 1e18;
    }
    double *grad_r = (double*)calloc(3 * N, sizeof(double));
    double gH[3][3] = {{0}};
    double vir[3][3] = {{0}};
    double E = 0.0;
    double rmin2 = 1e18;

    const double sr = 1.0 / RC_FACTOR;
    const double sr6 = sr*sr*sr*sr*sr*sr;
    const double sr12 = sr6*sr6;
    const double c2 = 6.0*sr12 - 3.0*sr6;
    const double c0 = -(7.0*sr12 - 4.0*sr6);

    double *sw = (double*)malloc(3 * N * sizeof(double));
    for (int i = 0; i < 3*N; i++) sw[i] = c->s[i] - floor(c->s[i]);

    // Fast z-range pruning: for each pair (i,j), nz only in range where |H[2][2]*(ds2+nz)| < rc
    double H22 = c->H[2][2];
    double invH22 = 1.0 / H22;
    double H11 = c->H[1][1], H12 = c->H[1][2];
    double invH11 = 1.0 / H11;
    double H00 = c->H[0][0], H01 = c->H[0][1], H02 = c->H[0][2];
    double invH00 = 1.0 / H00;

    for (int i = 0; i < N; i++) {
        int ti = c->type[i];
        double si0 = sw[3*i+0], si1 = sw[3*i+1], si2 = sw[3*i+2];
        for (int j = i; j < N; j++) {
            int tj = c->type[j];
            double sig = SIG[ti][tj];
            double eps = EPS[ti][tj];
            double rc = RC_FACTOR * sig;
            double rc2 = rc * rc;
            double sig2 = sig * sig;
            double inv_rc2 = 1.0 / rc2;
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
                double rem_yz = sqrt(rem_yz2);
                double y_off = H12 * ds2;
                int ny_lo = (int)ceil((-rem_yz - y_off) * invH11 - ds1_base);
                int ny_hi = (int)floor(( rem_yz - y_off) * invH11 - ds1_base);
                for (int ny = ny_lo; ny <= ny_hi; ny++) {
                    double ds1 = ds1_base + ny;
                    double dy = H11 * ds1 + y_off;
                    double rem_x2 = rem_yz2 - dy*dy;
                    if (rem_x2 <= 0.0) continue;
                    double rem_x = sqrt(rem_x2);
                    double x_off = H01 * ds1 + H02 * ds2;
                    int nx_lo = (int)ceil((-rem_x - x_off) * invH00 - ds0_base);
                    int nx_hi = (int)floor(( rem_x - x_off) * invH00 - ds0_base);
                    for (int nx = nx_lo; nx <= nx_hi; nx++) {
                        if (i == j) {
                            if (nx < 0 || (nx == 0 && (ny < 0 || (ny == 0 && nz <= 0)))) continue;
                        }
                        double ds0 = ds0_base + nx;
                        double dx = H00 * ds0 + x_off;
                        double r2 = dx*dx + dy*dy + dz*dz;
                        if (r2 >= rc2) continue;
                        if (r2 < 1e-6) { free(grad_r); free(sw); return 1e18; }
                        if (r2 < rmin2) rmin2 = r2;
                        double inv_r2 = 1.0 / r2;
                        double u2 = sig2 * inv_r2;
                        double u6 = u2 * u2 * u2;
                        double u12 = u6 * u6;
                        double phi = 4.0 * eps * (u12 - u6 + c2 * (r2 * inv_rc2) + c0);
                        E += phi;
                        double dphi_over_r = 4.0 * eps * ((-12.0 * u12 + 6.0 * u6) * inv_r2 + 2.0 * c2 * inv_rc2);
                        double fx = dphi_over_r * dx;
                        double fy = dphi_over_r * dy;
                        double fz = dphi_over_r * dz;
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
    int N = c->N;
    int D = 3 * N + 6;
    const int M = 20;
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

    double hscale = 1.0 / sqrt((double)N);
    double sscale[3] = { c->H[0][0], c->H[1][1], c->H[2][2] };
    for (int i = 0; i < N; i++) {
        x[3*i+0] = c->s[3*i+0] * sscale[0];
        x[3*i+1] = c->s[3*i+1] * sscale[1];
        x[3*i+2] = c->s[3*i+2] * sscale[2];
    }
    x[3*N+0] = c->H[0][0] / hscale;
    x[3*N+1] = c->H[0][1] / hscale;
    x[3*N+2] = c->H[1][1] / hscale;
    x[3*N+3] = c->H[0][2] / hscale;
    x[3*N+4] = c->H[1][2] / hscale;
    x[3*N+5] = c->H[2][2] / hscale;

    double maxf = 1e9, maxs = 1e9, rmin = 0;
    double *gs = (double*)malloc(3 * N * sizeof(double));
    double gH[6];
    double f = eval_full(c, gs, gH, &maxf, &maxs, &rmin);
    for (int i = 0; i < N; i++) {
        g[3*i+0] = gs[3*i+0] / sscale[0];
        g[3*i+1] = gs[3*i+1] / sscale[1];
        g[3*i+2] = gs[3*i+2] / sscale[2];
    }
    for (int k = 0; k < 6; k++) g[3*N+k] = gH[k] * hscale;

    int hist = 0, head = 0;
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
            double sc = gnorm > 1.0 ? 0.02 / gnorm : 0.02;
            for (int j = 0; j < D; j++) d[j] = -sc * g[j];
            dg = -sc * gnorm * gnorm;
        }
        double maxd = 0;
        for (int j = 0; j < D; j++) if (fabs(d[j]) > maxd) maxd = fabs(d[j]);
        double step = (maxd > 0.2) ? (0.2 / maxd) : 1.0;

        double f_new = 1e18;
        int ok = 0;
        for (int ls = 0; ls < 25; ls++) {
            for (int j = 0; j < D; j++) x_new[j] = x[j] + step * d[j];
            for (int i = 0; i < N; i++) {
                c->s[3*i+0] = x_new[3*i+0] / sscale[0];
                c->s[3*i+1] = x_new[3*i+1] / sscale[1];
                c->s[3*i+2] = x_new[3*i+2] / sscale[2];
            }
            c->H[0][0] = x_new[3*N+0] * hscale;
            c->H[0][1] = x_new[3*N+1] * hscale;
            c->H[1][1] = x_new[3*N+2] * hscale;
            c->H[0][2] = x_new[3*N+3] * hscale;
            c->H[1][2] = x_new[3*N+4] * hscale;
            c->H[2][2] = x_new[3*N+5] * hscale;
            f_new = eval_full(c, gs, gH, &maxf, &maxs, &rmin);
            if (f_new <= f + 1e-4 * step * dg) { ok = 1; break; }
            step *= 0.5;
        }
        if (!ok) {
            hist = 0;
            if (step < 1e-12) break;
            continue;
        }
        for (int i = 0; i < N; i++) {
            g_new[3*i+0] = gs[3*i+0] / sscale[0];
            g_new[3*i+1] = gs[3*i+1] / sscale[1];
            g_new[3*i+2] = gs[3*i+2] / sscale[2];
        }
        for (int k = 0; k < 6; k++) g_new[3*N+k] = gH[k] * hscale;

        double sy = 0;
        for (int j = 0; j < D; j++) {
            double sj = x_new[j] - x[j];
            double yj = g_new[j] - g[j];
            S[head*D + j] = sj;
            Y[head*D + j] = yj;
            sy += sj * yj;
        }
        if (sy > 1e-25) {
            rho[head] = 1.0 / sy;
            head = (head + 1) % M;
            hist++;
        }
        memcpy(x, x_new, D * sizeof(double));
        memcpy(g, g_new, D * sizeof(double));
        f = f_new;
    }
    for (int i = 0; i < N; i++) {
        c->s[3*i+0] = x[3*i+0] / sscale[0];
        c->s[3*i+1] = x[3*i+1] / sscale[1];
        c->s[3*i+2] = x[3*i+2] / sscale[2];
    }
    c->H[0][0] = x[3*N+0] * hscale;
    c->H[0][1] = x[3*N+1] * hscale;
    c->H[1][1] = x[3*N+2] * hscale;
    c->H[0][2] = x[3*N+3] * hscale;
    c->H[1][2] = x[3*N+4] * hscale;
    c->H[2][2] = x[3*N+5] * hscale;
    free(x); free(g); free(x_new); free(g_new); free(d); free(q);
    free(S); free(Y); free(rho); free(alpha); free(gs);
    return f / N;
}

static Cell make_slab_100(int nx_f, int ny_f, int nz_f, int nx_c, int ny_c, int nz_c, double gap) {
    double af = 1.5565, ac = 1.0422;
    double Lx = 0.5 * (nx_f * af + nx_c * ac);
    double Ly = 0.5 * (ny_f * af + ny_c * ac);
    double dz_f = 0.5 * af;
    double dz_c = 0.5 * ac;
    // FIXED Lz: last fcc layer at (nz_f-1)*dz_f, first CsCl at +gap, last CsCl at +(2*nz_c-1)*dz_c, periodic wrap +gap
    double Lz = (nz_f - 1) * dz_f + (2 * nz_c - 1) * dz_c + 2.0 * gap;
    int n_f = 2 * nx_f * ny_f * nz_f;
    int n_c = 2 * nx_c * ny_c * nz_c;
    Cell c;
    c.N = n_f + n_c;
    memset(c.H, 0, sizeof(c.H));
    c.H[0][0] = Lx; c.H[1][1] = Ly; c.H[2][2] = Lz;
    c.s = (double*)malloc(3 * c.N * sizeof(double));
    c.type = (int*)malloc(c.N * sizeof(int));
    int idx = 0;
    for (int iz = 0; iz < nz_f; iz++) {
        double sz = (iz * dz_f) / Lz;
        double shift = (iz % 2 == 0) ? 0.0 : 0.5;
        for (int ix = 0; ix < nx_f; ix++) {
            for (int iy = 0; iy < ny_f; iy++) {
                c.s[3*idx+0] = (ix + shift) / nx_f; c.s[3*idx+1] = (iy + 0.0) / ny_f; c.s[3*idx+2] = sz; c.type[idx++] = 0;
                c.s[3*idx+0] = (ix + 0.5 - shift) / nx_f; c.s[3*idx+1] = (iy + 0.5) / ny_f; c.s[3*idx+2] = sz; c.type[idx++] = 0;
            }
        }
    }
    double z0 = (nz_f - 1) * dz_f + gap;
    for (int iz = 0; iz < nz_c; iz++) {
        double szA = (z0 + (2*iz) * dz_c) / Lz;
        double szB = (z0 + (2*iz + 1) * dz_c) / Lz;
        for (int ix = 0; ix < nx_c; ix++) {
            for (int iy = 0; iy < ny_c; iy++) {
                c.s[3*idx+0] = (ix + 0.0) / nx_c; c.s[3*idx+1] = (iy + 0.0) / ny_c; c.s[3*idx+2] = szA; c.type[idx++] = 0;
                c.s[3*idx+0] = (ix + 0.5) / nx_c; c.s[3*idx+1] = (iy + 0.5) / ny_c; c.s[3*idx+2] = szB; c.type[idx++] = 1;
            }
        }
    }
    return c;
}

static Cell make_slab_111_110(int nx_f, int ny_f, int nz_f, int nx_c, int ny_c, int nz_c, double gap) {
    double dA = 1.1006, ac = 1.0422;
    double uf_x = dA, uf_y = sqrt(3.0) * dA;
    double uc_x = ac, uc_y = sqrt(2.0) * ac;
    double Lx = 0.5 * (nx_f * uf_x + nx_c * uc_x);
    double Ly = 0.5 * (ny_f * uf_y + ny_c * uc_y);
    double dz_f = sqrt(2.0/3.0) * dA;
    double dz_c = ac / sqrt(2.0);
    // FIXED Lz!
    double Lz = (nz_f - 1) * dz_f + (nz_c - 1) * dz_c + 2.0 * gap;
    int n_f = 2 * nx_f * ny_f * nz_f;
    int n_c = 2 * nx_c * ny_c * nz_c;
    Cell c;
    c.N = n_f + n_c;
    memset(c.H, 0, sizeof(c.H));
    c.H[0][0] = Lx; c.H[1][1] = Ly; c.H[2][2] = Lz;
    c.s = (double*)malloc(3 * c.N * sizeof(double));
    c.type = (int*)malloc(c.N * sizeof(int));
    int idx = 0;
    for (int iz = 0; iz < nz_f; iz++) {
        double sz = (iz * dz_f) / Lz;
        double sh_y = (iz % 3) / 3.0;
        for (int ix = 0; ix < nx_f; ix++) {
            for (int iy = 0; iy < ny_f; iy++) {
                c.s[3*idx+0] = (ix + 0.0) / nx_f; c.s[3*idx+1] = (iy + sh_y) / ny_f; c.s[3*idx+2] = sz; c.type[idx++] = 0;
                c.s[3*idx+0] = (ix + 0.5) / nx_f; c.s[3*idx+1] = (iy + sh_y + 0.5) / ny_f; c.s[3*idx+2] = sz; c.type[idx++] = 0;
            }
        }
    }
    double z0 = (nz_f - 1) * dz_f + gap;
    for (int iz = 0; iz < nz_c; iz++) {
        double sz = (z0 + iz * dz_c) / Lz;
        double sh = (iz % 2 == 0) ? 0.0 : 0.5;
        for (int ix = 0; ix < nx_c; ix++) {
            for (int iy = 0; iy < ny_c; iy++) {
                c.s[3*idx+0] = (ix + sh) / nx_c; c.s[3*idx+1] = (iy + sh) / ny_c; c.s[3*idx+2] = sz; c.type[idx++] = 0;
                c.s[3*idx+0] = (ix + sh + 0.5) / nx_c; c.s[3*idx+1] = (iy + sh + 0.5) / ny_c; c.s[3*idx+2] = sz; c.type[idx++] = 1;
            }
        }
    }
    return c;
}

// N=320 exact (256 A + 64 B) from 2x2 fcc(100) [24 layers = 192 A] || 3x3 CsCl(100) [7 bilayers = 63 A + 63 B] + 1 extra A + 1 extra B at interface?
// Even cleaner: 2x2 fcc(100) [25 layers = 200 A] || 3x3 CsCl(100) [7 bilayers = 63 A + 63 B] -> 263 A + 63 B = 326.
// Better: 2x2 fcc(100) [24 layers = 192 A] || 3x3 CsCl(100) [7 bilayers = 63 A + 63 B] + 1 A + 1 B = 320!
// Wait: even cleaner for N=320: 2x2 fcc(100) [22 layers = 176 A] + 8 bilayers CsCl (72 A + 72 B) = 248 A + 72 B = 320 -> swap 8 B at interface to A -> 256 A + 64 B = 320!!
static Cell make_n320_100_2x2_3x3(double gap) {
    Cell c = make_slab_100(2, 2, 22, 3, 3, 8, gap); // 176 A + 72 A + 72 B = 320 (248 A, 72 B)
    // Flip 8 B atoms in the last (interface) CsCl B-layer to A -> 256 A, 64 B!
    int flipped = 0;
    for (int i = c.N - 1; i >= 0 && flipped < 8; i--) {
        if (c.type[i] == 1) { c.type[i] = 0; flipped++; }
    }
    return c;
}

int main(int argc, char **argv) {
    const char *outdir = (argc > 1) ? argv[1] : ".";
    typedef struct { const char *name; Cell c; } Job;
    Job jobs[12];
    int nj = 0;

    // Full win N=320 candidates!
    jobs[nj++] = (Job){"n320_100_2x2_3x3_swap8", make_n320_100_2x2_3x3(0.68)};
    jobs[nj++] = (Job){"n320_111_110_1x3_1x4_tall", make_slab_111_110(1, 3, 32, 1, 4, 16, 0.80)};
    jobs[nj++] = (Job){"n160_111_110_1x3_1x4", make_slab_111_110(1, 3, 16, 1, 4, 8, 0.80)};
    jobs[nj++] = (Job){"n320_111_110_2x3_2x4", make_slab_111_110(2, 3, 16, 2, 4, 8, 0.80)};
    // Full win N=60 candidates!
    jobs[nj++] = (Job){"n60_111_110_1x3_1x4", make_slab_111_110(1, 3, 6, 1, 4, 3, 0.80)};
    jobs[nj++] = (Job){"n60_111_110_1x2_1x3", make_slab_111_110(1, 2, 9, 1, 3, 4, 0.80)};
    // p1 candidates (N=360, N=720)
    jobs[nj++] = (Job){"p1_360_100_2x2_3x3", make_slab_100(2, 2, 27, 3, 3, 8, 0.68)};
    jobs[nj++] = (Job){"p1_720_100_2x2_3x3", make_slab_100(2, 2, 54, 3, 3, 16, 0.68)};

    #pragma omp parallel for schedule(dynamic)
    for (int k = 0; k < nj; k++) {
        unsigned int seed = 54321 + k * 997;
        for (int i = 0; i < 3 * jobs[k].c.N; i++) {
            seed = seed * 1103515245 + 12345;
            double r = ((seed >> 16) & 0x7fff) / 32768.0 - 0.5;
            jobs[k].c.s[i] += 0.003 * r;
        }
        double e = relax_lbfgs(&jobs[k].c, 2500, 1e-10, 1e-9);
        double maxf, maxs, rmin;
        eval_full(&jobs[k].c, NULL, NULL, &maxf, &maxs, &rmin);
        int nA = 0, nB = 0;
        for (int i = 0; i < jobs[k].c.N; i++) if (jobs[k].c.type[i]==0) nA++; else nB++;
        char path[512];
        snprintf(path, sizeof(path), "%s/%s.ascii", outdir, jobs[k].name);
        save_ascii(path, &jobs[k].c, e);
        #pragma omp critical
        {
            printf("%-28s N=%3d (%3dA,%3dB) E/N=%.10f max|F|=%.2e max|S|=%.2e rmin=%.4f\n",
                   jobs[k].name, jobs[k].c.N, nA, nB, e, maxf, maxs, rmin);
            fflush(stdout);
        }
        free(jobs[k].c.s); free(jobs[k].c.type);
    }
    return 0;
}
