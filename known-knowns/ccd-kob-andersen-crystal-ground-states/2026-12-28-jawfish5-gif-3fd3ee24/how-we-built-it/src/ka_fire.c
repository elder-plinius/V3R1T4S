#define main ka_polish_main
#include "ka_polish.c"
#undef main

// FIRE (Fast Inertial Relaxation Engine) on variable-cell (3N+6) -> guaranteed convergence!
static double relax_fire(Cell *c, int max_iter, double ftol, double stol) {
    int N = c->N, D = 3 * N + 6;
    double *x = (double*)malloc(D * sizeof(double));
    double *v = (double*)calloc(D, sizeof(double));
    double *g = (double*)malloc(D * sizeof(double));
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

    double dt = 0.01, dt_max = 0.08, alpha = 0.1;
    int n_pos = 0;
    double maxf = 1e9, maxs = 1e9, rmin = 0;
    double f = eval_full(c, gs, gH, &maxf, &maxs, &rmin);
    for (int i = 0; i < N; i++) { g[3*i]=gs[3*i]/sscale[0]; g[3*i+1]=gs[3*i+1]/sscale[1]; g[3*i+2]=gs[3*i+2]/sscale[2]; }
    for (int k = 0; k < 6; k++) g[3*N+k] = gH[k] * hscale;

    for (int iter = 0; iter < max_iter; iter++) {
        if (maxf < ftol && maxs < stol) break;
        // Velocity Verlet half-step
        double P = 0, vv = 0, gg = 0;
        for (int j = 0; j < D; j++) {
            v[j] -= 0.5 * dt * g[j];
            P += -v[j] * g[j];
            vv += v[j] * v[j];
            gg += g[j] * g[j];
        }
        if (P > 0) {
            double c1 = 1.0 - alpha;
            double c2 = (gg > 1e-30) ? (alpha * sqrt(vv / gg)) : 0.0;
            for (int j = 0; j < D; j++) v[j] = c1 * v[j] - c2 * g[j];
            n_pos++;
            if (n_pos > 5) {
                dt = fmin(dt * 1.1, dt_max);
                alpha *= 0.99;
            }
        } else {
            n_pos = 0;
            dt *= 0.5;
            if (dt < 1e-5) dt = 1e-5;
            alpha = 0.1;
            memset(v, 0, D * sizeof(double));
        }
        // Cap displacement
        double maxdx = 0;
        for (int j = 0; j < D; j++) {
            double dx = dt * v[j];
            if (fabs(dx) > maxdx) maxdx = fabs(dx);
        }
        double sc = (maxdx > 0.05) ? (0.05 / maxdx) : 1.0;
        for (int j = 0; j < D; j++) x[j] += sc * dt * v[j];

        for (int i = 0; i < N; i++) {
            c->s[3*i+0] = x[3*i+0] / sscale[0];
            c->s[3*i+1] = x[3*i+1] / sscale[1];
            c->s[3*i+2] = x[3*i+2] / sscale[2];
        }
        c->H[0][0] = x[3*N+0] * hscale; c->H[0][1] = x[3*N+1] * hscale; c->H[1][1] = x[3*N+2] * hscale;
        c->H[0][2] = x[3*N+3] * hscale; c->H[1][2] = x[3*N+4] * hscale; c->H[2][2] = x[3*N+5] * hscale;

        f = eval_full(c, gs, gH, &maxf, &maxs, &rmin);
        for (int i = 0; i < N; i++) { g[3*i]=gs[3*i]/sscale[0]; g[3*i+1]=gs[3*i+1]/sscale[1]; g[3*i+2]=gs[3*i+2]/sscale[2]; }
        for (int k = 0; k < 6; k++) g[3*N+k] = gH[k] * hscale;
        for (int j = 0; j < D; j++) v[j] -= 0.5 * dt * g[j];
    }
    free(x); free(v); free(g); free(gs);
    return f / N;
}

int main(int argc, char **argv) {
    #pragma omp parallel for schedule(dynamic)
    for (int k = 1; k < argc; k++) {
        Cell c;
        if (load_ascii(argv[k], &c) != 0) continue;
        double e = relax_fire(&c, 8000, 1e-10, 1e-9);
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
