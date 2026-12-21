// caykf.c -- fixed-size conflict-minimising tabu search over the cosets of a ternary linear code D (the kftabu move
// rule applied to the quotient Cayley graph). Finds a large union of cosets of D with minimum distance >= d.
// usage: caykf DGENFILE d seed iters target_cosets outfile [INITCODE|-]
//   D must have minimum distance >= d. Cosets live in the quotient F3^r (r = n-k). Cosets s, t conflict iff the coset
//   (s-t)+D has minimum weight < d ("bad" syndrome, read from a bitmap built from all vectors of weight < d).
//   Keeps a set S of K cosets and minimises f = number of conflicting pairs. A move swaps a member u for a non-member v:
//   delta = conf[v] - [u,v conflict] - conf[u]. Non-members with conf 0,1,2 are kept in buckets; when f = 0 the union
//   is written to outfile and the lowest-conflict non-member is added (K+1). Tabu tenure tt = TT0 + rnd(TTR) + TTF*f
//   (env KF_TT0, KF_TTR, KF_TTF; defaults 5, 10, 1.0), aspiration on a new best f at this K.
//   INITCODE: a union of cosets of D to start from (conflicting cosets are still added); '-' or none: start from D.
// Seeded xorshift RNG from the command line, iteration count; no clock.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MAXN 32
static int n, k, r, d; static uint8_t Gm[MAXN][MAXN], Hm[MAXN][MAXN]; static int piv[MAXN], fre[MAXN];
static long long Q, pw3[40]; static uint8_t *bad; static uint8_t cd[MAXN][3][MAXN];
static uint64_t rs; static inline uint64_t rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static int nch, chlen[4], chM[4]; static long long chW[4]; static uint32_t *addt[4], *negt[4];
static inline void dec(long long x, int *c){ for (int i=0;i<nch;i++){ c[i]=(int)((x/chW[i])%chM[i]); } }
static inline long long addc(const int *a, const int *b){ long long x=0; for (int i=0;i<nch;i++) x += (long long)addt[i][a[i]*chM[i]+b[i]]*chW[i]; return x; }
static void ballb(int j0, int left, uint8_t *s){
  long long ix=0; for (int i=0;i<r;i++) ix += s[i]*pw3[i]; bad[ix>>3] |= 1<<(ix&7);
  if (!left) return; uint8_t t[MAXN];
  for (int j=j0;j<n;j++) for (int a=1;a<3;a++){ for (int i=0;i<r;i++) t[i]=(s[i]+cd[j][a][i])%3; ballb(j+1,left-1,t); }
}
static inline int isbad(long long x){ return (bad[x>>3]>>(x&7))&1; }
static inline int conflict(long long u, long long v){ int a[4], b[4], nb2[4]; dec(u,a); dec(v,b); for (int i=0;i<nch;i++) nb2[i]=(int)negt[i][a[i]]; return isbad(addc(b,nb2)); }
static long long syn(const uint8_t *v){ long long x=0; for (int t=0;t<r;t++){ int s=0; for (int j=0;j<n;j++) s += Hm[t][j]*v[j]; x += (s%3)*pw3[t]; } return x; }
static int (*ball)[4]; static long long nball=0;
static uint16_t *conf; static uint32_t *xr; static uint8_t *in; static int32_t *pos; static uint32_t *tabu;
static uint32_t *bk[3]; static long long nb[3]={0,0,0};
static uint32_t *code; static int32_t *cp; static long long nc=0;
static uint32_t *cm; static int32_t *cmp; static long long ncm=0;
static long long f=0; static long long TT0=5, TTR=10; static double TTF=1.0;
static inline void bdel(long long y){ int32_t p=pos[y]; if (p<0) return; int b=conf[y]; uint32_t z=bk[b][--nb[b]]; bk[b][p]=z; pos[z]=p; pos[y]=-1; }
static inline void bins(long long y){ int b=conf[y]; if (b<=2){ pos[y]=(int32_t)nb[b]; bk[b][nb[b]++]=(uint32_t)y; } else pos[y]=-1; }
static inline void cmins(long long y){ if (cmp[y]>=0) return; cmp[y]=(int32_t)ncm; cm[ncm++]=(uint32_t)y; }
static inline void cmdel(long long y){ int32_t p=cmp[y]; if (p<0) return; uint32_t z=cm[--ncm]; cm[p]=z; cmp[z]=p; cmp[y]=-1; }
static void addw(long long x){ int c[4]; dec(x,c); bdel(x); in[x]=1; cp[x]=(int32_t)nc; code[nc++]=(uint32_t)x; f += conf[x]; if (conf[x]>0) cmins(x);
  for (long long i=0;i<nball;i++){ long long y=addc(c,ball[i]); int old=conf[y];
    if (in[y]){ conf[y]=old+1; if (old==0) cmins(y); }
    else { if (old<=2) bdel(y); conf[y]=old+1; if (old+1<=2) bins(y); }
    xr[y]^=(uint32_t)x; } }
static void dropw(long long x){ int c[4]; dec(x,c); in[x]=0; int32_t p=cp[x]; uint32_t z=code[--nc]; code[p]=z; cp[z]=p; f -= conf[x]; cmdel(x); bins(x);
  for (long long i=0;i<nball;i++){ long long y=addc(c,ball[i]); int old=conf[y];
    if (in[y]){ conf[y]=old-1; if (old==1) cmdel(y); }
    else { if (old<=2) bdel(y); conf[y]=old-1; if (old-1<=2) bins(y); }
    xr[y]^=(uint32_t)x; } }
static void writecode(const char *fn){ FILE *fo=fopen(fn,"w"); long long M=pw3[k];
  for (long long t=0;t<nc;t++){ uint8_t lead[MAXN]={0}; long long y=code[t]; for (int i=0;i<r;i++){ lead[fre[i]]=y%3; y/=3; }
    for (long long x=0;x<M;x++){ long long z=x; uint8_t v[MAXN]; memcpy(v,lead,n); for (int i=0;i<k;i++){ int a=z%3; z/=3; if (a) for (int j=0;j<n;j++) v[j]=(v[j]+a*Gm[i][j])%3; }
      for (int j=0;j<n;j++) fputc('0'+v[j],fo); fputc('\n',fo); } }
  fclose(fo); }
int main(int argc, char **argv){
  if (argc<7){ fprintf(stderr,"usage: caykf DGENFILE d seed iters target_cosets outfile [INITCODE|-]\n"); return 2; }
  d=atoi(argv[2]); long long seed=atoll(argv[3]); long long iters=atoll(argv[4]); long long target=atoll(argv[5]); const char *outf=argv[6];
  { char *e; if ((e=getenv("KF_TT0"))) TT0=atoll(e); if ((e=getenv("KF_TTR"))) TTR=atoll(e); if ((e=getenv("KF_TTF"))) TTF=atof(e); }
  rs = 0x9E3779B97F4A7C15ULL ^ (uint64_t)seed*0xD1B54A32D192ED03ULL; for (int i=0;i<10;i++) rnd();
  FILE *fg=fopen(argv[1],"r"); if(!fg){fprintf(stderr,"no genfile\n");return 2;} char buf[256]; k=0; n=0;
  while (fscanf(fg,"%255s",buf)==1){ int L=strlen(buf); if (n==0) n=L; if (L!=n){fprintf(stderr,"row length\n");return 2;} for (int j=0;j<n;j++) Gm[k][j]=buf[j]-'0'; k++; }
  fclose(fg);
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
  if (r>19){ fprintf(stderr,"quotient too large\n"); return 2; }
  for (int j=0;j<n;j++) for (int a=0;a<3;a++) for (int t=0;t<r;t++) cd[j][a][t]=(Hm[t][j]*a)%3;
  long long M=pw3[k]; int mind=n;
  for (long long x=1;x<M;x++){ long long y=x; int w=0; uint8_t v[MAXN]={0}; for (int i=0;i<k;i++){ int a=y%3; y/=3; if (a) for (int j=0;j<n;j++) v[j]=(v[j]+a*Gm[i][j])%3; }
    for (int j=0;j<n;j++) w += v[j]!=0; if (w<mind) mind=w; }
  printf("caykf n=%d k=%d d=%d min distance of D = %d, quotient 3^%d = %lld, seed=%lld iters=%lld target=%lld tt=%lld+rnd(%lld)+%.2f*f\n", n,k,d,mind,r,Q,seed,iters,target,TT0,TTR,TTF);
  if (mind<d){ printf("D has minimum distance below d\n"); return 3; }
  nch=0; { int left=r, off=0; while (left>0){ int c = left>6?6:left; chlen[nch]=c; chM[nch]=(int)pw3[c]; chW[nch]=pw3[off]; off+=c; left-=c; nch++; } if (nch==0){ nch=1; chlen[0]=0; chM[0]=1; chW[0]=1; } }
  for (int i=0;i<nch;i++){ int Mc=chM[i]; addt[i]=malloc(sizeof(uint32_t)*Mc*Mc); negt[i]=malloc(sizeof(uint32_t)*Mc);
    for (int a=0;a<Mc;a++){ int x=0, aa=a; for (int t=0;t<chlen[i];t++){ x += ((3-aa%3)%3)*(int)pw3[t]; aa/=3; } negt[i][a]=x;
      for (int b=0;b<Mc;b++){ int y=0, a2=a, bb=b; for (int t=0;t<chlen[i];t++){ y += ((a2%3+bb%3)%3)*(int)pw3[t]; a2/=3; bb/=3; } addt[i][a*Mc+b]=y; } } }
  bad=calloc(Q/8+1,1); uint8_t s0[MAXN]={0}; ballb(0,d-1,s0);
  long long nbad=0; for (long long x=0;x<Q;x++) nbad+=isbad(x);
  printf("bad cosets (incl. D) = %lld, good = %lld\n", nbad, Q-nbad); fflush(stdout);
  ball=malloc(sizeof(*ball)*nbad); for (long long x=1;x<Q;x++) if (isbad(x)){ dec(x,ball[nball]); nball++; }
  conf=calloc(Q,2); xr=calloc(Q,4); in=calloc(Q,1); pos=malloc(4*Q); cp=malloc(4*Q); tabu=calloc(Q,4);
  for (int b=0;b<3;b++) bk[b]=malloc(4*Q); code=malloc(4*Q); cm=malloc(4*Q); cmp=malloc(4*Q);
  for (long long y=0;y<Q;y++){ cmp[y]=-1; pos[y]=(int32_t)nb[0]; bk[0][nb[0]++]=(uint32_t)y; }
  if (argc>7 && strcmp(argv[7],"-")!=0){ FILE *fi=fopen(argv[7],"r"); if(!fi){fprintf(stderr,"no init\n");return 2;} char w[256]; long long cnt=0;
    while (fscanf(fi,"%255s",w)==1){ if ((int)strlen(w)!=n) continue; uint8_t v[MAXN]; for (int j=0;j<n;j++) v[j]=w[j]-'0'; long long s=syn(v); cnt++; if (!in[s]) addw(s); }
    fclose(fi); printf("init: %lld words, %lld cosets, f=%lld\n", cnt, nc, f); }
  else addw(0);
  long long best = (f==0) ? nc : 0; long long bestf=f, lastlog=0;
  if (f==0) writecode(outf);
  uint32_t *cand=malloc(4*4096); int ncand;
  for (long long it=1; it<=iters; it++){
    if (f==0){
      if (nc>best){ best=nc; writecode(outf); printf("it=%lld cosets %lld = %lld words written\n", it, best, best*M); fflush(stdout); }
      if (best>=target) break;
      int b=0; while (b<3 && nb[b]==0) b++; long long y;
      if (b<3) y=bk[b][rnd()%nb[b]];
      else { long long by=-1; int bc=1<<30; for (int t=0;t<4096;t++){ long long z=(long long)(rnd()%(uint64_t)Q); if (in[z]) continue; if (conf[z]<bc){ bc=conf[z]; by=z; } }
        if (by<0){ printf("no candidate to add\n"); break; } y=by; }
      addw(y); bestf=f; continue;
    }
    long long bu=-1, bv=-1; int bdelta=1<<30; int nties=0;
    int maxc=0; for (long long i=0;i<ncm;i++){ int c=conf[cm[i]]; if (c>maxc) maxc=c; }
    ncand=0; for (long long i=0;i<ncm && ncand<4096;i++) if (conf[cm[i]]==maxc) cand[ncand++]=cm[i];
    #define CONSIDER(U,V,DL) do { int dl_=(DL); long long uu_=(U), vv_=(V); \
      int ok_ = (tabu[vv_] <= (uint32_t)it) || (f+dl_ < bestf); \
      if (ok_){ if (dl_<bdelta){ bdelta=dl_; bu=uu_; bv=vv_; nties=1; } else if (dl_==bdelta){ nties++; if (rnd()%nties==0){ bu=uu_; bv=vv_; } } } } while(0)
    if (nb[0]>0){ for (int t=0;t<64 && t<nb[0];t++){ long long v=bk[0][rnd()%nb[0]]; long long u=cand[rnd()%ncand]; CONSIDER(u,v,-maxc); } }
    { long long lim=nb[1], step=1, start=0; if (lim>20000){ step=lim/20000; start=rnd()%step; }
      for (long long i=start;i<nb[1];i+=step){ long long v=bk[1][i]; long long m=xr[v];
        if (m<Q && in[m]){ CONSIDER(m,v,-(int)conf[m]); }
        if (bdelta>=1-maxc){ long long u=cand[rnd()%ncand]; if (u!=m) CONSIDER(u,v,1-maxc); } } }
    if (bdelta>=1-maxc){ long long lim=nb[2], step=1, start=0; long long cap = ncm<=8 ? 4000 : 4000*8/ncm; if (cap<200) cap=200;
      if (lim>cap){ step=lim/cap; start=rnd()%step; }
      for (long long i=start;i<nb[2];i+=step){ long long v=bk[2][i]; int found=0;
        for (long long j=0;j<ncm;j++){ long long u=cm[j]; if (conflict(u,v)){ CONSIDER(u,v,1-(int)conf[u]); found++; if (found==2) break; } }
        if (bdelta>=2-maxc){ long long u=cand[rnd()%ncand]; CONSIDER(u,v,2-maxc); } } }
    if (bu<0 || bdelta>=3-maxc){
      for (int t=0;t<2048;t++){ long long v=(long long)(rnd()%(uint64_t)Q); if (in[v]) continue; long long u=cand[rnd()%ncand];
        int near=conflict(u,v); CONSIDER(u,v,(int)conf[v]-near-maxc); } }
    if (bu<0){ long long u=cand[rnd()%ncand]; long long v; do { v=(long long)(rnd()%(uint64_t)Q); } while (in[v]); bu=u; bv=v; }
    dropw(bu); tabu[bu]=(uint32_t)(it + TT0 + (TTR>0 ? rnd()%TTR : 0) + (long long)(TTF*f)); addw(bv);
    if (f<bestf) bestf=f;
    if (it-lastlog>=2000){ lastlog=it; printf("it=%lld K=%lld f=%lld bestf=%lld best=%lld cm=%lld b0=%lld b1=%lld b2=%lld\n", it,nc,f,bestf,best,ncm,nb[0],nb[1],nb[2]); fflush(stdout); }
  }
  printf("done: best=%lld cosets words=%lld\n", best, best*M);
  return 0;
}
