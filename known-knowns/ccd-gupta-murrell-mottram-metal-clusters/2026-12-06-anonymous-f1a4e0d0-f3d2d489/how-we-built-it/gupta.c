#include <math.h>
#include <stdlib.h>
/* Gupta energy and gradient, reduced units. x: 3n coords. returns E, fills g. */
double gupta_eg(int n, const double *x, double *g, double A, double xi, double p, double q){
    double *rho = calloc(n, sizeof(double));
    double E = 0.0;
    for (int i=0;i<n;i++){ g[3*i]=g[3*i+1]=g[3*i+2]=0.0; }
    for (int i=0;i<n;i++) for (int j=i+1;j<n;j++){
        double dx=x[3*i]-x[3*j], dy=x[3*i+1]-x[3*j+1], dz=x[3*i+2]-x[3*j+2];
        double r=sqrt(dx*dx+dy*dy+dz*dz);
        double a=xi*xi*exp(-2*q*(r-1));
        rho[i]+=a; rho[j]+=a;
        E += 2*A*exp(-p*(r-1));
    }
    for (int i=0;i<n;i++){ rho[i]=sqrt(rho[i]); E-=rho[i]; }
    for (int i=0;i<n;i++) for (int j=i+1;j<n;j++){
        double dx=x[3*i]-x[3*j], dy=x[3*i+1]-x[3*j+1], dz=x[3*i+2]-x[3*j+2];
        double r=sqrt(dx*dx+dy*dy+dz*dz);
        double rep=A*exp(-p*(r-1)), a=xi*xi*exp(-2*q*(r-1));
        double f=-2*p*rep + q*a*(1/rho[i]+1/rho[j]);
        f/=r;
        g[3*i]+=f*dx; g[3*i+1]+=f*dy; g[3*i+2]+=f*dz;
        g[3*j]-=f*dx; g[3*j+1]-=f*dy; g[3*j+2]-=f*dz;
    }
    free(rho); return E;
}
