
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <time.h>
#include "glue_params.h"

#define MAX_N 256
#define MAX_PAIRS (MAX_N * (MAX_N - 1) / 2)

typedef struct { uint64_t s[4]; } RNG;

static inline uint64_t rotl64(const uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }
static uint64_t splitmix64(uint64_t *x) {
    uint64_t z = (*x += 0x9e3779b97f4a7c15ULL);
    z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
    z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
    return z ^ (z >> 31);
}
static void rng_seed(RNG *r, uint64_t seed) {
    for (int i = 0; i < 4; i++) r->s[i] = splitmix64(&seed);
}
static inline uint64_t rng_next(RNG *r) {
    const uint64_t res = rotl64(r->s[1] * 5, 7) * 9;
    const uint64_t t = r->s[1] << 17;
    r->s[2] ^= r->s[0]; r->s[3] ^= r->s[1]; r->s[1] ^= r->s[2]; r->s[0] ^= r->s[3];
    r->s[2] ^= t; r->s[3] = rotl64(r->s[3], 45);
    return res;
}
static inline double rng_uniform(RNG *r) { return (rng_next(r) >> 11) * (1.0 / 9007199254740992.0); }
static inline double rng_gauss(RNG *r) {
    double u1 = rng_uniform(r); if (u1 < 1e-15) u1 = 1e-15;
    double u2 = rng_uniform(r);
    return sqrt(-2.0 * log(u1)) * cos(6.28318530717958647692 * u2);
}

static inline double now_sec(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + ts.tv_nsec * 1e-9;
}

// --- Spline evaluation for Al ---
static inline void seval_both(int n, double u, const double *x, const double *y,
                              const double *b, const double *c, const double *d,
                              double *val, double *dval) {
    int i;
    if (u < x[0]) {
        i = 0;
    } else if (u >= x[n - 1]) {
        i = n - 1;
    } else {
        int lo = 0, hi = n;
        while (hi > lo + 1) {
            int mid = (lo + hi) >> 1;
            if (u < x[mid]) hi = mid; else lo = mid;
        }
        i = lo;
    }
    double dx = u - x[i];
    *val  = y[i] + dx * (b[i] + dx * (c[i] + dx * d[i]));
    *dval = b[i] + dx * (2.0 * c[i] + 3.0 * dx * d[i]);
}

typedef struct {
    int i, j;
    double dx, dy, dz;
    double inv_r;
    double dv2, drh;
} Pair;

static Pair g_pairs[MAX_PAIRS];

static double eval_al(int N, const double *x, double *g, double *e_atom) {
    double rho[MAX_N], du[MAX_N];
    for (int i = 0; i < N; i++) {
        rho[i] = 0.0;
        if (e_atom) e_atom[i] = 0.0;
        if (g) { g[3*i] = 0.0; g[3*i+1] = 0.0; g[3*i+2] = 0.0; }
    }
    const double rrc2 = AL_RRC * AL_RRC;
    double E = 0.0;
    int np = 0;
    for (int i = 0; i < N; i++) {
        double xi = x[3*i], yi = x[3*i+1], zi = x[3*i+2];
        for (int j = i + 1; j < N; j++) {
            double dx = xi - x[3*j];
            double dy = yi - x[3*j+1];
            double dz = zi - x[3*j+2];
            double r2 = dx*dx + dy*dy + dz*dz;
            if (r2 < rrc2) {
                double r = sqrt(r2);
                double v2, dv2, rh, drh;
                seval_both(17, r, AL_XV2, AL_YV2, AL_BV2, AL_CV2, AL_DV2, &v2, &dv2);
                seval_both(17, r, AL_XRH, AL_YRH, AL_BRH, AL_CRH, AL_DRH, &rh, &drh);
                E += v2;
                if (e_atom) { e_atom[i] += 0.5 * v2; e_atom[j] += 0.5 * v2; }
                rho[i] += rh;
                rho[j] += rh;
                if (g) {
                    Pair *p = &g_pairs[np++];
                    p->i = i; p->j = j;
                    p->dx = dx; p->dy = dy; p->dz = dz;
                    p->inv_r = 1.0 / r;
                    p->dv2 = dv2; p->drh = drh;
                }
            }
        }
    }
    for (int i = 0; i < N; i++) {
        double uval, duval;
        if (rho[i] <= AL_U_ARGMIN) { uval = 0.0; duval = 0.0; }
        else seval_both(13, rho[i], AL_XUU, AL_YUU, AL_BUU, AL_CUU, AL_DUU, &uval, &duval);
        E += uval;
        if (e_atom) e_atom[i] += uval;
        du[i] = duval;
    }
    if (g) {
        for (int k = 0; k < np; k++) {
            const Pair *p = &g_pairs[k];
            double f = (p->dv2 + (du[p->i] + du[p->j]) * p->drh) * p->inv_r;
            double fx = f * p->dx, fy = f * p->dy, fz = f * p->dz;
            g[3*p->i]   += fx; g[3*p->i+1] += fy; g[3*p->i+2] += fz;
            g[3*p->j]   -= fx; g[3*p->j+1] -= fy; g[3*p->j+2] -= fz;
        }
    }
    return E;
}

static double eval_pb(int N, const double *x, double *g, double *e_atom) {
    double rho[MAX_N], du[MAX_N];
    for (int i = 0; i < N; i++) {
        rho[i] = 0.0;
        if (e_atom) e_atom[i] = 0.0;
        if (g) { g[3*i] = 0.0; g[3*i+1] = 0.0; g[3*i+2] = 0.0; }
    }
    const double rrc2 = PB_RRC * PB_RRC;
    double E = 0.0;
    int np = 0;
    for (int i = 0; i < N; i++) {
        double xi = x[3*i], yi = x[3*i+1], zi = x[3*i+2];
        for (int j = i + 1; j < N; j++) {
            double dx = xi - x[3*j];
            double dy = yi - x[3*j+1];
            double dz = zi - x[3*j+2];
            double r2 = dx*dx + dy*dy + dz*dz;
            if (r2 < rrc2) {
                double r = sqrt(r2);
                double rh, drh;
                if (r >= PB_RRB) {
                    double t = r - PB_RRC;
                    rh = (t*t) * (PB_R2III + t * PB_R3III);
                    drh = t * (2.0 * PB_R2III + 3.0 * t * PB_R3III);
                } else if (r >= PB_RRD) {
                    double t = r - PB_RRD;
                    rh = PB_RHOD + t * (PB_R1II + t * (PB_R2II + t * PB_R3II));
                    drh = PB_R1II + t * (2.0 * PB_R2II + 3.0 * t * PB_R3II);
                } else {
                    double t = r - PB_RRD;
                    rh = PB_RHOD + t * (PB_R1I + t * (PB_R2I + t * PB_R3I));
                    drh = PB_R1I + t * (2.0 * PB_R2I + 3.0 * t * PB_R3I);
                }
                double v2 = 0.0, dv2 = 0.0;
                if (r < PB_RC) {
                    if (r >= PB_A) {
                        double t = r - PB_RC;
                        v2 = (t*t*t) * (PB_A5III*t*t + PB_A4III*t + PB_A3III);
                        dv2 = (t*t) * (5.0*PB_A5III*t*t + 4.0*PB_A4III*t + 3.0*PB_A3III);
                    } else if (r >= PB_D) {
                        double t = r - PB_D;
                        v2 = PB_A0II + t*(PB_A1II + t*(PB_A2II + t*(PB_A3II + t*(PB_A4II + t*(PB_A5II + t*PB_A6II)))));
                        dv2 = PB_A1II + t*(2.0*PB_A2II + t*(3.0*PB_A3II + t*(4.0*PB_A4II + t*(5.0*PB_A5II + t*6.0*PB_A6II))));
                    } else {
                        double t = r - PB_D;
                        v2 = PB_A0I + t*(PB_A1I + t*(PB_A2I + t*(PB_A3I + t*PB_A4I)));
                        dv2 = PB_A1I + t*(2.0*PB_A2I + t*(3.0*PB_A3I + t*4.0*PB_A4I));
                    }
                }
                E += v2;
                if (e_atom) { e_atom[i] += 0.5 * v2; e_atom[j] += 0.5 * v2; }
                rho[i] += rh;
                rho[j] += rh;
                if (g) {
                    Pair *p = &g_pairs[np++];
                    p->i = i; p->j = j;
                    p->dx = dx; p->dy = dy; p->dz = dz;
                    p->inv_r = 1.0 / r;
                    p->dv2 = dv2; p->drh = drh;
                }
            }
        }
    }
    for (int i = 0; i < N; i++) {
        double uval, duval;
        double d = rho[i];
        if (d > PB_DB) {
            double t = d - PB_DB;
            uval = PB_UB + (t*t) * (PB_B2III + t * PB_B3III);
            duval = t * (2.0 * PB_B2III + 3.0 * t * PB_B3III);
        } else if (d > PB_DSW) {
            double t = d - PB_DB;
            uval = PB_UB + (t*t) * (PB_B2II + t * (PB_B3II + t * PB_B4II));
            duval = t * (2.0 * PB_B2II + t * (3.0 * PB_B3II + 4.0 * t * PB_B4II));
        } else {
            double t = d - PB_DSW;
            uval = PB_B0I + t*(PB_B1I + t*(PB_B2I + t*(PB_B3I + t*PB_B4I)));
            duval = PB_B1I + t*(2.0*PB_B2I + t*(3.0*PB_B3I + 4.0*t*PB_B4I));
        }
        E += uval;
        if (e_atom) e_atom[i] += uval;
        du[i] = duval;
    }
    if (g) {
        for (int k = 0; k < np; k++) {
            const Pair *p = &g_pairs[k];
            double f = (p->dv2 + (du[p->i] + du[p->j]) * p->drh) * p->inv_r;
            double fx = f * p->dx, fy = f * p->dy, fz = f * p->dz;
            g[3*p->i]   += fx; g[3*p->i+1] += fy; g[3*p->i+2] += fz;
            g[3*p->j]   -= fx; g[3*p->j+1] -= fy; g[3*p->j+2] -= fz;
        }
    }
    return E;
}

static int g_is_al = 1;
static inline double eval_pot(int N, const double *x, double *g, double *e_atom) {
    return g_is_al ? eval_al(N, x, g, e_atom) : eval_pb(N, x, g, e_atom);
}

// --- Fast L-BFGS (m = 10) ---
#define LBFGS_M 10
static double lbfgs_minimize(int N, double *x, double gtol, int max_iter, int *out_evals) {
    int dim = 3 * N;
    double g[3*MAX_N], g_new[3*MAX_N], x_new[3*MAX_N], d[3*MAX_N], q[3*MAX_N];
    double s[LBFGS_M][3*MAX_N], y[LBFGS_M][3*MAX_N];
    double rho[LBFGS_M], alpha[LBFGS_M];
    int m_used = 0, head = 0;
    int evals = 1;
    double f = eval_pot(N, x, g, NULL);

    for (int iter = 0; iter < max_iter; iter++) {
        double gnorm2 = 0.0;
        for (int i = 0; i < dim; i++) gnorm2 += g[i] * g[i];
        double grms = sqrt(gnorm2 / dim);
        if (grms < gtol) break;

        // Two-loop recursion
        memcpy(q, g, dim * sizeof(double));
        for (int k = m_used - 1; k >= 0; k--) {
            int idx = (head - m_used + k + LBFGS_M) % LBFGS_M;
            double dot = 0.0;
            for (int i = 0; i < dim; i++) dot += s[idx][i] * q[i];
            alpha[k] = rho[idx] * dot;
            for (int i = 0; i < dim; i++) q[i] -= alpha[k] * y[idx][i];
        }
        double gamma = 1.0;
        if (m_used > 0) {
            int last = (head - 1 + LBFGS_M) % LBFGS_M;
            double sy = 0.0, yy = 0.0;
            for (int i = 0; i < dim; i++) { sy += s[last][i]*y[last][i]; yy += y[last][i]*y[last][i]; }
            if (yy > 1e-30 && sy > 0.0) gamma = sy / yy;
        } else {
            double gn = sqrt(gnorm2);
            gamma = (gn > 1.0) ? (0.5 / gn) : 0.5;
        }
        for (int i = 0; i < dim; i++) d[i] = -gamma * q[i];
        for (int k = 0; k < m_used; k++) {
            int idx = (head - m_used + k + LBFGS_M) % LBFGS_M;
            double dot = 0.0;
            for (int i = 0; i < dim; i++) dot += y[idx][i] * d[i];
            double beta = rho[idx] * dot;
            for (int i = 0; i < dim; i++) d[i] += s[idx][i] * (alpha[k] - beta);
        }

        double dg = 0.0;
        for (int i = 0; i < dim; i++) dg += d[i] * g[i];
        if (dg >= 0.0) {
            m_used = 0;
            for (int i = 0; i < dim; i++) d[i] = -g[i];
            dg = -gnorm2;
        }

        // Cap max atom step to 0.35 A to avoid crashing atoms
        double max_step = 0.0;
        for (int i = 0; i < N; i++) {
            double s2 = d[3*i]*d[3*i] + d[3*i+1]*d[3*i+1] + d[3*i+2]*d[3*i+2];
            if (s2 > max_step) max_step = s2;
        }
        double step = 1.0;
        max_step = sqrt(max_step);
        if (max_step > 0.35) step = 0.35 / max_step;

        double f_new = f;
        int ok = 0;
        for (int ls = 0; ls < 18; ls++) {
            for (int i = 0; i < dim; i++) x_new[i] = x[i] + step * d[i];
            f_new = eval_pot(N, x_new, g_new, NULL);
            evals++;
            if (f_new <= f + 1e-4 * step * dg) { ok = 1; break; }
            step *= 0.45;
        }
        if (!ok) {
            if (m_used > 0) { m_used = 0; continue; }
            break;
        }

        double sy = 0.0;
        for (int i = 0; i < dim; i++) {
            s[head][i] = x_new[i] - x[i];
            y[head][i] = g_new[i] - g[i];
            sy += s[head][i] * y[head][i];
        }
        if (sy > 1e-24) {
            rho[head] = 1.0 / sy;
            head = (head + 1) % LBFGS_M;
            if (m_used < LBFGS_M) m_used++;
        }
        memcpy(x, x_new, dim * sizeof(double));
        memcpy(g, g_new, dim * sizeof(double));
        f = f_new;
    }
    if (out_evals) *out_evals = evals;
    return f;
}

static void center_cluster(int N, double *x) {
    double cx = 0, cy = 0, cz = 0;
    for (int i = 0; i < N; i++) { cx += x[3*i]; cy += x[3*i+1]; cz += x[3*i+2]; }
    cx /= N; cy /= N; cz /= N;
    for (int i = 0; i < N; i++) { x[3*i] -= cx; x[3*i+1] -= cy; x[3*i+2] -= cz; }
}

static int is_connected(int N, const double *x, double r_bond) {
    int vis[MAX_N] = {0}, q[MAX_N];
    int head = 0, tail = 0;
    vis[0] = 1; q[tail++] = 0;
    double rb2 = r_bond * r_bond;
    while (head < tail) {
        int u = q[head++];
        for (int v = 0; v < N; v++) {
            if (!vis[v]) {
                double dx = x[3*u]-x[3*v], dy = x[3*u+1]-x[3*v+1], dz = x[3*u+2]-x[3*v+2];
                if (dx*dx+dy*dy+dz*dz < rb2) { vis[v] = 1; q[tail++] = v; }
            }
        }
    }
    return tail == N;
}

static double min_pair_dist(int N, const double *x) {
    double m2 = 1e30;
    for (int i = 0; i < N; i++)
        for (int j = i + 1; j < N; j++) {
            double dx = x[3*i]-x[3*j], dy = x[3*i+1]-x[3*j+1], dz = x[3*i+2]-x[3*j+2];
            double r2 = dx*dx+dy*dy+dz*dz;
            if (r2 < m2) m2 = r2;
        }
    return sqrt(m2);
}

static int load_pts(const char *path, double *x) {
    FILE *fp = fopen(path, "r");
    if (!fp) return -1;
    int n = 0;
    double a, b, c;
    while (n < MAX_N && fscanf(fp, "%lf %lf %lf", &a, &b, &c) == 3) {
        x[3*n] = a; x[3*n+1] = b; x[3*n+2] = c;
        n++;
    }
    fclose(fp);
    return n;
}

static void save_pts(const char *path, int N, const double *x) {
    FILE *fp = fopen(path, "w");
    if (!fp) return;
    for (int i = 0; i < N; i++)
        fprintf(fp, "%22.15f %22.15f %22.15f\n", x[3*i], x[3*i+1], x[3*i+2]);
    fclose(fp);
}

// Find a random non-overlapping surface site on an M-atom cluster
static void pick_surface_site(int M, const double *x, double r0, RNG *rng, double out[3]) {
    double rmax = 0.0;
    for (int i = 0; i < M; i++) {
        double r = sqrt(x[3*i]*x[3*i] + x[3*i+1]*x[3*i+1] + x[3*i+2]*x[3*i+2]);
        if (r > rmax) rmax = r;
    }
    for (int tries = 0; tries < 60; tries++) {
        double ux = rng_gauss(rng), uy = rng_gauss(rng), uz = rng_gauss(rng);
        double un = sqrt(ux*ux + uy*uy + uz*uz);
        if (un < 1e-12) continue;
        ux /= un; uy /= un; uz /= un;
        // Start outside cluster and bring inward until closest atom is ~r0
        double rad = rmax + r0;
        // Find max projection distance along u such that dist to all atoms >= 0.92*r0
        double best_t = rad;
        for (double t = rmax + r0; t >= 0.0; t -= 0.15) {
            double px = t*ux, py = t*uy, pz = t*uz;
            double md2 = 1e30;
            for (int i = 0; i < M; i++) {
                double dx = px-x[3*i], dy = py-x[3*i+1], dz = pz-x[3*i+2];
                double d2 = dx*dx+dy*dy+dz*dz;
                if (d2 < md2) md2 = d2;
            }
            if (md2 < (0.88*r0)*(0.88*r0)) break;
            best_t = t;
        }
        out[0] = best_t*ux; out[1] = best_t*uy; out[2] = best_t*uz;
        return;
    }
    out[0] = rmax + r0; out[1] = 0.0; out[2] = 0.0;
}

// Deaven-Ho cut-and-splice crossover of two N-atom clusters
static void deaven_ho(int N, const double *a, const double *b, RNG *rng, double *out) {
    double ux = rng_gauss(rng), uy = rng_gauss(rng), uz = rng_gauss(rng);
    double un = sqrt(ux*ux + uy*uy + uz*uz);
    if (un < 1e-12) { ux = 1; uy = 0; uz = 0; } else { ux /= un; uy /= un; uz /= un; }
    // Project atoms of a and b onto u
    double pa[MAX_N], pb[MAX_N];
    int ia[MAX_N], ib[MAX_N];
    for (int i = 0; i < N; i++) {
        pa[i] = a[3*i]*ux + a[3*i+1]*uy + a[3*i+2]*uz; ia[i] = i;
        pb[i] = b[3*i]*ux + b[3*i+1]*uy + b[3*i+2]*uz; ib[i] = i;
    }
    // Simple insertion sort
    for (int i = 1; i < N; i++) {
        double kv = pa[i]; int ki = ia[i], j = i - 1;
        while (j >= 0 && pa[j] > kv) { pa[j+1] = pa[j]; ia[j+1] = ia[j]; j--; }
        pa[j+1] = kv; ia[j+1] = ki;
    }
    for (int i = 1; i < N; i++) {
        double kv = pb[i]; int ki = ib[i], j = i - 1;
        while (j >= 0 && pb[j] > kv) { pb[j+1] = pb[j]; ib[j+1] = ib[j]; j--; }
        pb[j+1] = kv; ib[j+1] = ki;
    }
    int cut = N / 3 + (int)(rng_uniform(rng) * (N / 3));
    if (cut < 1) cut = 1;
    if (cut >= N) cut = N - 1;
    for (int i = 0; i < cut; i++) {
        int idx = ia[i];
        out[3*i] = a[3*idx]; out[3*i+1] = a[3*idx+1]; out[3*i+2] = a[3*idx+2];
    }
    for (int i = cut; i < N; i++) {
        int idx = ib[i];
        out[3*i] = b[3*idx]; out[3*i+1] = b[3*idx+1]; out[3*i+2] = b[3*idx+2];
    }
    center_cluster(N, out);
}

// Move: surface-atom relocation (move k highest-energy atoms to new surface sites)
static void move_surface_reloc(int N, const double *in, double *out, int k_move, double r0, RNG *rng) {
    memcpy(out, in, 3 * N * sizeof(double));
    double ea[MAX_N];
    eval_pot(N, out, NULL, ea);
    int ord[MAX_N];
    for (int i = 0; i < N; i++) ord[i] = i;
    // Partial sort: find top k_move + 6 highest-energy (least negative) atoms
    int pool = k_move + 8; if (pool > N) pool = N;
    for (int i = 0; i < pool; i++) {
        int best = i;
        for (int j = i + 1; j < N; j++) if (ea[ord[j]] > ea[ord[best]]) best = j;
        int tmp = ord[i]; ord[i] = ord[best]; ord[best] = tmp;
    }
    for (int m = 0; m < k_move; m++) {
        int pick = m + (int)(rng_uniform(rng) * (pool - m));
        int tmp = ord[m]; ord[m] = ord[pick]; ord[pick] = tmp;
        int idx = ord[m];
        // Temporarily swap out atom idx to end and pick surface site on remaining N-1
        double tmp_xyz[3] = { out[3*idx], out[3*idx+1], out[3*idx+2] };
        out[3*idx] = out[3*(N-1)]; out[3*idx+1] = out[3*(N-1)+1]; out[3*idx+2] = out[3*(N-1)+2];
        double site[3];
        pick_surface_site(N - 1, out, r0, rng, site);
        out[3*(N-1)] = out[3*idx]; out[3*(N-1)+1] = out[3*idx+1]; out[3*(N-1)+2] = out[3*idx+2];
        out[3*idx] = site[0]; out[3*idx+1] = site[1]; out[3*idx+2] = site[2];
        (void)tmp_xyz;
    }
    // Small rattle
    for (int i = 0; i < 3 * N; i++) out[i] += 0.08 * r0 * (2.0 * rng_uniform(rng) - 1.0);
}

// Move: half-cluster twist (rotate one hemisphere around a random plane)
static void move_twist(int N, const double *in, double *out, RNG *rng) {
    memcpy(out, in, 3 * N * sizeof(double));
    double ux = rng_gauss(rng), uy = rng_gauss(rng), uz = rng_gauss(rng);
    double un = sqrt(ux*ux + uy*uy + uz*uz);
    if (un < 1e-12) { ux = 0; uy = 0; uz = 1; } else { ux /= un; uy /= un; uz /= un; }
    double ang = (0.2 + 1.0 * rng_uniform(rng)) * (rng_uniform(rng) < 0.5 ? 1.0 : -1.0);
    double ca = cos(ang), sa = sin(ang);
    double shift = 0.5 * (2.0 * rng_uniform(rng) - 1.0);
    for (int i = 0; i < N; i++) {
        double px = out[3*i], py = out[3*i+1], pz = out[3*i+2];
        double dot = px*ux + py*uy + pz*uz;
        if (dot > shift) {
            // Rodrigues rotation around u
            double cx = uy*pz - uz*py, cy = uz*px - ux*pz, cz = ux*py - uy*px;
            out[3*i]   = px*ca + cx*sa + ux*dot*(1.0 - ca);
            out[3*i+1] = py*ca + cy*sa + uy*dot*(1.0 - ca);
            out[3*i+2] = pz*ca + cz*sa + uz*dot*(1.0 - ca);
        }
    }
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "Usage: %s <al|pb> <verify|polish|hunt> ...\n", argv[0]);
        return 1;
    }
    g_is_al = (strcmp(argv[1], "al") == 0);
    const double r0 = g_is_al ? 2.86 : 3.47;
    const double r_bond = g_is_al ? 4.2 : 4.8;
    const char *mode = argv[2];

    if (strcmp(mode, "verify") == 0) {
        double x[3*MAX_N], g[3*MAX_N];
        int N = load_pts(argv[3], x);
        double E = eval_pot(N, x, g, NULL);
        double gnorm = 0.0;
        for (int i = 0; i < 3*N; i++) gnorm += g[i]*g[i];
        gnorm = sqrt(gnorm);
        printf("VERIFY %s N=%d E=%.15f gnorm=%.3e", argv[1], N, E, gnorm);
        if (N <= 30) {
            // Perturb slightly so gradient is large and test central finite differences
            RNG rng; rng_seed(&rng, 42);
            for (int i = 0; i < 3*N; i++) x[i] += 0.05 * (2.0 * rng_uniform(&rng) - 1.0);
            eval_pot(N, x, g, NULL);
            double h = 1e-6, max_err = 0.0, max_rel = 0.0;
            for (int i = 0; i < 3*N; i++) {
                double orig = x[i];
                x[i] = orig + h; double ep = eval_pot(N, x, NULL, NULL);
                x[i] = orig - h; double em = eval_pot(N, x, NULL, NULL);
                x[i] = orig;
                double fd = (ep - em) / (2.0 * h);
                double err = fabs(fd - g[i]);
                double rel = err / (1.0 + fabs(g[i]));
                if (err > max_err) max_err = err;
                if (rel > max_rel) max_rel = rel;
            }
            printf(" fd_max_abs=%.3e fd_max_rel=%.3e", max_err, max_rel);
        }
        printf("\n");
        return 0;
    }

    if (strcmp(mode, "polish") == 0) {
        double x[3*MAX_N], g[3*MAX_N];
        int N = load_pts(argv[3], x);
        double e0 = eval_pot(N, x, NULL, NULL);
        int evals = 0;
        double e1 = lbfgs_minimize(N, x, 1e-12, 2000, &evals);
        eval_pot(N, x, g, NULL);
        double gn = 0.0; for (int i = 0; i < 3*N; i++) gn += g[i]*g[i];
        gn = sqrt(gn);
        if (argc >= 5) save_pts(argv[4], N, x);
        printf("POLISH %s N=%d E0=%.15f E1=%.15f dE=%.3e gnorm=%.3e evals=%d\n",
               argv[1], N, e0, e1, e1 - e0, gn, evals);
        return 0;
    }

    if (strcmp(mode, "hunt") == 0) {
        // args: <al|pb> hunt <N> <pts_dir> <other_pts_dir> <out_best_file> <budget_secs> <rng_seed>
        if (argc < 9) return 1;
        int N = atoi(argv[3]);
        const char *pts_dir = argv[4];
        const char *other_dir = argv[5];
        const char *out_best = argv[6];
        double budget = atof(argv[7]);
        uint64_t seed = strtoull(argv[8], NULL, 10);
        RNG rng; rng_seed(&rng, seed);

        double t0 = now_sec();
        char path[512];
        double x_inc[3*MAX_N], x_best[3*MAX_N], x_cur[3*MAX_N], x_try[3*MAX_N];
        snprintf(path, sizeof(path), "%s/%d", pts_dir, N);
        int n_loaded = load_pts(path, x_inc);
        if (n_loaded != N) { fprintf(stderr, "Failed load %s\n", path); return 1; }
        center_cluster(N, x_inc);

        int tot_mins = 0;
        double E_inc_raw = eval_pot(N, x_inc, NULL, NULL);
        double E_inc = lbfgs_minimize(N, x_inc, 1e-10, 1000, NULL);
        tot_mins++;
        double E_best = E_inc;
        memcpy(x_best, x_inc, 3 * N * sizeof(double));
        int best_src = 0; // 0=inc, 1=N-1, 2=N+1, 3=other, 4=BH, 5=GA

        // Pool of distinct low-energy minima for Deaven-Ho crossover
        #define POOL_MAX 8
        double pool_x[POOL_MAX][3*MAX_N];
        double pool_e[POOL_MAX];
        int pool_n = 0;
        memcpy(pool_x[0], x_inc, 3*N*sizeof(double));
        pool_e[0] = E_inc; pool_n = 1;

        void add_to_pool(const double *cand, double ec) {
            for (int p = 0; p < pool_n; p++) {
                if (fabs(pool_e[p] - ec) < 1e-4) return;
            }
            if (pool_n < POOL_MAX) {
                memcpy(pool_x[pool_n], cand, 3*N*sizeof(double));
                pool_e[pool_n] = ec; pool_n++;
            } else {
                int worst = 0;
                for (int p = 1; p < pool_n; p++) if (pool_e[p] > pool_e[worst]) worst = p;
                if (ec < pool_e[worst]) {
                    memcpy(pool_x[worst], cand, 3*N*sizeof(double));
                    pool_e[worst] = ec;
                }
            }
        }

        // --- Stage 1: Cross-size & cross-metal seeding ---
        // 1a. Other metal rescaled (Al <-> Pb)
        double scale = g_is_al ? (2.86 / 3.47) : (3.47 / 2.86);
        snprintf(path, sizeof(path), "%s/%d", other_dir, N);
        double x_tmp[3*MAX_N];
        if (load_pts(path, x_tmp) == N) {
            center_cluster(N, x_tmp);
            for (int i = 0; i < 3*N; i++) x_tmp[i] *= scale;
            double ec = lbfgs_minimize(N, x_tmp, 1e-7, 600, NULL); tot_mins++;
            if (is_connected(N, x_tmp, r_bond) && min_pair_dist(N, x_tmp) > 0.65 * r0) {
                add_to_pool(x_tmp, ec);
                if (ec < E_best - 1e-6) {
                    ec = lbfgs_minimize(N, x_tmp, 1e-10, 800, NULL);
                    if (ec < E_best - 1e-6) { E_best = ec; memcpy(x_best, x_tmp, 3*N*sizeof(double)); best_src = 3; }
                }
            }
        }

        // 1b. N-1 + 1 atom (up to 18 surface placements)
        snprintf(path, sizeof(path), "%s/%d", pts_dir, N - 1);
        if (load_pts(path, x_tmp) == N - 1) {
            center_cluster(N - 1, x_tmp);
            for (int t = 0; t < 18 && now_sec() - t0 < budget * 0.25; t++) {
                memcpy(x_try, x_tmp, 3 * (N - 1) * sizeof(double));
                double site[3];
                pick_surface_site(N - 1, x_tmp, r0, &rng, site);
                x_try[3*(N-1)] = site[0]; x_try[3*(N-1)+1] = site[1]; x_try[3*(N-1)+2] = site[2];
                double ec = lbfgs_minimize(N, x_try, 1e-6, 400, NULL); tot_mins++;
                if (is_connected(N, x_try, r_bond) && min_pair_dist(N, x_try) > 0.65 * r0) {
                    add_to_pool(x_try, ec);
                    if (ec < E_best - 1e-6) {
                        ec = lbfgs_minimize(N, x_try, 1e-10, 800, NULL);
                        if (ec < E_best - 1e-6) { E_best = ec; memcpy(x_best, x_try, 3*N*sizeof(double)); best_src = 1; }
                    }
                }
            }
        }

        // 1c. N+1 - 1 atom (remove each of top 18 highest-energy atoms)
        snprintf(path, sizeof(path), "%s/%d", pts_dir, N + 1);
        if (load_pts(path, x_tmp) == N + 1) {
            center_cluster(N + 1, x_tmp);
            double ea[MAX_N];
            eval_pot(N + 1, x_tmp, NULL, ea);
            int ord[MAX_N]; for (int i = 0; i < N + 1; i++) ord[i] = i;
            int ntry = 18; if (ntry > N + 1) ntry = N + 1;
            for (int i = 0; i < ntry; i++) {
                int best = i;
                for (int j = i + 1; j < N + 1; j++) if (ea[ord[j]] > ea[ord[best]]) best = j;
                int tmp = ord[i]; ord[i] = ord[best]; ord[best] = tmp;
            }
            for (int t = 0; t < ntry && now_sec() - t0 < budget * 0.40; t++) {
                int rem = ord[t], k = 0;
                for (int i = 0; i < N + 1; i++) {
                    if (i == rem) continue;
                    x_try[3*k] = x_tmp[3*i]; x_try[3*k+1] = x_tmp[3*i+1]; x_try[3*k+2] = x_tmp[3*i+2];
                    k++;
                }
                double ec = lbfgs_minimize(N, x_try, 1e-6, 400, NULL); tot_mins++;
                if (is_connected(N, x_try, r_bond) && min_pair_dist(N, x_try) > 0.65 * r0) {
                    add_to_pool(x_try, ec);
                    if (ec < E_best - 1e-6) {
                        ec = lbfgs_minimize(N, x_try, 1e-10, 800, NULL);
                        if (ec < E_best - 1e-6) { E_best = ec; memcpy(x_best, x_try, 3*N*sizeof(double)); best_src = 2; }
                    }
                }
            }
        }

        // --- Stage 2: Basin-hopping + surface relocation + twist + Deaven-Ho crossover ---
        memcpy(x_cur, x_best, 3 * N * sizeof(double));
        double E_cur = E_best;
        double temps[3] = { 0.18, 0.40, 0.75 };
        int step = 0, no_imp = 0;

        while (now_sec() - t0 < budget) {
            step++;
            double T = temps[(step / 25) % 3];
            double u = rng_uniform(&rng);
            int mv_type = 0;

            if (u < 0.42) {
                // Surface-atom relocation (1 to 3 atoms)
                int km = 1 + (int)(rng_uniform(&rng) * 3.0);
                move_surface_reloc(N, x_cur, x_try, km, r0, &rng);
                mv_type = 4;
            } else if (u < 0.72) {
                // Cartesian rattle
                double amp = (0.18 + 0.22 * rng_uniform(&rng)) * r0;
                for (int i = 0; i < 3 * N; i++) x_try[i] = x_cur[i] + amp * (2.0 * rng_uniform(&rng) - 1.0);
                mv_type = 4;
            } else if (u < 0.86) {
                // Hemisphere twist
                move_twist(N, x_cur, x_try, &rng);
                mv_type = 4;
            } else if (pool_n >= 2) {
                // Deaven-Ho crossover between two pool members
                int p1 = (int)(rng_uniform(&rng) * pool_n);
                int p2 = (int)(rng_uniform(&rng) * (pool_n - 1));
                if (p2 >= p1) p2++;
                deaven_ho(N, pool_x[p1], pool_x[p2], &rng, x_try);
                mv_type = 5;
            } else {
                move_surface_reloc(N, x_cur, x_try, 2, r0, &rng);
                mv_type = 4;
            }

            double ec = lbfgs_minimize(N, x_try, 1e-6, 350, NULL);
            tot_mins++;

            if (!is_connected(N, x_try, r_bond) || min_pair_dist(N, x_try) < 0.65 * r0) {
                continue;
            }
            center_cluster(N, x_try);
            add_to_pool(x_try, ec);

            if (ec < E_best - 1e-6) {
                ec = lbfgs_minimize(N, x_try, 1e-10, 1000, NULL);
                if (ec < E_best - 1e-6) {
                    E_best = ec;
                    memcpy(x_best, x_try, 3 * N * sizeof(double));
                    best_src = mv_type;
                    no_imp = 0;
                }
            }

            if (ec < E_cur || rng_uniform(&rng) < exp((E_cur - ec) / T)) {
                E_cur = ec;
                memcpy(x_cur, x_try, 3 * N * sizeof(double));
            } else {
                no_imp++;
                if (no_imp > 30) {
                    // Restart from random pool member
                    int p = (int)(rng_uniform(&rng) * pool_n);
                    memcpy(x_cur, pool_x[p], 3 * N * sizeof(double));
                    E_cur = pool_e[p];
                    no_imp = 0;
                }
            }
        }

        // Final polish of best
        E_best = lbfgs_minimize(N, x_best, 1e-12, 2000, NULL);
        if (E_best < E_inc - 1e-5) {
            save_pts(out_best, N, x_best);
        }
        double dE = E_best - E_inc;
        const char *src_names[] = {"inc", "N-1", "N+1", "other", "BH", "GA"};
        printf("HUNT %s N=%3d E_raw=%14.6f E_inc=%16.9f E_best=%16.9f dE=%+12.6f src=%-5s mins=%4d pool=%d t=%.1fs\n",
               argv[1], N, E_inc_raw, E_inc, E_best, dE, src_names[best_src], tot_mins, pool_n, now_sec() - t0);
        return 0;
    }

    return 1;
}
