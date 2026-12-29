#define main ka_polish_main
#include "ka_polish.c"
#undef main

static double polish_clean(Cell *c, int max_iter, double ftol, double stol) {
    int N = c->N, D = 3 * N + 6;
    const int M = 60;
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
        double gamma = 0.005;
        if (count > 0) {
            int last = (head - 1 + M) % M;
            double sy = 0, yy = 0;
            for (int j = 0; j < D; j++) { sy += S[last*D+j]*Y[last*D+j]; yy += Y[last*D+j]*Y[last*D+j]; }
            if (yy > 1e-30 && sy > 0) gamma = sy / yy;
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
            double sc = gnorm > 1.0 ? 0.005 / gnorm : 0.005;
            for (int j = 0; j < D; j++) d[j] = -sc * g[j];
            dg = -sc * gnorm * gnorm;
        }
        double maxd = 0;
        for (int j = 0; j < D; j++) if (fabs(d[j]) > maxd) maxd = fabs(d[j]);
        double step = (maxd > 0.1) ? (0.1 / maxd) : 1.0;

        double f_new = 1e18;
        int ok = 0;
        for (int ls = 0; ls < 40; ls++) {
            for (int j = 0; j < D; j++) x_new[j] = x[j] + step * d[j];
            for (int i = 0; i < N; i++) {
                c->s[3*i+0] = x_new[3*i+0] / sscale[0];
                c->s[3*i+1] = x_new[3*i+1] / sscale[1];
                c->s[3*i+2] = x_new[3*i+2] / sscale[2];
            }
            c->H[0][0] = x_new[3*N+0] * hscale; c->H[0][1] = x_new[3*N+1] * hscale; c->H[1][1] = x_new[3*N+2] * hscale;
            c->H[0][2] = x_new[3*N+3] * hscale; c->H[1][2] = x_new[3*N+4] * hscale; c->H[2][2] = x_new[3*N+5] * hscale;
            f_new = eval_full(c, gs, gH, &maxf, &maxs, &rmin);
            if (f_new <= f + 1e-12) { ok = 1; break; }
            step *= 0.5;
        }
        if (!ok) {
            hist = 0;
            if (++fails > 30) break;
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
        if (sy > 1e-30) { rho[head] = 1.0 / sy; head = (head + 1) % M; hist++; }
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
    Cell c;
    if (load_ascii(argv[1], &c) != 0) return 1;
    double e = polish_clean(&c, 6000, 1e-10, 1e-9);
    double maxf, maxs, rmin;
    eval_full(&c, NULL, NULL, &maxf, &maxs, &rmin);
    save_ascii(argv[2], &c, e);
    printf("POLISHED: N=%d E/N=%.12f max|F|=%.3e max|S|=%.3e rmin=%.6f\n", c.N, e, maxf, maxs, rmin);
    return 0;
}
