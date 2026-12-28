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
    double H[3][3]; // upper triangular: H[0][0], H[0][1], H[1][1], H[0][2], H[1][2], H[2][2]
    double *s;      // 3*N fractional coords
    int *type;      // N types (0=A, 1=B)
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

// Evaluate E, grad_s (3N), grad_H (6: dxx, dyx, dyy, dzx, dzy, dzz), and optionally max|F_cart|, max|stress|, rmin
static double eval_full(const Cell *c, double *grad_s, double grad_H[6],
                        double *maxf_out, double *maxs_out, double *rmin_out) {
    int N = c->N;
    double inv[3][3], det;
    invert3x3(c->H, inv, &det);
    double vol = fabs(det);
    if (vol < 1e-6 || c->H[0][0] <= 0.1 || c->H[1][1] <= 0.1 || c->H[2][2] <= 0.1) {
        if (grad_s) memset(grad_s, 0, 3*N*sizeof(double));
        if (grad_H) memset(grad_H, 0, 6*sizeof(double));
        return 1e18;
    }
    double rc_max = 2.5;
    int nmax[3];
    for (int k = 0; k < 3; k++) {
        double rnorm = sqrt(inv[k][0]*inv[k][0] + inv[k][1]*inv[k][1] + inv[k][2]*inv[k][2]);
        nmax[k] = (int)ceil(rc_max * rnorm) + 1;
        if (nmax[k] > 12) return 1e18; // prevent runaway sheared cells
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

    // Wrap s to [0, 1)
    double *sw = (double*)malloc(3 * N * sizeof(double));
    for (int i = 0; i < 3*N; i++) sw[i] = c->s[i] - floor(c->s[i]);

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

            for (int nx = -nmax[0]; nx <= nmax[0]; nx++) {
                double ds0 = ds0_base + nx;
                for (int ny = -nmax[1]; ny <= nmax[1]; ny++) {
                    double ds1 = ds1_base + ny;
                    for (int nz = -nmax[2]; nz <= nmax[2]; nz++) {
                        if (i == j) {
                            if (nx < 0 || (nx == 0 && (ny < 0 || (ny == 0 && nz <= 0)))) continue;
                        }
                        double ds2 = ds2_base + nz;
                        double dz = c->H[2][2]*ds2;
                        if (dz*dz >= rc2) continue;
                        double dy = c->H[1][1]*ds1 + c->H[1][2]*ds2;
                        double r2_yz = dy*dy + dz*dz;
                        if (r2_yz >= rc2) continue;
                        double dx = c->H[0][0]*ds0 + c->H[0][1]*ds1 + c->H[0][2]*ds2;
                        double r2 = dx*dx + r2_yz;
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
        // grad_s = H^T * grad_r
        for (int i = 0; i < N; i++) {
            double gx = grad_r[3*i+0], gy = grad_r[3*i+1], gz = grad_r[3*i+2];
            grad_s[3*i+0] = c->H[0][0]*gx;
            grad_s[3*i+1] = c->H[0][1]*gx + c->H[1][1]*gy;
            grad_s[3*i+2] = c->H[0][2]*gx + c->H[1][2]*gy + c->H[2][2]*gz;
        }
    }
    if (grad_H) {
        grad_H[0] = gH[0][0];
        grad_H[1] = gH[0][1];
        grad_H[2] = gH[1][1];
        grad_H[3] = gH[0][2];
        grad_H[4] = gH[1][2];
        grad_H[5] = gH[2][2];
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

// L-BFGS on variable-cell (3N + 6) coordinates with scaling so fractional and H coords are well-conditioned
static double relax_lbfgs(Cell *c, int max_iter, double ftol, double stol) {
    int N = c->N;
    int D = 3 * N + 6;
    const int M = 16;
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

    // Scale H variables by scale_H = 1.0/sqrt(N) so H steps match atom steps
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

    auto_eval:;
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
        // Cap max component step
        double maxd = 0;
        for (int j = 0; j < D; j++) if (fabs(d[j]) > maxd) maxd = fabs(d[j]);
        double step = (maxd > 0.25) ? (0.25 / maxd) : 1.0;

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

    // Re-sync final cell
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

// Build a semi-coherent fcc(100) [nx_f x ny_f conventional cells, nz_f atomic layers]
// stacked along z with CsCl(100) [nx_c x ny_c cells, nz_c bilayers]
static Cell make_slab_100(int nx_f, int ny_f, int nz_f, int nx_c, int ny_c, int nz_c, double gap) {
    double af = 1.5565, ac = 1.0422;
    double Lx = 0.5 * (nx_f * af + nx_c * ac);
    double Ly = 0.5 * (ny_f * af + ny_c * ac);
    double dz_f = 0.5 * af;
    double dz_c = 0.5 * ac;
    double Lz = nz_f * dz_f + 2 * nz_c * dz_c + 2 * gap;
    int n_f = 2 * nx_f * ny_f * nz_f; // 2 atoms per (002) layer per conventional cell
    int n_c = 2 * nx_c * ny_c * nz_c; // 1 A + 1 B per bilayer per cell
    Cell c;
    c.N = n_f + n_c;
    memset(c.H, 0, sizeof(c.H));
    c.H[0][0] = Lx; c.H[1][1] = Ly; c.H[2][2] = Lz;
    c.s = (double*)malloc(3 * c.N * sizeof(double));
    c.type = (int*)malloc(c.N * sizeof(int));
    int idx = 0;
    // fcc(100) layers
    for (int iz = 0; iz < nz_f; iz++) {
        double sz = (iz * dz_f) / Lz;
        double shift = (iz % 2 == 0) ? 0.0 : 0.5;
        for (int ix = 0; ix < nx_f; ix++) {
            for (int iy = 0; iy < ny_f; iy++) {
                // 2 atoms per layer in conventional cell
                double fx1 = (ix + shift) / nx_f;
                double fy1 = (iy + 0.0) / ny_f;
                double fx2 = (ix + 0.5 - shift) / nx_f;
                double fy2 = (iy + 0.5) / ny_f;
                c.s[3*idx+0] = fx1; c.s[3*idx+1] = fy1; c.s[3*idx+2] = sz; c.type[idx++] = 0;
                c.s[3*idx+0] = fx2; c.s[3*idx+1] = fy2; c.s[3*idx+2] = sz; c.type[idx++] = 0;
            }
        }
    }
    // CsCl(100) bilayers (A layer, then B layer)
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

// Build semi-coherent fcc(111) [nx_f x ny_f rect cells, nz_f layers]
// || CsCl(110) [nx_c x ny_c rect cells, nz_c layers]
// fcc(111) rect: u1 = d_A = 1.1006, u2 = sqrt(3)*d_A = 1.9063, 2 A atoms/layer, dz = sqrt(2/3)*d_A = 0.8986
// CsCl(110) rect: v1 = a_c = 1.0422, v2 = sqrt(2)*a_c = 1.4739, 1A+1B per layer (or 2A+2B per rect!), dz = a_c/sqrt(2) = 0.7370
static Cell make_slab_111_110(int nx_f, int ny_f, int nz_f, int nx_c, int ny_c, int nz_c, int swap_xy, double gap) {
    double dA = 1.1006, ac = 1.0422;
    double uf_x = dA, uf_y = sqrt(3.0) * dA;
    double uc_x = swap_xy ? sqrt(2.0)*ac : ac;
    double uc_y = swap_xy ? ac : sqrt(2.0)*ac;
    double Lx = 0.5 * (nx_f * uf_x + nx_c * uc_x);
    double Ly = 0.5 * (ny_f * uf_y + ny_c * uc_y);
    double dz_f = sqrt(2.0/3.0) * dA;
    double dz_c = ac / sqrt(2.0);
    double Lz = nz_f * dz_f + nz_c * dz_c + 2 * gap;
    int n_f = 2 * nx_f * ny_f * nz_f;
    int n_c = 2 * nx_c * ny_c * nz_c; // each CsCl(110) rect has 1 A + 1 B per layer? Wait: in (110) plane, rect is ac x sqrt(2)*ac, area sqrt(2)*ac^2, volume per layer = ac^3 -> 1 A + 1 B per layer!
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
                double ax = (ix + sh) / nx_c, ay = (iy + sh) / ny_c;
                double bx = swap_xy ? (ix + sh) / nx_c : (ix + sh + 0.5) / nx_c;
                double by = swap_xy ? (iy + sh + 0.5) / ny_c : (iy + sh) / ny_c;
                // Wait: in CsCl(110), A is at (0,0) and B is at (0.5, 0.5) in the (ac, sqrt(2)*ac) rect!
                bx = (ix + sh + 0.5) / nx_c;
                by = (iy + sh + 0.5) / ny_c;
                c.s[3*idx+0] = ax; c.s[3*idx+1] = ay; c.s[3*idx+2] = sz; c.type[idx++] = 0;
                c.s[3*idx+0] = bx; c.s[3*idx+1] = by; c.s[3*idx+2] = sz; c.type[idx++] = 1;
            }
        }
    }
    return c;
}

int main(int argc, char **argv) {
    const char *outdir = (argc > 1) ? argv[1] : ".";
    typedef struct { const char *name; Cell c; } Job;
    Job jobs[20];
    int nj = 0;

    // 1. N=360 (p1): 2x2 fcc(100) [27 layers = 216 A] || 3x3 CsCl(100) [8 bilayers = 72 A + 72 B] -> 288 A + 72 B = 360!
    jobs[nj++] = (Job){"p1_360_100_2x2_3x3", make_slab_100(2, 2, 27, 3, 3, 8, 0.85)};
    // 2. N=720 (p1): 2x2 fcc(100) [54 layers] || 3x3 CsCl(100) [16 bilayers] -> 576 A + 144 B = 720!
    jobs[nj++] = (Job){"p1_720_100_2x2_3x3", make_slab_100(2, 2, 54, 3, 3, 16, 0.85)};
    // 3. N=320 FULL WIN candidates!
    // 3a: fcc(111) [4x3 rect = 24 A/layer, 8 layers = 192 A] || CsCl(110) [3x? wait: 64 B needed!]
    // 64 B in CsCl(110): 4x2=8 B/layer * 8 layers = 64 B + 64 A; fcc(111) 3x2=12 A/layer * 16 layers = 192 A -> 256 A + 64 B = 320!!
    // Check mismatch: fcc(111) 3*1.1006=3.302 x 2*1.9063=3.813 vs CsCl(110) swap=0: 4*1.0422=4.169 x 2*1.4739=2.948 (no)
    // Check swap=1: CsCl(110) 2*1.4739=2.948 x 4*1.0422=4.169 vs fcc(111) 3*1.1006=3.302 x 2*1.9063=3.813 (~10%)
    // Check 4x1 fcc(111) (4.402 x 1.906, 8 A/layer, 24 layers = 192 A) vs 3x? no, 64 not div by 3.
    // Check 2x2 fcc(111) (2.201 x 3.813, 8 A/layer, 24 layers = 192 A) vs CsCl(110) swap=0: 2x2 (2.084 x 2.948) or 2x4 (2.084 x 5.896)
    // Check 4x2 fcc(111) (4.402 x 3.813, 16 A/layer, 12 layers = 192 A) vs CsCl(110) swap=1: 3x4? (4.422 x 4.169, 12 B/layer -> 5 layers = 60 B -> N=300!)
    // WAIT: 4x2 fcc(111) [16 A/layer, 12 layers = 192 A] || CsCl(110) [4x2 swap=0: 4.169 x 2.948, 8 B/layer, 8 layers = 64 B] -> N=320!
    jobs[nj++] = (Job){"n320_111_110_4x2_4x2", make_slab_111_110(4, 2, 12, 4, 2, 8, 0, 0.85)};
    // 3b: fcc(111) [3x3 rect = 18 A/layer] no; what about fcc(111) [4x3 = 24 A/layer, 8 layers = 192 A] || CsCl(110) [4x4 = 16 B/layer, 4 layers = 64 B]!
    // Check dimensions: fcc(111) 4*1.1006 = 4.4024 x 3*1.9063 = 5.7189; CsCl(110) swap=0: 4*1.0422 = 4.1688 (5.3%) x 4*1.4739 = 5.8956 (3.0%)!!
    jobs[nj++] = (Job){"n320_111_110_4x3_4x4", make_slab_111_110(4, 3, 8, 4, 4, 4, 0, 0.85)};
    // 3c: fcc(111) [2x3 = 12 A/layer, 16 layers = 192 A] || CsCl(110) [2x4 = 8 B/layer, 8 layers = 64 B]!!
    // Check dimensions: fcc(111) 2*1.1006 = 2.2012 x 3*1.9063 = 5.7189; CsCl(110) swap=0: 2*1.0422 = 2.0844 (5.3%) x 4*1.4739 = 5.8956 (3.0%)!!
    // AND 16 layers of fcc + 8 layers of CsCl -> THICKER SLABS, LOWER INTERFACE FRACTION!!
    jobs[nj++] = (Job){"n320_111_110_2x3_2x4", make_slab_111_110(2, 3, 16, 2, 4, 8, 0, 0.85)};
    // 3d: N=160 (tiles to 320!!): fcc(111) [1x3 = 6 A/layer, 16 layers = 96 A] || CsCl(110) [1x4 = 4 B/layer, 8 layers = 32 B] -> 128 A + 32 B = 160!!
    jobs[nj++] = (Job){"n160_111_110_1x3_1x4", make_slab_111_110(1, 3, 16, 1, 4, 8, 0, 0.85)};
    // 3e: N=320 with 1x3 || 1x4 doubled along z: 32 layers fcc + 16 layers CsCl!!
    jobs[nj++] = (Job){"n320_111_110_1x3_1x4_tall", make_slab_111_110(1, 3, 32, 1, 4, 16, 0, 0.85)};
    // 3f: N=320 with fcc(100) [2x1 = 4 A/layer, 48 layers = 192 A] || CsCl(100) [4x1 = 4 B/bilayer, 16 bilayers = 64 B]? No, 2*1.556=3.113 vs 4*1.042=4.169.
    // What about fcc(100) [1x2 = 4 A/layer] || CsCl(100) [2x2 = 4 B/bilayer]? 1.556 x 3.113 vs 2.084 x 2.084 (no).
    // What about fcc(111) [1x4 = 8 A/layer, 24 layers = 192 A] || CsCl(110) [1x5? no, 64 not div by 5].
    // 3g: N=60 FULL WIN candidates! (48 A + 12 B -> 36 A fcc + 12 A + 12 B CsCl)
    // fcc(111) [1x3 = 6 A/layer, 6 layers = 36 A] || CsCl(110) [1x4 = 4 B/layer, 3 layers = 12 B] -> 48 A + 12 B = 60!!
    jobs[nj++] = (Job){"n60_111_110_1x3_1x4", make_slab_111_110(1, 3, 6, 1, 4, 3, 0, 0.85)};
    // 3h: N=60: fcc(100) [1x2 = 4 A/layer, 9 layers = 36 A] || CsCl(100) [1x3? 3 B/bilayer, 4 bilayers = 12 B] -> 1.5565 x 3.113 vs 1.042 x 3.127 (y is 0.4% mismatch! x is 1.556 vs 1.042)
    // Better along x: fcc(100) rotated? No, fcc(111) [2x1 = 4 A/layer, 9 layers = 36 A] || CsCl(110) [2x1? no]
    // What about fcc(111) [1x2 = 4 A/layer, 9 layers = 36 A] || CsCl(110) [1x3 = 3 B/layer, 4 layers = 12 B] (1.101 x 3.813 vs 1.042 x 4.422)!
    jobs[nj++] = (Job){"n60_111_110_1x2_1x3", make_slab_111_110(1, 2, 9, 1, 3, 4, 0, 0.85)};

    #pragma omp parallel for schedule(dynamic)
    for (int k = 0; k < nj; k++) {
        // Add tiny symmetry-breaking jitter so atoms can relax off high-symmetry saddle points
        unsigned int seed = 12345 + k * 997;
        for (int i = 0; i < 3 * jobs[k].c.N; i++) {
            seed = seed * 1103515245 + 12345;
            double r = ((seed >> 16) & 0x7fff) / 32768.0 - 0.5;
            jobs[k].c.s[i] += 0.002 * r;
        }
        double e = relax_lbfgs(&jobs[k].c, 3000, 1e-10, 1e-9);
        double maxf, maxs, rmin;
        eval_full(&jobs[k].c, NULL, NULL, &maxf, &maxs, &rmin);
        int nA = 0, nB = 0;
        for (int i = 0; i < jobs[k].c.N; i++) if (jobs[k].c.type[i]==0) nA++; else nB++;
        char path[512];
        snprintf(path, sizeof(path), "%s/%s.ascii", outdir, jobs[k].name);
        save_ascii(path, &jobs[k].c, e);
        #pragma omp critical
        {
            printf("%-28s N=%3d (%3dA,%2dB) E/N=%.10f max|F|=%.2e max|S|=%.2e rmin=%.4f\n",
                   jobs[k].name, jobs[k].c.N, nA, nB, e, maxf, maxs, rmin);
            fflush(stdout);
        }
        free(jobs[k].c.s); free(jobs[k].c.type);
    }
    return 0;
}
