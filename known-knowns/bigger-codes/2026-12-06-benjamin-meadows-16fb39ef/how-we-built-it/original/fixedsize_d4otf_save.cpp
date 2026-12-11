// Fixed-size conflict-minimizing local search for d=6 constant-weight codes.
// Conflict graph edges join weight-w words at Hamming distance 2 or 4 (overlap
// w-1 or w-2).  Uses exact conflict-degree buckets but generates neighbors on
// the fly, so it can handle universes too large for an explicit adjacency list.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;

static uint64_t Cbin[40][40];
static void initC(){for(int n=0;n<40;n++){Cbin[n][0]=Cbin[n][n]=1;for(int k=1;k<n;k++)Cbin[n][k]=Cbin[n-1][k-1]+Cbin[n-1][k];}}
static inline uint64_t gosper_next(uint64_t x){uint64_t c=x&-x,r=x+c;return(((r^x)>>2)/c)|r;}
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
  cerr<<"usage fixedsize_d4otf n w seedfile outfile target seconds [threads] [seedbase] [initlosspct] [patience] [uphillpct]\n";return 2;
 }
 initC();
 int n=atoi(argv[1]),w=atoi(argv[2]);string seedfn=argv[3],outfn=argv[4];
 int target=atoi(argv[5]);double tl=atof(argv[6]);
 int THREADS=argc>7?atoi(argv[7]):1;
 int SEEDBASE=argc>8?atoi(argv[8]):1;
 int INITLOSSPCT=argc>9?atoi(argv[9]):0;
 int PATIENCE=argc>10?atoi(argv[10]):100000;
 int UPHILLPCT=argc>11?atoi(argv[11]):3;
 int V=(int)Cbin[n][w];
 int deg=w*(n-w);
 vector<uint64_t> masks;masks.reserve(V);
 uint64_t xx=(1ULL<<w)-1;
 while(true){masks.push_back(xx);if((int)masks.size()==V)break;xx=gosper_next(xx);}
 cerr<<"n "<<n<<" w "<<w<<" V "<<V<<" deg "<<deg<<" target "<<target<<"\n";
 // Dense mask->rank table is a major speedup for n<=27; use the slower combinational
 // rank only for larger lengths.
 vector<uint32_t> ranktab;
 bool directrank=(n<=27);
 if(directrank){
  ranktab.assign(1ULL<<n,UINT32_MAX);
  for(int i=0;i<V;i++)ranktab[masks[i]]=(uint32_t)i;
  cerr<<"ranktable mb "<<((1ULL<<n)*4/1048576)<<"\n";
 }
 auto rankmask=[&](uint64_t x)->uint32_t{
  if(directrank)return ranktab[x];
  return rankcomb_mask(x);
 };
 auto seedmasks=parsecode(seedfn,n,w);vector<int> seed;
 for(uint64_t z:seedmasks)seed.push_back((int)rankmask(z));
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
  for(int d=0;d<=deg;d++)buckets[d].reserve(4);
  auto erase_conf=[&](int v){int p=confpos[v];if(p<0)return;int z=confsel.back();confsel[p]=z;confpos[z]=p;confsel.pop_back();confpos[v]=-1;};
  auto insert_conf=[&](int v){if(confpos[v]<0){confpos[v]=confsel.size();confsel.push_back(v);}};
  auto erase_cur=[&](int v){int p=curpos[v];int z=cur.back();cur[p]=z;curpos[z]=p;cur.pop_back();curpos[v]=-1;};
  auto insert_cur=[&](int v){curpos[v]=cur.size();cur.push_back(v);};
  auto erase_bucket=[&](int v,int d){
   int p=bpos[v];if(p<0)return;vector<int>&B=buckets[d];int z=B.back();B[p]=z;bpos[z]=p;B.pop_back();bpos[v]=-1;
  };
  auto insert_bucket=[&](int v,int d){if(bpos[v]<0){bpos[v]=buckets[d].size();buckets[d].push_back(v);}};
  auto touch=[&](int v,int delta){
   int old=confdeg[v],nw=old+delta;
   if(!sel[v]){erase_bucket(v,old);confdeg[v]=nw;insert_bucket(v,nw);}
   else confdeg[v]=nw;
   if(sel[v]){
    if(old==0&&nw>0)insert_conf(v);
    else if(old>0&&nw==0)erase_conf(v);
   }
  };
  int ones[32],zeros[64];
  auto foreach_neighbor_mask=[&](uint64_t x,auto&&fn){
   int m1=0,m0=0;
   for(int b=0;b<n;b++)if((x>>b)&1)ones[m1++]=b;else zeros[m0++]=b;
   // Hamming distance 2: one 1-bit exchanged for one 0-bit.
   for(int ai=0;ai<m1;ai++){
    uint64_t base=x^(1ULL<<ones[ai]);
    for(int bi=0;bi<m0;bi++)fn((uint32_t)rankmask(base|(1ULL<<zeros[bi])));
   }
  };
  auto addv=[&](int v){
   int inc=confdeg[v];erase_bucket(v,inc);
   uint64_t x=masks[v];
   foreach_neighbor_mask(x,[&](int y){touch(y,+1);});
   sel[v]=1;insert_cur(v);if(inc>0)insert_conf(v);
   return inc;
  };
  auto remv=[&](int v){
   int dec=confdeg[v];if(dec>0)erase_conf(v);
   erase_cur(v);sel[v]=0;insert_bucket(v,dec);
   uint64_t x=masks[v];
   foreach_neighbor_mask(x,[&](int y){touch(y,-1);});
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
   clear_state();vector<int> init=seed;
   if(losspct>0){
    int drops=(int)((long long)init.size()*losspct/100);
    for(int q=0;q<drops&&!init.empty();q++){int z=rng()%init.size();init[z]=init.back();init.pop_back();}
   }
   for(int v:init)if(!sel[v])addv(v);
   // Clustered filler initialization: prefer degree-1 candidates blocked by the
   // same seed word, so the local search starts near compact augmenting trades.
   if(getenv("CLUSTERFILL")){
    unordered_map<int,vector<int>> groups;
    for(int v=0;v<V;v++)if(!sel[v]&&confdeg[v]==1){
     int blocker=-1;foreach_neighbor_mask(masks[v],[&](int y){if(sel[y])blocker=y;});
     if(blocker>=0)groups[blocker].push_back(v);
    }
    vector<int> keys;for(auto &kv:groups)keys.push_back(kv.first);
    sort(keys.begin(),keys.end(),[&](int a,int b){return groups[a].size()>groups[b].size();});
    if(!keys.empty()&&cur.size()==init.size())cerr<<"clusterfill groups "<<keys.size()<<" largest "<<groups[keys[0]].size()<<"\n";
    for(int key:keys){
     auto &g=groups[key];shuffle(g.begin(),g.end(),rng);
     int take=min((int)g.size(),max(1,target-(int)init.size())/max(1,(int)keys.size())+2);
     for(int z=0;z<(int)g.size()&&(int)cur.size()<target;z++)if(!sel[g[z]])addv(g[z]);
     if((int)cur.size()>=target)break;
    }
   }
   while((int)cur.size()<target){int v=rng()%V;if(!sel[v])addv(v);}
  };
  auto rebuild_from=[&](const vector<int>&state){
   clear_state();for(int v:state)if(!sel[v])addv(v);
   while((int)cur.size()<target){int v=rng()%V;if(!sel[v])addv(v);}
  };
  reset_seed(INITLOSSPCT+(tid==0?0:2*tid+3));
  long long totalconf=0;for(int v:cur)totalconf+=confdeg[v];totalconf/=2;
  int bestconf=(int)totalconf;vector<int> beststate=cur;
  uint64_t iter=0,swaps=0,undos=0,perturbs=0,restores=0,bucketbad=0;
  int sincebest=0,sincekick=0,kickround=0;
  double t0=omp_get_wtime();
  auto choose_low=[&](int limit,int tries)->pair<int,int>{
   int maxd=min(deg,limit);
   for(int d=0;d<=maxd;d++){
    if(buckets[d].empty())continue;
    for(int q=0;q<max(4,tries);q++){
     int v=buckets[d][rng()%buckets[d].size()];
     if(sel[v]||confdeg[v]!=d){bucketbad++;continue;}
     if(tabu[v]>(int)iter)continue;
     return {v,d};
    }
   }
   return {-1,INT_MAX};
  };
  auto exact_total=[&](){long long z=0;for(int v:cur)z+=confdeg[v];return z/2;};
  while(omp_get_wtime()-t0<tl&&!found){
   iter++;sincekick++;
   if(totalconf==0){
    #pragma omp critical
    if(!found){
     found=true;
     cerr<<"SUCCESS tid "<<tid<<" iter "<<iter<<" time "<<(omp_get_wtime()-t0)<<" size "<<cur.size()<<"\n";
     vector<int> zz=cur;sort(zz.begin(),zz.end());
     ofstream out(outfn);out<<"# fixedsize_d4otf n="<<n<<" w="<<w<<" size="<<zz.size()<<" iter="<<iter<<"\n";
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
     vector<int> zz=beststate;sort(zz.begin(),zz.end());
     ofstream bout(outfn+".best");bout<<"# best incomplete target-size state n="<<n<<" w="<<w<<" size="<<zz.size()<<" conflicts="<<bestconf<<"\n";
     for(int vv:zz)bout<<maskbits(masks[vv],n)<<"\n";
    }
   }else sincebest++;
   if(confsel.empty()){cerr<<"corruption empty confsel total "<<totalconf<<"\n";break;}
   int u=-1,usc=-1;
   int usamp=1+(sincekick>PATIENCE/2?2:0);
   for(int q=0;q<usamp;q++){
    int z=confsel[rng()%confsel.size()];int sc=confdeg[z]*4+(int)(rng()%4);
    if(sc>usc){usc=sc;u=z;}
   }
   if(u<0||!sel[u])continue;
   int ucost=confdeg[u];
   remv(u);tabu[u]=(int)iter+20+(int)(rng()%80);
   int limit=ucost;
   if((int)(rng()%100)<UPHILLPCT)limit=min(deg,ucost+1+(int)(rng()%2));
   auto got=choose_low(limit,5);
   int v=got.first,vcost=got.second;
   if(v<0&&(int)(rng()%100)<25){got=choose_low(min(deg,ucost+2),8);v=got.first;vcost=got.second;}
   if(v<0){v=u;vcost=confdeg[u];undos++;}
   addv(v);swaps++;
   totalconf+=(long long)vcost-ucost;
   if(sincekick>PATIENCE){
    int r=2+(int)(rng()%7);
    for(int q=0;q<r&&!cur.empty();q++){
     int z=cur[rng()%cur.size()];int zc=confdeg[z];
     remv(z);tabu[z]=(int)iter+8+(int)(rng()%35);
     auto gz=choose_low(min(deg,zc+3),5);int rv=gz.first;
     if(rv<0)rv=z;
     int rc=confdeg[rv];addv(rv);totalconf+=(long long)rc-zc;
    }
    perturbs++;sincekick=0;kickround++;
    if((kickround%5)==0&&bestconf<INT_MAX){
     rebuild_from(beststate);totalconf=exact_total();restores++;
    }
   }
   if((iter&255)==0){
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
