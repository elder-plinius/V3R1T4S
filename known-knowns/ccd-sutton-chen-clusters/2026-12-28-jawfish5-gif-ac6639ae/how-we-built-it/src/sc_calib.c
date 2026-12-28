#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

typedef struct {
    int n, m;
    double c;
} SCParams;

static double sc_energy_grad(int N, const double *x, const SCParams *p, double *g) {
    double *rho = (double *)calloc(N, sizeof(double));
    double *inv_sqrt_rho = (double *)malloc(N * sizeof(double));
    double E_rep = 0.0;
    int n = p->n, m = p->m;
    double c = p->c;

    if (g) memset(g, 0, sizeof(double) * 3 * N);

    for (int i = 0; i < N; i++) {
        double xi = x[3*i], yi = x[3*i+1], zi = x[3*i+2];
        for (int j = i + 1; j < N; j++) {
            double dx = xi - x[3*j];
            double dy = yi - x[3*j+1];
            double dz = zi - x[3*j+2];
            double r2 = dx*dx + dy*dy + dz*dz;
            double inv_r2 = 1.0 / r2;
            double rm, rn;
            if (m == 6) {
                rm = inv_r2 * inv_r2 * inv_r2;
            } else if (m == 8) {
                double r4 = inv_r2 * inv_r2;
                rm = r4 * r4;
            } else {
                rm = pow(inv_r2, 0.5 * m);
            }
            if (n == 12) {
                rn = rm * rm;
            } else if (n == 10) {
                double r4 = inv_r2 * inv_r2;
                rn = r4 * r4 * inv_r2;
            } else if (n == 9) {
                double inv_r = sqrt(inv_r2);
                rn = rm * inv_r2 * inv_r;
            } else {
                rn = pow(inv_r2, 0.5 * n);
            }
            E_rep += rn;
            rho[i] += rm;
            rho[j] += rm;
        }
    }

    double E_att = 0.0;
    for (int i = 0; i < N; i++) {
        double sr = sqrt(rho[i]);
        E_att += sr;
        inv_sqrt_rho[i] = (sr > 0.0) ? (1.0 / sr) : 0.0;
    }

    if (g) {
        for (int i = 0; i < N; i++) {
            double xi = x[3*i], yi = x[3*i+1], zi = x[3*i+2];
            double isr_i = inv_sqrt_rho[i];
            for (int j = i + 1; j < N; j++) {
                double dx = xi - x[3*j];
                double dy = yi - x[3*j+1];
                double dz = zi - x[3*j+2];
                double r2 = dx*dx + dy*dy + dz*dz;
                double inv_r2 = 1.0 / r2;
                double rm, rn;
                if (m == 6) {
                    rm = inv_r2 * inv_r2 * inv_r2;
                } else if (m == 8) {
                    double r4 = inv_r2 * inv_r2;
                    rm = r4 * r4;
                } else {
                    rm = pow(inv_r2, 0.5 * m);
                }
                if (n == 12) {
                    rn = rm * rm;
                } else if (n == 10) {
                    double r4 = inv_r2 * inv_r2;
                    rn = r4 * r4 * inv_r2;
                } else if (n == 9) {
                    double inv_r = sqrt(inv_r2);
                    rn = rm * inv_r2 * inv_r;
                } else {
                    rn = pow(inv_r2, 0.5 * n);
                }
                // d(r^-n)/dxi = -n * r^-n * dx / r^2
                // d(-c*(sqrt(rho_i)+sqrt(rho_j)))/dxi = +0.5*c*m*(isr_i + isr_j)*r^-m * dx / r^2
                double fac = (-n * rn + 0.5 * c * m * (isr_i + inv_sqrt_rho[j]) * rm) * inv_r2;
                double fx = fac * dx, fy = fac * dy, fz = fac * dz;
                g[3*i]   += fx; g[3*i+1] += fy; g[3*i+2] += fz;
                g[3*j]   -= fx; g[3*j+1] -= fy; g[3*j+2] -= fz;
            }
        }
    }

    free(rho);
    free(inv_sqrt_rho);
    return E_rep - c * E_att;
}

// Simple L-BFGS minimizer (m=10) with backtracking line search
static double lbfgs_minimize(int N, double *x, const SCParams *p, int max_iter, double gtol, double *out_gmax) {
    int dim = 3 * N;
    int M = 10;
    double *g = (double *)malloc(sizeof(double) * dim);
    double *g_new = (double *)malloc(sizeof(double) * dim);
    double *x_new = (double *)malloc(sizeof(double) * dim);
    double *q = (double *)malloc(sizeof(double) * dim);
    double *d = (double *)malloc(sizeof(double) * dim);
    double *S = (double *)calloc(M * dim, sizeof(double));
    double *Y = (double *)calloc(M * dim, sizeof(double));
    double *rho_mem = (double *)calloc(M, sizeof(double));
    double *alpha = (double *)calloc(M, sizeof(double));

    double f = sc_energy_grad(N, x, p, g);
    int hist = 0, head = 0;

    for (int iter = 0; iter < max_iter; iter++) {
        double gmax = 0.0;
        for (int i = 0; i < dim; i++) {
            double a = fabs(g[i]);
            if (a > gmax) gmax = a;
        }
        if (out_gmax) *out_gmax = gmax;
        if (gmax < gtol) break;

        memcpy(q, g, sizeof(double) * dim);
        for (int k = hist - 1; k >= 0; k--) {
            int idx = (head - 1 - (hist - 1 - k) + M * 100) % M;
            double dot = 0.0;
            double *sk = S + idx * dim;
            double *yk = Y + idx * dim;
            for (int i = 0; i < dim; i++) dot += sk[i] * q[i];
            alpha[k] = rho_mem[idx] * dot;
            for (int i = 0; i < dim; i++) q[i] -= alpha[k] * yk[i];
        }

        double gamma = 1.0;
        if (hist > 0) {
            int last = (head - 1 + M) % M;
            double *sl = S + last * dim;
            double *yl = Y + last * dim;
            double sy = 0.0, yy = 0.0;
            for (int i = 0; i < dim; i++) { sy += sl[i] * yl[i]; yy += yl[i] * yl[i]; }
            if (yy > 1e-30 && sy > 0.0) gamma = sy / yy;
        } else {
            double gn = 0.0;
            for (int i = 0; i < dim; i++) gn += g[i] * g[i];
            gamma = 1.0 / (sqrt(gn) + 1.0);
        }

        for (int i = 0; i < dim; i++) d[i] = gamma * q[i];
        for (int k = 0; k < hist; k++) {
            int idx = (head - 1 - (hist - 1 - k) + M * 100) % M;
            double dot = 0.0;
            double *sk = S + idx * dim;
            double *yk = Y + idx * dim;
            for (int i = 0; i < dim; i++) dot += yk[i] * d[i];
            double beta = rho_mem[idx] * dot;
            for (int i = 0; i < dim; i++) d[i] += sk[i] * (alpha[k] - beta);
        }
        for (int i = 0; i < dim; i++) d[i] = -d[i];

        double dg = 0.0;
        for (int i = 0; i < dim; i++) dg += d[i] * g[i];
        if (dg >= 0.0) {
            for (int i = 0; i < dim; i++) d[i] = -g[i];
            dg = 0.0;
            for (int i = 0; i < dim; i++) dg += d[i] * g[i];
            hist = 0;
        }

        // Cap max atomic displacement per step
        double max_d = 0.0;
        for (int i = 0; i < dim; i++) {
            double a = fabs(d[i]);
            if (a > max_d) max_d = a;
        }
        double step = (max_d > 0.2) ? (0.2 / max_d) : 1.0;

        double f_new = f;
        int accepted = 0;
        for (int ls = 0; ls < 25; ls++) {
            for (int i = 0; i < dim; i++) x_new[i] = x[i] + step * d[i];
            f_new = sc_energy_grad(N, x_new, p, g_new);
            if (isfinite(f_new) && f_new <= f + 1e-4 * step * dg) {
                accepted = 1;
                break;
            }
            step *= 0.5;
        }
        if (!accepted) break;

        double *sk = S + head * dim;
        double *yk = Y + head * dim;
        double sy = 0.0;
        for (int i = 0; i < dim; i++) {
            sk[i] = x_new[i] - x[i];
            yk[i] = g_new[i] - g[i];
            sy += sk[i] * yk[i];
        }
        if (sy > 1e-30) {
            rho_mem[head] = 1.0 / sy;
            head = (head + 1) % M;
            if (hist < M) hist++;
        } else {
            hist = 0;
        }
        memcpy(x, x_new, sizeof(double) * dim);
        memcpy(g, g_new, sizeof(double) * dim);
        f = f_new;
    }

    double gmax = 0.0;
    for (int i = 0; i < dim; i++) { double a = fabs(g[i]); if (a > gmax) gmax = a; }
    if (out_gmax) *out_gmax = gmax;

    free(g); free(g_new); free(x_new); free(q); free(d);
    free(S); free(Y); free(rho_mem); free(alpha);
    return f;
}

static int load_ccd_points(const char *path, int N, double *x, SCParams *p) {
    FILE *fp = fopen(path, "r");
    if (!fp) return -1;
    double eps, c, a, dn, dm;
    if (fscanf(fp, "%lf %lf %lf %lf %lf", &eps, &c, &a, &dn, &dm) != 5) {
        fclose(fp); return -2;
    }
    p->n = (int)llround(dn);
    p->m = (int)llround(dm);
    p->c = c;
    for (int i = 0; i < N; i++) {
        if (fscanf(fp, "%lf %lf %lf", &x[3*i], &x[3*i+1], &x[3*i+2]) != 3) {
            fclose(fp); return -3;
        }
    }
    fclose(fp);
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 2) {
        fprintf(stderr, "Usage: %s <baselines_dir>\n", argv[0]);
        return 1;
    }
    const char *base = argv[1];
    const char *variants[3] = {"12-6", "9-6", "10-8"};
    double x[3 * 80];
    double g[3 * 80];

    for (int vi = 0; vi < 3; vi++) {
        const char *v = variants[vi];
        for (int N = 3; N <= 80; N++) {
            char path[512];
            snprintf(path, sizeof(path), "%s/points_%s/points/%d", base, v, N);
            SCParams p;
            int rc = load_ccd_points(path, N, x, &p);
            if (rc != 0) {
                printf("ERR %s %d rc=%d\n", v, N, rc);
                continue;
            }
            double E_raw = sc_energy_grad(N, x, &p, g);
            double gmax_raw = 0.0;
            for (int i = 0; i < 3*N; i++) { double a = fabs(g[i]); if (a > gmax_raw) gmax_raw = a; }
            double gmax_pol = 0.0;
            double E_pol = lbfgs_minimize(N, x, &p, 500, 1e-11, &gmax_pol);
            printf("%s %d %.10f %.3e %.10f %.3e %.3e\n", v, N, E_raw, gmax_raw, E_pol, gmax_pol, E_raw - E_pol);
        }
    }
    return 0;
}
