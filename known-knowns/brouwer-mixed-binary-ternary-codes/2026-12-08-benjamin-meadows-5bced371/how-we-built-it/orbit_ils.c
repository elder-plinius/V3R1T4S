// orbit_ils.c -- tabu search for codes invariant under a prescribed group H, with conflicts kept
// implicitly (no conflict graph).  Candidates are the admissible H-orbits of size <= maxsize; a code is a
// set of candidates with pairwise distance >= d between all their points.
//
// usage: orbit_ils SPECFILE seed iters outfile [target_words] [mode]
//   SPECFILE: alph Q^N[,Q^N]  d D  maxsize M  H g (g lines: p_0..p_{L-1} map_0..map_{L-1})  end
//   image rule y[p_j] = map_j[x_j].  mode: 0 = choose automatically, 1 = ball updates, 2 = pairwise updates.
// For every candidate we keep cnt = number of code points within distance d-1 of its representative,
// idsum = sum of their candidate ids and hsum = sum of a random 64-bit hash of their ids, so a candidate whose
// conflicts all come from one code orbit P is recognised as "1-tight" (idsum = cnt*P, hsum = cnt*h(P)).
// Moves: add a free candidate; else the best non-tabu swap (remove P, add a 1-tight O); else a forced insert.
// Seeds only from the command line; search length is an iteration count.  Prints the best code found.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MAXL 42
static uint64_t rs;
static inline uint64_t rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static int L, d, maxsize = 100, ngen = 0;
static int qs[MAXL]; static long long wt[MAXL]; static long long N;
static int hp[64][MAXL]; static uint8_t hm[64][MAXL][8];
static void die(const char *m){ fprintf(stderr, "error: %s\n", m); exit(2); }
static inline void decode(long long x, uint8_t *v){ for (int j=0;j<L;j++) v[j]=(x/wt[j])%qs[j]; }
static const uint64_t M3 = 0x1249249249249249ULL;
typedef struct { uint64_t w[2]; } PV;
static inline PV pack(const uint8_t *v){ PV p={{0,0}}; for (int j=0;j<L;j++) p.w[j/21] |= (uint64_t)v[j] << (3*(j%21)); return p; }
static inline int pdist(PV a, PV b){ int s=0; for (int k=0;k<2;k++){ uint64_t t=a.w[k]^b.w[k]; t=(t|t>>1|t>>2)&M3; s+=__builtin_popcountll(t); } return s; }
static uint32_t *par;
static inline uint32_t findr(uint32_t x){ while (par[x]!=x){ par[x]=par[par[x]]; x=par[x]; } return x; }

// candidates
static int nc; static uint32_t *crep; static int *csz; static long long *cstart; static uint32_t *cpts; static PV *cpv;
static uint64_t *chash; static int32_t *ccnt; static uint32_t *cidsum; static uint8_t *incode; static long long *tabu;
static uint32_t *candOf; // point -> candidate index if the point is a candidate's representative, else UINT32_MAX
static int mode;
// ball update around point x with sign s for code candidate P
static uint8_t bv[MAXL]; static int curP, curS;
static inline void touch(uint32_t c){ ccnt[c]+=curS; cidsum[c]+=(uint32_t)curS*(uint32_t)curP; chash[c]+=(uint64_t)(int64_t)curS*chash[nc+curP]; }
static void ball_rec(int j0, int left, long long idx){
  uint32_t c = candOf[idx]; if (c!=UINT32_MAX) touch(c);
  if (!left) return;
  for (int j=j0;j<L;j++){ long long base = idx - (long long)bv[j]*wt[j];
    for (int a=0;a<qs[j];a++) if (a!=bv[j]) ball_rec(j+1, left-1, base + (long long)a*wt[j]); }
}
static void apply(int P, int s){ // add (s=+1) or remove (s=-1) candidate P from the code
  curP=P; curS=s;
  for (long long k=cstart[P]; k<cstart[P]+csz[P]; k++){
    uint32_t x=cpts[k];
    if (mode==1){ decode(x,bv); ball_rec(0,d-1,x); }
    else { uint8_t v[MAXL]; decode(x,v); PV px=pack(v); for (int c=0;c<nc;c++) if (pdist(cpv[c],px)<d) touch(c); }
  }
  incode[P] = s>0;
}
static int cmp_u32(const void *a, const void *b){ uint32_t x=*(const uint32_t*)a, y=*(const uint32_t*)b; return x<y?-1:x>y; }
int main(int argc, char **argv){
  if (argc < 5) die("usage: orbit_ils SPECFILE seed iters outfile [target_words] [mode]");
  long long seed=atoll(argv[2]), iters=atoll(argv[3]); const char *out=argv[4];
  long long target = argc>5 ? atoll(argv[5]) : (1LL<<62); mode = argc>6 ? atoi(argv[6]) : 0;
  rs = 0x9E3779B97F4A7C15ULL ^ (uint64_t)seed * 0xD1B54A32D192ED03ULL; for (int i=0;i<10;i++) rnd();
  FILE *f=fopen(argv[1],"r"); if (!f) die("cannot open spec"); char tok[256];
  while (fscanf(f,"%255s",tok)==1){
    if (!strcmp(tok,"alph")){ char a[256]; if (fscanf(f,"%255s",a)!=1) die("alph"); L=0; char *s=a;
      while (*s){ int q=atoi(s); s=strchr(s,'^'); int n=atoi(s+1); for (int i=0;i<n;i++){ if (L>=MAXL) die("too long"); qs[L++]=q; } s=strchr(s,','); if (!s) break; s++; } }
    else if (!strcmp(tok,"d")){ if (fscanf(f,"%d",&d)!=1) die("d"); }
    else if (!strcmp(tok,"maxsize")){ if (fscanf(f,"%d",&maxsize)!=1) die("maxsize"); }
    else if (!strcmp(tok,"maxorbits")){ int t; if (fscanf(f,"%d",&t)!=1) die("maxorbits"); }
    else if (!strcmp(tok,"H")){ if (fscanf(f,"%d",&ngen)!=1 || ngen>64) die("H"); for (int g=0;g<ngen;g++){
        for (int j=0;j<L;j++) if (fscanf(f,"%d",&hp[g][j])!=1) die("H perm");
        for (int j=0;j<L;j++){ char m[16]; if (fscanf(f,"%15s",m)!=1 || (int)strlen(m)!=qs[j]) die("H map"); for (int a=0;a<qs[j];a++) hm[g][j][a]=m[a]-'0'; } } }
    else if (!strcmp(tok,"end")) break; else die("unknown spec token"); }
  fclose(f);
  for (int g=0;g<ngen;g++){ int used[MAXL]={0}; for (int j=0;j<L;j++){ int pj=hp[g][j]; if (pj<0||pj>=L||used[pj]||qs[pj]!=qs[j]) die("H perm invalid"); used[pj]=1;
      int seen[8]={0}; for (int a=0;a<qs[j];a++){ if (hm[g][j][a]>=qs[j]||seen[hm[g][j][a]]) die("H map not a bijection"); seen[hm[g][j][a]]=1; } } }
  N=1; for (int j=L-1;j>=0;j--){ wt[j]=N; N*=qs[j]; if (N > (1LL<<29)) die("space too large"); }
  printf("L=%d N=%lld d=%d maxsize=%d gens=%d seed=%lld iters=%lld\n", L, N, d, maxsize, ngen, seed, iters); fflush(stdout);
  static long long T[64][MAXL][8];
  for (int g=0;g<ngen;g++) for (int j=0;j<L;j++) for (int a=0;a<qs[j];a++) T[g][j][a] = (long long)hm[g][j][a]*wt[hp[g][j]];
  par = malloc(4*N); if (!par) die("memory"); for (long long x=0;x<N;x++) par[x]=(uint32_t)x;
  { uint8_t v[MAXL]; memset(v,0,L);
    for (long long x=0;x<N;x++){
      for (int g=0;g<ngen;g++){ long long y=0; for (int j=0;j<L;j++) y+=T[g][j][v[j]];
        uint32_t a=findr((uint32_t)x), b=findr((uint32_t)y); if (a!=b){ if (a<b) par[b]=a; else par[a]=b; } }
      for (int j=L-1;j>=0;j--){ if (++v[j] < qs[j]) break; v[j]=0; } } }
  // orbit sizes; root = smallest element (union by smaller index) after full compression
  for (long long x=0;x<N;x++) par[x]=findr((uint32_t)x);
  uint32_t *osz = calloc(N,4); if (!osz) die("memory");
  for (long long x=0;x<N;x++) osz[par[x]]++;
  long long norb=0, nsmall=0, psmall=0;
  for (long long x=0;x<N;x++) if (par[x]==x){ norb++; if ((int)osz[x]<=maxsize){ nsmall++; psmall+=osz[x]; } }
  printf("orbits: %lld, of size <= %d: %lld (%lld points)\n", norb, maxsize, nsmall, psmall); fflush(stdout);
  // gather points of small orbits
  long long *start = malloc(8*(nsmall+1)); uint32_t *roots = malloc(4*(nsmall+1)); if (!start||!roots) die("memory");
  { long long k=0, pos=0; for (long long x=0;x<N;x++) if (par[x]==x && (int)osz[x]<=maxsize){ roots[k]=(uint32_t)x; start[k]=pos; pos+=osz[x]; k++; } start[k]=pos; }
  // map root -> small index via osz reuse: store index+1 in osz for roots of small orbits (others 0)
  for (long long x=0;x<N;x++) if (par[x]==x) osz[x] = 0;
  for (long long k=0;k<nsmall;k++) osz[roots[k]] = (uint32_t)(k+1);
  uint32_t *pts = malloc(4*(psmall+1)); long long *fill = calloc(nsmall+1,8); if (!pts||!fill) die("memory");
  for (long long x=0;x<N;x++){ uint32_t k=osz[par[x]]; if (k){ k--; pts[start[k]+fill[k]++] = (uint32_t)x; } }
  free(fill); free(par); free(osz);
  // admissibility: representative (smallest point) against all other points of its orbit
  uint8_t *adm = calloc(nsmall+1,1); long long nadm=0, padm=0;
  for (long long k=0;k<nsmall;k++){ uint8_t v[MAXL]; decode(pts[start[k]],v); PV r=pack(v); int ok=1;
    for (long long t=start[k]+1;t<start[k+1] && ok;t++){ decode(pts[t],v); if (pdist(r,pack(v))<d) ok=0; }
    adm[k]=ok; if (ok){ nadm++; padm+=start[k+1]-start[k]; } }
  printf("admissible orbits: %lld (%lld points)\n", nadm, padm); fflush(stdout);
  if (nadm==0){ FILE *o=fopen(out,"w"); if(o) fclose(o); printf("done: best=0 words=0\n"); return 0; }
  if (nadm > 40000000) die("too many candidates");
  nc=(int)nadm; crep=malloc(4*nc); csz=malloc(4*nc); cstart=malloc(8*(nc+1)); cpv=malloc(sizeof(PV)*nc);
  chash=malloc(8*(2*(long long)nc)); ccnt=calloc(nc,4); cidsum=calloc(nc,4); incode=calloc(nc,1); tabu=calloc(nc,8);
  if (!crep||!csz||!cstart||!cpv||!chash||!ccnt||!cidsum||!incode||!tabu) die("memory");
  { long long pos=0; int c=0; for (long long k=0;k<nsmall;k++) if (adm[k]){ long long s=start[k+1]-start[k];
      memmove(pts+pos, pts+start[k], 4*s); cstart[c]=pos; csz[c]=(int)s; crep[c]=pts[pos]; pos+=s; c++; } cstart[nc]=pos; }
  free(start); free(roots); free(adm); cpts=pts;
  for (int c=0;c<nc;c++){ uint8_t v[MAXL]; decode(crep[c],v); cpv[c]=pack(v); chash[c]=0; chash[nc+c]=rnd()|1; }
  // ball size
  long long ball=0; { // coefficient sum of prod_j (1+(q_j-1)t) up to t^(d-1)
    long long poly[MAXL+1]={0}; poly[0]=1; for (int j=0;j<L;j++){ for (int i=L;i>=1;i--) poly[i]+=poly[i-1]*(qs[j]-1); }
    for (int i=0;i<d;i++) ball+=poly[i]; }
  if (mode==0) mode = (8LL*ball <= nc) ? 1 : 2;
  if (mode==1){ candOf = malloc(4*N); if (!candOf) die("memory"); memset(candOf,0xff,4*N); for (int c=0;c<nc;c++) candOf[crep[c]]=(uint32_t)c; }
  printf("candidates=%d ball(d-1)=%lld mode=%s\n", nc, ball, mode==1?"ball":"pairwise"); fflush(stdout);
  long long cur=0, best=0, bestit=0; int *bestset=malloc(4*nc); int nbest=0; int *buf=malloc(4*nc); int *conf=malloc(4*nc);
  int alg = getenv("ILS_ALG") ? atoi(getenv("ILS_ALG")) : 1;
  printf("algorithm=%s\n", alg==1 ? "tabu" : alg==3 ? "tabu+drop" : "ils(1,2)-swaps"); fflush(stdout);
  if (alg==1 || alg==3){
  long long tmin = 7, tmax = 7 + (nc>1000?20:5);
  long long stall = getenv("ILS_STALL") ? atoll(getenv("ILS_STALL")) : 25000, runbest=0, lastimp=0, nrestart=0;
  // optional start code (ILS_INIT=file of words): every candidate orbit that holds one of its words and fits is put in;
  // restarts then go back to this start code instead of the empty code.
  int *initset=NULL, ninit=0;
  if (getenv("ILS_INIT")){
    FILE *fi=fopen(getenv("ILS_INIT"),"r"); if (!fi) die("cannot open ILS_INIT");
    uint32_t *pc=malloc(4*(size_t)N); if (!pc) die("memory"); memset(pc,0xff,4*(size_t)N);
    for (int c=0;c<nc;c++) for (long long k=cstart[c];k<cstart[c]+csz[c];k++) pc[cpts[k]]=(uint32_t)c;
    initset=malloc(4*nc); char line[256]; int nw=0, nmiss=0;
    while (fgets(line,sizeof line,fi)){ int len=0; while (line[len] && line[len]!='\n' && line[len]!='\r') len++; if (len==0) continue;
      if (len!=L) die("ILS_INIT word length"); long long x=0; for (int j=0;j<L;j++) x+=(long long)(line[j]-'0')*wt[j]; nw++;
      uint32_t c=pc[x]; if (c==UINT32_MAX){ nmiss++; continue; }
      if (!incode[c] && ccnt[c]==0){ apply((int)c,+1); cur+=csz[c]; initset[ninit++]=(int)c; } }
    fclose(fi); free(pc);
    printf("init: %d words read, %d not in a candidate orbit, start code %lld words in %d orbits\n", nw, nmiss, cur, ninit); fflush(stdout);
    best=runbest=cur; nbest=0; for (int c=0;c<nc;c++) if (incode[c]) bestset[nbest++]=c; }
  for (long long it=1; it<=iters; it++){
    if (it-lastimp > stall){ // restart from the start code (empty unless ILS_INIT; global best is kept)
      for (int c=0;c<nc;c++) if (incode[c]) apply(c,-1);
      memset(tabu,0,8*(size_t)nc); cur=0; runbest=0; lastimp=it; nrestart++;
      for (int i=0;i<ninit;i++) if (ccnt[initset[i]]==0){ apply(initset[i],+1); cur+=csz[initset[i]]; } }
    // 1) free candidates of maximum weight
    int nb=0, bw=-1;
    for (int c=0;c<nc;c++) if (!incode[c] && ccnt[c]==0 && tabu[c]<it){ if (csz[c]>bw){ bw=csz[c]; nb=0; } if (csz[c]==bw) buf[nb++]=c; }
    if (nb){ int c=buf[rnd()%nb]; apply(c,+1); cur+=csz[c]; }
    else {
      // 2) best swap with a 1-tight candidate (aspiration: tabu allowed if it gives a new best)
      long long bd=-(1LL<<40); nb=0;
      for (int c=0;c<nc;c++){ if (incode[c] || ccnt[c]<=0) continue;
        uint32_t cn=(uint32_t)ccnt[c]; if (cidsum[c]%cn) continue; uint32_t P=cidsum[c]/cn; if ((int)P>=nc || !incode[P]) continue;
        if (chash[c] != (uint64_t)cn*chash[nc+P]) continue;
        long long dl = (long long)csz[c]-csz[P];
        if (tabu[c]>=it && cur+dl<=best) continue;
        if (dl>bd){ bd=dl; nb=0; } if (dl==bd) buf[nb++]=c; }
      if (nb){ int c=buf[rnd()%nb]; uint32_t P=cidsum[c]/(uint32_t)ccnt[c];
        apply((int)P,-1); tabu[P]=it+tmin+(long long)(rnd()%(tmax-tmin+1)); apply(c,+1); cur+=csz[c]-csz[P]; }
      else if (alg==3 && cur>0) {
        // 3') drop move (multi-neighbourhood tabu): remove a random code orbit, tabu it
        int nco=0; for (int c=0;c<nc;c++) if (incode[c]) buf[nco++]=c;
        int P=buf[rnd()%nco]; apply(P,-1); cur-=csz[P]; tabu[P]=it+tmin+(long long)(rnd()%(tmax-tmin+1));
      }
      else {
        // 3) forced insert of a random non-tabu candidate with few conflicts
        int c=-1; for (int tries=0;tries<64;tries++){ int t=(int)(rnd()%nc); if (!incode[t] && tabu[t]<it){ if (c<0 || ccnt[t]<ccnt[c]) c=t; } }
        if (c<0) continue;
        // conflicting code candidates of c: check rep of c against points of code candidates
        int ncf=0; for (int P=0;P<nc;P++) if (incode[P]){ for (long long k=cstart[P];k<cstart[P]+csz[P];k++){ uint8_t v[MAXL]; decode(cpts[k],v); if (pdist(cpv[c],pack(v))<d){ conf[ncf++]=P; break; } } }
        for (int i=0;i<ncf;i++){ apply(conf[i],-1); cur-=csz[conf[i]]; tabu[conf[i]]=it+tmin+(long long)(rnd()%(tmax-tmin+1)); }
        apply(c,+1); cur+=csz[c];
      }
    }
    if (cur>runbest){ runbest=cur; lastimp=it; }
    if (cur>best){ best=cur; bestit=it; nbest=0; for (int c=0;c<nc;c++) if (incode[c]) bestset[nbest++]=c;
      if (best>=target) { printf("target reached at it=%lld\n", it); break; } }
    if (it % 20000 == 0){ printf("it=%lld cur=%lld best=%lld (at %lld) restarts=%lld\n", it, cur, best, bestit, nrestart); fflush(stdout); }
  }
  } else {
    // ILS with (1,k)-swaps (Andrade-Resende-Werneck style, weighted by orbit size)
    int *head=malloc(4*nc), *nxt=malloc(4*nc), *ord=malloc(4*nc), *tl=malloc(4*nc), *pick=malloc(4*nc);
    uint8_t *lock=calloc(nc,1);
    long long lastimp=0, nrestore=0;
    for (long long it=1; it<=iters; it++){
      // local search to a local optimum
      for (;;){
        // free adds, heaviest first
        for (;;){ int nb=0, bw=-1;
          for (int c=0;c<nc;c++) if (!incode[c] && ccnt[c]==0 && tabu[c]<it){ if (csz[c]>bw){ bw=csz[c]; nb=0; } if (csz[c]==bw) buf[nb++]=c; }
          if (!nb) break; int c=buf[rnd()%nb]; apply(c,+1); cur+=csz[c]; }
        // bucket 1-tight candidates by their unique conflicting code orbit
        int ncode=0; for (int c=0;c<nc;c++){ head[c]=-1; if (incode[c]) ord[ncode++]=c; }
        for (int c=0;c<nc;c++){ if (incode[c] || ccnt[c]<=0 || tabu[c]>=it) continue;
          uint32_t cn=(uint32_t)ccnt[c]; if (cidsum[c]%cn) continue; uint32_t P=cidsum[c]/cn; if ((int)P>=nc || !incode[P]) continue;
          if (chash[c] != (uint64_t)cn*chash[nc+P]) continue; nxt[c]=head[P]; head[P]=c; }
        for (int i=ncode-1;i>0;i--){ int j=(int)(rnd()%(i+1)); int t=ord[i]; ord[i]=ord[j]; ord[j]=t; }
        int improved=0;
        for (int i=0;i<ncode && !improved;i++){ int P=ord[i]; if (lock[P] || head[P]<0) continue;
          int nt=0; for (int c=head[P]; c>=0; c=nxt[c]) tl[nt++]=c;
          for (int a2=nt-1;a2>0;a2--){ int j=(int)(rnd()%(a2+1)); int t=tl[a2]; tl[a2]=tl[j]; tl[j]=t; }
          // heaviest first (stable on the shuffled order)
          for (int a2=1;a2<nt;a2++){ int t=tl[a2], b2=a2-1; while (b2>=0 && csz[tl[b2]]<csz[t]){ tl[b2+1]=tl[b2]; b2--; } tl[b2+1]=t; }
          long long w=0; int np=0;
          for (int a2=0;a2<nt;a2++){ int c=tl[a2]; int ok=1;
            for (int u=0;u<np && ok;u++){ int o=pick[u];
              for (long long k=cstart[o];k<cstart[o]+csz[o];k++){ uint8_t v[MAXL]; decode(cpts[k],v); if (pdist(cpv[c],pack(v))<d){ ok=0; break; } } }
            if (ok){ pick[np++]=c; w+=csz[c]; } }
          if (w > csz[P] || (w == csz[P] && np>1 && (rnd()&3)==0)){
            apply(P,-1); cur-=csz[P]; tabu[P]=it+1; for (int u=0;u<np;u++){ apply(pick[u],+1); cur+=csz[pick[u]]; }
            if (w > csz[P]) improved=1; else improved=2; }
        }
        if (improved!=1) break;
      }
      if (cur>best){ best=cur; bestit=it; lastimp=it; nbest=0; for (int c=0;c<nc;c++) if (incode[c]) bestset[nbest++]=c;
        if (best>=target){ printf("target reached at it=%lld\n", it); break; } }
      // restore the best solution when the walk has drifted for a long time
      if (it-lastimp > 400 && cur < best){ for (int c=0;c<nc;c++) if (incode[c]){ apply(c,-1); } cur=0;
        for (int i=0;i<nbest;i++){ apply(bestset[i],+1); cur+=csz[bestset[i]]; } lastimp=it; nrestore++; }
      // perturbation: force in k random candidates (k=1 mostly), remove their conflicts
      memset(lock,0,nc);
      int k=1; while (k<4 && (rnd()%(2*(nbest+1)))==0) k++;
      for (int r=0;r<k;r++){
        int c=-1; for (int tries=0;tries<64;tries++){ int t=(int)(rnd()%nc); if (!incode[t] && tabu[t]<it){ if (c<0 || ccnt[t]<ccnt[c]) c=t; } }
        if (c<0) break;
        int ncf=0; for (int P=0;P<nc;P++) if (incode[P]){ for (long long kk=cstart[P];kk<cstart[P]+csz[P];kk++){ uint8_t v[MAXL]; decode(cpts[kk],v); if (pdist(cpv[c],pack(v))<d){ conf[ncf++]=P; break; } } }
        for (int i=0;i<ncf;i++){ apply(conf[i],-1); cur-=csz[conf[i]]; tabu[conf[i]]=it+1+(long long)(rnd()%3); }
        apply(c,+1); cur+=csz[c]; lock[c]=1;
      }
      if (it % 2000 == 0){ printf("it=%lld cur=%lld best=%lld (at %lld) restores=%lld\n", it, cur, best, bestit, nrestore); fflush(stdout); }
    }
  }
  // write best code (sorted point indices, decoded)
  long long nw=0; for (int i=0;i<nbest;i++) nw+=csz[bestset[i]];
  uint32_t *w=malloc(4*(nw+1)); long long k=0; for (int i=0;i<nbest;i++) for (long long t=cstart[bestset[i]]; t<cstart[bestset[i]]+csz[bestset[i]]; t++) w[k++]=cpts[t];
  qsort(w,nw,4,cmp_u32);
  FILE *o=fopen(out,"w"); if (!o) die("cannot write output");
  for (long long i=0;i<nw;i++){ uint8_t v[MAXL]; decode(w[i],v); for (int j=0;j<L;j++) fputc('0'+v[j],o); fputc('\n',o); }
  fclose(o);
  printf("done: best=%lld words=%lld\n", best, nw);
  return 0;
}
