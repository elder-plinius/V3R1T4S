#define main ka_polish_main
#include "ka_polish.c"
#undef main
int main() {
    Cell c;
    load_ascii("/workspace/v3r1t4s-hunt-dec28/ccd-kob-andersen-crystal-ground-states/object/p1_360_100_2x2_3x3.ascii", &c);
    double *gs = malloc(3*c.N*sizeof(double)), gH[6];
    double E0 = eval_full(&c, gs, gH, NULL, NULL, NULL);
    double eps = 1e-7;
    // Check s[0..2]
    for (int k = 0; k < 3; k++) {
        c.s[k] += eps; double Ep = eval_full(&c, NULL, NULL, NULL, NULL, NULL);
        c.s[k] -= 2*eps; double Em = eval_full(&c, NULL, NULL, NULL, NULL, NULL);
        c.s[k] += eps;
        double fd = (Ep - Em)/(2*eps);
        printf("s[%d]: ana=%.10f fd=%.10f diff=%.2e\n", k, gs[k], fd, fabs(gs[k]-fd));
    }
    int hi[6] = {0,0,1,0,1,2}, hj[6] = {0,1,1,2,2,2};
    for (int k = 0; k < 6; k++) {
        c.H[hi[k]][hj[k]] += eps; double Ep = eval_full(&c, NULL, NULL, NULL, NULL, NULL);
        c.H[hi[k]][hj[k]] -= 2*eps; double Em = eval_full(&c, NULL, NULL, NULL, NULL, NULL);
        c.H[hi[k]][hj[k]] += eps;
        double fd = (Ep - Em)/(2*eps);
        printf("H[%d][%d]: ana=%.10f fd=%.10f diff=%.2e\n", hi[k], hj[k], gH[k], fd, fabs(gH[k]-fd));
    }
    return 0;
}
