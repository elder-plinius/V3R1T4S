
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
typedef __int128 i128;
static int N, M[12][12];
static unsigned long long rs=88172645463325252ULL;
static inline unsigned long long xr(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static inline double ur(){ return (xr()>>11)*(1.0/9007199254740992.0); }

i128 det_bareiss(int n, int A[12][12]){
  i128 a[12][12]; int sign=1;
  for(int i=0;i<n;i++) for(int j=0;j<n;j++) a[i][j]=A[i][j];
  i128 prev=1;
  for(int k=0;k<n-1;k++){
    if(a[k][k]==0){ int p=-1; for(int i=k+1;i<n;i++) if(a[i][k]!=0){p=i;break;}
      if(p<0) return 0;
      for(int j=0;j<n;j++){ i128 t=a[k][j]; a[k][j]=a[p][j]; a[p][j]=t; } sign=-sign; }
    for(int i=k+1;i<n;i++) for(int j=k+1;j<n;j++)
      a[i][j]=(a[i][j]*a[k][k]-a[i][k]*a[k][j])/prev;
    prev=a[k][k];
  }
  return sign*a[n-1][n-1];
}
i128 perm_ryser(int n, int A[12][12]){
  long long row[12]; i128 tot=0; int prevg=0;
  for(int i=0;i<n;i++) row[i]=0;
  for(int k=1;k<(1<<n);k++){
    int g=k^(k>>1); int d=g^prevg; int b=__builtin_ctz(d); int add=(g&d)?1:-1;
    for(int i=0;i<n;i++) row[i]+=add*A[i][b];
    prevg=g;
    i128 p=1; for(int i=0;i<n;i++) p*=row[i];
    if((__builtin_popcount(g))&1) tot-=p; else tot+=p;
  }
  if(n&1) tot=-tot;
  return tot;
}
static void p128(i128 v, char*out){ char b[64]; int i=0,neg=v<0; unsigned __int128 u=neg?-(unsigned __int128)v:(unsigned __int128)v; if(!u){strcpy(out,"0");return;} while(u){b[i++]='0'+u%10;u/=10;} int o=0; if(neg)out[o++]='-'; while(i)out[o++]=b[--i]; out[o]=0; }

int mode; int CYC=0; // 0 det max|.|, 1 perm max, 2 perm min
i128 eval(int A[12][12]){
  if(mode==0){ i128 d=det_bareiss(N,A); return d<0?-d:d; }
  return perm_ryser(N,A);
}
// score: larger is better
static inline i128 score(i128 v){ return mode==2? -v : v; }

void printM(FILE*f,int A[12][12]){ for(int i=0;i<N;i++){ for(int j=0;j<N;j++) fprintf(f,"%d ",A[i][j]); fprintf(f,"\n");} }

int main(int argc,char**argv){
  // args: mode n seedfile seconds T0 T1 seed outprefix [randstart]
  mode=atoi(argv[1]); CYC=getenv("CYC")?1:0; N=atoi(argv[2]);
  double secs=atof(argv[4]), T0=atof(argv[5]), T1=atof(argv[6]);
  rs=strtoull(argv[7],0,10)|1;
  int randstart = argc>9? atoi(argv[9]):0;
  int S[12][12];
  FILE*f=fopen(argv[3],"r"); if(!f){perror("seed");return 1;}
  int cnt=0; for(int i=0;i<N;i++) for(int j=0;j<N;j++){ if(fscanf(f,"%d",&S[i][j])!=1){fprintf(stderr,"bad seed\n");return 1;} cnt++; }
  fclose(f);
  if(randstart){ int flat[144]; for(int i=0;i<N*N;i++) flat[i]=S[i/N][i%N]; for(int i=N*N-1;i>0;i--){int j=xr()%(i+1);int t=flat[i];flat[i]=flat[j];flat[j]=t;} for(int i=0;i<N*N;i++) S[i/N][i%N]=flat[i]; }
  memcpy(M,S,sizeof M);
  i128 cur=eval(M), best=cur; int B[12][12]; memcpy(B,M,sizeof M);
  i128 seedv=cur;
  struct timespec ts; clock_gettime(CLOCK_MONOTONIC,&ts); double t0=ts.tv_sec+ts.tv_nsec*1e-9;
  double el=0; long long it=0, since=0; int restarts=0; static long long posTabu[144];

  if(getenv("TABU")){
    int tenure=atoi(getenv("TABU"));
    int tab[12][12][12][12]; memset(tab,0,sizeof tab);
    long long step=0, lastimp=0;
    while(1){
      clock_gettime(CLOCK_MONOTONIC,&ts); el=ts.tv_sec+ts.tv_nsec*1e-9-t0; if(el>secs) break;
      step++;
      i128 bsc=0, bv=0; int ba=-1,bb=-1; int have=0;
      for(int a=0;a<N*N;a++) for(int b=a+1;b<N*N;b++){
        int va=M[a/N][a%N], vb=M[b/N][b%N];
        if(va==vb) continue;
        int t=va; M[a/N][a%N]=vb; M[b/N][b%N]=va;
        i128 v=eval(M); it++;
        i128 sc=score(v);
        int istabu = tab[a/N][a%N][vb<12?vb:0][va<12?va:0] > step || tab[b/N][b%N][va<12?va:0][vb<12?vb:0] > step;
        // simpler tabu: positions
        istabu = posTabu[a] > step || posTabu[b] > step;
        if(sc>score(best)) istabu=0;
        if(!istabu && (!have || sc>bsc)){ have=1; bsc=sc; bv=v; ba=a; bb=b; }
        M[a/N][a%N]=va; M[b/N][b%N]=vb;
      }
      if(!have) break;
      int va=M[ba/N][ba%N], vb=M[bb/N][bb%N];
      M[ba/N][ba%N]=vb; M[bb/N][bb%N]=va; cur=bv;
      posTabu[ba]=step+tenure+(xr()%tenure); posTabu[bb]=step+tenure+(xr()%tenure);
      if(score(cur)>score(best)){ best=cur; memcpy(B,M,sizeof M); lastimp=step;
        char buf[64]; p128(best,buf); char fn[512]; snprintf(fn,sizeof fn,"%s.best",argv[8]); FILE*o=fopen(fn,"w"); fprintf(o,"%s\n",buf); printM(o,B); fclose(o); }
      if(step-lastimp>300){ memcpy(M,B,sizeof M); int kk=3+xr()%8; for(int k=0;k<kk;k++){int a=xr()%(N*N),b=xr()%(N*N);int tt=M[a/N][a%N];M[a/N][a%N]=M[b/N][b%N];M[b/N][b%N]=tt;} cur=eval(M); lastimp=step; memset(posTabu,0,sizeof posTabu); }
    }
    char b1[64],b2[64]; p128(seedv,b1); p128(best,b2);
    printf("TABU mode=%d n=%d seed=%s best=%s evals=%lld steps=%lld\n",mode,N,b1,b2,it,step);
    return 0;
  }


  const char* envs=getenv("ILS");
  if(envs){
    int K=atoi(envs); int kickmax = getenv("KICK")? atoi(getenv("KICK")):6;
    // steepest descent with pair swaps
    long long rounds=0;
    while(1){
      clock_gettime(CLOCK_MONOTONIC,&ts); el=ts.tv_sec+ts.tv_nsec*1e-9-t0; if(el>secs) break;
      // descend
      int improved=1;
      while(improved){
        improved=0; i128 bestsc=score(cur); int bi=-1,bj=-1; i128 bv=cur;
        for(int a=0;a<N*N;a++) for(int b=a+1;b<N*N;b++){
          if(M[a/N][a%N]==M[b/N][b%N]) continue;
          int t=M[a/N][a%N]; M[a/N][a%N]=M[b/N][b%N]; M[b/N][b%N]=t;
          i128 v=eval(M); it++;
          if(score(v)>bestsc){ bestsc=score(v); bi=a; bj=b; bv=v; }
          t=M[a/N][a%N]; M[a/N][a%N]=M[b/N][b%N]; M[b/N][b%N]=t;
        }
        if(bi>=0){ int t=M[bi/N][bi%N]; M[bi/N][bi%N]=M[bj/N][bj%N]; M[bj/N][bj%N]=t; cur=bv; improved=1; }
        clock_gettime(CLOCK_MONOTONIC,&ts); el=ts.tv_sec+ts.tv_nsec*1e-9-t0; if(el>secs) break;
      }
      if(score(cur)>score(best)){ best=cur; memcpy(B,M,sizeof M);
        char buf[64]; p128(best,buf); char fn[512]; snprintf(fn,sizeof fn,"%s.best",argv[8]); FILE*o=fopen(fn,"w"); fprintf(o,"%s\n",buf); printM(o,B); fclose(o); }
      rounds++;
      // kick best
      memcpy(M,B,sizeof M);
      int kk=2+xr()%(kickmax-1>0?kickmax-1:1);
      for(int k=0;k<kk;k++){int a=xr()%(N*N),b=xr()%(N*N);int tt=M[a/N][a%N];M[a/N][a%N]=M[b/N][b%N];M[b/N][b%N]=tt;}
      cur=eval(M);
    }
    char b1[64],b2[64]; p128(seedv,b1); p128(best,b2);
    printf("ILS mode=%d n=%d seed=%s best=%s evals=%lld rounds=%lld\n",mode,N,b1,b2,it,rounds);
    return 0;
  }


  while(1){
    if((it&1023)==0){ clock_gettime(CLOCK_MONOTONIC,&ts); el=ts.tv_sec+ts.tv_nsec*1e-9-t0; if(el>secs) break; }
    double frac=el/secs; double T=T0*pow(T1/T0,frac);
    int p1=xr()%(N*N),p2=xr()%(N*N),p3=-1;
    int cyc = CYC && (xr()%3==0);
    if(cyc){ p3=xr()%(N*N); }
    int *A1=&M[p1/N][p1%N], *A2=&M[p2/N][p2%N];
    if(!cyc){ if(*A1==*A2){it++;continue;} int t=*A1; *A1=*A2; *A2=t; }
    else { int *A3=&M[p3/N][p3%N]; int t=*A1; *A1=*A3; *A3=*A2; *A2=t; }
    i128 v=eval(M);
    i128 dsc=score(v)-score(cur);
    int acc;
    if(dsc>=0) acc=1; else { double rel=-(double)dsc/(double)(score(cur)<0?-score(cur):score(cur)); acc = ur() < exp(-rel/T); }
    if(acc){ cur=v; } else { if(!cyc){ int t=*A1; *A1=*A2; *A2=t; } else { int *A3=&M[p3/N][p3%N]; int t=*A1; *A1=*A2; *A2=*A3; *A3=t; } }
    if(score(cur)>score(best)){ best=cur; memcpy(B,M,sizeof M); since=0;
      char buf[64]; p128(best,buf); char fn[512]; snprintf(fn,sizeof fn,"%s.best",argv[8]); FILE*o=fopen(fn,"w"); fprintf(o,"%s\n",buf); printM(o,B); fclose(o);
    } else since++;
    it++;
    if(since>400000){ // restart from best with kicks
      memcpy(M,B,sizeof M); for(int k=0;k<6;k++){int a=xr()%(N*N),b=xr()%(N*N);int tt=M[a/N][a%N];M[a/N][a%N]=M[b/N][b%N];M[b/N][b%N]=tt;}
      cur=eval(M); since=0; restarts++;
    }
  }
  char b1[64],b2[64]; p128(seedv,b1); p128(best,b2);
  printf("mode=%d n=%d seed=%s best=%s iters=%lld restarts=%d\n",mode,N,b1,b2,it,restarts);
  return 0;
}
