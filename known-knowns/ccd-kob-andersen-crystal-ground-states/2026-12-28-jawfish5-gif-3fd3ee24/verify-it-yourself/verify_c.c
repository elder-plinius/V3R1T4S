/* verify_c.c - standalone IEEE-754 float64 verifier for the Kob-Andersen (KA) 80:20 binary
 * Lennard-Jones crystal claim (V3R1T4S target ccd-kob-andersen-crystal-ground-states, partial win p1).
 * Standard C library only (compile: gcc -O2 -o verify_c verify_c.c -lm).
 *
 * Potential (Stoddard-Ford quadratic smoothing, rc = 2.5*sigma_ab), for 0 < r < rc:
 *   phi_ab(r) = 4 eps_ab [ (s/r)^12 - (s/r)^6 + (6 (s/rc)^12 - 3 (s/rc)^6)(r/rc)^2 - (7 (s/rc)^12 - 4 (s/rc)^6) ]
 *   phi_ab(r) = 0 for r >= rc.   s = sigma_ab.
 *   sigma_AA=1, sigma_AB=0.8, sigma_BB=0.88; eps_AA=1, eps_AB=1.5, eps_BB=0.5.
 * Full periodic lattice sum over all integer images n in Z^3 with |r_j + H n - r_i| < rc (never minimum image).
 *
 * File format (Cambridge Cluster Database .ascii): line 1: N; line 2: dxx dyx dyy; line 3: dzx dzy dzz
 * (upper-triangular cell matrix, columns = lattice vectors); then N lines "x y z A|B" (Cartesian).
 *
 * usage: verify_c --calib FILE EXPECTED   calibration: |E/N - EXPECTED| <= 1e-5
 *        verify_c --claim FILE           p1 acceptance test (exit 0 = ACCEPT, exit 1 = REJECT)
 *        verify_c --eval  FILE           print quantities only
 * Prints one machine-readable line "EN=<E/N>" among its output.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

static const char *base(const char *p) { const char *s = strrchr(p, 47); return s ? s + 1 : p; }

static const double SIG[2][2] = {{1.0, 0.8}, {0.8, 0.88}};
static const double EPS[2][2] = {{1.0, 1.5}, {1.5, 0.5}};

typedef struct { int N, nA, nB, badlabel; double H[3][3]; double *s; int *t; } Cell;
typedef struct { double en, maxf, maxs, rmin, vol; } Res;

static void invert3(const double H[3][3], double I[3][3], double *det) {
    double d = H[0][0]*(H[1][1]*H[2][2]-H[1][2]*H[2][1]) - H[0][1]*(H[1][0]*H[2][2]-H[1][2]*H[2][0]) + H[0][2]*(H[1][0]*H[2][1]-H[1][1]*H[2][0]);
    *det = d;
    double q = 1.0/d;
    I[0][0] =  (H[1][1]*H[2][2]-H[1][2]*H[2][1])*q; I[0][1] = -(H[0][1]*H[2][2]-H[0][2]*H[2][1])*q; I[0][2] =  (H[0][1]*H[1][2]-H[0][2]*H[1][1])*q;
    I[1][0] = -(H[1][0]*H[2][2]-H[1][2]*H[2][0])*q; I[1][1] =  (H[0][0]*H[2][2]-H[0][2]*H[2][0])*q; I[1][2] = -(H[0][0]*H[1][2]-H[0][2]*H[1][0])*q;
    I[2][0] =  (H[1][0]*H[2][1]-H[1][1]*H[2][0])*q; I[2][1] = -(H[0][0]*H[2][1]-H[0][1]*H[2][0])*q; I[2][2] =  (H[0][0]*H[1][1]-H[0][1]*H[1][0])*q;
}

static int load(const char *path, Cell *c) {
    FILE *f = fopen(path, "r");
    if (!f) return -1;
    char line[1024];
    double a[3], b[3];
    if (!fgets(line, sizeof line, f)) { fclose(f); return -1; }
    c->N = atoi(line);
    if (c->N <= 0 || c->N > 200000) { fclose(f); return -1; }
    if (!fgets(line, sizeof line, f) || sscanf(line, "%lf %lf %lf", &a[0], &a[1], &a[2]) != 3) { fclose(f); return -1; }
    if (!fgets(line, sizeof line, f) || sscanf(line, "%lf %lf %lf", &b[0], &b[1], &b[2]) != 3) { fclose(f); return -1; }
    memset(c->H, 0, sizeof c->H);
    c->H[0][0] = a[0]; c->H[0][1] = a[1]; c->H[1][1] = a[2];
    c->H[0][2] = b[0]; c->H[1][2] = b[1]; c->H[2][2] = b[2];
    if (!(c->H[0][0] > 0 && c->H[1][1] > 0 && c->H[2][2] > 0)) { fclose(f); return -1; }
    double I[3][3], det;
    invert3(c->H, I, &det);
    c->s = malloc(3 * c->N * sizeof(double));
    c->t = malloc(c->N * sizeof(int));
    c->nA = c->nB = c->badlabel = 0;
    int idx = 0;
    while (idx < c->N && fgets(line, sizeof line, f)) {
        char *p = line;
        while (*p == ' ' || *p == '\t') p++;
        if (*p == '#' || *p == '\n' || *p == '\r' || *p == '\0') continue;
        double r[3]; char sp[16];
        if (sscanf(p, "%lf %lf %lf %15s", &r[0], &r[1], &r[2], sp) != 4) { fclose(f); return -1; }
        if (!isfinite(r[0]) || !isfinite(r[1]) || !isfinite(r[2])) { fclose(f); return -1; }
        for (int k = 0; k < 3; k++) {
            double v = I[k][0]*r[0] + I[k][1]*r[1] + I[k][2]*r[2];
            c->s[3*idx+k] = v - floor(v);
        }
        if (sp[0] == 'A' && sp[1] == '\0') { c->t[idx] = 0; c->nA++; }
        else if (sp[0] == 'B' && sp[1] == '\0') { c->t[idx] = 1; c->nB++; }
        else { c->t[idx] = 0; c->badlabel++; }
        idx++;
    }
    fclose(f);
    return idx == c->N ? 0 : -1;
}

static void evaluate(const Cell *c, Res *R) {
    int N = c->N;
    double I[3][3], det;
    invert3(c->H, I, &det);
    double vol = fabs(det);
    int nm[3];
    for (int k = 0; k < 3; k++) {
        double rn = sqrt(I[k][0]*I[k][0] + I[k][1]*I[k][1] + I[k][2]*I[k][2]);
        nm[k] = (int)ceil(2.5 * rn) + 1;   /* generous bound: any image pair within rc is covered */
    }
    double *g = calloc(3 * N, sizeof(double));
    double vir[3][3] = {{0}};
    double E = 0.0, rm2 = 1e300;
    const double sr = 1.0/2.5, sr6 = pow(sr, 6), sr12 = sr6*sr6;
    const double c2 = 6.0*sr12 - 3.0*sr6, c0 = -(7.0*sr12 - 4.0*sr6);
    for (int i = 0; i < N; i++) {
        for (int j = i; j < N; j++) {
            int ti = c->t[i], tj = c->t[j];
            double sig = SIG[ti][tj], eps = EPS[ti][tj];
            double rc2 = 2.5*sig*2.5*sig, sig2 = sig*sig, irc2 = 1.0/rc2;
            for (int nx = -nm[0]; nx <= nm[0]; nx++)
            for (int ny = -nm[1]; ny <= nm[1]; ny++)
            for (int nz = -nm[2]; nz <= nm[2]; nz++) {
                if (i == j && (nx < 0 || (nx == 0 && (ny < 0 || (ny == 0 && nz <= 0))))) continue;
                double d0 = c->s[3*j]   - c->s[3*i]   + nx;
                double d1 = c->s[3*j+1] - c->s[3*i+1] + ny;
                double d2 = c->s[3*j+2] - c->s[3*i+2] + nz;
                double dx = c->H[0][0]*d0 + c->H[0][1]*d1 + c->H[0][2]*d2;
                double dy = c->H[1][1]*d1 + c->H[1][2]*d2;
                double dz = c->H[2][2]*d2;
                double r2 = dx*dx + dy*dy + dz*dz;
                if (r2 >= rc2) continue;
                if (r2 < rm2) rm2 = r2;
                double ir2 = 1.0/r2, u2 = sig2*ir2, u6 = u2*u2*u2, u12 = u6*u6;
                E += 4.0*eps*(u12 - u6 + c2*r2*irc2 + c0);
                double w = 4.0*eps*((-12.0*u12 + 6.0*u6)*ir2 + 2.0*c2*irc2); /* (1/r) dphi/dr */
                if (i != j) {
                    g[3*i]   -= w*dx; g[3*i+1] -= w*dy; g[3*i+2] -= w*dz;
                    g[3*j]   += w*dx; g[3*j+1] += w*dy; g[3*j+2] += w*dz;
                }
                vir[0][0] += w*dx*dx; vir[0][1] += w*dx*dy; vir[0][2] += w*dx*dz;
                vir[1][1] += w*dy*dy; vir[1][2] += w*dy*dz; vir[2][2] += w*dz*dz;
            }
        }
    }
    vir[1][0] = vir[0][1]; vir[2][0] = vir[0][2]; vir[2][1] = vir[1][2];
    R->maxf = 0; R->maxs = 0;
    for (int i = 0; i < N; i++) {
        double f = sqrt(g[3*i]*g[3*i] + g[3*i+1]*g[3*i+1] + g[3*i+2]*g[3*i+2]);
        if (f > R->maxf) R->maxf = f;
    }
    for (int a = 0; a < 3; a++) for (int b = 0; b < 3; b++) { double z = fabs(vir[a][b]/vol); if (z > R->maxs) R->maxs = z; }
    R->en = E / N; R->rmin = sqrt(rm2); R->vol = vol;
    free(g);
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s --calib|--claim|--eval FILE [EXPECTED]\n", argv[0]); return 2; }
    const char *mode = argv[1], *path = argv[2];
    Cell c;
    if (load(path, &c) != 0) { printf("C %s %s: PARSE ERROR\nREJECT\n", mode, base(path)); return 1; }
    Res R;
    evaluate(&c, &R);
    printf("C %s %s: N=%d (%dA+%dB) E/N=%.15f max|F|=%.3e max|S|=%.3e rmin=%.6f V/N=%.6f\n",
           mode + 2, base(path), c.N, c.nA, c.nB, R.en, R.maxf, R.maxs, R.rmin, R.vol/c.N);
    printf("EN=%.17g\n", R.en);
    int rc = 0;
    if (strcmp(mode, "--calib") == 0) {
        if (argc < 4) return 2;
        double exp_ = atof(argv[3]), diff = fabs(R.en - exp_);
        int ok = diff <= 1e-5 && c.badlabel == 0;
        printf("calibration expected=%.6f |diff|=%.3e -> %s\n", exp_, diff, ok ? "OK" : "MISMATCH");
        rc = ok ? 0 : 1;
    } else if (strcmp(mode, "--claim") == 0) {
        int okN = (c.N >= 321 && c.N <= 5000);
        int okC = (c.badlabel == 0 && c.nA == 4*c.nB && c.nA + c.nB == c.N);
        int okE = (R.en <= -7.502546);
        int okF = (R.maxf < 1e-8);
        int okS = (R.maxs < 1e-7);
        int okR = (R.rmin > 0.5);
        printf("p1 checks: 321<=N<=5000:%s  N_A==4*N_B:%s  E/N<=-7.502546:%s  max|F|<1e-8:%s  max|S|<1e-7:%s  rmin>0.5:%s\n",
               okN?"yes":"no", okC?"yes":"no", okE?"yes":"no", okF?"yes":"no", okS?"yes":"no", okR?"yes":"no");
        int ok = okN && okC && okE && okF && okS && okR;
        printf("%s\n", ok ? "ACCEPT" : "REJECT");
        rc = ok ? 0 : 1;
    }
    free(c.s); free(c.t);
    return rc;
}
