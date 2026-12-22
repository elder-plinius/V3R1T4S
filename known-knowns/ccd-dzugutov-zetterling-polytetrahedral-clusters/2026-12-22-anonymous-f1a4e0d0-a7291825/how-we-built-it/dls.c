/* Fast cluster search for the modified Dzugutov potential.
   Moves: (a) lattice-search relocation: remove k high-energy atoms, refill the lowest-energy cap sites greedily;
          (b) peel: remove a planar slice of k atoms on one side, refill greedily;
          (c) cut-and-splice between two population members (Deaven-Ho 1995);
          (d) twist of one half about a random axis; all followed by L-BFGS.
   usage: dls N seconds seed out parents...   (parents: point files, any N; trimmed or grown to N)
   With no parents the population starts from random compact gas spheres.                                        */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#define MX 280
#define PM 64
static const double A=3.0,B=2.109,a=1.65,b=1.94,c=0.52,d=0.55;
static unsigned long long S[2];
static double U(){unsigned long long x=S[0],y=S[1];S[0]=y;x^=x<<23;S[1]=x^y^(x>>17)^(y>>26);return ((S[1]+y)>>11)*(1.0/9007199254740992.0);}
static double G(){return sqrt(-2*log(1-U()))*cos(6.283185307179586*U());}
static inline double pv(double r2,double*f){ /* V and (dV/dr)/r */
  double r=sqrt(r2),V=0,D=0;
  if(r<a){double x=1/(r-a),e=exp(c*x),i2=1/r2,rm=i2*i2;V=A*(rm-B)*e;D=A*e*(-4*rm/r-(rm-B)*c*x*x);}
  if(r<b){double y=1/(r-b),e=B*exp(d*y);V+=e;D-=e*d*y*y;}
  *f=D/r;return V;}
static int np,PI[MX*MX/2],PJ[MX*MX/2];static double XR[3*MX];static int haveN;
#define SK 0.25
static void nl(int n,const double*x){np=0;double q=(b+SK)*(b+SK);for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){double u=x[3*i]-x[3*j],v=x[3*i+1]-x[3*j+1],w=x[3*i+2]-x[3*j+2];if(u*u+v*v+w*w<q){PI[np]=i;PJ[np++]=j;}}memcpy(XR,x,24*n);haveN=n;}
static double eg(int n,const double*x,double*g){
  int re=haveN!=n;if(!re)for(int i=0;i<n;i++){double u=x[3*i]-XR[3*i],v=x[3*i+1]-XR[3*i+1],w=x[3*i+2]-XR[3*i+2];if(u*u+v*v+w*w>SK*SK/4){re=1;break;}}
  if(re)nl(n,x);double E=0;memset(g,0,24*n);
  for(int p=0;p<np;p++){const double*s=x+3*PI[p],*t=x+3*PJ[p];double u=s[0]-t[0],v=s[1]-t[1],w=s[2]-t[2],r2=u*u+v*v+w*w;if(r2>=b*b)continue;
    if(r2<0.25){double f=-400;E+=200*(0.25-r2)+60;double*gi=g+3*PI[p],*gj=g+3*PJ[p];gi[0]+=f*u;gi[1]+=f*v;gi[2]+=f*w;gj[0]-=f*u;gj[1]-=f*v;gj[2]-=f*w;continue;}
    double f;E+=pv(r2,&f);double*gi=g+3*PI[p],*gj=g+3*PJ[p];gi[0]+=f*u;gi[1]+=f*v;gi[2]+=f*w;gj[0]-=f*u;gj[1]-=f*v;gj[2]-=f*w;}
  return E;}
#define M 12
static long nrel,nev;
static double relax(int n,double*x,double tol,int maxit){
  static double g[3*MX],xn[3*MX],gn[3*MX],s[M][3*MX],y[M][3*MX],rho[M],al[M],q[3*MX];int D=3*n,h=0;haveN=0;nrel++;
  double E=eg(n,x,g);nev++;
  for(int it=0;it<maxit;it++){
    double gm=0;for(int i=0;i<D;i++)if(fabs(g[i])>gm)gm=fabs(g[i]);if(gm<tol)break;
    memcpy(q,g,8*D);int m=h<M?h:M;
    for(int k=h-1;k>=h-m;k--){int z=k%M;double t=0;for(int i=0;i<D;i++)t+=s[z][i]*q[i];al[z]=rho[z]*t;for(int i=0;i<D;i++)q[i]-=al[z]*y[z][i];}
    double ga=m?1/(rho[(h-1)%M]*({double t=0;int z=(h-1)%M;for(int i=0;i<D;i++)t+=y[z][i]*y[z][i];t;})):0.005;
    for(int i=0;i<D;i++)q[i]*=ga;
    for(int k=h-m;k<h;k++){int z=k%M;double t=0;for(int i=0;i<D;i++)t+=y[z][i]*q[i];t*=rho[z];for(int i=0;i<D;i++)q[i]+=s[z][i]*(al[z]-t);}
    double mv=0,gd=0;for(int i=0;i<n;i++){double t=q[3*i]*q[3*i]+q[3*i+1]*q[3*i+1]+q[3*i+2]*q[3*i+2];if(t>mv)mv=t;}mv=sqrt(mv);
    for(int i=0;i<D;i++)gd-=g[i]*q[i];if(gd>=0){h=0;for(int i=0;i<D;i++)q[i]=0.005*g[i];gd=0;for(int i=0;i<D;i++)gd-=g[i]*q[i];mv=0;for(int i=0;i<n;i++){double t=q[3*i]*q[3*i]+q[3*i+1]*q[3*i+1]+q[3*i+2]*q[3*i+2];if(t>mv)mv=t;}mv=sqrt(mv);}
    double st=mv>0.15?0.15/mv:1;int ok=0;double En=E;
    for(int ls=0;ls<12;ls++){for(int i=0;i<D;i++)xn[i]=x[i]-st*q[i];En=eg(n,xn,gn);nev++;if(En<=E+1e-4*st*gd+1e-12){ok=1;break;}st*=0.3;}
    if(!ok){if(h==0)break;h=0;continue;}
    int z=h%M;double sy=0;for(int i=0;i<D;i++){s[z][i]=xn[i]-x[i];y[z][i]=gn[i]-g[i];sy+=s[z][i]*y[z][i];}
    if(sy>1e-14){rho[z]=1/sy;h++;}
    memcpy(x,xn,8*D);memcpy(g,gn,8*D);E=En;}
  return E;}
static void atomE(int n,const double*x,double*e){for(int i=0;i<n;i++)e[i]=0;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){double u=x[3*i]-x[3*j],v=x[3*i+1]-x[3*j+1],w=x[3*i+2]-x[3*j+2],r2=u*u+v*v+w*w,f;if(r2<b*b){double V=pv(r2,&f);e[i]+=V;e[j]+=V;}}}
/* cap sites over bonded triangles, each with its one-particle energy, refined by a few descent steps */
#define SM 3000
static double SX[SM][3],SE[SM];static int ns;
static double siteE(int n,const double*x,const double*p,double*g){double E=0;if(g)g[0]=g[1]=g[2]=0;for(int i=0;i<n;i++){double u=p[0]-x[3*i],v=p[1]-x[3*i+1],w=p[2]-x[3*i+2],r2=u*u+v*v+w*w,f;if(r2<b*b){if(r2<0.36)return 99;E+=pv(r2,&f);if(g){g[0]+=f*u;g[1]+=f*v;g[2]+=f*w;}}}return E;}
static void sites(int n,const double*x){
  static int nb[MX][40],nn[MX];static char bd[MX][MX];ns=0;
  for(int i=0;i<n;i++)nn[i]=0;memset(bd,0,sizeof bd);
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){double u=x[3*i]-x[3*j],v=x[3*i+1]-x[3*j+1],w=x[3*i+2]-x[3*j+2];if(u*u+v*v+w*w<1.45*1.45){bd[i][j]=bd[j][i]=1;if(nn[i]<40)nb[i][nn[i]++]=j;}}
  for(int i=0;i<n;i++)for(int p=0;p<nn[i];p++){int j=nb[i][p];for(int q=p+1;q<nn[i];q++){int k=nb[i][q];if(!bd[j][k])continue;
    const double*I=x+3*i,*J=x+3*j,*K=x+3*k;double C[3],e1[3],e2[3],m[3];for(int t=0;t<3;t++){C[t]=(I[t]+J[t]+K[t])/3;e1[t]=J[t]-I[t];e2[t]=K[t]-I[t];}
    m[0]=e1[1]*e2[2]-e1[2]*e2[1];m[1]=e1[2]*e2[0]-e1[0]*e2[2];m[2]=e1[0]*e2[1]-e1[1]*e2[0];double L=sqrt(m[0]*m[0]+m[1]*m[1]+m[2]*m[2]);if(L<1e-6)continue;
    for(int sg=-1;sg<=1;sg+=2){if(ns>=SM)return;double P[3];for(int t=0;t<3;t++)P[t]=C[t]+sg*0.9*m[t]/L;int ok=1;
      for(int z=0;z<n&&ok;z++){double u=P[0]-x[3*z],v=P[1]-x[3*z+1],w=P[2]-x[3*z+2];if(u*u+v*v+w*w<0.75)ok=0;}
      for(int z=0;z<ns&&ok;z++){double u=P[0]-SX[z][0],v=P[1]-SX[z][1],w=P[2]-SX[z][2];if(u*u+v*v+w*w<0.04)ok=0;}
      if(!ok)continue;double g[3],E=siteE(n,x,P,g);
      for(int it=0;it<15;it++){double Q[3],L2=sqrt(g[0]*g[0]+g[1]*g[1]+g[2]*g[2]),s=0.006;if(s*L2>0.08)s=0.08/L2;for(int t=0;t<3;t++)Q[t]=P[t]-s*g[t];double g2[3],E2=siteE(n,x,Q,g2);if(E2>=E)break;E=E2;memcpy(P,Q,24);memcpy(g,g2,24);}
      for(int z=0;z<ns&&ok;z++){double u=P[0]-SX[z][0],v=P[1]-SX[z][1],w=P[2]-SX[z][2];if(u*u+v*v+w*w<0.06)ok=0;}
      if(!ok)continue;memcpy(SX[ns],P,24);SE[ns++]=E;}}}}
/* greedily add atoms until n==N; noise T on the site energies; sites refreshed every batch */
static int fill(int n,double*x,int N,double T){
  while(n<N){sites(n,x);if(!ns)return 0;int batch=(N-n+1)/2;if(batch<1)batch=1;if(N-n<=3)batch=1;
    for(int z=0;z<ns;z++)SE[z]+=T*G();
    for(int q=0;q<batch&&n<N;q++){int bz=-1;double be=50;for(int z=0;z<ns;z++)if(SE[z]<be){be=SE[z];bz=z;}if(bz<0){if(!q)return 0;break;}
      memcpy(x+3*n,SX[bz],24);double f;SE[bz]=99;for(int z=0;z<ns;z++){double u=SX[z][0]-x[3*n],v=SX[z][1]-x[3*n+1],w=SX[z][2]-x[3*n+2],r2=u*u+v*v+w*w;if(r2<0.7)SE[z]=99;else if(r2<b*b)SE[z]+=pv(r2,&f);}n++;}}
  return 1;}
static void del(int*n,double*x,int i){(*n)--;memmove(x+3*i,x+3*i+3,24*(*n-i));}
static void center(int n,double*x){double m[3]={0,0,0};for(int i=0;i<n;i++)for(int t=0;t<3;t++)m[t]+=x[3*i+t]/n;for(int i=0;i<n;i++)for(int t=0;t<3;t++)x[3*i+t]-=m[t];}
static int fix(int n,double*x,int N){double e[MX];while(n>N){atomE(n,x,e);int k=0;for(int i=1;i<n;i++)if(e[i]>e[k])k=i;del(&n,x,k);}return n<N?fill(n,x,N,0.2):1;}
static void dir(double*v){double L;do{for(int t=0;t<3;t++)v[t]=G();L=sqrt(v[0]*v[0]+v[1]*v[1]+v[2]*v[2]);}while(L<1e-6);for(int t=0;t<3;t++)v[t]/=L;}
static void rot(int n,double*x,const double*u,double th,double z0){double C=cos(th),Sg=sin(th);for(int i=0;i<n;i++){double*p=x+3*i,dt=p[0]*u[0]+p[1]*u[1]+p[2]*u[2];if(dt<z0)continue;double cr[3]={u[1]*p[2]-u[2]*p[1],u[2]*p[0]-u[0]*p[2],u[0]*p[1]-u[1]*p[0]};for(int t=0;t<3;t++)p[t]=p[t]*C+cr[t]*Sg+u[t]*dt*(1-C);}}
static void rrot(int n,double*x){double u[3];for(int r=0;r<3;r++){dir(u);rot(n,x,u,6.283*U(),-1e9);}}
static int relocate(int N,double*x){ /* move (a) or (b) */
  double e[MX];int n=N;atomE(n,x,e);double r=U();
  if(r<0.7){int k=1+(int)(-log(1-U())*2.2);if(k>14)k=14;double T=U()<0.5?0.3:1.2;double s[MX];for(int i=0;i<n;i++)s[i]=e[i]+T*G();
    for(int q=0;q<k;q++){int m=0;for(int i=1;i<n;i++)if(s[i]>s[m])m=i;memmove(s+m,s+m+1,8*(n-m-1));del(&n,x,m);}
    return fill(n,x,N,U()<0.5?0.15:0.8);}
  double u[3];dir(u);int k=3+(int)(U()*28);for(int q=0;q<k;q++){int m=0;double hm=-1e9;for(int i=0;i<n;i++){double h=x[3*i]*u[0]+x[3*i+1]*u[1]+x[3*i+2]*u[2];if(h>hm){hm=h;m=i;}}del(&n,x,m);}
  return fill(n,x,N,U()<0.5?0.15:0.6);}
static double now(){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+1e-9*t.tv_nsec;}
static int rd(const char*f,double*x){FILE*p=fopen(f,"r");if(!p)return 0;char l[512];int n=0;if(!fgets(l,512,p)){fclose(p);return 0;}n=atoi(l);if(!fgets(l,512,p)||n<=0||n>MX){fclose(p);return 0;}for(int i=0;i<n;i++){char s[64];if(!fgets(l,512,p)||sscanf(l,"%63s %lf %lf %lf",s,x+3*i,x+3*i+1,x+3*i+2)!=4){fclose(p);return 0;}}fclose(p);return n;}
static void wr(const char*f,int n,const double*x,double E,const char*note){char t[600];snprintf(t,600,"%s.tmp",f);FILE*p=fopen(t,"w");fprintf(p,"%6d\nEnergy %.10f %s\n",n,E,note);for(int i=0;i<n;i++)fprintf(p,"LA %.14f %.14f %.14f\n",x[3*i],x[3*i+1],x[3*i+2]);fclose(p);rename(t,f);}
int main(int ac,char**av){
  int N=atoi(av[1]);double secs=atof(av[2]);int seed=atoi(av[3]);const char*out=av[4];S[0]=seed*2654435761ULL+88172645463325252ULL;S[1]=N*40503ULL+362436069;for(int i=0;i<50;i++)U();
  static double P[PM][3*MX],E[PM];int pn=0,PS=14;static double x[3*MX],w[3*MX],z[3*MX];double t0=now(),tc=t0;
  for(int i=5;i<ac&&pn<PM;i++){int n=rd(av[i],x);if(!n){printf("cannot read %s\n",av[i]);continue;}relax(n,x,1e-4,600);if(!fix(n,x,N))continue;E[pn]=relax(N,x,1e-5,2000);center(N,x);memcpy(P[pn++],x,24*N);}
  int np0=pn;
  while(pn<PS){if(np0&&U()<0.7){memcpy(x,P[(int)(U()*np0)],24*N);for(int k=0;k<4;k++)if(!relocate(N,x))break;}
    else{double R=0.62*cbrt(N*1.0);for(int i=0;i<N;i++){double v[3];dir(v);double r=R*cbrt(U());for(int t=0;t<3;t++)x[3*i+t]=r*v[t];}}
    double e=relax(N,x,1e-4,1500);if(!isfinite(e)||e>0)continue;E[pn]=e;center(N,x);memcpy(P[pn++],x,24*N);}
  if(pn>PS)PS=pn;
  printf("N %d seed %d parents %d init",N,seed,np0);for(int i=0;i<pn;i++)printf(" %.4f",E[i]);printf("\n");fflush(stdout);
  double best=1e9;long gen=0,ins=0;
  while(now()-t0<secs){gen++;
    int i=(int)(U()*PS),j=(int)(U()*PS);double r=U(),e;
    if(r<0.45&&i!=j){ /* cut and splice */
      memcpy(x,P[i],24*N);memcpy(z,P[j],24*N);rrot(N,x);rrot(N,z);double lo=-6,hi=6,q=0;int cnt=0;double sh=(U()-0.5)*4;
      /* atoms of x above sh, then the N-n lowest atoms of z */
      int n=0;for(int k=0;k<N;k++)if(x[3*k+2]>sh){memcpy(w+3*n,x+3*k,24);n++;}(void)lo;(void)hi;(void)q;(void)cnt;
      if(n<N/6||n>N-5)continue;static char us[MX];memset(us,0,sizeof us);
      while(n<N){int m=-1;double hm=1e9;for(int k=0;k<N;k++)if(!us[k]&&z[3*k+2]<hm){hm=z[3*k+2];m=k;}us[m]=1;int bad=0;for(int k=0;k<n;k++){double u=w[3*k]-z[3*m],v=w[3*k+1]-z[3*m+1],y=w[3*k+2]-z[3*m+2];if(u*u+v*v+y*y<0.49){bad=1;break;}}if(hm>sh+1.5)break;if(!bad){memcpy(w+3*n,z+3*m,24);n++;}}
      if(n<N&&!fill(n,w,N,0.3))continue;memcpy(x,w,24*N);e=relax(N,x,1e-3,800);}
    else if(r<0.55){memcpy(x,P[i],24*N);double u[3];dir(u);rot(N,x,u,6.283*U(),(U()-0.3)*2.5);e=relax(N,x,1e-3,800);}
    else if(r<0.6){memcpy(x,P[i],24*N);double s=0.1+0.3*U();for(int k=0;k<3*N;k++)x[k]+=s*G();e=relax(N,x,1e-3,800);}
    else{memcpy(x,P[i],24*N);e=E[i];}
    if(!isfinite(e))continue;
    /* local lattice search, Metropolis at low T, keep the best */
    static double bx[3*MX];double be=e,T=0.05+0.4*U()*U();memcpy(bx,x,24*N);int L=60,fail=0;
    for(int k=0;k<L&&fail<40;k++){memcpy(w,x,24*N);if(!relocate(N,w)){fail++;continue;}double f=relax(N,w,2e-3,400);if(!isfinite(f)||f<-4.0*N){fail++;continue;}
      if(f<e||U()<exp(-(f-e)/T)){memcpy(x,w,24*N);e=f;}
      if(e<be-1e-5){be=e;memcpy(bx,x,24*N);fail=0;}else fail++;}
    be=relax(N,bx,1e-6,3000);center(N,bx);
    /* insertion: replace a same-energy twin never, else its worst; keep 14 distinct energies */
    int dup=0;for(int k=0;k<PS;k++)if(fabs(E[k]-be)<1e-4)dup=1;if(dup)continue;
    int wst=0;for(int k=1;k<PS;k++)if(E[k]>E[wst])wst=k;
    /* half of the time compete with the parent only, which keeps separate funnels alive */
    int tgt=U()<0.5?i:wst;if(be<E[tgt]){E[tgt]=be;memcpy(P[tgt],bx,24*N);ins++;}
    int m=0;for(int k=1;k<PS;k++)if(E[k]<E[m])m=k;
    if(E[m]<best-1e-6){best=E[m];printf("t %.0f gen %ld best %.8f nrel %ld\n",now()-t0,gen,best,nrel);fflush(stdout);char nt[80];snprintf(nt,80,"dls seed %d gen %ld",seed,gen);wr(out,N,P[m],best,nt);}
    if(now()-tc>120){tc=now();}
  }
  int m=0;for(int k=1;k<PS;k++)if(E[k]<E[m])m=k;double e=relax(N,P[m],1e-9,5000);char nt[80];snprintf(nt,80,"dls seed %d gens %ld",seed,gen);wr(out,N,P[m],e,nt);
  printf("END %d seed %d best %.8f gens %ld ins %ld nrel %ld nev %ld\n",N,seed,e,gen,ins,nrel,nev);return 0;}
