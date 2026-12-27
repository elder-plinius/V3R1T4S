// Fast mDzugutov (m=4) cluster optimizer: exhaustive etching (N+1->N), surface-pocket grafting (N-1->N),
// guided single-atom surface relocation, and basin-hopping with L-BFGS.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>

#define MAXN 260
#define MAXD (3*MAXN)
#define MH 12

static const double A = 3.00, B = 2.109, a = 1.65, b = 1.94, c = 0.52, d = 0.55;
static const double a2 = 1.65*1.65, b2 = 1.94*1.94;

static double fg(int N, const double *x, double *g) {
    double E = 0.0;
    if (g) memset(g, 0, sizeof(double) * 3 * N);
    for (int i = 0; i < N; i++) {
        double xi = x[3*i], yi = x[3*i+1], zi = x[3*i+2];
        double gxi = 0, gyi = 0, gzi = 0;
        for (int j = i + 1; j < N; j++) {
            double dx = xi - x[3*j], dy = yi - x[3*j+1], dz = zi - x[3*j+2];
            double r2 = dx*dx + dy*dy + dz*dz;
            if (r2 >= b2) continue;
            double r = sqrt(r2);
            double rb = r - b;
            double e2 = exp(d / rb);
            double v = B * e2;
            double dv = B * e2 * (-d / (rb * rb));
            if (r < a) {
                double inv_r2 = 1.0 / r2;
                double inv_r4 = inv_r2 * inv_r2;
                double ra = r - a;
                double e1 = exp(c / ra);
                double t = inv_r4 - B;
                v += A * t * e1;
                dv += A * (-4.0 * inv_r4 / r) * e1 + A * t * e1 * (-c / (ra * ra));
            }
            E += v;
            if (g) {
                double f = dv / r;
                double fx = f * dx, fy = f * dy, fz = f * dz;
                gxi += fx; gyi += fy; gzi += fz;
                g[3*j] -= fx; g[3*j+1] -= fy; g[3*j+2] -= fz;
            }
        }
        if (g) { g[3*i] += gxi; g[3*i+1] += gyi; g[3*i+2] += gzi; }
    }
    return E;
}

static double lbfgs(int N, double *x, double *gout, int maxit, double gtol) {
    int n = 3 * N;
    double S[MH][MAXD], Y[MH][MAXD], rho[MH];
    double g[MAXD], ng[MAXD], dir[MAXD], xn[MAXD], q[MAXD];
    double E = fg(N, x, g);
    int k = 0;
    for (int it = 0; it < maxit; it++) {
        double gn2 = 0;
        for (int i = 0; i < n; i++) gn2 += g[i] * g[i];
        double gn = sqrt(gn2);
        if (gn < gtol) break;
        for (int i = 0; i < n; i++) q[i] = g[i];
        double alpha[MH];
        int cnt = k < MH ? k : MH;
        for (int h = 0; h < cnt; h++) {
            int idx = (k - 1 - h + 2 * MH) % MH;
            double s = 0;
            for (int i = 0; i < n; i++) s += S[idx][i] * q[i];
            alpha[h] = rho[idx] * s;
            for (int i = 0; i < n; i++) q[i] -= alpha[h] * Y[idx][i];
        }
        double gamma = 1.0;
        if (k > 0) {
            int idx = (k - 1) % MH;
            double sy = 0, yy = 0;
            for (int i = 0; i < n; i++) { sy += S[idx][i] * Y[idx][i]; yy += Y[idx][i] * Y[idx][i]; }
            if (yy > 0) gamma = sy / yy;
        }
        for (int i = 0; i < n; i++) q[i] *= gamma;
        for (int h = cnt - 1; h >= 0; h--) {
            int idx = (k - 1 - h + 2 * MH) % MH;
            double s = 0;
            for (int i = 0; i < n; i++) s += Y[idx][i] * q[i];
            double beta = rho[idx] * s;
            for (int i = 0; i < n; i++) q[i] += S[idx][i] * (alpha[h] - beta);
        }
        for (int i = 0; i < n; i++) dir[i] = -q[i];
        double dg = 0;
        for (int i = 0; i < n; i++) dg += dir[i] * g[i];
        if (dg >= 0) { for (int i = 0; i < n; i++) dir[i] = -g[i]; dg = -gn2; k = 0; }
        // Cap max atomic displacement per step to avoid blowing up
        double maxd = 0;
        for (int i = 0; i < n; i++) { double ad = fabs(dir[i]); if (ad > maxd) maxd = ad; }
        double step = (maxd > 0.3) ? (0.3 / maxd) : 1.0;
        double En = E; int ok = 0;
        for (int ls = 0; ls < 35; ls++) {
            for (int i = 0; i < n; i++) xn[i] = x[i] + step * dir[i];
            En = fg(N, xn, ng);
            if (En <= E + 1e-4 * step * dg) { ok = 1; break; }
            step *= 0.5;
        }
        if (!ok || step < 1e-11) break;
        if (E - En < 1e-13 * fabs(E) && gn < 1e-4) {
            memcpy(x, xn, sizeof(double) * n);
            memcpy(g, ng, sizeof(double) * n);
            E = En;
            break;
        }
        int idx = k % MH;
        double ys = 0;
        for (int i = 0; i < n; i++) { S[idx][i] = xn[i] - x[i]; Y[idx][i] = ng[i] - g[i]; ys += Y[idx][i] * S[idx][i]; }
        if (ys > 1e-20) { rho[idx] = 1.0 / ys; k++; }
        memcpy(x, xn, sizeof(double) * n);
        memcpy(g, ng, sizeof(double) * n);
        E = En;
    }
    if (gout) memcpy(gout, g, sizeof(double) * n);
    return E;
}

static int has_overlap(int N, const double *x) {
    for (int i = 0; i < N; i++)
        for (int j = i + 1; j < N; j++) {
            double dx = x[3*i]-x[3*j], dy = x[3*i+1]-x[3*j+1], dz = x[3*i+2]-x[3*j+2];
            if (dx*dx + dy*dy + dz*dz < 0.5) return 1;
        }
    return 0;
}

static double single_atom_E(int N, const double *x, double px, double py, double pz) {
    double E = 0;
    for (int j = 0; j < N; j++) {
        double dx = px - x[3*j], dy = py - x[3*j+1], dz = pz - x[3*j+2];
        double r2 = dx*dx + dy*dy + dz*dz;
        if (r2 < 0.64) return 1e9;
        if (r2 >= b2) continue;
        double r = sqrt(r2);
        E += B * exp(d / (r - b));
        if (r < a) {
            double inv_r2 = 1.0 / r2;
            E += A * (inv_r2 * inv_r2 - B) * exp(c / (r - a));
        }
    }
    return E;
}

// Find best surface pockets from triangular faces of neighbors (r < 1.35)
typedef struct { double x, y, z, e; } Site;
static int cmp_site(const void *p, const void *q) {
    double a = ((const Site*)p)->e, b = ((const Site*)q)->e;
    return (a < b) ? -1 : (a > b) ? 1 : 0;
}

static int find_pockets(int N, const double *x, Site *out, int max_out) {
    // Build neighbor list for r < 1.38
    int adj[MAXN][24], nadj[MAXN];
    memset(nadj, 0, sizeof(int) * N);
    for (int i = 0; i < N; i++) {
        for (int j = i + 1; j < N; j++) {
            double dx = x[3*i]-x[3*j], dy = x[3*i+1]-x[3*j+1], dz = x[3*i+2]-x[3*j+2];
            double r2 = dx*dx + dy*dy + dz*dz;
            if (r2 < 1.38 * 1.38) {
                if (nadj[i] < 24) adj[i][nadj[i]++] = j;
                if (nadj[j] < 24) adj[j][nadj[j]++] = i;
            }
        }
    }
    static Site cand[20000];
    int nc = 0;
    double req = 1.13;
    for (int i = 0; i < N; i++) {
        for (int a_i = 0; a_i < nadj[i]; a_i++) {
            int j = adj[i][a_i];
            if (j <= i) continue;
            for (int b_i = a_i + 1; b_i < nadj[i]; b_i++) {
                int k = adj[i][b_i];
                if (k <= j) continue;
                // Check if j and k are neighbors
                double dxjk = x[3*j]-x[3*k], dyjk = x[3*j+1]-x[3*k+1], dzjk = x[3*j+2]-x[3*k+2];
                if (dxjk*dxjk + dyjk*dyjk + dzjk*dzjk >= 1.38 * 1.38) continue;
                // Centroid and normal of triangle (i,j,k)
                double mx = (x[3*i]+x[3*j]+x[3*k])/3.0;
                double my = (x[3*i+1]+x[3*j+1]+x[3*k+1])/3.0;
                double mz = (x[3*i+2]+x[3*j+2]+x[3*k+2])/3.0;
                double ux = x[3*j]-x[3*i], uy = x[3*j+1]-x[3*i+1], uz = x[3*j+2]-x[3*i+2];
                double vx = x[3*k]-x[3*i], vy = x[3*k+1]-x[3*i+1], vz = x[3*k+2]-x[3*i+2];
                double nx = uy*vz - uz*vy, ny = uz*vx - ux*vz, nz = ux*vy - uy*vx;
                double nn = sqrt(nx*nx + ny*ny + nz*nz);
                if (nn < 1e-6) continue;
                nx /= nn; ny /= nn; nz /= nn;
                double h = 0.92; // approx tetrahedral height
                for (int sgn = -1; sgn <= 1; sgn += 2) {
                    double px = mx + sgn * h * nx, py = my + sgn * h * ny, pz = mz + sgn * h * nz;
                    double e = single_atom_E(N, x, px, py, pz);
                    if (e < -0.5 && nc < 20000) {
                        cand[nc++] = (Site){px, py, pz, e};
                    }
                }
            }
        }
    }
    qsort(cand, nc, sizeof(Site), cmp_site);
    int nout = 0;
    for (int c_i = 0; c_i < nc && nout < max_out; c_i++) {
        int dup = 0;
        for (int o = 0; o < nout; o++) {
            double dx = cand[c_i].x - out[o].x, dy = cand[c_i].y - out[o].y, dz = cand[c_i].z - out[o].z;
            if (dx*dx + dy*dy + dz*dz < 0.16) { dup = 1; break; }
        }
        if (!dup) out[nout++] = cand[c_i];
    }
    return nout;
}

static void atom_energies(int N, const double *x, double *ae) {
    for (int i = 0; i < N; i++) ae[i] = 0;
    for (int i = 0; i < N; i++) for (int j = i + 1; j < N; j++) {
        double dx = x[3*i]-x[3*j], dy = x[3*i+1]-x[3*j+1], dz = x[3*i+2]-x[3*j+2];
        double r2 = dx*dx + dy*dy + dz*dz;
        if (r2 >= b2) continue;
        double r = sqrt(r2);
        double v = B * exp(d / (r - b));
        if (r < a) { double ir2 = 1.0/r2; v += A * (ir2*ir2 - B) * exp(c / (r - a)); }
        ae[i] += 0.5 * v; ae[j] += 0.5 * v;
    }
}

static int readpts(const char *fn, double *x) {
    FILE *f = fopen(fn, "r");
    if (!f) return -1;
    char line[512]; int n = 0;
    while (fgets(line, sizeof line, f)) {
        char *tok[64]; int nt = 0;
        char *p = strtok(line, " \t\r\n");
        while (p && nt < 64) { tok[nt++] = p; p = strtok(NULL, " \t\r\n"); }
        if (nt < 3) continue;
        double v[3]; int ok = 1;
        for (int q = 0; q < 3; q++) {
            char *e; char buf[64]; strncpy(buf, tok[nt-3+q], 63); buf[63] = 0;
            for (char *z = buf; *z; z++) if (*z == 'D') *z = 'E';
            v[q] = strtod(buf, &e); if (e == buf) ok = 0;
        }
        if (!ok) continue;
        x[3*n] = v[0]; x[3*n+1] = v[1]; x[3*n+2] = v[2]; n++;
    }
    fclose(f); return n;
}

static void writepts(const char *fn, int N, const double *x) {
    FILE *f = fopen(fn, "w");
    for (int i = 0; i < N; i++) fprintf(f, "%.17g %.17g %.17g\n", x[3*i], x[3*i+1], x[3*i+2]);
    fclose(f);
}

static unsigned long long rs;
static inline double urand(void) { rs ^= rs<<13; rs ^= rs>>7; rs ^= rs<<17; return (rs>>11)*(1.0/9007199254740992.0); }
static inline double grand(void) { double u = urand(), v = urand(); return sqrt(-2*log(u+1e-300))*cos(2*M_PI*v); }

typedef struct { double e; int idx; } Pair;
static int cmp_pair_desc(const void *p, const void *q) {
    double a = ((const Pair*)p)->e, b = ((const Pair*)q)->e;
    return (a > b) ? -1 : (a < b) ? 1 : 0;
}

int main(int argc, char **argv) {
    // usage: dz_sweep N bh_secs seed outprefix self_file [neighbor_files...]
    int N = atoi(argv[1]);
    double bh_secs = atof(argv[2]);
    rs = strtoull(argv[3], 0, 10) | 1ULL;
    for (int i = 0; i < 20; i++) urand();
    const char *outp = argv[4];
    const char *self_fn = argv[5];

    double best[MAXD], cur[MAXD], tmp[MAXD], g[MAXD];
    int n0 = readpts(self_fn, best);
    if (n0 != N) { fprintf(stderr, "bad self %s (%d != %d)\n", self_fn, n0, N); return 1; }
    double startE = lbfgs(N, best, g, 2000, 1e-8);
    double bestE = startE;
    int relax_cnt = 0;
    char best_src[64] = "self";

    // Keep top pool of diverse starting structures for BH
    static double pool[12][MAXD];
    double poolE[12]; int npool = 0;
    memcpy(pool[0], best, sizeof(double)*3*N); poolE[0] = bestE; npool = 1;

    // Helper to consider a candidate
    #define TRY_CAND(arr, label) do { \
        double _E = lbfgs(N, arr, g, 1500, 1e-7); relax_cnt++; \
        if (!has_overlap(N, arr)) { \
            if (_E < bestE - 1e-7) { \
                bestE = _E; memcpy(best, arr, sizeof(double)*3*N); strncpy(best_src, label, 63); \
            } \
            int _dup = 0; for (int _p = 0; _p < npool; _p++) if (fabs(poolE[_p] - _E) < 1e-5) { _dup = 1; break; } \
            if (!_dup) { \
                if (npool < 12) { memcpy(pool[npool], arr, sizeof(double)*3*N); poolE[npool++] = _E; } \
                else { int _w = 0; for (int _p = 1; _p < npool; _p++) if (poolE[_p] > poolE[_w]) _w = _p; \
                    if (_E < poolE[_w]) { memcpy(pool[_w], arr, sizeof(double)*3*N); poolE[_w] = _E; } } \
            } \
        } \
    } while(0)

    // Phase 1: Systematic grafting from N-1 and etching from N+1 (and N-2, N+2)
    for (int ai = 6; ai < argc; ai++) {
        static double nb[3*(MAXN+3)];
        int nn = readpts(argv[ai], nb);
        if (nn == N - 1) {
            Site sites[80];
            int ns = find_pockets(N - 1, nb, sites, 60);
            for (int s = 0; s < ns; s++) {
                memcpy(tmp, nb, sizeof(double) * 3 * (N - 1));
                tmp[3*(N-1)] = sites[s].x; tmp[3*(N-1)+1] = sites[s].y; tmp[3*(N-1)+2] = sites[s].z;
                TRY_CAND(tmp, "graft_N-1");
            }
        } else if (nn == N + 1) {
            // Try removing each atom (prioritize highest-energy atoms, up to all N+1 if <= 140 else top 80)
            double ae[MAXN+3]; atom_energies(nn, nb, ae);
            Pair order[MAXN+3];
            for (int i = 0; i < nn; i++) order[i] = (Pair){ae[i], i};
            qsort(order, nn, sizeof(Pair), cmp_pair_desc);
            int lim = (nn <= 160) ? nn : 90;
            for (int oi = 0; oi < lim; oi++) {
                int rem = order[oi].idx;
                int k = 0;
                for (int j = 0; j < nn; j++) if (j != rem) { memcpy(tmp + 3*k, nb + 3*j, sizeof(double)*3); k++; }
                TRY_CAND(tmp, "etch_N+1");
            }
        } else if (nn == N - 2) {
            // Two-step graft: top 10 sites -> top 6 sites
            Site s1[12]; int n1 = find_pockets(N - 2, nb, s1, 10);
            static double mid[MAXD];
            for (int i1 = 0; i1 < n1; i1++) {
                memcpy(mid, nb, sizeof(double)*3*(N-2));
                mid[3*(N-2)] = s1[i1].x; mid[3*(N-2)+1] = s1[i1].y; mid[3*(N-2)+2] = s1[i1].z;
                lbfgs(N - 1, mid, g, 600, 1e-6);
                Site s2[8]; int n2 = find_pockets(N - 1, mid, s2, 6);
                for (int i2 = 0; i2 < n2; i2++) {
                    memcpy(tmp, mid, sizeof(double)*3*(N-1));
                    tmp[3*(N-1)] = s2[i2].x; tmp[3*(N-1)+1] = s2[i2].y; tmp[3*(N-1)+2] = s2[i2].z;
                    TRY_CAND(tmp, "graft_N-2");
                }
            }
        } else if (nn == N + 2) {
            // Two-step etch: remove top 10 highest-energy -> remove top 6
            double ae[MAXN+3]; atom_energies(nn, nb, ae);
            Pair o1[MAXN+3]; for (int i = 0; i < nn; i++) o1[i] = (Pair){ae[i], i};
            qsort(o1, nn, sizeof(Pair), cmp_pair_desc);
            static double mid[MAXD];
            int l1 = nn < 10 ? nn : 10;
            for (int i1 = 0; i1 < l1; i1++) {
                int r1 = o1[i1].idx, k = 0;
                for (int j = 0; j < nn; j++) if (j != r1) { memcpy(mid + 3*k, nb + 3*j, sizeof(double)*3); k++; }
                lbfgs(N + 1, mid, g, 600, 1e-6);
                double ae2[MAXN+3]; atom_energies(N + 1, mid, ae2);
                Pair o2[MAXN+3]; for (int i = 0; i < N + 1; i++) o2[i] = (Pair){ae2[i], i};
                qsort(o2, N + 1, sizeof(Pair), cmp_pair_desc);
                int l2 = (N + 1) < 6 ? (N + 1) : 6;
                for (int i2 = 0; i2 < l2; i2++) {
                    int r2 = o2[i2].idx, k2 = 0;
                    for (int j = 0; j < N + 1; j++) if (j != r2) { memcpy(tmp + 3*k2, mid + 3*j, sizeof(double)*3); k2++; }
                    TRY_CAND(tmp, "etch_N+2");
                }
            }
        }
    }

    // Phase 2: Guided single-atom surface relocation on top 3 pool structures
    int ncheck = npool < 3 ? npool : 3;
    // Sort pool by energy
    for (int i = 0; i < npool; i++) for (int j = i + 1; j < npool; j++) if (poolE[j] < poolE[i]) {
        double te = poolE[i]; poolE[i] = poolE[j]; poolE[j] = te;
        memcpy(tmp, pool[i], sizeof(double)*3*N); memcpy(pool[i], pool[j], sizeof(double)*3*N); memcpy(pool[j], tmp, sizeof(double)*3*N);
    }
    for (int pi = 0; pi < ncheck; pi++) {
        double ae[MAXN]; atom_energies(N, pool[pi], ae);
        Pair ord[MAXN]; for (int i = 0; i < N; i++) ord[i] = (Pair){ae[i], i};
        qsort(ord, N, sizeof(Pair), cmp_pair_desc);
        int nrem = N < 15 ? N : 15;
        for (int ri = 0; ri < nrem; ri++) {
            int rem = ord[ri].idx;
            static double sub[MAXD]; int k = 0;
            for (int j = 0; j < N; j++) if (j != rem) { memcpy(sub + 3*k, pool[pi] + 3*j, sizeof(double)*3); k++; }
            Site sites[10]; int ns = find_pockets(N - 1, sub, sites, 8);
            for (int s = 0; s < ns; s++) {
                memcpy(tmp, sub, sizeof(double)*3*(N-1));
                tmp[3*(N-1)] = sites[s].x; tmp[3*(N-1)+1] = sites[s].y; tmp[3*(N-1)+2] = sites[s].z;
                TRY_CAND(tmp, "reloc");
            }
        }
    }

    // Phase 3: Basin-hopping for bh_secs
    double curE = bestE; memcpy(cur, best, sizeof(double)*3*N);
    double T = 0.6;
    time_t t0 = time(0);
    int bh_it = 0;
    while (bh_secs > 0 && difftime(time(0), t0) < bh_secs) {
        bh_it++; T = 0.35 + 0.75 * (0.5 * (1.0 + sin(bh_it * 0.015)));
        memcpy(tmp, cur, sizeof(double)*3*N);
        double u = urand();
        if (npool > 1 && u < 0.06) {
            int pi = (int)(urand() * npool) % npool;
            memcpy(tmp, pool[pi], sizeof(double)*3*N);
            for (int i = 0; i < 3*N; i++) tmp[i] += 0.08 * grand();
        } else if (u < 0.45) {
            // Move 1 or 2 high-energy atoms to random top pockets
            int nm = (urand() < 0.7) ? 1 : 2;
            for (int mv = 0; mv < nm; mv++) {
                double ae[MAXN]; atom_energies(N, tmp, ae);
                int pick = (int)(urand() * N) % N;
                for (int tr = 0; tr < 4; tr++) { int j = (int)(urand() * N) % N; if (ae[j] > ae[pick]) pick = j; }
                static double sub[MAXD]; int k = 0;
                for (int j = 0; j < N; j++) if (j != pick) { memcpy(sub + 3*k, tmp + 3*j, sizeof(double)*3); k++; }
                Site sites[20]; int ns = find_pockets(N - 1, sub, sites, 16);
                if (ns > 0) {
                    int s = (int)(urand() * ns) % ns;
                    memcpy(tmp, sub, sizeof(double)*3*(N-1));
                    tmp[3*(N-1)] = sites[s].x; tmp[3*(N-1)+1] = sites[s].y; tmp[3*(N-1)+2] = sites[s].z;
                }
            }
        } else if (u < 0.65) {
            // Block twist
            double cx=0,cy=0,cz=0; for(int i=0;i<N;i++){cx+=tmp[3*i];cy+=tmp[3*i+1];cz+=tmp[3*i+2];} cx/=N;cy/=N;cz/=N;
            double ax=grand(),ay=grand(),az=grand(); double an=sqrt(ax*ax+ay*ay+az*az); ax/=an;ay/=an;az/=an;
            double ang=(urand()<0.5?1:-1)*(M_PI/5.0)*(1.0+(int)(urand()*4));
            double cs=cos(ang),sn=sin(ang);
            for(int i=0;i<N;i++){
                double px=tmp[3*i]-cx,py=tmp[3*i+1]-cy,pz=tmp[3*i+2]-cz;
                if(px*ax+py*ay+pz*az<0) continue;
                double dot=px*ax+py*ay+pz*az;
                double crx=ay*pz-az*py,cry=az*px-ax*pz,crz=ax*py-ay*px;
                tmp[3*i]=px*cs+crx*sn+ax*dot*(1-cs)+cx;
                tmp[3*i+1]=py*cs+cry*sn+ay*dot*(1-cs)+cy;
                tmp[3*i+2]=pz*cs+crz*sn+az*dot*(1-cs)+cz;
            }
            for(int i=0;i<3*N;i++) tmp[i]+=0.03*grand();
        } else {
            double amp = 0.15 + 0.25 * urand();
            for (int i = 0; i < 3*N; i++) tmp[i] += amp * (urand() - 0.5) * 2.0;
        }
        double En = lbfgs(N, tmp, g, 1500, 1e-7); relax_cnt++;
        if (has_overlap(N, tmp)) continue;
        if (En < curE - 1e-9 || urand() < exp(-(En - curE) / T)) { curE = En; memcpy(cur, tmp, sizeof(double)*3*N); }
        if (En < bestE - 1e-7) { bestE = En; memcpy(best, tmp, sizeof(double)*3*N); strncpy(best_src, "bh", 63); }
        if (curE > bestE + 3.0) { curE = bestE; memcpy(cur, best, sizeof(double)*3*N); }
    }

    bestE = lbfgs(N, best, g, 4000, 1e-10);
    char fn[512]; snprintf(fn, sizeof fn, "%s_best.txt", outp);
    writepts(fn, N, best);
    printf("N=%d startE=%.10f bestE=%.10f gain=%.6f src=%s relax=%d bh=%d\n", N, startE, bestE, startE - bestE, best_src, relax_cnt, bh_it);
    return 0;
}
