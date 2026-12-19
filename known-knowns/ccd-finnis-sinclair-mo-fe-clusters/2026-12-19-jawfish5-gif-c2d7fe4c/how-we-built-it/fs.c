/* Finnis-Sinclair cluster energy/gradient + L-BFGS + basin hopping.
   usage:
     fs METAL eval FILE                      -> energy gradnorm
     fs METAL min FILE OUT [gtol] [maxit]    -> local minimization
     fs METAL bh N SEEDFILE OUT SECONDS SEED MODE   -> basin hopping (MODE: inc, grow, shrink, rand)
   MODE grow: SEEDFILE has N-1 atoms; shrink: N+1 atoms; inc: N atoms; rand: random.
*/
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>

#define MAXN 160
typedef struct { double d,A,beta,c,c0,c1,c2; } par_t;
static par_t PMo = {4.114825, 1.887117, 0.0, 3.25, 43.4475218, -31.9332978, 6.0804249};
static par_t PFe = {3.569745, 1.828905, 1.8, 3.40, 1.2371147, -0.3592185, -0.0385607};
static par_t P;
static double deadline = 1e300;
static double now(void){ struct timespec t; clock_gettime(CLOCK_MONOTONIC,&t); return t.tv_sec + 1e-9*t.tv_nsec; }

/* returns energy; if g != NULL also gradient */
double fs_eg(const double *x, int N, double *g){
    double d=P.d, c=P.c, b=P.beta, d2=d*d, c2=c*c;
    static double rho[MAXN];
    double E=0.0;
    for(int i=0;i<N;i++) rho[i]=0.0;
    if(g) for(int k=0;k<3*N;k++) g[k]=0.0;
    /* first pass: density */
    for(int i=0;i<N;i++) for(int j=i+1;j<N;j++){
        double dx=x[3*i]-x[3*j], dy=x[3*i+1]-x[3*j+1], dz=x[3*i+2]-x[3*j+2];
        double r2=dx*dx+dy*dy+dz*dz;
        if(r2>=d2) continue;
        double r=sqrt(r2), t=r-d;
        double phi=t*t*(1.0 + b*t/d);
        rho[i]+=phi; rho[j]+=phi;
        if(r2<c2){ double s=r-c; double V=s*s*(P.c0 + P.c1*r + P.c2*r*r); E+=V; }
    }
    static double w[MAXN];
    for(int i=0;i<N;i++){ double s=sqrt(rho[i]>1e-300?rho[i]:1e-300); E -= P.A*s; w[i] = -P.A/(2.0*s); }
    if(!g) return E;
    for(int i=0;i<N;i++) for(int j=i+1;j<N;j++){
        double dx=x[3*i]-x[3*j], dy=x[3*i+1]-x[3*j+1], dz=x[3*i+2]-x[3*j+2];
        double r2=dx*dx+dy*dy+dz*dz;
        if(r2>=d2) continue;
        double r=sqrt(r2), t=r-d;
        double dphi=2*t + 3*b*t*t/d;
        double dV=0.0;
        if(r2<c2){ double s=r-c; dV=2*s*(P.c0 + P.c1*r + P.c2*r*r) + s*s*(P.c1 + 2*P.c2*r); }
        double f=(dV + (w[i]+w[j])*dphi)/r;
        g[3*i]+=f*dx; g[3*i+1]+=f*dy; g[3*i+2]+=f*dz;
        g[3*j]-=f*dx; g[3*j+1]-=f*dy; g[3*j+2]-=f*dz;
    }
    return E;
}
static double gnorm(const double *g,int n){ double s=0; for(int i=0;i<n;i++) s+=g[i]*g[i]; return sqrt(s); }
static long nfev=0;

#define MH 12
/* L-BFGS. returns energy; x updated. */
double lbfgs(double *x, int N, double gtol, int maxit){
    int n=3*N;
    static double g[3*MAXN], ng[3*MAXN], xn[3*MAXN], q[3*MAXN];
    static double S[MH][3*MAXN], Y[MH][3*MAXN], rho[MH], al[MH];
    int hist=0, head=0, stagnant=0;
    double f=fs_eg(x,N,g); nfev++;
    int stall_ls=0;
    for(int it=0; it<maxit; it++){
        if(gnorm(g,n) < gtol) break;
        if((it&15)==0 && now()>deadline) break;
        for(int k=0;k<n;k++) q[k]=g[k];
        for(int h=0;h<hist;h++){
            int idx=(head-1-h+2*MH)%MH;
            double s=0; for(int k=0;k<n;k++) s+=S[idx][k]*q[k];
            al[h]=rho[idx]*s;
            for(int k=0;k<n;k++) q[k]-=al[h]*Y[idx][k];
        }
        double gamma=1.0;
        if(hist>0){ int idx=(head-1+MH)%MH; double sy=0,yy=0; for(int k=0;k<n;k++){ sy+=S[idx][k]*Y[idx][k]; yy+=Y[idx][k]*Y[idx][k]; } gamma=sy/yy; }
        for(int k=0;k<n;k++) q[k]*=gamma;
        for(int h=hist-1;h>=0;h--){
            int idx=(head-1-h+2*MH)%MH;
            double s=0; for(int k=0;k<n;k++) s+=Y[idx][k]*q[k];
            double be=rho[idx]*s;
            for(int k=0;k<n;k++) q[k]+=S[idx][k]*(al[h]-be);
        }
        double dg=0; for(int k=0;k<n;k++) dg-=q[k]*g[k];
        if(dg>=0){ for(int k=0;k<n;k++) q[k]=-g[k]; dg=0; for(int k=0;k<n;k++) dg+=g[k]*g[k]; hist=0; head=0; }
        /* backtracking Armijo */
        double step=1.0, fn; int ok=0;
        for(int ls=0; ls<40; ls++){
            for(int k=0;k<n;k++) xn[k]=x[k]-step*q[k];
            fn=fs_eg(xn,N,ng); nfev++;
            if(fn <= f + 1e-4*step*dg || step<1e-14){ ok=1; break; }
            /* near a minimum the energy change is below double rounding (~1e-13);
               accept the step if it reduces the gradient norm instead */
            if(fabs(fn-f) <= 4e-13*(1+fabs(f)) && gnorm(ng,n) < gnorm(g,n)){ ok=1; break; }
            step*=0.5;
        }
        if(!ok){
            /* last resort: limited gradient-descent steps accepted on gradient-norm reduction */
            if(stall_ls>=2) break;
            stall_ls++;
            double alpha=1e-3; int moved=0;
            for(int t=0;t<60 && !moved;t++){
                for(int k=0;k<n;k++) xn[k]=x[k]-alpha*g[k];
                fn=fs_eg(xn,N,ng); nfev++;
                if(gnorm(ng,n) < gnorm(g,n)){ memcpy(x,xn,sizeof(double)*n); memcpy(g,ng,sizeof(double)*n); f=fn; moved=1; hist=0; head=0; }
                alpha*=0.5;
            }
            if(!moved) break;
            continue;
        }
        double sy=0; for(int k=0;k<n;k++){ S[head][k]=xn[k]-x[k]; Y[head][k]=ng[k]-g[k]; sy+=S[head][k]*Y[head][k]; }
        if(sy>1e-20){ rho[head]=1.0/sy; head=(head+1)%MH; if(hist<MH) hist++; }
        double df=f-fn;
        memcpy(x,xn,sizeof(double)*n); memcpy(g,ng,sizeof(double)*n); f=fn;
        if(df>=0 && df < 1e-17*(1+fabs(f))){ stagnant++; if(stagnant>=40) break; } else stagnant=0;
    }
    return f;
}

static int readpts(const char *fn, double *x){
    FILE *f=fopen(fn,"r"); if(!f){ fprintf(stderr,"cannot open %s\n",fn); exit(1);} 
    int n=0; while(fscanf(f,"%lf %lf %lf",&x[3*n],&x[3*n+1],&x[3*n+2])==3) n++;
    fclose(f); return n;
}
static void writepts(const char *fn, const double *x, int N){
    FILE *f=fopen(fn,"w"); for(int i=0;i<N;i++) fprintf(f,"%24.16f %24.16f %24.16f\n",x[3*i],x[3*i+1],x[3*i+2]); fclose(f);
}

/* RNG xoshiro */
static unsigned long long rs[4];
static inline unsigned long long rotl(unsigned long long x,int k){ return (x<<k)|(x>>(64-k)); }
static unsigned long long rnd64(void){ unsigned long long r=rotl(rs[1]*5,7)*9, t=rs[1]<<17; rs[2]^=rs[0]; rs[3]^=rs[1]; rs[1]^=rs[2]; rs[0]^=rs[3]; rs[2]^=t; rs[3]=rotl(rs[3],45); return r; }
static double urand(void){ return (rnd64()>>11)*(1.0/9007199254740992.0); }
static double grand(void){ double u=urand(), v=urand(); if(u<1e-300) u=1e-300; return sqrt(-2*log(u))*cos(2*M_PI*v); }
static void seed_rng(unsigned long long s){ for(int i=0;i<4;i++){ s+=0x9E3779B97F4A7C15ULL; unsigned long long z=s; z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL; z=(z^(z>>27))*0x94D049BB133111EBULL; rs[i]=z^(z>>31);} }

static double mindist(const double *x,int N){ double m=1e9; for(int i=0;i<N;i++) for(int j=i+1;j<N;j++){ double dx=x[3*i]-x[3*j],dy=x[3*i+1]-x[3*j+1],dz=x[3*i+2]-x[3*j+2]; double r2=dx*dx+dy*dy+dz*dz; if(r2<m)m=r2;} return sqrt(m); }
static int connected(const double *x,int N){
    int comp[MAXN], st[MAXN], top=0, cnt=0; for(int i=0;i<N;i++) comp[i]=0;
    double cut=P.d*P.d*1.0; /* within d */
    comp[0]=1; st[top++]=0; cnt=1;
    while(top){ int i=st[--top]; for(int j=0;j<N;j++) if(!comp[j]){ double dx=x[3*i]-x[3*j],dy=x[3*i+1]-x[3*j+1],dz=x[3*i+2]-x[3*j+2]; if(dx*dx+dy*dy+dz*dz<cut){ comp[j]=1; st[top++]=j; cnt++; } } }
    return cnt==N;
}
/* per-atom energy contribution: 1/2 sum_j V - A sqrt(rho) */
static void atom_energies(const double *x,int N,double *ea,int *coord){
    double d=P.d,c=P.c,b=P.beta;
    for(int i=0;i<N;i++){ ea[i]=0; coord[i]=0; }
    static double rho[MAXN]; for(int i=0;i<N;i++) rho[i]=0;
    for(int i=0;i<N;i++) for(int j=i+1;j<N;j++){
        double dx=x[3*i]-x[3*j],dy=x[3*i+1]-x[3*j+1],dz=x[3*i+2]-x[3*j+2]; double r2=dx*dx+dy*dy+dz*dz;
        if(r2>=d*d) continue; double r=sqrt(r2),t=r-d; double phi=t*t*(1+b*t/d); rho[i]+=phi; rho[j]+=phi;
        coord[i]++; coord[j]++;
        if(r2<c*c){ double s=r-c; double V=s*s*(P.c0+P.c1*r+P.c2*r*r); ea[i]+=0.5*V; ea[j]+=0.5*V; }
    }
    for(int i=0;i<N;i++) ea[i]-=P.A*sqrt(rho[i]);
}

/* find surface pocket positions: candidate sites near surface atoms at neighbour distance */
static int surface_sites(const double *x,int N,double (*sites)[3]){
    int coord[MAXN]; double ea[MAXN]; atom_energies(x,N,ea,coord);
    int cmax=0; for(int i=0;i<N;i++) if(coord[i]>cmax) cmax=coord[i];
    /* typical nn distance */
    double nn=1e9; for(int i=0;i<N;i++) for(int j=i+1;j<N;j++){ double dx=x[3*i]-x[3*j],dy=x[3*i+1]-x[3*j+1],dz=x[3*i+2]-x[3*j+2]; double r=sqrt(dx*dx+dy*dy+dz*dz); if(r<nn) nn=r; }
    nn*=1.0;
    int ns=0;
    double cx=0,cy=0,cz=0; for(int i=0;i<N;i++){ cx+=x[3*i]; cy+=x[3*i+1]; cz+=x[3*i+2]; } cx/=N; cy/=N; cz/=N;
    for(int trial=0; trial<4000 && ns<600; trial++){
        int i=(int)(urand()*N); if(coord[i]>=cmax-1 && urand()<0.7) continue;
        /* random direction */
        double vx=grand(),vy=grand(),vz=grand(); double vn=sqrt(vx*vx+vy*vy+vz*vz); vx/=vn; vy/=vn; vz/=vn;
        double px=x[3*i]+nn*vx, py=x[3*i+1]+nn*vy, pz=x[3*i+2]+nn*vz;
        /* must not overlap, must touch >=2 atoms within d (surface pocket), prefer outside */
        int touch=0, bad=0;
        for(int j=0;j<N;j++){ double dx=px-x[3*j],dy=py-x[3*j+1],dz=pz-x[3*j+2]; double r=sqrt(dx*dx+dy*dy+dz*dz); if(r<0.85*nn){bad=1;break;} if(r<P.d) touch++; }
        if(bad||touch<2) continue;
        double ro=sqrt((px-cx)*(px-cx)+(py-cy)*(py-cy)+(pz-cz)*(pz-cz));
        double ri=sqrt((x[3*i]-cx)*(x[3*i]-cx)+(x[3*i+1]-cy)*(x[3*i+1]-cy)+(x[3*i+2]-cz)*(x[3*i+2]-cz));
        if(ro<ri) continue;
        sites[ns][0]=px; sites[ns][1]=py; sites[ns][2]=pz; ns++;
    }
    return ns;
}

int main(int argc, char **argv){
    if(argc<4){ fprintf(stderr,"bad args\n"); return 1; }
    P = strcmp(argv[1],"Mo")==0 ? PMo : PFe;
    const char *cmd=argv[2];
    static double x[3*MAXN], g[3*MAXN];
    if(!strcmp(cmd,"eval")){
        int N=readpts(argv[3],x); double E=fs_eg(x,N,g);
        printf("%.15f %.6e %d\n",E,gnorm(g,3*N),N); return 0;
    }
    if(!strcmp(cmd,"grad")){
        int N=readpts(argv[3],x); double E=fs_eg(x,N,g);
        for(int k=0;k<3*N;k++) printf("%.17g\n",g[k]); return 0;
    }
    if(!strcmp(cmd,"min")){
        int N=readpts(argv[3],x);
        double gt = argc>5? atof(argv[5]) : 1e-12; int mi = argc>6? atoi(argv[6]) : 20000;
        double E0=fs_eg(x,N,g); double g0=gnorm(g,3*N);
        double E=lbfgs(x,N,gt,mi); fs_eg(x,N,g);
        writepts(argv[4],x,N);
        printf("%.15f %.6e %.15f %.6e %ld\n",E,gnorm(g,3*N),E0,g0,nfev); return 0;
    }
    if(!strcmp(cmd,"bh")){
        int N=atoi(argv[3]); const char *sf=argv[4]; const char *out=argv[5];
        double secs=atof(argv[6]); unsigned long long sd=strtoull(argv[7],NULL,10); const char *mode=argv[8];
        seed_rng(sd);
        deadline = now()+secs;
        static double best[3*MAXN], cur[3*MAXN], trial[3*MAXN], sites[600][3];
        double Ebest;
        int M=0;
        if(strcmp(sf,"none")) M=readpts(sf,x);
        if(!strcmp(mode,"rand") || M==0){
            /* random initial: place atoms in sphere with min separation */
            double R=1.6*pow(N,1.0/3.0)*(P.d/4.0)*1.05;
            for(int i=0;i<N;i++){ int ok=0; while(!ok){ double px=(2*urand()-1)*R,py=(2*urand()-1)*R,pz=(2*urand()-1)*R; if(px*px+py*py+pz*pz>R*R) continue; ok=1; for(int j=0;j<i;j++){ double dx=px-x[3*j],dy=py-x[3*j+1],dz=pz-x[3*j+2]; if(dx*dx+dy*dy+dz*dz< 2.2*2.2){ok=0;break;} } if(ok){x[3*i]=px;x[3*i+1]=py;x[3*i+2]=pz;} } }
        } else if(!strcmp(mode,"grow")){
            /* x has N-1 atoms; add atom at best surface site */
            memcpy(trial,x,sizeof(double)*3*(N-1));
            int ns=surface_sites(trial,N-1,sites);
            double be=1e300; int bi=-1;
            for(int s=0;s<ns;s++){ memcpy(x,trial,sizeof(double)*3*(N-1)); x[3*(N-1)]=sites[s][0]; x[3*(N-1)+1]=sites[s][1]; x[3*(N-1)+2]=sites[s][2];
                double e=lbfgs(x,N,1e-7,3000); if(e<be && mindist(x,N)>1.5 && connected(x,N)){ be=e; bi=s; memcpy(cur,x,sizeof(double)*3*N);} }
            if(bi<0){ fprintf(stderr,"grow failed\n"); return 2; }
            memcpy(x,cur,sizeof(double)*3*N);
        } else if(!strcmp(mode,"shrink")){
            /* x has N+1 atoms; remove highest-energy atom */
            double ea[MAXN]; int coord[MAXN]; atom_energies(x,N+1,ea,coord);
            int wi=0; for(int i=1;i<N+1;i++) if(ea[i]>ea[wi]) wi=i;
            int k=0; for(int i=0;i<N+1;i++) if(i!=wi){ x[3*k]=x[3*i]; x[3*k+1]=x[3*i+1]; x[3*k+2]=x[3*i+2]; k++; }
        }
        double E=lbfgs(x,N,1e-9,20000);
        if(mindist(x,N)<1.5 || !connected(x,N)){ /* still accept as start but note */ }
        memcpy(best,x,sizeof(double)*3*N); Ebest=E;
        memcpy(cur,x,sizeof(double)*3*N); double Ecur=E;
        long steps=0, acc=0, nmin=1;
        double shake=0.35*(P.d/4.0)*1.3;
        int noimp=0;
        double T = 0.8;
        while(now()<deadline){
            steps++;
            memcpy(trial,cur,sizeof(double)*3*N);
            double mv=urand();
            if(mv<0.45){
                /* adaptive shake of all atoms */
                double amp=shake*(0.5+urand());
                for(int k=0;k<3*N;k++) trial[k]+=amp*(2*urand()-1);
            } else if(mv<0.80){
                /* surface relocation: move a high-energy atom to a surface pocket */
                double ea[MAXN]; int coord[MAXN]; atom_energies(trial,N,ea,coord);
                int order[MAXN]; for(int i=0;i<N;i++) order[i]=i;
                for(int a=0;a<N;a++) for(int b2=a+1;b2<N;b2++) if(ea[order[b2]]>ea[order[a]]){ int t=order[a]; order[a]=order[b2]; order[b2]=t; }
                int pick=order[(int)(urand()*urand()*fmin(N,6))];
                int ns=surface_sites(trial,N,sites);
                if(ns>0){ int s=(int)(urand()*ns); trial[3*pick]=sites[s][0]+0.05*grand(); trial[3*pick+1]=sites[s][1]+0.05*grand(); trial[3*pick+2]=sites[s][2]+0.05*grand(); }
                else for(int k=0;k<3;k++) trial[3*pick+k]+=shake*(2*urand()-1)*2;
            } else {
                /* twist: rotate a half of the cluster about a random axis through centroid */
                double cx=0,cy=0,cz=0; for(int i=0;i<N;i++){ cx+=trial[3*i]; cy+=trial[3*i+1]; cz+=trial[3*i+2]; } cx/=N; cy/=N; cz/=N;
                double ax=grand(),ay=grand(),az=grand(); double an=sqrt(ax*ax+ay*ay+az*az); ax/=an; ay/=an; az/=an;
                /* choose plane offset: split by projection sign or random offset */
                double off=(urand()-0.5)*2.0;
                double ang=(urand()-0.5)*M_PI*0.9;
                for(int i=0;i<N;i++){
                    double px=trial[3*i]-cx, py=trial[3*i+1]-cy, pz=trial[3*i+2]-cz;
                    if(px*ax+py*ay+pz*az < off) continue;
                    double cs=cos(ang), sn=sin(ang);
                    double dot=px*ax+py*ay+pz*az;
                    double crx=ay*pz-az*py, cry=az*px-ax*pz, crz=ax*py-ay*px;
                    trial[3*i]=cx+px*cs+crx*sn+ax*dot*(1-cs);
                    trial[3*i+1]=cy+py*cs+cry*sn+ay*dot*(1-cs);
                    trial[3*i+2]=cz+pz*cs+crz*sn+az*dot*(1-cs);
                }
                for(int k=0;k<3*N;k++) trial[k]+=0.08*(2*urand()-1);
            }
            if(mindist(trial,N)<1.4){ continue; }
            double Et=lbfgs(trial,N,1e-8,4000); nmin++;
            if(mindist(trial,N)<1.5 || !connected(trial,N)) continue;
            if(Et < Ecur || urand() < exp((Ecur-Et)/T)){ memcpy(cur,trial,sizeof(double)*3*N); Ecur=Et; acc++; }
            if(Et < Ebest - 1e-9){
                memcpy(best,trial,sizeof(double)*3*N); Ebest=Et; noimp=0;
                fprintf(stderr,"new best %.12f step %ld t %.1f\n",Ebest,steps,secs-(deadline-now()));
            } else noimp++;
            if(noimp>60){ /* restart from best with stronger perturbation */ memcpy(cur,best,sizeof(double)*3*N); Ecur=Ebest; noimp=0; }
            if(steps%25==0){ double ar=(double)acc/25.0; if(ar<0.3) shake*=0.95; else if(ar>0.6) shake*=1.05; if(shake<0.1) shake=0.1; if(shake>1.2) shake=1.2; acc=0; }
        }
        /* tight polish of best */
        deadline = now()+20;
        memcpy(x,best,sizeof(double)*3*N);
        double Ep=lbfgs(x,N,1e-13,20000); fs_eg(x,N,g);
        writepts(out,x,N);
        printf("%.15f %.6e %ld %ld start %.15f\n",Ep,gnorm(g,3*N),steps,nmin,E);
        return 0;
    }
    return 1;
}
