// cayclique.c -- largest union of cosets of a ternary linear code C with minimum distance >= d.
// usage: cayclique GENFILE d seed nodelimit outfile
//   GENFILE: k lines, each a generator row of C (n ternary digits). C must have minimum distance >= d.
// Cosets x+C, y+C are compatible iff the coset (x-y)+C has minimum weight >= d ("good").
// The compatibility graph is a Cayley graph on F3^(n-k), so a largest clique can be taken to contain C itself;
// the other members are then good cosets, pairwise compatible. Exact branch and bound (greedy colouring bound)
// with a node limit; a seeded greedy multi-start gives the first lower bound. No clock is used.
// Output: "result: cosets=M words=M*3^k exact=0/1"; outfile gets the M*3^k codewords, one per line.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MAXN 32
static int n, k, r, d; static uint8_t Gm[MAXN][MAXN], Hm[MAXN][MAXN]; // H: r x n parity check
static long long Q; static uint8_t *bad;
static uint64_t rs;
static inline uint64_t rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static long long pw3[MAXN];
static int col[MAXN][MAXN]; // col[j][a] = syndrome index contribution digits handled via digits array
static uint8_t cd[MAXN][3][MAXN]; // syndrome digits contributed by coordinate j with value a
static void ball(int j0, int left, uint8_t *s){
  long long ix=0; for (int i=0;i<r;i++) ix += s[i]*pw3[i]; bad[ix>>3] |= 1<<(ix&7);
  if (!left) return;
  uint8_t t[MAXN];
  for (int j=j0;j<n;j++) for (int a=1;a<3;a++){ for (int i=0;i<r;i++) t[i]=(s[i]+cd[j][a][i])%3; ball(j+1,left-1,t); }
}
static int isbad(long long x){ return (bad[x>>3]>>(x&7))&1; }
// clique machinery
static int m; static uint64_t *adj; static int W;
static inline int has(int a,int b){ return (adj[(long long)a*W+(b>>6)]>>(b&63))&1; }
static int best=0; static int *bestset, *curset; static long long nodes=0, nodelimit; static int aborted=0;
static void expand(uint64_t *P, int depth){
  if (aborted) return;
  if (++nodes > nodelimit){ aborted=1; return; }
  // greedy colouring of P for the bound
  int cnt=0; for (int w=0;w<W;w++) cnt += __builtin_popcountll(P[w]);
  if (cnt==0){ if (depth>best){ best=depth; memcpy(bestset,curset,sizeof(int)*depth); } return; }
  int *order=malloc(sizeof(int)*cnt), *colr=malloc(sizeof(int)*cnt);
  uint64_t *U=malloc(8*W), *Qc=malloc(8*W); memcpy(U,P,8*W); int c=0, no=0;
  while (1){ int any=0; for (int w=0;w<W;w++) if (U[w]){any=1;break;} if (!any) break; c++;
    memcpy(Qc,U,8*W);
    while (1){ int v=-1; for (int w=0;w<W;w++) if (Qc[w]){ v=w*64+__builtin_ctzll(Qc[w]); break; } if (v<0) break;
      Qc[v>>6] &= ~(1ULL<<(v&63)); U[v>>6] &= ~(1ULL<<(v&63)); order[no]=v; colr[no]=c; no++;
      uint64_t *av=adj+(long long)v*W; for (int w=0;w<W;w++) Qc[w] &= ~av[w]; } }
  uint64_t *NP=malloc(8*W);
  for (int i=no-1;i>=0;i--){ if (depth+colr[i] <= best) break; int v=order[i];
    curset[depth]=v; uint64_t *av=adj+(long long)v*W; for (int w=0;w<W;w++) NP[w]=P[w]&av[w];
    expand(NP, depth+1); P[v>>6] &= ~(1ULL<<(v&63)); if (aborted) break; }
  free(order); free(colr); free(U); free(Qc); free(NP);
}
int main(int argc, char **argv){
  if (argc<6){ fprintf(stderr,"usage: cayclique GENFILE d seed nodelimit outfile\n"); return 2; }
  d=atoi(argv[2]); long long seed=atoll(argv[3]); nodelimit=atoll(argv[4]);
  rs = 0x9E3779B97F4A7C15ULL ^ (uint64_t)seed*0xD1B54A32D192ED03ULL; for (int i=0;i<10;i++) rnd();
  FILE *f=fopen(argv[1],"r"); if(!f){fprintf(stderr,"no genfile\n");return 2;} char buf[256]; k=0; n=0;
  while (fscanf(f,"%255s",buf)==1){ int L=strlen(buf); if (n==0) n=L; if (L!=n){fprintf(stderr,"row length\n");return 2;} for (int j=0;j<n;j++) Gm[k][j]=buf[j]-'0'; k++; }
  fclose(f);
  // row reduce G to systematic form on some pivot set
  int piv[MAXN], ispiv[MAXN]={0}, rk=0;
  for (int c=0;c<n && rk<k;c++){ int p=-1; for (int i=rk;i<k;i++) if (Gm[i][c]){p=i;break;} if (p<0) continue;
    for (int j=0;j<n;j++){ uint8_t t=Gm[rk][j]; Gm[rk][j]=Gm[p][j]; Gm[p][j]=t; }
    int inv = Gm[rk][c]==1?1:2; for (int j=0;j<n;j++) Gm[rk][j]=(Gm[rk][j]*inv)%3;
    for (int i=0;i<k;i++) if (i!=rk && Gm[i][c]){ int fct=Gm[i][c]; for (int j=0;j<n;j++) Gm[i][j]=(Gm[i][j]+3*3-fct*Gm[rk][j])%3; }
    piv[rk]=c; ispiv[c]=1; rk++; }
  if (rk<k){ fprintf(stderr,"generator rows dependent (rank %d)\n",rk); return 2; } 
  r=n-k; int fre[MAXN], nf=0; for (int c=0;c<n;c++) if (!ispiv[c]) fre[nf++]=c;
  // H: row t corresponds to free column fre[t]: H[t][fre[t]]=1, H[t][piv[i]] = -G[i][fre[t]]
  memset(Hm,0,sizeof Hm); for (int t=0;t<r;t++){ Hm[t][fre[t]]=1; for (int i=0;i<k;i++) Hm[t][piv[i]]=(3-Gm[i][fre[t]])%3; }
  pw3[0]=1; for (int i=1;i<MAXN;i++) pw3[i]=pw3[i-1]*3; Q=pw3[r];
  for (int j=0;j<n;j++) for (int a=0;a<3;a++) for (int t=0;t<r;t++) cd[j][a][t]=(Hm[t][j]*a)%3;
  // check min distance of C >= d by brute force over messages (k small enough)
  long long M=pw3[k]; int mind=n;
  for (long long x=1;x<M;x++){ long long y=x; int w=0; uint8_t v[MAXN]={0}; for (int i=0;i<k;i++){ int a=y%3; y/=3; if (a) for (int j=0;j<n;j++) v[j]=(v[j]+a*Gm[i][j])%3; }
    for (int j=0;j<n;j++) w += v[j]!=0; if (w<mind) mind=w; }
  printf("n=%d k=%d d=%d minimum distance of C = %d, quotient 3^%d = %lld\n", n,k,d,mind,r,Q);
  if (mind<d){ printf("result: C has minimum distance below d\n"); return 3; }
  bad=calloc(Q/8+1,1); uint8_t s0[MAXN]={0}; ball(0,d-1,s0);
  int *good=malloc(sizeof(int)*Q); m=0; for (long long x=1;x<Q;x++) if (!isbad(x)) good[m++]=(int)x;
  printf("good cosets: %d\n", m); fflush(stdout);
  if (m>200000){ printf("result: too many good cosets for this tool\n"); return 4; }
  W=(m+63)/64; adj=calloc((long long)m*W,8); long long ne=0;
  uint8_t (*dg)[MAXN]=malloc(sizeof(*dg)*(m>0?m:1)); for (int a=0;a<m;a++){ long long y=good[a]; for (int i=0;i<r;i++){ dg[a][i]=y%3; y/=3; } }
  for (int a=0;a<m;a++) for (int b=a+1;b<m;b++){ long long x=0; for (int i=0;i<r;i++) x += ((dg[a][i]+3-dg[b][i])%3)*pw3[i];
      if (!isbad(x)){ adj[(long long)a*W+(b>>6)] |= 1ULL<<(b&63); adj[(long long)b*W+(a>>6)] |= 1ULL<<(a&63); ne++; } }
  printf("compatibility graph on good cosets: %d vertices, %lld edges, density %.4f\n", m, ne, m>1? 2.0*ne/((double)m*(m-1)) : 0.0); fflush(stdout);
  bestset=malloc(sizeof(int)*(m+1)); curset=malloc(sizeof(int)*(m+1));
  // greedy multi-start for an initial bound
  int *cand=malloc(sizeof(int)*(m+1)), *tmp=malloc(sizeof(int)*(m+1));
  for (int rep=0; rep<200 && m>0; rep++){ int nc=m; for (int i=0;i<m;i++) cand[i]=i; int sz=0;
    while (nc>0){ int v=cand[rnd()%nc]; tmp[sz++]=v; int nn=0; for (int i=0;i<nc;i++) if (cand[i]!=v && has(v,cand[i])) cand[nn++]=cand[i]; nc=nn; }
    if (sz>best){ best=sz; memcpy(bestset,tmp,sizeof(int)*sz); } }
  printf("greedy: %d good cosets (+C itself)\n", best); fflush(stdout);
  if (m>0){ uint64_t *P=calloc(W,8); for (int a=0;a<m;a++) P[a>>6]|=1ULL<<(a&63); expand(P,0); free(P); }
  printf("branch and bound: nodes %lld%s\n", nodes, aborted?" (node limit reached: not proven optimal)":" (optimal)");
  int M2 = best+1; printf("result: cosets=%d words=%lld exact=%d\n", M2, (long long)M2*M, aborted?0:1);
  // write the code: C plus the chosen cosets; coset leader of syndrome s: free coords carry s digits, pivots 0
  FILE *fo=fopen(argv[5],"w"); long long nw=0;
  for (int t=0;t<M2;t++){ uint8_t lead[MAXN]={0}; if (t>0){ long long y=good[bestset[t-1]]; for (int i=0;i<r;i++){ lead[fre[i]]=y%3; y/=3; } }
    // syndrome of lead with H must equal the chosen syndrome: H[t][fre[t]]=1, pivots 0 -> yes
    for (long long x=0;x<M;x++){ long long y=x; uint8_t v[MAXN]; memcpy(v,lead,n); for (int i=0;i<k;i++){ int a=y%3; y/=3; if (a) for (int j=0;j<n;j++) v[j]=(v[j]+a*Gm[i][j])%3; }
      for (int j=0;j<n;j++) fputc('0'+v[j],fo); fputc('\n',fo); nw++; } }
  fclose(fo); printf("wrote %lld words to %s\n", nw, argv[5]);
  return 0;
}
