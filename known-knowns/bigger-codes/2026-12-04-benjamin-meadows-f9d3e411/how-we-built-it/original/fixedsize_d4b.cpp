// Fixed-size conflict-minimizing Johnson-graph local search, version 2.
// Maintains exact buckets of unselected vertices by their conflict degree into
// the current fixed-size selection.  Replacement vertices are sampled from the
// lowest nonempty degree buckets, making rare zero/low-degree exchanges visible.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;

static uint64_t Cbin[40][40];
static void initC(){
 for(int n=0;n<40;n++){
  Cbin[n][0]=Cbin[n][n]=1;
  for(int k=1;k<n;k++)Cbin[n][k]=Cbin[n-1][k-1]+Cbin[n-1][k];
 }
}
static inline uint64_t gosper_next(uint64_t x){
 uint64_t c=x&-x,r=x+c;return(((r^x)>>2)/c)|r;
}
static inline uint32_t rankcomb_mask(uint64_t x){
 int k=0;uint32_t r=0;
 while(x){int c=__builtin_ctzll(x);r+=(uint32_t)Cbin[c][k+1];k++;x&=x-1;}
 return r;
}
static inline string maskbits(uint64_t x,int n){string s(n,'0');for(int i=0;i<n;i++)if(x>>i&1)s[i]='1';return s;}
static vector<uint64_t> parsecode(const string&fn,int n,int w){
 ifstream in(fn);vector<uint64_t> code;string line;
 while(getline(in,line)){
  size_t aa=line.find_first_not_of(" \t\r\n");if(aa==string::npos)continue;line=line.substr(aa);
  size_t bb=line.find_last_not_of(" \t\r\n");line=line.substr(0,bb+1);
  if(line.empty()||line[0]=='#'||line[0]=='$'||line[0]=='('||line=="..")continue;
  bool isbin=all_of(line.begin(),line.end(),[](char c){return c=='0'||c=='1';});
  if(isbin&&(int)line.size()==n){
   uint64_t x=0;for(int i=0;i<n;i++)if(line[i]=='1')x|=1ULL<<i;
   if(__builtin_popcountll(x)==w)code.push_back(x);
  }
 }
 sort(code.begin(),code.end());code.erase(unique(code.begin(),code.end()),code.end());
 return code;
}

int main(int argc,char**argv){
 if(argc<7){
  cerr<<"usage fixedsize_d4b n w seedfile outfile target seconds [threads] [seedbase] [initlosspct] [patience] [uphillpct]\n";
  return 2;
 }
 initC();
 int n=atoi(argv[1]),w=atoi(argv[2]);
 string seedfn=argv[3],outfn=argv[4];
 int target=atoi(argv[5]);double tl=atof(argv[6]);
 int THREADS=argc>7?atoi(argv[7]):1;
 int SEEDBASE=argc>8?atoi(argv[8]):1;
 int INITLOSSPCT=argc>9?atoi(argv[9]):0;
 int PATIENCE=argc>10?atoi(argv[10]):100000;
 int UPHILLPCT=argc>11?atoi(argv[11]):3;
 int V=(int)Cbin[n][w],deg=w*(n-w);
 vector<uint64_t> masks;masks.reserve(V);
 uint64_t xx=(1ULL<<w)-1;
 while(true){masks.push_back(xx);if((int)masks.size()==V)break;xx=gosper_next(xx);}
 for(int i=0;i<min(V,1000);i++)if((int)rankcomb_mask(masks[i])!=i){cerr<<"rank mismatch\n";return 2;}
 cerr<<"n "<<n<<" w "<<w<<" V "<<V<<" deg "<<deg<<" target "<<target<<"\n";
 double tb=omp_get_wtime();
 vector<uint32_t> adj((size_t)V*deg);
 #pragma omp parallel for schedule(static)
 for(int vi=0;vi<V;vi++){
  uint64_t x=masks[vi];int ones[32],zeros[64],m1=0,m0=0;
  for(int b=0;b<n;b++)if(x>>b&1)ones[m1++]=b;else zeros[m0++]=b;
  int q=0;
  for(int ai=0;ai<m1;ai++)for(int bi=0;bi<m0;bi++){
   uint64_t y=(x^(1ULL<<ones[ai]))|(1ULL<<zeros[bi]);
   adj[(size_t)vi*deg+q++]=(uint32_t)rankcomb_mask(y);
  }
 }
 cerr<<"adjacency built mb "<<(adj.size()*4/1048576)<<" time "<<(omp_get_wtime()-tb)<<"\n";
 auto seedmasks=parsecode(seedfn,n,w);vector<int> seed;
 for(uint64_t z:seedmasks)seed.push_back((int)rankcomb_mask(z));
 cerr<<"seed "<<seed.size()<<"\n";
 if((int)seed.size()>target){cerr<<"seed larger than target\n";return 2;}
 omp_set_num_threads(max(1,THREADS));
 volatile bool found=false;
 int bestglobal=INT_MAX;
 #pragma omp parallel shared(found,bestglobal)
 {
  int tid=omp_get_thread_num();
  mt19937 rng((unsigned)SEEDBASE+0x9e3779b9u*(tid+1)+(unsigned)time(0));
  vector<uint8_t> sel(V,0);
  vector<int> confdeg(V,0),confpos(V,-1),curpos(V,-1),tabu(V,-1000000000),bpos(V,-1);
  vector<int> confsel,cur;
  vector<vector<int>> buckets(deg+1);
  confsel.reserve(4096);cur.reserve(target+16);
  for(int d=0;d<=deg;d++)buckets[d].reserve(64);
  auto erase_conf=[&](int v){
   int p=confpos[v];if(p<0)return;int z=confsel.back();confsel[p]=z;confpos[z]=p;confsel.pop_back();confpos[v]=-1;
  };
  auto insert_conf=[&](int v){if(confpos[v]<0){confpos[v]=confsel.size();confsel.push_back(v);}};
  auto erase_cur=[&](int v){int p=curpos[v];int z=cur.back();cur[p]=z;curpos[z]=p;cur.pop_back();curpos[v]=-1;};
  auto insert_cur=[&](int v){curpos[v]=cur.size();cur.push_back(v);};
  auto erase_bucket=[&](int v,int d){
   if(d<0||d>deg)return;
   int p=bpos[v];if(p<0)return;
   vector<int>&B=buckets[d];
   int z=B.back();B[p]=z;bpos[z]=p;B.pop_back();bpos[v]=-1;
  };
  auto insert_bucket=[&](int v,int d){
   if(d<0||d>deg||bpos[v]>=0)return;
   bpos[v]=buckets[d].size();buckets[d].push_back(v);
  };
  auto touch=[&](int v,int delta){
   int old=confdeg[v],nw=old+delta;
   if(!sel[v]){erase_bucket(v,old);confdeg[v]=nw;insert_bucket(v,nw);}
   else confdeg[v]=nw;
   if(sel[v]){
    if(old==0&&nw>0)insert_conf(v);
    else if(old>0&&nw==0)erase_conf(v);
   }
  };
  auto addv=[&](int v){
   int inc=confdeg[v];
   erase_bucket(v,inc);
   for(int p=0;p<deg;p++)touch((int)adj[(size_t)v*deg+p],+1);
   sel[v]=1;insert_cur(v);
   if(inc>0)insert_conf(v);
   return inc;
  };
  auto remv=[&](int v){
   int dec=confdeg[v];
   if(dec>0)erase_conf(v);
   erase_cur(v);sel[v]=0;
   insert_bucket(v,dec);
   for(int p=0;p<deg;p++)touch((int)adj[(size_t)v*deg+p],-1);
   return dec;
  };
  auto clear_state=[&](){
   fill(sel.begin(),sel.end(),0);fill(confdeg.begin(),confdeg.end(),0);
   fill(confpos.begin(),confpos.end(),-1);fill(curpos.begin(),curpos.end(),-1);
   fill(tabu.begin(),tabu.end(),-1000000000);fill(bpos.begin(),bpos.end(),-1);
   confsel.clear();cur.clear();
   for(int d=0;d<=deg;d++)buckets[d].clear();
   buckets[0].resize(V);
   for(int v=0;v<V;v++){buckets[0][v]=v;bpos[v]=v;}
  };
  auto reset_seed=[&](int losspct){
   clear_state();
   vector<int> init=seed;
   if(losspct>0){
    int drops=(int)((long long)init.size()*losspct/100);
    for(int q=0;q<drops&&!init.empty();q++){int z=rng()%init.size();init[z]=init.back();init.pop_back();}
   }
   for(int v:init)if(!sel[v])addv(v);
   while((int)cur.size()<target){
    int v=rng()%V;
    if(!sel[v])addv(v);
   }
  };
  auto rebuild_from=[&](const vector<int>&state){
   clear_state();
   for(int v:state)if(!sel[v])addv(v);
   while((int)cur.size()<target){int v=rng()%V;if(!sel[v])addv(v);}
  };
  reset_seed(INITLOSSPCT+(tid==0?0:2*tid+3));
  long long totalconf=0;for(int v:cur)totalconf+=confdeg[v];totalconf/=2;
  int bestconf=(int)totalconf;vector<int> beststate=cur;
  uint64_t iter=0,swaps=0,undos=0,perturbs=0,restores=0,bucketbad=0;
  int sincebest=0;
  double t0=omp_get_wtime();
  auto choose_low=[&](int limit,int tries)->pair<int,int>{
   int chosen=-1,cd=INT_MAX;
   int maxd=min(deg,limit);
   for(int d=0;d<=maxd;d++){
    if(buckets[d].empty())continue;
    int bc=INT_MAX,bv=-1;
    int tt=max(4,tries);
    for(int q=0;q<tt;q++){
     int v=buckets[d][rng()%buckets[d].size()];
     if(sel[v]||confdeg[v]!=d){bucketbad++;continue;}
     if(tabu[v]>(int)iter)continue;
     // Among equal degrees prefer a random survivor; no secondary scoring is needed.
     bv=v;bc=d;break;
    }
    if(bv>=0){chosen=bv;cd=bc;break;}
   }
   return {chosen,cd};
  };
  auto exact_total=[&](){
   long long z=0;for(int v:cur)z+=confdeg[v];return z/2;
  };
  while(omp_get_wtime()-t0<tl&&!found){
   iter++;
   if(totalconf==0){
    #pragma omp critical
    if(!found){
     found=true;
     cerr<<"SUCCESS tid "<<tid<<" iter "<<iter<<" time "<<(omp_get_wtime()-t0)<<" size "<<cur.size()<<"\n";
     vector<int> zz=cur;sort(zz.begin(),zz.end());
     ofstream out(outfn);out<<"# fixedsize_d4b n="<<n<<" w="<<w<<" size="<<zz.size()<<" iter="<<iter<<"\n";
     for(int v:zz)out<<maskbits(masks[v],n)<<"\n";
    }
    break;
   }
   if(totalconf<bestconf){
    bestconf=(int)totalconf;beststate=cur;sincebest=0;
    #pragma omp critical
    if(bestconf<bestglobal){
     bestglobal=bestconf;
     cerr<<"bestconf "<<bestconf<<" tid "<<tid<<" iter "<<iter<<" time "<<(omp_get_wtime()-t0)<<" swaps "<<swaps<<"\n";
    }
   }else sincebest++;
   if(confsel.empty()){
    cerr<<"corruption empty confsel total "<<totalconf<<"\n";break;
   }
   // Pick a conflicted word, biased slightly toward high-conflict words.
   int u=-1,usc=-1;
   int usamp=1+(sincebest>PATIENCE/2?2:0);
   for(int q=0;q<usamp;q++){
    int z=confsel[rng()%confsel.size()];int sc=confdeg[z]*4+(int)(rng()%4);
    if(sc>usc){usc=sc;u=z;}
   }
   if(u<0||!sel[u])continue;
   int ucost=confdeg[u];
   remv(u);tabu[u]=(int)iter+20+(int)(rng()%80);
   // Prefer a strictly improving or sideways replacement.  Rarely permit one step uphill.
   int limit=ucost;
   if((int)(rng()%100)<UPHILLPCT)limit=min(deg,ucost+1+(int)(rng()%2));
   auto got=choose_low(limit,5);
   int v=got.first,vcost=got.second;
   if(v<0){
    // No non-tabu sideways move.  Uphill moves are occasionally necessary on plateaus.
    if((int)(rng()%100)<25)got=choose_low(min(deg,ucost+2),8);
    v=got.first;vcost=got.second;
   }
   if(v<0){
    // Last resort: undo the move rather than accepting an uncontrolled large uphill step.
    v=u;vcost=confdeg[u];undos++;
   }
   addv(v);swaps++;
   totalconf += (long long)vcost-ucost;
   if(sincebest>PATIENCE){
    // Small coordinated kick: a few random selected vertices are replaced by the best
    // low-degree vertices available after each removal.  This is intentionally larger
    // than a one-for-one move but remains guided.
    int r=2+(int)(rng()%7);
    for(int q=0;q<r&&!cur.empty();q++){
     int z=cur[rng()%cur.size()];int zc=confdeg[z];
     remv(z);tabu[z]=(int)iter+8+(int)(rng()%35);
     auto gz=choose_low(min(deg,zc+3),5);
     int rv=gz.first;
     if(rv<0)rv=z;
     int rc=confdeg[rv];addv(rv);totalconf+=(long long)rc-zc;
    }
    perturbs++;
    if(sincebest>3*PATIENCE&&bestconf<INT_MAX){
     rebuild_from(beststate);
     totalconf=exact_total();sincebest=0;restores++;
    }else sincebest=PATIENCE/3;
   }
   if((iter&8191)==0){
    long long chk=exact_total();
    if(chk!=totalconf){
     #pragma omp critical
     cerr<<"resync tid "<<tid<<" iter "<<iter<<" total "<<totalconf<<" chk "<<chk<<"\n";
     totalconf=chk;
    }
   }
  }
  #pragma omp critical
  cerr<<"tid "<<tid<<" iter "<<iter<<" finalconf "<<totalconf<<" bestconf "<<bestconf<<" swaps "<<swaps<<" undos "<<undos<<" perturbs "<<perturbs<<" restores "<<restores<<" bucketbad "<<bucketbad<<"\n";
 }
 cerr<<"FOUND_FLAG "<<(found?1:0)<<" BESTGLOBAL "<<bestglobal<<"\n";
 return found?0:1;
}
