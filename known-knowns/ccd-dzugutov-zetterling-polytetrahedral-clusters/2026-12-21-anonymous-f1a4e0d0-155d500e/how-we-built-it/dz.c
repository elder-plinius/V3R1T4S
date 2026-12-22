/* Dzugutov pair potential (original or modified), energy and gradient. */
#include <math.h>
static double A_,B_,a_,b_,c_,d_; static int m_;
void dz_set(double A,double B,double a,double b,double c,double d,int m){A_=A;B_=B;a_=a;b_=b;c_=c;d_=d;m_=m;}
static inline void pair(double r,double *v,double *dv){
  double V=0,D=0;
  if(r<a_){double x=r-a_; double e=exp(c_/x); double rm=pow(r,-m_);
    V+=A_*(rm-B_)*e; D+=A_*(-m_*rm/r*e + (rm-B_)*e*(-c_/(x*x)));}
  if(r<b_){double y=r-b_; double e=exp(d_/y); V+=B_*e; D+=B_*e*(-d_/(y*y));}
  *v=V;*dv=D;}
double dz_pair(double r){double v,d;pair(r,&v,&d);return v;}
double dz_eg(int n,const double *x,double *g){
  double E=0; if(g) for(int i=0;i<3*n;i++) g[i]=0;
  double bb=b_*b_;
  for(int i=0;i<n;i++){const double *xi=x+3*i;
    for(int j=i+1;j<n;j++){const double *xj=x+3*j;
      double dx=xi[0]-xj[0],dy=xi[1]-xj[1],dz=xi[2]-xj[2]; double r2=dx*dx+dy*dy+dz*dz;
      if(r2>=bb) continue; double r=sqrt(r2),v,dv; pair(r,&v,&dv); E+=v;
      if(g){double f=dv/r; g[3*i]+=f*dx;g[3*i+1]+=f*dy;g[3*i+2]+=f*dz; g[3*j]-=f*dx;g[3*j+1]-=f*dy;g[3*j+2]-=f*dz;}}}
  return E;}
/* per-atom energies (half of pair sums) */
void dz_atomE(int n,const double *x,double *ea){
  for(int i=0;i<n;i++) ea[i]=0; double bb=b_*b_;
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){double dx=x[3*i]-x[3*j],dy=x[3*i+1]-x[3*j+1],dz=x[3*i+2]-x[3*j+2];
    double r2=dx*dx+dy*dy+dz*dz; if(r2>=bb)continue; double v,dv; pair(sqrt(r2),&v,&dv); ea[i]+=0.5*v; ea[j]+=0.5*v;}}
