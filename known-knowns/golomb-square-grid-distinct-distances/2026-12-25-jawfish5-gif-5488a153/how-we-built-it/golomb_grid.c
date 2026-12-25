
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <pthread.h>
#include <time.h>
#include <math.h>
#include <stdatomic.h>

#define MAXN 40
#define MAXK 64
#define MAXD (2*MAXK*MAXK)

static int N, K, MAXT;
static double TLIM;
static int seedpts[MAXN][2]; static int haveseed=0;
static atomic_int gbest;
static atomic_int gfound;
static pthread_mutex_t outmx = PTHREAD_MUTEX_INITIALIZER;
static int winpts[MAXN][2];
static int bestpts[MAXN][2];
static int havebest=0;
static int winN, winK;
static double t0;
static double now(void){ struct timespec ts; clock_gettime(CLOCK_MONOTONIC,&ts); return ts.tv_sec + ts.tv_nsec*1e-9; }

typedef struct { uint64_t s; } rng_t;
static inline uint64_t rnd(rng_t*r){ uint64_t x=r->s; x^=x<<13; x^=x>>7; x^=x<<17; return r->s=x; }
static inline int ri(rng_t*r,int m){ return (int)(rnd(r)%(uint64_t)m); }
static inline double rd(rng_t*r){ return (rnd(r)>>11)*(1.0/9007199254740992.0); }

typedef struct {
  int px[MAXN], py[MAXN];
  unsigned char occ[MAXK][MAXK];
  int cnt[MAXD];
  long long E;
} st_t;

static inline int d2(int x1,int y1,int x2,int y2){ int a=x1-x2,b=y1-y2; return a*a+b*b; }

static long long recompute(st_t*s){
  memset(s->cnt,0,sizeof(int)*(2*(K-1)*(K-1)+1));
  memset(s->occ,0,sizeof(s->occ));
  for(int i=0;i<N;i++) s->occ[s->px[i]][s->py[i]]=1;
  long long E=0;
  for(int i=0;i<N;i++) for(int j=i+1;j<N;j++){ int d=d2(s->px[i],s->py[i],s->px[j],s->py[j]); if(s->cnt[d]>=1) E+=s->cnt[d]; s->cnt[d]++; }
  s->E=E; return E;
}

/* delta of moving point i to (nx,ny); does not modify */
static long long delta_move(st_t*s,int i,int nx,int ny){
  int ox=s->px[i], oy=s->py[i];
  long long dE=0;
  /* remove old distances: for each old d, E contribution decreases by cnt-1 */
  /* but new distances may overlap old ones; handle with temp marks */
  static _Thread_local int tmpd_old[MAXN], tmpd_new[MAXN];
  int m=0;
  for(int j=0;j<N;j++) if(j!=i){ tmpd_old[m]=d2(ox,oy,s->px[j],s->py[j]); tmpd_new[m]=d2(nx,ny,s->px[j],s->py[j]); m++; }
  /* apply removal */
  for(int a=0;a<m;a++){ int d=tmpd_old[a]; dE -= (s->cnt[d]-1); s->cnt[d]--; }
  for(int a=0;a<m;a++){ int d=tmpd_new[a]; dE += s->cnt[d]; s->cnt[d]++; }
  /* revert */
  for(int a=0;a<m;a++){ s->cnt[tmpd_new[a]]--; }
  for(int a=0;a<m;a++){ s->cnt[tmpd_old[a]]++; }
  return dE;
}
static void apply_move(st_t*s,int i,int nx,int ny){
  int ox=s->px[i], oy=s->py[i];
  for(int j=0;j<N;j++) if(j!=i){ s->cnt[d2(ox,oy,s->px[j],s->py[j])]--; }
  for(int j=0;j<N;j++) if(j!=i){ s->cnt[d2(nx,ny,s->px[j],s->py[j])]++; }
  s->occ[ox][oy]=0; s->occ[nx][ny]=1;
  s->px[i]=nx; s->py[i]=ny;
}

/* remove point i from set (mark absent by occ and distances); caller keeps coords */
static void remove_pt(st_t*s,int i){
  for(int j=0;j<N;j++) if(j!=i && s->occ[s->px[j]][s->py[j]]) {
    /* only subtract distances to points currently present */
  }
}
/* We'll implement removal by a present[] flag */
typedef struct { st_t b; unsigned char present[MAXN]; } work_t;

static void w_recompute(work_t*w){
  st_t*s=&w->b;
  memset(s->cnt,0,sizeof(int)*(2*(K-1)*(K-1)+1));
  memset(s->occ,0,sizeof(s->occ));
  long long E=0;
  for(int i=0;i<N;i++) if(w->present[i]) s->occ[s->px[i]][s->py[i]]=1;
  for(int i=0;i<N;i++) if(w->present[i]) for(int j=i+1;j<N;j++) if(w->present[j]){ int d=d2(s->px[i],s->py[i],s->px[j],s->py[j]); E+=s->cnt[d]; s->cnt[d]++; }
  s->E=E;
}
static void w_remove(work_t*w,int i){
  st_t*s=&w->b;
  for(int j=0;j<N;j++) if(j!=i && w->present[j]){ int d=d2(s->px[i],s->py[i],s->px[j],s->py[j]); s->E-=s->cnt[d]-1; s->cnt[d]--; }
  w->present[i]=0; s->occ[s->px[i]][s->py[i]]=0;
}
static long long w_cost_place(work_t*w,int x,int y){
  st_t*s=&w->b; long long c=0;
  for(int j=0;j<N;j++) if(w->present[j]) c+=s->cnt[d2(x,y,s->px[j],s->py[j])];
  return c;
}
static void w_place(work_t*w,int i,int x,int y){
  st_t*s=&w->b;
  long long c=0;
  for(int j=0;j<N;j++) if(w->present[j]){ int d=d2(x,y,s->px[j],s->py[j]); c+=s->cnt[d]; s->cnt[d]++; }
  s->E+=c; w->present[i]=1; s->px[i]=x; s->py[i]=y; s->occ[x][y]=1;
}

static int conflict_point(st_t*s, rng_t*r){
  int cand[MAXN], c=0;
  for(int i=0;i<N;i++){
    int bad=0;
    for(int j=0;j<N;j++) if(j!=i){ if(s->cnt[d2(s->px[i],s->py[i],s->px[j],s->py[j])]>1){bad=1;break;} }
    if(bad) cand[c++]=i;
  }
  if(!c) return ri(r,N);
  return cand[ri(r,c)];
}

static void record_best(st_t*s, long long E, int tid){
  int e=(int)E;
  int cur=atomic_load(&gbest);
  while(e<cur && !atomic_compare_exchange_weak(&gbest,&cur,e)){}
  pthread_mutex_lock(&outmx);
  if(e<=atomic_load(&gbest)){ havebest=1; for(int i=0;i<N;i++){ bestpts[i][0]=s->px[i]; bestpts[i][1]=s->py[i]; } }
  pthread_mutex_unlock(&outmx);
  if(E==0 && !atomic_exchange(&gfound,1)){
    pthread_mutex_lock(&outmx);
    winN=N; winK=K;
    for(int i=0;i<N;i++){ winpts[i][0]=s->px[i]; winpts[i][1]=s->py[i]; }
    pthread_mutex_unlock(&outmx);
  }
}

/* exact 1-point repair: try moving each present point to every empty cell */
static int repair1(st_t*s){
  for(int i=0;i<N;i++){
    for(int x=0;x<K;x++) for(int y=0;y<K;y++){
      if(s->occ[x][y]) continue;
      long long dE=delta_move(s,i,x,y);
      if(s->E+dE==0){ apply_move(s,i,x,y); s->E+=dE; return 1; }
    }
  }
  return 0;
}

/* exact 2-point repair over pairs of points, at least one conflicting. returns 1 if E=0 */
static int repair2(st_t*s, rng_t*r){
  work_t w;
  for(int a=0;a<N;a++) for(int b=a+1;b<N;b++){
    /* skip if neither involved in conflict */
    int inv=0;
    for(int j=0;j<N && !inv;j++) if(j!=a && s->cnt[d2(s->px[a],s->py[a],s->px[j],s->py[j])]>1) inv=1;
    for(int j=0;j<N && !inv;j++) if(j!=b && s->cnt[d2(s->px[b],s->py[b],s->px[j],s->py[j])]>1) inv=1;
    if(!inv) continue;
    memcpy(&w.b,s,sizeof(st_t));
    memset(w.present,1,N);
    w_remove(&w,a); w_remove(&w,b);
    long long base=w.b.E;
    /* candidate cells for a: those with placement cost small */
    static _Thread_local int cx[MAXK*MAXK], cy[MAXK*MAXK]; static _Thread_local long long cc[MAXK*MAXK];
    int nc=0;
    for(int x=0;x<K;x++) for(int y=0;y<K;y++) if(!w.b.occ[x][y]){ cx[nc]=x; cy[nc]=y; cc[nc]=w_cost_place(&w,x,y); nc++; }
    for(int p=0;p<nc;p++){
      if(base+cc[p] > s->E + 2) continue; /* prune: second point adds >=0; allow some slack? cost only grows. keep if base+cc[p] <=? we need final 0, second adds >=0 so base+cc[p] must be 0 */
      if(base+cc[p] != 0) continue;
      w_place(&w,a,cx[p],cy[p]);
      for(int q=0;q<nc;q++){
        if(q==p) continue;
        int x=cx[q], y=cy[q];
        if(w.b.occ[x][y]) continue;
        if(w.b.E + w_cost_place(&w,x,y)==0){
          w_place(&w,b,x,y);
          memcpy(s,&w.b,sizeof(st_t));
          return 1;
        }
      }
      /* undo placement of a */
      w_remove(&w,a);
    }
    if(atomic_load(&gfound)) return 0;
  }
  return 0;
}

/* ruin and recreate: remove r points (prefer conflicting), reinsert greedily best cell with random tie */
static void ruin(st_t*s, rng_t*r, int nr){
  work_t w; memcpy(&w.b,s,sizeof(st_t)); memset(w.present,1,N);
  int removed[4];
  for(int t=0;t<nr;t++){
    int i;
    if(t==0 || rd(r)<0.7) i=conflict_point(s,r); else i=ri(r,N);
    int tries=0;
    while(!w.present[i] && tries++<50) i=ri(r,N);
    if(!w.present[i]){ for(i=0;i<N && !w.present[i];i++); }
    removed[t]=i; w_remove(&w,i);
  }
  for(int t=nr-1;t>=0;t--){
    int i=removed[t];
    long long best=1LL<<60; int bx=-1,by=-1; int ties=0;
    for(int x=0;x<K;x++) for(int y=0;y<K;y++) if(!w.b.occ[x][y]){
      long long c=w_cost_place(&w,x,y);
      if(c<best){ best=c; bx=x; by=y; ties=1; }
      else if(c==best){ ties++; if(ri(r,ties)==0){ bx=x; by=y; } }
    }
    w_place(&w,i,bx,by);
  }
  memcpy(s,&w.b,sizeof(st_t));
}

static void random_init(st_t*s, rng_t*r){
  memset(s->occ,0,sizeof(s->occ));
  for(int i=0;i<N;i++){
    int x,y; do { x=ri(r,K); y=ri(r,K);} while(s->occ[x][y]);
    s->occ[x][y]=1; s->px[i]=x; s->py[i]=y;
  }
  recompute(s);
}


static int repair3(st_t*s){
  work_t w;
  static _Thread_local int cx[MAXK*MAXK], cy[MAXK*MAXK];
  for(int a=0;a<N;a++) for(int b=a+1;b<N;b++) for(int c=b+1;c<N;c++){
    memcpy(&w.b,s,sizeof(st_t));
    memset(w.present,1,N);
    w_remove(&w,a); w_remove(&w,b); w_remove(&w,c);
    if(w.b.E!=0) continue;
    int nc=0;
    for(int x=0;x<K;x++) for(int y=0;y<K;y++) if(!w.b.occ[x][y]){
      if(w_cost_place(&w,x,y)==0){ cx[nc]=x; cy[nc]=y; nc++; }
    }
    for(int p=0;p<nc;p++){
      w_place(&w,a,cx[p],cy[p]);
      if(w.b.E==0){
        for(int q=0;q<nc;q++){
          if(q==p) continue;
          if(w.b.occ[cx[q]][cy[q]]) continue;
          if(w_cost_place(&w,cx[q],cy[q])!=0) continue;
          w_place(&w,b,cx[q],cy[q]);
          if(w.b.E==0){
            for(int t=0;t<nc;t++){
              if(t==p||t==q) continue;
              if(w.b.occ[cx[t]][cy[t]]) continue;
              if(w_cost_place(&w,cx[t],cy[t])==0){
                w_place(&w,c,cx[t],cy[t]);
                memcpy(s,&w.b,sizeof(st_t));
                return 1;
              }
            }
          }
          w_remove(&w,b);
        }
      }
      w_remove(&w,a);
    }
  }
  return 0;
}

static void* worker(void* arg){
  int tid=(int)(intptr_t)arg;
  rng_t r; r.s = 0x9E3779B97F4A7C15ULL ^ ((uint64_t)(tid+1)*0xBF58476D1CE4E5B9ULL) ^ ((uint64_t)N<<32) ^ (uint64_t)K*0x94D049BB133111EBULL;
  if(!r.s) r.s=1;
  st_t s, best;
  long long localbest=1LL<<60;
  int restarts=0;
  while(now()-t0 < TLIM && !atomic_load(&gfound)){
    if(haveseed && (restarts%3!=2)){
      memset(s.occ,0,sizeof(s.occ));
      int ok=1;
      for(int i=0;i<N;i++){ int x=seedpts[i][0], y=seedpts[i][1]; if(x<0||y<0||x>=K||y>=K||s.occ[x][y]) ok=0; s.px[i]=x; s.py[i]=y; if(x>=0&&y>=0&&x<K&&y<K) s.occ[x][y]=1; }
      if(!ok) random_init(&s,&r); else recompute(&s);
      int kicks = 1 + restarts%6;
      for(int z=0;z<kicks;z++){ int i=ri(&r,N); int x,y; do{x=ri(&r,K);y=ri(&r,K);}while(s.occ[x][y]); apply_move(&s,i,x,y);} 
      recompute(&s);
    } else random_init(&s,&r);
    restarts++;
    double T = 1.5;
    long long since=0;
    memcpy(&best,&s,sizeof(st_t)); long long rb=s.E;
    int iter=0;
    int maxiter = 200000;
    while(iter<maxiter && now()-t0<TLIM && !atomic_load(&gfound)){
      iter++;
      if(s.E==0) break;
      if(s.E<=3 && (iter%50==0)){
        if(repair1(&s)){ break; }
        if(s.E<=2 && repair2(&s,&r)){ break; }
        if(s.E<=2 && s.E>0 && (iter%400==0) && repair3(&s)){ break; }
      }
      int i = (rd(&r)<0.85)? conflict_point(&s,&r) : ri(&r,N);
      int M = 24;
      long long bestd=1LL<<60; int bx=0,by=0; int ties=0;
      /* sample M empty cells plus sometimes scan all if E small */
      if(s.E<=4 && rd(&r)<0.3){
        for(int x=0;x<K;x++) for(int y=0;y<K;y++) if(!s.occ[x][y]){
          long long dE=delta_move(&s,i,x,y);
          if(dE<bestd){bestd=dE;bx=x;by=y;ties=1;} else if(dE==bestd){ties++; if(ri(&r,ties)==0){bx=x;by=y;}}
        }
      } else {
        for(int m=0;m<M;m++){
          int x,y; do{ x=ri(&r,K); y=ri(&r,K);} while(s.occ[x][y]);
          long long dE=delta_move(&s,i,x,y);
          if(dE<bestd){bestd=dE;bx=x;by=y;ties=1;} else if(dE==bestd){ties++; if(ri(&r,ties)==0){bx=x;by=y;}}
        }
      }
      int accept=0;
      if(bestd<=0) accept=1;
      else if(rd(&r) < exp(-(double)bestd/T)) accept=1;
      if(accept){
        apply_move(&s,i,bx,by); s.E+=bestd;
        if(s.E<rb){ rb=s.E; memcpy(&best,&s,sizeof(st_t)); since=0; }
        else since++;
      } else since++;
      T *= 0.9995;
      if(T<0.05) T=0.05;
      if(since>3000){
        /* kick: ruin */
        memcpy(&s,&best,sizeof(st_t));
        ruin(&s,&r, 2 + ri(&r,2));
        since=0; T=0.8;
        if(s.E<rb){ rb=s.E; memcpy(&best,&s,sizeof(st_t)); }
      }
      if(s.E==0) break;
    }
    if(best.E<s.E) memcpy(&s,&best,sizeof(st_t));
    if(s.E>0 && s.E<=6){
      if(repair1(&s)){}
      else if(s.E<=3){ repair2(&s,&r); if(s.E>0 && s.E<=2) repair3(&s); }
    }
    if(s.E<localbest){ localbest=s.E; record_best(&s,s.E,tid); }
    if(s.E==0){ record_best(&s,0,tid); break; }
  }
  return NULL;
}

int main(int argc,char**argv){
  if(argc<4){ fprintf(stderr,"usage: %s n k seconds [threads]\n",argv[0]); return 1; }
  N=atoi(argv[1]); K=atoi(argv[2]); TLIM=atof(argv[3]);
  int nth=argc>4?atoi(argv[4]):8;
  if(argc>5){ FILE*sf=fopen(argv[5],"r"); int i=0; if(sf){ while(i<N && fscanf(sf,"%d %d",&seedpts[i][0],&seedpts[i][1])==2) i++; fclose(sf); if(i==N) haveseed=1; } }
  atomic_store(&gbest, 1<<30); atomic_store(&gfound,0);
  t0=now();
  pthread_t th[64];
  for(int i=0;i<nth;i++) pthread_create(&th[i],NULL,worker,(void*)(intptr_t)i);
  for(int i=0;i<nth;i++) pthread_join(th[i],NULL);
  printf("n=%d k=%d bestE=%d found=%d time=%.1f\n",N,K,atomic_load(&gbest),atomic_load(&gfound),now()-t0);
  if(havebest){ char bn[256]; snprintf(bn,sizeof(bn),"logs/best_n%d_k%d.txt",N,K); FILE*bf=fopen(bn,"w"); for(int i=0;i<N;i++) fprintf(bf,"%d %d\n",bestpts[i][0],bestpts[i][1]); fclose(bf);} 
  if(atomic_load(&gfound)){
    int minx=100,miny=100;
    for(int i=0;i<winN;i++){ if(winpts[i][0]<minx)minx=winpts[i][0]; if(winpts[i][1]<miny)miny=winpts[i][1]; }
    for(int i=0;i<winN;i++){ winpts[i][0]-=minx; winpts[i][1]-=miny; }
    for(int i=0;i<winN;i++) for(int j=i+1;j<winN;j++) if(winpts[j][0]<winpts[i][0] || (winpts[j][0]==winpts[i][0] && winpts[j][1]<winpts[i][1])){ int tx=winpts[i][0],ty=winpts[i][1]; winpts[i][0]=winpts[j][0]; winpts[i][1]=winpts[j][1]; winpts[j][0]=tx; winpts[j][1]=ty; }
    char fn[256]; snprintf(fn,sizeof(fn),"wins/n%d_k%d.txt",winN,winK);
    FILE*f=fopen(fn,"w");
    for(int i=0;i<winN;i++) fprintf(f,"%d %d\n",winpts[i][0],winpts[i][1]);
    fclose(f);
    printf("saved %s\n",fn);
  }
  return 0;
}
