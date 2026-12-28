#define main ka_polish_main
#include "ka_polish.c"
#undef main

double eval_c_api(int N, const double *H6, const double *s, const int *type,
                  double *grad_s, double *grad_H, double *maxf, double *maxs, double *rmin) {
    Cell c;
    c.N = N;
    memset(c.H, 0, sizeof(c.H));
    c.H[0][0] = H6[0]; c.H[0][1] = H6[1]; c.H[1][1] = H6[2];
    c.H[0][2] = H6[3]; c.H[1][2] = H6[4]; c.H[2][2] = H6[5];
    c.s = (double*)s;
    c.type = (int*)type;
    return eval_full(&c, grad_s, grad_H, maxf, maxs, rmin);
}
