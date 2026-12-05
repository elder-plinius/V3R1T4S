#include <bits/stdc++.h>
#include <omp.h>
using namespace std;

static uint64_t Cbin[35][35];
static void initC(){for(int n=0;n<35;n++){Cbin[n][0]=Cbin[n][n]=1;for(int k=1;k<n;k++)Cbin[n][k]=Cbin[n-1][k-1]+Cbin[n-1][k];}}
static inline uint64_t gosper_next(uint64_t x){uint64_t c=x&-x,r=x+c;return(((r^x)>>2)/c)|r;}
static inline uint32_t rankcomb_mask(uint64_t x){
 int k=0;uint32_t r=0;
 while(x){int c=__builtin_ctzll(x);r += (uint32_t)Cbin[c][k+1];k++;x&=x-1;}
 return r;
}
static vector<uint64_t> parsecode(const string&fn,int n,int w){
 ifstream in(fn);vector<uint64_t>code;string line;
 while(getline(in,line)){
  size_t aa=line.find_first_not_of(" \t\r\n");if(aa==string::npos)continue;line=line.substr(aa);size_t bb=line.find_last_not_of(" \t\r\n");line=line.substr(0,bb+1);
  if(line.empty()||line[0]=='#'||line[0]=='$'||line[0]=='('||line=="..")continue;
  bool isbin=all_of(line.begin(),line.end(),[](char c){return c=='0'||c=='1';});
  if(isbin&&(int)line.size()==n){uint64_t x=0;for(int i=0;i<n;++i)if(line[i]=='1')x|=1ULL<<i;if(__builtin_popcountll(x)==w)code.push_back(x);}
 }
 return code;
}
static string maskbits(uint64_t x,int n){string s(n,'0');for(int i=0;i<n;i++)if(x>>i&1)s[i]='1';return s;}

int main(int argc,char**argv){
 if(argc<7){cerr<<"usage: walk_d4_guided n w input outprefix seconds [seed] [sample] [force2pct] [force3pct]\n";return 2;}
 initC();
 int n=atoi(argv[1]),w=atoi(argv[2]);string input=argv[3],prefix=argv[4];double tl=atof(argv[5]);
 int seedbase=argc>6?atoi(argv[6]):1;
 int SAMPLE=argc>7?atoi(argv[7]):160;
 int force2pct=argc>8?atoi(argv[8]):20;
 int force3pct=argc>9?atoi(argv[9]):0;
 int t=w-1;
 if(t<1){cerr<<"bad w\n";return 2;}
 uint32_t V=(uint32_t)Cbin[n][w], R=(uint32_t)Cbin[n][t];
 vector<uint64_t> masks(V);
 uint64_t xx=(1ULL<<w)-1;
 for(uint32_t z=0;z<V;z++){uint32_t rr=rankcomb_mask(xx);masks[rr]=xx;if(z+1<V)xx=gosper_next(xx);}
 vector<uint64_t> initv=parsecode(input,n,w);
 vector<uint32_t> init;for(uint64_t x:initv)init.push_back(rankcomb_mask(x));
 cerr<<"V "<<V<<" R "<<R<<" initial "<<init.size()<<" t "<<t<<"\n";
 const uint64_t full=(n==64?~0ull:((1ULL<<n)-1));
 int globalbest=init.size();vector<uint32_t> globalcode=init;
 #pragma omp parallel
 {
  int tid=omp_get_thread_num();
  mt19937 rng(seedbase+tid*1000003+(unsigned)time(0));
  vector<uint16_t> deg(V,0);
  vector<int32_t> owner(R,-1),pos(V,-1),tabu(V,-1000000000),seen(V,0);
  vector<uint8_t> sel(V,0);
  vector<uint32_t> cur;cur.reserve(init.size()+512);
  vector<uint32_t> freeq;freeq.reserve(4096);
  int32_t stamp=0;
  long long freecount=0;

  // Enumerate the C(w,2) (w-2)-subsets of x as x with two positions removed.
  auto foreach_tsub=[&](uint64_t x,auto&&fn){
   int pp[32],m=0;
   for(uint64_t y=x;y;y&=y-1)pp[m++]=__builtin_ctzll(y);
   for(int a=0;a<m;a++)fn(x^(1ULL<<pp[a]));
  };
  auto chdeg=[&](uint32_t y,int delta){
   bool before=!sel[y] && deg[y]==0;
   deg[y]+=delta;
   bool after=!sel[y] && deg[y]==0;
   if(!before&&after){freecount++;freeq.push_back(y);}
   else if(before&&!after)freecount--;
  };
  // All y sharing one (w-1)-subset with x: replace one selected coordinate by one zero coordinate.
  auto foreach_conflict_neighbor=[&](uint64_t x,auto&&fn){
   ++stamp;if(stamp==INT32_MAX){fill(seen.begin(),seen.end(),0);stamp=1;}
   foreach_tsub(x,[&](uint64_t sub){
    uint64_t missing=full^sub;
    for(uint64_t zz=missing;zz;zz&=zz-1){
     uint64_t y=sub|(zz&-zz);
     if(y==x)continue;
     uint32_t yi=rankcomb_mask(y);
     if(seen[yi]!=stamp){seen[yi]=stamp;fn(yi);}
    }
   });
  };
  auto assign_owner=[&](uint64_t x,int val){
   foreach_tsub(x,[&](uint64_t sub){owner[rankcomb_mask(sub)]=val;});
  };
  auto addword=[&](uint32_t xi){
   if(!sel[xi] && deg[xi]==0)freecount--;
   sel[xi]=1;pos[xi]=(int)cur.size();cur.push_back(xi);
   uint64_t x=masks[xi];
   assign_owner(x,(int)xi);
   foreach_conflict_neighbor(x,[&](uint32_t y){chdeg(y,+1);});
  };
  auto removeword=[&](uint32_t xi){
   int idx=pos[xi];uint32_t last=cur.back();
   cur[idx]=last;pos[last]=idx;cur.pop_back();pos[xi]=-1;sel[xi]=0;
   uint64_t x=masks[xi];
   assign_owner(x,-1);
   foreach_conflict_neighbor(x,[&](uint32_t y){chdeg(y,-1);});
   if(deg[xi]==0){freecount++;freeq.push_back(xi);}
   // xi may be queued here, but callers normally mark it tabu before refill.
  };
  auto reset_to=[&](const vector<uint32_t>&cd){
   fill(deg.begin(),deg.end(),0);fill(owner.begin(),owner.end(),-1);fill(pos.begin(),pos.end(),-1);
   fill(sel.begin(),sel.end(),0);fill(tabu.begin(),tabu.end(),-1000000000);fill(seen.begin(),seen.end(),0);
   cur.clear();freeq.clear();freecount=V;stamp=0;
   for(uint32_t x:cd)addword(x);
  };
  auto blockers_of=[&](uint32_t xi){
   uint64_t x=masks[xi];vector<uint32_t> out;
   foreach_tsub(x,[&](uint64_t sub){
    int ow=owner[rankcomb_mask(sub)];
    if(ow>=0){
     bool dup=false;for(uint32_t z:out)if((int)z==ow){dup=true;break;}
     if(!dup)out.push_back((uint32_t)ow);
    }
   });
   return out;
  };

  reset_to(init);
  // The initial hosted codes are maximal. If freecount disagrees it is a state bug, but continue after reporting.
  if(freecount)cerr<<"warning initial freecount "<<freecount<<" tid "<<tid<<"\n";
  vector<uint32_t> bestcode=cur;int bestlocal=cur.size();
  double t0=omp_get_wtime();uint64_t iter=0,sw1=0,force=0,refills=0,mismatch=0;int sincebest=0;
  uniform_int_distribution<uint32_t> vdist(0,V-1);
  while(omp_get_wtime()-t0<tl){
   ++iter;
   // Insert currently free, non-tabu vertices discovered by recent removals.
   while(!freeq.empty()){
    uint32_t cand=freeq.back();freeq.pop_back();
    if(!sel[cand]&&deg[cand]==0&&tabu[cand]<(int)iter){
     addword(cand);refills++;
    }
   }
   int cursz=(int)cur.size();
   if(cursz>bestlocal){
    bestlocal=cursz;sincebest=0;bestcode=cur;
    #pragma omp critical
    if(cursz>globalbest){
     globalbest=cursz;globalcode=cur;
     cerr<<"NEWBEST "<<cursz<<" tid "<<tid<<" iter "<<iter<<" time "<<(omp_get_wtime()-t0)<<" sw1 "<<sw1<<" force "<<force<<" refills "<<refills<<"\n";
     ofstream out(prefix+".best.txt");out<<"# walk_d4_guided improved n="<<n<<" w="<<w<<" size="<<cursz<<"\n";for(uint32_t z:globalcode)out<<maskbits(masks[z],n)<<"\n";
    }
   }else ++sincebest;

   // Guided sample: choose a selected word, then a random one-bit swap. Every d=4
   // conflict is such a neighbor, so this makes rare cost-1/2 plateau moves discoverable.
   uint32_t choice=0;int bestcost=INT_MAX,ties=0;bool any=false;
   int sample=SAMPLE;
   if(sincebest>20000)sample*=4;
   for(int q=0;q<sample&&!cur.empty();q++){
    uint32_t base=cur[rng()%cur.size()];uint64_t x=masks[base];
    int ones[32],zeros[64],m1=0,m0=0;
    for(int b=0;b<n;b++)if(x>>b&1)ones[m1++]=b;else zeros[m0++]=b;
    int ai=rng()%m1,bi=rng()%m0;
    uint64_t y=x^(1ULL<<ones[ai])|(1ULL<<zeros[bi]);
    uint32_t cand=rankcomb_mask(y);
    if(sel[cand]||tabu[cand]>=(int)iter)continue;
    int cost=deg[cand];
    if(cost==0)continue;
    if(!any||cost<bestcost){any=true;bestcost=cost;choice=cand;ties=1;}
    else if(cost==bestcost){++ties;if((rng()%ties)==0)choice=cand;}
    if(bestcost==1&&(rng()&15)==0)break;
   }
   bool accept=false;
   if(any){
    if(bestcost==1)accept=true;
    else if(bestcost==2&&(int)(rng()%100)<force2pct)accept=true;
    else if(bestcost==3&&(int)(rng()%100)<force3pct)accept=true;
   }
   if(accept){
    vector<uint32_t> conf=blockers_of(choice);
    if((int)conf.size()!=deg[choice]){
     mismatch++;
     if((mismatch&15)==1)cerr<<"mismatch tid "<<tid<<" choice "<<choice<<" deg "<<deg[choice]<<" conf "<<conf.size()<<" iter "<<iter<<"\n";
     reset_to(bestcode);continue;
    }
    for(uint32_t x:conf){removeword(x);tabu[x]=iter+20+(rng()%100);}
    if(!sel[choice]&&deg[choice]==0)addword(choice);
    else{
     // The insertion ought to be clean after exactly its blockers are removed. If not, resynchronize.
     cerr<<"badinsert tid "<<tid<<" iter "<<iter<<" choicedeg "<<deg[choice]<<" sel "<<(int)sel[choice]<<"\n";reset_to(bestcode);continue;
    }
    if(bestcost==1)sw1++;else force++;
   }else if(sincebest>100000){
    // Perturb by removing a small random chunk, then continue.
    int r=3+(rng()%10);
    for(int q=0;q<r&&!cur.empty();q++){
     uint32_t x=cur[rng()%cur.size()];
     if(sel[x]){removeword(x);tabu[x]=iter+10+(rng()%40);}
    }
    sincebest=0;
   }
  }
  #pragma omp critical
  cerr<<"tid "<<tid<<" iter "<<iter<<" bestlocal "<<bestlocal<<" sw1 "<<sw1<<" force "<<force<<" refills "<<refills<<" mismatch "<<mismatch<<"\n";
 }
 cerr<<"FINALBEST "<<globalbest<<"\n";
 ofstream out(prefix+".final.txt");out<<"# walk_d4_guided final size="<<globalbest<<"\n";for(uint32_t z:globalcode)out<<maskbits(masks[z],n)<<"\n";
 cout<<globalbest<<"\n";
}
