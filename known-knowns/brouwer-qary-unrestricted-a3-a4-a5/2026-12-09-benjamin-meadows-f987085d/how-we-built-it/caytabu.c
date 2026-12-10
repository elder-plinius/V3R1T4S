// caytabu.c -- tabu search for a large union of cosets of a ternary linear code D with minimum distance >= d.
// usage: caytabu DGENFILE d seed iters target_cosets outfile [INITCODE]
//   DGENFILE: generator rows of D (n ternary digits each); D must have minimum distance >= d.
//   INITCODE (optional): a code that is a union of cosets of D (e.g. a linear code containing D); the search starts from it.
// The cosets form the quotient V/D = F3^r. Cosets s, t are compatible iff the coset (s-t)+D has minimum weight >= d,
// read from a bitmap of "bad" syndromes built by enumerating all vectors of weight < d. The search keeps a set S of
// pairwise compatible cosets (0 = D itself included at start) and maximises |S| with add / swap / drop moves and a tabu list.
// Seeded xorshift RNG from the command line, iteration count; no clock. Code written: all words of the best S.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MAXN 32
static int n, k, r, d; static uint8_t Gm[MAXN][MAXN], Hm[MAXN][MAXN]; static int piv[MAXN], fre[MAXN];
static long long Q, pw3[40]; static uint8_t *bad; static uint8_t cd[MAXN][3][MAXN];
static uint64_t rs; static inline uint64_t rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static int nch, chlen[4], chM[4]; static long long chW[4]; static uint32_t *addt[4];
static inline void dec(long long x, int *c){ for (int i=0;i<nch;i++){ c[i]=(int)((x/chW[i])%chM[i]); } }
static inline long long addc(const int *a, const int *b){ long long x=0; for (int i=0;i<nch;i++) x += (long long)addt[i][a[i]*chM[i]+b[i]]*chW[i]; return x; }
static void ball(int j0, int left, uint8_t *s){
  long long ix=0; for (int i=0;i<r;i++) ix += s[i]*pw3[i]; bad[ix>>3] |= 1<<(ix&7);
  if (!left) return; uint8_t t[MAXN];
  for (int j=j0;j<n;j++) for (int a=1;a<3;a++){ for (int i=0;i<r;i++) t[i]=(s[i]+cd[j][a][i])%3; ball(j+1,left-1,t); }
}
static inline int isbad(long long x){ return (bad[x>>3]>>(x&7))&1; }
static long long syn(const uint8_t *v){ long long x=0; for (int t=0;t<r;t++){ int s=0; for (int j=0;j<n;j++) s += Hm[t][j]*v[j]; x += (s%3)*pw3[t]; } return x; }
// search state
static int *conf; static long long *idsum; static uint8_t *in; static long long *tabu_until;
static int nb; static int (*bch)[4]; // bad syndromes incl. 0, chunk form
static long long *S; static int ns; static long long *pos;
static void apply(long long s, int delta){ int sc[4]; dec(s,sc); for (int i=0;i<nb;i++){ long long x=addc(sc,bch[i]); conf[x]+=delta; idsum[x]+=delta*s; } }
static void add_s(long long s){ apply(s,+1); in[s]=1; pos[s]=ns; S[ns++]=s; }
static void drop_s(long long s){ apply(s,-1); in[s]=0; long long p=pos[s]; S[p]=S[--ns]; pos[S[p]]=p; }
int main(int argc, char **argv){
  if (argc<7){ fprintf(stderr,"usage: caytabu DGENFILE d seed iters target_cosets outfile [INITCODE]\n"); return 2; }
  d=atoi(argv[2]); long long seed=atoll(argv[3]); long long iters=atoll(argv[4]); int target=atoi(argv[5]);
  rs = 0x9E3779B97F4A7C15ULL ^ (uint64_t)seed*0xD1B54A32D192ED03ULL; for (int i=0;i<10;i++) rnd();
  FILE *f=fopen(argv[1],"r"); if(!f){fprintf(stderr,"no genfile\n");return 2;} char buf[256]; k=0; n=0;
  while (fscanf(f,"%255s",buf)==1){ int L=strlen(buf); if (n==0) n=L; if (L!=n){fprintf(stderr,"row length\n");return 2;} for (int j=0;j<n;j++) Gm[k][j]=buf[j]-'0'; k++; }
  fclose(f);
  int ispiv[MAXN]={0}, rk=0;
  for (int c=0;c<n && rk<k;c++){ int p=-1; for (int i=rk;i<k;i++) if (Gm[i][c]){p=i;break;} if (p<0) continue;
    for (int j=0;j<n;j++){ uint8_t t=Gm[rk][j]; Gm[rk][j]=Gm[p][j]; Gm[p][j]=t; }
    int inv = Gm[rk][c]==1?1:2; for (int j=0;j<n;j++) Gm[rk][j]=(Gm[rk][j]*inv)%3;
    for (int i=0;i<k;i++) if (i!=rk && Gm[i][c]){ int fct=Gm[i][c]; for (int j=0;j<n;j++) Gm[i][j]=(Gm[i][j]+9-fct*Gm[rk][j])%3; }
    piv[rk]=c; ispiv[c]=1; rk++; }
  if (rk<k){ fprintf(stderr,"generator rows dependent\n"); return 2; }
  r=n-k; int nf=0; for (int c=0;c<n;c++) if (!ispiv[c]) fre[nf++]=c;
  memset(Hm,0,sizeof Hm); for (int t=0;t<r;t++){ Hm[t][fre[t]]=1; for (int i=0;i<k;i++) Hm[t][piv[i]]=(3-Gm[i][fre[t]])%3; }
  pw3[0]=1; for (int i=1;i<40;i++) pw3[i]=pw3[i-1]*3; Q=pw3[r];
  if (r>18){ fprintf(stderr,"quotient too large\n"); return 2; }
  for (int j=0;j<n;j++) for (int a=0;a<3;a++) for (int t=0;t<r;t++) cd[j][a][t]=(Hm[t][j]*a)%3;
  long long M=pw3[k]; int mind=n;
  for (long long x=1;x<M;x++){ long long y=x; int w=0; uint8_t v[MAXN]={0}; for (int i=0;i<k;i++){ int a=y%3; y/=3; if (a) for (int j=0;j<n;j++) v[j]=(v[j]+a*Gm[i][j])%3; }
    for (int j=0;j<n;j++) w += v[j]!=0; if (w<mind) mind=w; }
  printf("n=%d k=%d d=%d min distance of D = %d, quotient 3^%d = %lld, seed=%lld iters=%lld target=%d\n", n,k,d,mind,r,Q,seed,iters,target);
  if (mind<d){ printf("D has minimum distance below d\n"); return 3; }
  // chunks of <= 6 digits
  nch=0; { int left=r, off=0; while (left>0){ int c = left>6?6:left; chlen[nch]=c; chM[nch]=(int)pw3[c]; chW[nch]=pw3[off]; off+=c; left-=c; nch++; } if (nch==0){ nch=1; chlen[0]=0; chM[0]=1; chW[0]=1; } }
  for (int i=0;i<nch;i++){ int Mc=chM[i]; addt[i]=malloc(sizeof(uint32_t)*Mc*Mc);
    for (int a=0;a<Mc;a++) for (int b=0;b<Mc;b++){ int x=0, aa=a, bb=b; for (int t=0;t<chlen[i];t++){ x += ((aa%3+bb%3)%3)*(int)pw3[t]; aa/=3; bb/=3; } addt[i][a*Mc+b]=x; } }
  bad=calloc(Q/8+1,1); uint8_t s0[MAXN]={0}; ball(0,d-1,s0);
  long long nbad=0; for (long long x=0;x<Q;x++) nbad+=isbad(x);
  printf("bad cosets (incl. D) = %lld, good = %lld\n", nbad, Q-nbad); fflush(stdout);
  // conflicts are bad differences s-t; store them as additions: x conflicts with s iff (x - s) bad iff x = s + b, b bad
  bch=malloc(sizeof(*bch)*nbad); nb=0; for (long long x=0;x<Q;x++) if (isbad(x)){ dec(x,bch[nb]); nb++; }
  conf=calloc(Q,sizeof(int)); idsum=calloc(Q,8); in=calloc(Q,1); tabu_until=calloc(Q,8); S=malloc(8*Q); pos=malloc(8*Q); ns=0;
  long long *bestS=malloc(8*Q); int best=0;
  if (argc>7){ FILE *fi=fopen(argv[7],"r"); if(!fi){fprintf(stderr,"no init\n");return 2;} char w[256]; long long cnt=0;
    while (fscanf(fi,"%255s",w)==1){ if ((int)strlen(w)!=n) continue; uint8_t v[MAXN]; for (int j=0;j<n;j++) v[j]=w[j]-'0'; long long s=syn(v); cnt++;
      if (!in[s]){ if (conf[s]) { printf("init: coset %lld conflicts, skipped\n", s); continue; } add_s(s); } }
    fclose(fi); printf("init: %lld words, %d cosets of D\n", cnt, ns); }
  else add_s(0);
  best=ns; memcpy(bestS,S,8*ns); printf("start: %d cosets = %lld words\n", ns, ns*M); fflush(stdout);
  long long *cand=malloc(8*Q), *cand2=malloc(8*Q); long long laststall=0;
  for (long long it=1; it<=iters && best<target; it++){
    int na=0, nsw=0;
    for (long long x=0;x<Q;x++){ if (in[x]) continue; if (conf[x]==0){ if (tabu_until[x]<=it || ns+1>best) cand[na++]=x; }
      else if (conf[x]==1 && tabu_until[x]<=it) cand2[nsw++]=x; }
    if (na>0){ long long x=cand[rnd()%na]; add_s(x); }
    else if (nsw>0){ long long x=cand2[rnd()%nsw]; long long s=idsum[x]; if (s!=0 || ns>1){ drop_s(s); tabu_until[s]=it+7+rnd()%10; add_s(x); } }
    else if (ns>0){ long long s=S[rnd()%ns]; drop_s(s); tabu_until[s]=it+7+rnd()%10; }
    if (ns>best){ best=ns; memcpy(bestS,S,8*ns); laststall=it; printf("it=%lld best=%d cosets = %lld words\n", it, best, best*M); fflush(stdout); }
    if (it-laststall>20000){ // perturb: drop a few random cosets
      for (int t=0;t<3 && ns>0;t++){ long long s=S[rnd()%ns]; drop_s(s); tabu_until[s]=it+50; } laststall=it; }
    if (it%20000==0){ printf("it=%lld cur=%d best=%d\n", it, ns, best); fflush(stdout); }
  }
  printf("done: best=%d cosets words=%lld\n", best, best*M);
  FILE *fo=fopen(argv[6],"w"); long long nw=0;
  for (int t=0;t<best;t++){ uint8_t lead[MAXN]={0}; long long y=bestS[t]; for (int i=0;i<r;i++){ lead[fre[i]]=y%3; y/=3; }
    for (long long x=0;x<M;x++){ long long z=x; uint8_t v[MAXN]; memcpy(v,lead,n); for (int i=0;i<k;i++){ int a=z%3; z/=3; if (a) for (int j=0;j<n;j++) v[j]=(v[j]+a*Gm[i][j])%3; }
      for (int j=0;j<n;j++) fputc('0'+v[j],fo); fputc('\n',fo); nw++; } }
  fclose(fo); printf("wrote %lld words to %s\n", nw, argv[6]);
  return 0;
}
