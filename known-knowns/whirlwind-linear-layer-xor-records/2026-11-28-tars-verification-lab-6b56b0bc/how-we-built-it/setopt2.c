// Set-based local search for short XOR straight-line programs (V3R1T4S run, TARS).
// A circuit = set S of distinct nonzero 32-bit linear forms (targets + helpers); cost = |S|.
// S is valid iff it can be ordered so every element = XOR of two earlier elements or inputs (unit vectors).
// Moves: remove r helpers (r=1..3), greedily repair stuck elements with new helpers; accept if cost does not rise
// (and with small prob. +1); then prune removable helpers. Writes best circuit (ordered SLP) when cost < best.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
#define MAXS 400
#define HS 2048
typedef uint32_t u32;
static u32 hk[HS]; static int hg[HS]; static int gen=1;
static inline unsigned hh(u32 x){x*=2654435761u;return (x>>21)&(HS-1);}
static inline void hadd(u32 x){unsigned i=hh(x);while(hg[i]==gen&&hk[i]!=x)i=(i+1)&(HS-1);hg[i]=gen;hk[i]=x;}
static inline int hhas(u32 x){unsigned i=hh(x);while(hg[i]==gen){if(hk[i]==x)return 1;i=(i+1)&(HS-1);}return 0;}

static unsigned long long rs;
static inline unsigned long long rnd(void){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
u32 T[64]; int nT;
// closure: S (n elems). returns #built; fills A (avail incl inputs), stuck flags; pa/pb parents for order output
static u32 A[MAXS+40]; static int nA; static u32 PA[MAXS+40],PB[MAXS+40];
int closure(u32*S,int n,char*built){
  gen++; nA=0; for(int i=0;i<32;i++){A[nA++]=1u<<i;hadd(1u<<i);}
  memset(built,0,n); int nb=0,prog=1;
  while(prog){prog=0;
    for(int i=0;i<n;i++) if(!built[i]){u32 s=S[i];
      for(int j=0;j<nA;j++){u32 o=s^A[j]; if(hhas(o)){built[i]=1;PA[nA]=A[j];PB[nA]=o;A[nA++]=s;hadd(s);nb++;prog=1;break;}}
    }}
  return nb;
}
int istarget(u32 v){for(int i=0;i<nT;i++)if(T[i]==v)return 1;return 0;}
int inS(u32*S,int n,u32 v){for(int i=0;i<n;i++)if(S[i]==v)return 1;return 0;}
// try to unlock stuck element s by adding g=s^a with g=b^c (a,b,c avail). returns g or 0
u32 unlock(u32 s,u32*S,int n){
  int tries=0; u32 cand[64]; int nc=0;
  int st=rnd()%nA;
  for(int jj=0;jj<nA&&nc<64;jj++){int j=(st+jj)%nA; u32 g=s^A[j]; if(!g||hhas(g)||inS(S,n,g))continue;
    int ks=rnd()%nA;
    for(int kk=0;kk<nA;kk++){int k=(ks+kk)%nA; if(hhas(g^A[k])){cand[nc++]=g;break;}}
    tries++;}
  if(!nc)return 0; return cand[rnd()%nc];
}
void dump(u32*S,int n,const char*fn){char b[MAXS];int nb=closure(S,n,b); if(nb!=n){fprintf(stderr,"dump invalid\n");return;}
  FILE*f=fopen(fn,"w"); // name wires by value
  for(int i=32;i<nA;i++) fprintf(f,"%08x = %08x ^ %08x\n",A[i],PA[i],PB[i]);
  fprintf(f,"targets:");for(int i=0;i<nT;i++)fprintf(f," %08x",T[i]);fprintf(f,"\n");fclose(f);}
int prune(u32*S,int*n){ // remove helpers whose removal keeps validity
  char b[MAXS]; int red=0;
  for(int i=0;i<*n;i++){ if(istarget(S[i]))continue; u32 t=S[i]; S[i]=S[*n-1]; (*n)--;
    if(closure(S,*n,b)==*n){red++;i--;} else {S[*n]=S[i]; S[i]=t; (*n)++;} }
  return red;
}
int main(int argc,char**argv){
  if(argc<5){fprintf(stderr,"usage: setopt vals seed seconds outprefix [maxr]\n");return 1;}
  rs=strtoull(argv[2],0,10)*0x9E3779B97F4A7C15ull+1; double lim=atof(argv[3]); int maxr=argc>5?atoi(argv[5]):3;
  u32 S[MAXS],B[MAXS],BS[MAXS]; int nbs=0; long lastimp=0; int n=0; FILE*f=fopen(argv[1],"r"); u32 v; int t;
  while(fscanf(f,"%x %d",&v,&t)==2){S[n++]=v; if(t)T[nT++]=v;} fclose(f);
  char b[MAXS]; if(closure(S,n,b)!=n){fprintf(stderr,"initial invalid\n");return 1;}
  int best=n; prune(S,&n); if(n<best){best=n;} printf("start %d (after prune %d)\n",best,n); fflush(stdout); memcpy(BS,S,sizeof(u32)*n); nbs=n;
  time_t t0=time(0); long it=0; int cur=n; char fn[512];
  while(difftime(time(0),t0)<lim){ it++;
    memcpy(B,S,sizeof(u32)*n); int nb=n;
    int r=1+rnd()%maxr; int nh=0; for(int i=0;i<n;i++) if(!istarget(S[i])) nh++;
    for(int k=0;k<r&&nh>0;k++){ int idx; do idx=rnd()%n; while(istarget(S[idx])); S[idx]=S[n-1]; n--; nh--; }
    int added=0, ok=0;
    for(int step=0;step<r+2;step++){
      int bl=closure(S,n,b); if(bl==n){ok=1;break;}
      // pick a random stuck element
      int sc=0, pick=-1; for(int i=0;i<n;i++) if(!b[i]){ sc++; if(rnd()%sc==0) pick=i; }
      u32 g=unlock(S[pick],S,n); if(!g) break; S[n++]=g; added++;
    }
    if(ok){ prune(S,&n); }
    int accept= ok && (n<=nb || (n==nb+1 && rnd()%50==0));
    if(!accept){ memcpy(S,B,sizeof(u32)*nb); n=nb; }
    if(n<best){ best=n; sprintf(fn,"%s_%d.circ",argv[4],best); dump(S,n,fn); printf("it %ld NEW BEST %d\n",it,best); fflush(stdout); memcpy(BS,S,sizeof(u32)*n); nbs=n; lastimp=it;}
    if(it-lastimp>30000 && n>best){ memcpy(S,BS,sizeof(u32)*nbs); n=nbs; lastimp=it; }
    if(it%20000==0){printf("it %ld cur %d best %d\n",it,n,best);fflush(stdout);}
    // keep the walk from drifting far above best
    if(n>best+3){ /* restart from best file not kept in memory: just continue */ }
  }
  printf("done it %ld best %d\n",it,best); return 0;
}
