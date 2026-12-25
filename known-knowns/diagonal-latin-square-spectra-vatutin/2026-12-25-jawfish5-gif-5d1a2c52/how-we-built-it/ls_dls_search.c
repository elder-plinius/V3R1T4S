
// DLS local search: minimize intercalates (mode 0) ; also supports counting.
// usage: ls_dls_search n seed seconds mode infile outfile
// input: n lines of n ints (0-based or 1-based auto)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
#include <math.h>

#define MAXN 32
static int n;
static int L[MAXN][MAXN];
static int pos[MAXN][MAXN]; // pos[r][s] = column of symbol s in row r
static int cpos[MAXN][MAXN]; // cpos[c][s] = row of symbol s in column c

static uint64_t rngs;
static inline uint64_t rnd(void){ uint64_t x=rngs; x^=x<<13; x^=x>>7; x^=x<<17; return rngs=x; }
static inline int rndn(int m){ return (int)(rnd()%(uint64_t)m); }
static inline double rndd(void){ return (rnd()>>11)*(1.0/9007199254740992.0); }

static void rebuild(void){
  for(int r=0;r<n;r++) for(int c=0;c<n;c++){ pos[r][L[r][c]]=c; cpos[c][L[r][c]]=r; }
}
static int is_dls(void){
  unsigned seen;
  for(int r=0;r<n;r++){ seen=0; for(int c=0;c<n;c++){ int s=L[r][c]; if(s<0||s>=n||(seen>>s&1)) return 0; seen|=1u<<s; } }
  for(int c=0;c<n;c++){ seen=0; for(int r=0;r<n;r++){ int s=L[r][c]; if(seen>>s&1) return 0; seen|=1u<<s; } }
  seen=0; for(int i=0;i<n;i++){ int s=L[i][i]; if(seen>>s&1) return 0; seen|=1u<<s; }
  seen=0; for(int i=0;i<n;i++){ int s=L[i][n-1-i]; if(seen>>s&1) return 0; seen|=1u<<s; }
  return 1;
}
static int intercalates(void){
  int cnt=0;
  for(int r1=0;r1<n;r1++) for(int r2=r1+1;r2<n;r2++) for(int c=0;c<n;c++){
    int c2=pos[r2][L[r1][c]];
    if(c2>c && L[r2][c]==L[r1][c2]) cnt++;
  }
  return cnt;
}

// ---- moves. Each returns number of changed cells; stores undo info.
typedef struct { int r,c,old; } Cell;
static Cell undo[MAXN*MAXN]; static int nundo;
static void setcell(int r,int c,int s){ undo[nundo++]=(Cell){r,c,L[r][c]}; L[r][c]=s; }
static void rollback(void){ for(int i=nundo-1;i>=0;i--) L[undo[i].r][undo[i].c]=undo[i].old; nundo=0; }

// row cycle switch between rows a,b starting at column c0. swap entries of the two rows along the cycle.
static int row_cycle(int a,int b,int c0){
  int cols[MAXN], k=0, c=c0;
  do { cols[k++]=c; int s=L[b][c]; c=pos[a][s]; } while(c!=c0 && k<n);
  if(k>=n) return 0; // full cycle = swap whole rows; skip (usually breaks diagonals, and is big)
  for(int i=0;i<k;i++){ int cc=cols[i]; int x=L[a][cc], y=L[b][cc]; setcell(a,cc,y); setcell(b,cc,x);} 
  return k;
}
static int col_cycle(int a,int b,int r0){
  int rows[MAXN], k=0, r=r0;
  do { rows[k++]=r; int s=L[r][b]; r=cpos[a][s]; } while(r!=r0 && k<n);
  if(k>=n) return 0;
  for(int i=0;i<k;i++){ int rr=rows[i]; int x=L[rr][a], y=L[rr][b]; setcell(rr,a,y); setcell(rr,b,x);} 
  return k;
}
// symbol cycle: swap symbols x and y along a cycle of the permutation linking them.
// cells with symbol x or y: in each row exactly one x and one y. Start at row r0, column of x -> column of y in same row -> row where that column has... 
// Standard: consider rows. Let colx[r] = column of x in row r, coly[r].
// Build chain: row r -> column coly[r] -> row r' which has x in that column -> ...
static int sym_cycle(int x,int y,int r0){
  int rows[MAXN], k=0, r=r0;
  do { rows[k++]=r; int c=pos[r][y]; r=cpos[c][x]; } while(r!=r0 && k<n);
  if(k>=n) return 0;
  for(int i=0;i<k;i++){ int rr=rows[i]; int cx=pos[rr][x], cy=pos[rr][y]; setcell(rr,cx,y); setcell(rr,cy,x);} 
  return k;
}

static void save(const char* path){
  FILE* f=fopen(path,"w");
  for(int r=0;r<n;r++){ for(int c=0;c<n;c++) fprintf(f,"%d%c",L[r][c],c==n-1?'\n':' '); }
  fclose(f);
}

int main(int argc,char**argv){
  if(argc<6){ fprintf(stderr,"usage: %s n seed seconds mode infile [outfile]\n",argv[0]); return 1; }
  n=atoi(argv[1]); uint64_t seed=strtoull(argv[2],0,10); double secs=atof(argv[3]); int mode=atoi(argv[4]);
  rngs=seed*0x9E3779B97F4A7C15ULL+88172645463325252ULL; for(int i=0;i<10;i++) rnd();
  FILE* f=fopen(argv[5],"r"); if(!f){perror("in");return 1;}
  int mn=999;
  for(int r=0;r<n;r++) for(int c=0;c<n;c++){ if(fscanf(f,"%d",&L[r][c])!=1){fprintf(stderr,"bad input\n");return 1;} if(L[r][c]<mn) mn=L[r][c]; }
  fclose(f);
  if(mn==1){ for(int r=0;r<n;r++) for(int c=0;c<n;c++) L[r][c]--; }
  rebuild();
  if(!is_dls()){ fprintf(stderr,"input not DLS\n"); return 2; }
  int cur = intercalates();
  int best = cur;
  int startbest = cur;
  int BL[MAXN][MAXN]; memcpy(BL,L,sizeof L);
  const char* out = argc>6? argv[6] : "best.txt";
  struct timespec t0; clock_gettime(CLOCK_MONOTONIC,&t0);
  long long iters=0, acc=0;
  double T0=2.0, T1=0.05;
  int since_improve=0;
  while(1){
    iters++;
    if((iters&1023)==0){
      struct timespec t1; clock_gettime(CLOCK_MONOTONIC,&t1);
      double el=(t1.tv_sec-t0.tv_sec)+(t1.tv_nsec-t0.tv_nsec)*1e-9;
      if(el>secs) break;
    }
    nundo=0;
    int typ=rndn(3);
    int a=rndn(n), b=rndn(n); while(b==a) b=rndn(n);
    int k=0;
    if(typ==0) k=row_cycle(a,b,rndn(n));
    else if(typ==1) k=col_cycle(a,b,rndn(n));
    else k=sym_cycle(a,b,rndn(n));
    if(!k){ rollback(); continue; }
    rebuild();
    if(!is_dls()){ rollback(); rebuild(); continue; }
    int nv=intercalates();
    int delta=nv-cur;
    double frac=(double)(iters%20000)/20000.0;
    double T=T0*pow(T1/T0,frac);
    int accept = delta<=0 || rndd()<exp(-delta/T);
    if(accept){ cur=nv; acc++; nundo=0; }
    else { rollback(); rebuild(); }
    if(cur<best){ best=cur; memcpy(BL,L,sizeof L); since_improve=0;
      // save immediately
      int tmp[MAXN][MAXN]; memcpy(tmp,L,sizeof L); memcpy(L,BL,sizeof L); save(out); memcpy(L,tmp,sizeof L);
      fprintf(stderr,"n=%d seed=%llu new best %d at iter %lld\n",n,(unsigned long long)seed,best,iters);
      if(best==0) break;
    } else since_improve++;
    // restart from best with kicks if stuck
    if(since_improve>60000){
      memcpy(L,BL,sizeof L); rebuild(); cur=best; since_improve=0;
      int kicks=2+rndn(6);
      for(int q=0;q<kicks;q++){
        nundo=0; int t2=rndn(3); int a2=rndn(n), b2=rndn(n); while(b2==a2) b2=rndn(n);
        int kk = t2==0? row_cycle(a2,b2,rndn(n)) : t2==1? col_cycle(a2,b2,rndn(n)) : sym_cycle(a2,b2,rndn(n));
        if(!kk){ rollback(); continue; }
        rebuild();
        if(!is_dls()){ rollback(); rebuild(); continue; }
        nundo=0;
      }
      cur=intercalates();
    }
  }
  memcpy(L,BL,sizeof L); rebuild(); save(out);
  printf("RESULT n=%d seed=%llu start=%d best=%d iters=%lld acc=%lld valid=%d recount=%d\n",n,(unsigned long long)seed,startbest,best,iters,acc,is_dls(),intercalates());
  return 0;
}
