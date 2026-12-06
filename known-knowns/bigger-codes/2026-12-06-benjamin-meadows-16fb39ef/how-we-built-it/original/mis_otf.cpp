// Maximum independent set ARW/tabu search in a constant-weight conflict graph,
// with neighbors generated on the fly.  Conflicts are pairs at Hamming distance < d.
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
  if(line.empty()||line[0]=='#')continue;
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
 if(argc<7){cerr<<"usage mis_otf n w d seedfile outfile seconds [threads] [rng] [sample] [tabu] [patience] [perturb] [maxiter]\n";return 2;}
 initC();
 int n=atoi(argv[1]),w=atoi(argv[2]),dd=atoi(argv[3]);string seedfn=argv[4],outfn=argv[5];
 double tl=atof(argv[6]);
 int THREADS=argc>7?atoi(argv[7]):1;
 unsigned rngbase=argc>8?(unsigned)atoi(argv[8]):1;
 int SAMPLE=argc>9?atoi(argv[9]):16;
 int TABU=argc>10?atoi(argv[10]):80;
 int PATIENCE=argc>11?atoi(argv[11]):200000;
 int PERTURB=argc>12?atoi(argv[12]):6;
 uint64_t MAXITER=argc>13?strtoull(argv[13],0,10):0;
 int maxt=dd/2-1;
 uint64_t Vll=Cbin[n][w];if(Vll>50000000){cerr<<"universe too large\n";return 2;}int V=(int)Vll;
 vector<uint64_t> masks(V);
 uint64_t xx=(1ULL<<w)-1;
 for(int idx=0;idx<V;idx++){int rk=rankcomb_mask(xx);masks[rk]=xx;if(idx+1<V)xx=gosper_next(xx);}
 uint64_t deg=0;
 for(int t=1;t<=maxt;t++)deg+=Cbin[w][t]*Cbin[n-w][t];
 cerr<<"n "<<n<<" w "<<w<<" d "<<dd<<" V "<<V<<" deg "<<deg<<" maxt "<<maxt<<"\n";
 vector<uint32_t> ranktab;bool directrank=(n<=25);
 if(directrank){
  ranktab.assign(1ULL<<n,UINT32_MAX);
  for(int i=0;i<V;i++)ranktab[masks[i]]=i;
  cerr<<"ranktable mb "<<((1ULL<<n)*4/1048576)<<"\n";
 }
 auto rankmask=[&](uint64_t x)->uint32_t{return directrank?ranktab[x]:rankcomb_mask(x);};
 vector<int> seed;for(uint64_t z:parsecode(seedfn,n,w))seed.push_back((int)rankmask(z));
 cerr<<"seed "<<seed.size()<<" threads "<<THREADS<<"\n";
 int globalbest=(int)seed.size();vector<int> globalcode=seed;
 omp_set_num_threads(max(1,THREADS));
 #pragma omp parallel
 {
  int tid=omp_get_thread_num();
  mt19937 rng(rngbase+tid*1000033u+(unsigned)time(0));
  vector<uint8_t> sel(V,0);
  vector<int> cnt(V,0),pos(V,-1),fpfree(V,-1),fptight(V,-1),tabu(V,-1000000000);
  vector<int> cur,freev,tightv;
  cur.reserve(seed.size()+1024);freev.reserve(4096);tightv.reserve(4096);
  auto erase_free=[&](int v){int p=fpfree[v];if(p<0)return;int z=freev.back();freev[p]=z;fpfree[z]=p;freev.pop_back();fpfree[v]=-1;};
  auto erase_tight=[&](int v){int p=fptight[v];if(p<0)return;int z=tightv.back();tightv[p]=z;fptight[z]=p;tightv.pop_back();fptight[v]=-1;};
  auto insert_free=[&](int v){if(fpfree[v]<0){fpfree[v]=freev.size();freev.push_back(v);}};
  auto insert_tight=[&](int v){if(fptight[v]<0){fptight[v]=tightv.size();tightv.push_back(v);}};
  auto chcnt=[&](int v,int delta){
   int old=cnt[v],nw=old+delta;
   if(!sel[v]){
    if(old==0)erase_free(v);else if(old==1)erase_tight(v);
    cnt[v]=nw;
    if(nw==0)insert_free(v);else if(nw==1)insert_tight(v);
   }else cnt[v]=nw;
  };
  int ones[32],zeros[64];
  auto foreach_neighbor=[&](uint64_t x,auto&&fn){
   int no=0,nz=0;
   for(int b=0;b<n;b++)if((x>>b)&1)ones[no++]=b;else zeros[nz++]=b;
   // t=1
   for(int a=0;a<no;a++){
    uint64_t base=x^(1ULL<<ones[a]);
    for(int b=0;b<nz;b++)fn((int)rankmask(base|(1ULL<<zeros[b])));
   }
   if(maxt>=2){
    for(int a1=0;a1<no;a1++)for(int a2=a1+1;a2<no;a2++){
     uint64_t base=x^(1ULL<<ones[a1])^(1ULL<<ones[a2]);
     for(int b1=0;b1<nz;b1++)for(int b2=b1+1;b2<nz;b2++)
      fn((int)rankmask(base|(1ULL<<zeros[b1])|(1ULL<<zeros[b2])));
    }
   }
   if(maxt>=3){
    for(int a1=0;a1<no;a1++)for(int a2=a1+1;a2<no;a2++)for(int a3=a2+1;a3<no;a3++){
     uint64_t base=x^(1ULL<<ones[a1])^(1ULL<<ones[a2])^(1ULL<<ones[a3]);
     for(int b1=0;b1<nz;b1++)for(int b2=b1+1;b2<nz;b2++)for(int b3=b2+1;b3<nz;b3++)
      fn((int)rankmask(base|(1ULL<<zeros[b1])|(1ULL<<zeros[b2])|(1ULL<<zeros[b3])));
    }
   }
   if(maxt>=4){
    for(int a1=0;a1<no;a1++)for(int a2=a1+1;a2<no;a2++)for(int a3=a2+1;a3<no;a3++)for(int a4=a3+1;a4<no;a4++){
     uint64_t base=x^(1ULL<<ones[a1])^(1ULL<<ones[a2])^(1ULL<<ones[a3])^(1ULL<<ones[a4]);
     for(int b1=0;b1<nz;b1++)for(int b2=b1+1;b2<nz;b2++)for(int b3=b2+1;b3<nz;b3++)for(int b4=b3+1;b4<nz;b4++)
      fn((int)rankmask(base|(1ULL<<zeros[b1])|(1ULL<<zeros[b2])|(1ULL<<zeros[b3])|(1ULL<<zeros[b4])));
    }
   }
  };
  auto addv=[&](int v){
   if(fpfree[v]>=0)erase_free(v);if(fptight[v]>=0)erase_tight(v);
   sel[v]=1;pos[v]=cur.size();cur.push_back(v);
   foreach_neighbor(masks[v],[&](int y){chcnt(y,+1);});
  };
  auto remv=[&](int v){
   int pp=pos[v],last=cur.back();cur[pp]=last;pos[last]=pp;cur.pop_back();pos[v]=-1;sel[v]=0;
   foreach_neighbor(masks[v],[&](int y){chcnt(y,-1);});
   if(cnt[v]==0)insert_free(v);else if(cnt[v]==1)insert_tight(v);
  };
  auto blocker=[&](int v){
   int ans=-1;
   foreach_neighbor(masks[v],[&](int y){if(ans<0&&sel[y])ans=y;});
   return ans;
  };
  bool badseed=false;
  for(int v:seed){
   if(cnt[v]!=0){badseed=true;break;}
   addv(v);
  }
  if(!badseed){
   for(int v=0;v<V;v++)if(!sel[v]){
    if(cnt[v]==0)insert_free(v);else if(cnt[v]==1)insert_tight(v);
   }
  }
  vector<int> best=cur;int bestsz=cur.size();uint64_t iter=0,swaps=0,improvements=0,perts=0,bad=0;
  double t0=omp_get_wtime();int since=0;
  while(omp_get_wtime()-t0<tl&&!badseed&&(!MAXITER||iter<MAXITER)){
   iter++;
   int refillguard=0;
   while(!freev.empty()&&refillguard++<30000){
    int ix=rng()%freev.size();int v=freev[ix];
    freev[ix]=freev.back();fpfree[freev[ix] ]=ix;freev.pop_back();fpfree[v]=-1;
    if(sel[v]||cnt[v]!=0)continue;
    if(tabu[v]>(int)iter)continue;
    addv(v);
   }
   int cursz=(int)cur.size();
   if(cursz>bestsz){
    bestsz=cursz;best=cur;since=0;improvements++;
    #pragma omp critical
    if(cursz>globalbest){
     globalbest=cursz;globalcode=cur;
     cerr<<"newbest "<<cursz<<" tid "<<tid<<" iter "<<iter<<" time "<<(omp_get_wtime()-t0)<<" swaps "<<swaps<<"\n";
     ofstream out(outfn);out<<"# mis_otf n="<<n<<" w="<<w<<" d="<<dd<<" size="<<cursz<<"\n";
     vector<int> z=cur;sort(z.begin(),z.end());for(int vv:z)out<<maskbits(masks[vv],n)<<"\n";
    }
   }else since++;
   if(tightv.empty()){
    int r=1+(rng()%max(1,PERTURB));
    for(int q=0;q<r&&!cur.empty();q++){int u=cur[rng()%cur.size()];if(sel[u]){remv(u);tabu[u]=iter+TABU/2+(rng()%TABU);}}
    perts++;since=0;continue;
   }
   int bestv=-1,bestu=-1,bestscore=INT_MIN,ties=0;
   int smp=SAMPLE+(since>PATIENCE/2?SAMPLE:0);
   for(int qq=0;qq<smp;qq++){
    int v=tightv[rng()%tightv.size()];
    if(sel[v]||cnt[v]!=1){bad++;continue;}
    if(tabu[v]>(int)iter)continue;
    int u=blocker(v);if(u<0){bad++;continue;}
    // Count released tight vertices compatible with v; this scan is expensive, so only sample neighbors of u.
    int rel=0,compat=0,seen=0;
    foreach_neighbor(masks[u],[&](int z){
     if(cnt[z]==1&&!sel[z]){
      rel++;
      if(z!=v){
       // exact edge test by popcount of support intersection
       int inter=__builtin_popcountll(masks[z]&masks[v]);
       if(2*(w-inter)>=dd)compat++;
      }
     }
     seen++;
    });
    int sc=1000*compat+rel+(int)(rng()%4);
    if(sc>bestscore){bestscore=sc;bestv=v;bestu=u;ties=1;}
    else if(sc==bestscore){ties++;if((int)(rng()%ties)==0){bestv=v;bestu=u;}}
   }
   if(bestv<0){
    if(since>PATIENCE){
     int r=1+(rng()%max(1,PERTURB));
     for(int q=0;q<r&&!cur.empty();q++){int u=cur[rng()%cur.size()];if(sel[u]){remv(u);tabu[u]=iter+TABU/2+(rng()%TABU);}}
     since=0;perts++;
    }
    continue;
   }
   int v=bestv,u=bestu;
   if(!sel[u]||cnt[v]!=1){bad++;continue;}
   remv(u);tabu[u]=iter+TABU+(rng()%TABU);
   if(!sel[v]&&cnt[v]==0)addv(v);
   else{cerr<<"corrupt tid "<<tid<<" iter "<<iter<<" vcnt "<<cnt[v]<<" sel "<<(int)sel[v]<<"\n";break;}
   swaps++;
   if(since>PATIENCE){
    int r=1+(rng()%max(1,PERTURB));
    for(int q=0;q<r&&!cur.empty();q++){int x=cur[rng()%cur.size()];if(sel[x]){remv(x);tabu[x]=iter+TABU/2+(rng()%(TABU+1));}}
    since=0;perts++;
   }
  }
  #pragma omp critical
  cerr<<"tid "<<tid<<" iter "<<iter<<" best "<<bestsz<<" final "<<cur.size()<<" tight "<<tightv.size()<<" free "<<freev.size()<<" swaps "<<swaps<<" imp "<<improvements<<" perts "<<perts<<" bad "<<bad<<"\n";
 }
 cerr<<"FINAL "<<globalbest<<"\n";
 ofstream out(outfn);out<<"# mis_otf final n="<<n<<" w="<<w<<" d="<<dd<<" size="<<globalbest<<"\n";
 sort(globalcode.begin(),globalcode.end());for(int v:globalcode)out<<maskbits(masks[v],n)<<"\n";
 cout<<globalbest<<"\n";
}
