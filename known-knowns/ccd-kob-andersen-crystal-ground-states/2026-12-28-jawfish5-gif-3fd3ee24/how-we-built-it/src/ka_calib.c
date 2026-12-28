#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

static const double SIG[2][2] = {{1.0, 0.8}, {0.8, 0.88}};
static const double EPS[2][2] = {{1.0, 1.5}, {1.5, 0.5}};
static const double RC_FACTOR = 2.5;

typedef struct {
    int N;
    double H[3][3]; // columns are a, b, c; upper triangular: H[0][0]=dxx, H[0][1]=dyx, H[1][1]=dyy, H[0][2]=dzx, H[1][2]=dzy, H[2][2]=dzz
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
        double x, y, z;
        char sp[16];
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

static double eval_cell(const Cell *c, double *grad_r, double stress[3][3], double *rmin_out) {
    int N = c->N;
    double inv[3][3], det;
    invert3x3(c->H, inv, &det);
    double vol = fabs(det);
    double rc_max = 2.5;
    int nmax[3];
    for (int k = 0; k < 3; k++) {
        double rnorm = sqrt(inv[k][0]*inv[k][0] + inv[k][1]*inv[k][1] + inv[k][2]*inv[k][2]);
        nmax[k] = (int)ceil(rc_max * rnorm) + 1;
    }
    if (grad_r) memset(grad_r, 0, 3 * N * sizeof(double));
    double vir[3][3] = {{0}};
    double E = 0.0;
    double rmin = 1e9;

    const double sr = 1.0 / RC_FACTOR;
    const double sr6 = sr*sr*sr*sr*sr*sr;
    const double sr12 = sr6*sr6;
    const double c2 = 6.0*sr12 - 3.0*sr6;
    const double c0 = -(7.0*sr12 - 4.0*sr6);

    for (int i = 0; i < N; i++) {
        int ti = c->type[i];
        double si0 = c->s[3*i+0], si1 = c->s[3*i+1], si2 = c->s[3*i+2];
        for (int j = i; j < N; j++) {
            int tj = c->type[j];
            double sig = SIG[ti][tj];
            double eps = EPS[ti][tj];
            double rc = RC_FACTOR * sig;
            double rc2 = rc * rc;
            double sig2 = sig * sig;
            double inv_rc2 = 1.0 / rc2;
            double ds0_base = c->s[3*j+0] - si0;
            double ds1_base = c->s[3*j+1] - si1;
            double ds2_base = c->s[3*j+2] - si2;

            for (int nx = -nmax[0]; nx <= nmax[0]; nx++) {
                for (int ny = -nmax[1]; ny <= nmax[1]; ny++) {
                    for (int nz = -nmax[2]; nz <= nmax[2]; nz++) {
                        if (i == j) {
                            if (nx < 0 || (nx == 0 && (ny < 0 || (ny == 0 && nz <= 0)))) continue;
                        }
                        double ds0 = ds0_base + nx;
                        double ds1 = ds1_base + ny;
                        double ds2 = ds2_base + nz;
                        double dx = c->H[0][0]*ds0 + c->H[0][1]*ds1 + c->H[0][2]*ds2;
                        double dy = c->H[1][1]*ds1 + c->H[1][2]*ds2;
                        double dz = c->H[2][2]*ds2;
                        double r2 = dx*dx + dy*dy + dz*dz;
                        if (r2 >= rc2) continue;
                        if (r2 < rmin*rmin) rmin = sqrt(r2);
                        double inv_r2 = 1.0 / r2;
                        double u2 = sig2 * inv_r2;
                        double u6 = u2 * u2 * u2;
                        double u12 = u6 * u6;
                        double phi = 4.0 * eps * (u12 - u6 + c2 * (r2 * inv_rc2) + c0);
                        E += phi;
                        double dphi_over_r = 4.0 * eps * ((-12.0 * u12 + 6.0 * u6) * inv_r2 + 2.0 * c2 * inv_rc2);
                        if (i != j && grad_r) {
                            double fx = dphi_over_r * dx;
                            double fy = dphi_over_r * dy;
                            double fz = dphi_over_r * dz;
                            grad_r[3*i+0] -= fx; grad_r[3*i+1] -= fy; grad_r[3*i+2] -= fz;
                            grad_r[3*j+0] += fx; grad_r[3*j+1] += fy; grad_r[3*j+2] += fz;
                        }
                        vir[0][0] += dphi_over_r * dx * dx;
                        vir[0][1] += dphi_over_r * dx * dy;
                        vir[0][2] += dphi_over_r * dx * dz;
                        vir[1][1] += dphi_over_r * dy * dy;
                        vir[1][2] += dphi_over_r * dy * dz;
                        vir[2][2] += dphi_over_r * dz * dz;
                    }
                }
            }
        }
    }
    vir[1][0] = vir[0][1]; vir[2][0] = vir[0][2]; vir[2][1] = vir[1][2];
    if (stress) {
        for (int a = 0; a < 3; a++)
            for (int b = 0; b < 3; b++)
                stress[a][b] = vir[a][b] / vol;
    }
    if (rmin_out) *rmin_out = rmin;
    return E;
}

int main(int argc, char **argv) {
    for (int k = 1; k < argc; k++) {
        Cell c;
        if (load_ascii(argv[k], &c) != 0) { fprintf(stderr, "Failed %s\n", argv[k]); continue; }
        double *g = (double*)malloc(3 * c.N * sizeof(double));
        double stress[3][3], rmin;
        double E = eval_cell(&c, g, stress, &rmin);
        double maxf = 0, maxs = 0;
        int nA = 0, nB = 0;
        for (int i = 0; i < c.N; i++) {
            if (c.type[i] == 0) nA++; else nB++;
            double fn = sqrt(g[3*i]*g[3*i] + g[3*i+1]*g[3*i+1] + g[3*i+2]*g[3*i+2]);
            if (fn > maxf) maxf = fn;
        }
        for (int a = 0; a < 3; a++) for (int b = 0; b < 3; b++) if (fabs(stress[a][b]) > maxs) maxs = fabs(stress[a][b]);
        printf("%s: N=%d (%dA,%dB) E/N=%.10f max|F|=%.3e max|S|=%.3e rmin=%.6f\n",
               argv[k], c.N, nA, nB, E / c.N, maxf, maxs, rmin);
        free(g); free(c.s); free(c.type);
    }
    return 0;
}
