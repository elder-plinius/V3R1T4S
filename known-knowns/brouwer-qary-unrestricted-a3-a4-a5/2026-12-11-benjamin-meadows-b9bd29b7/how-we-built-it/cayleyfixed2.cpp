// Fast fixed-size conflict-minimizing tabu search for cliques in the good-syndrome
// Cayley compatibility graph of a ternary linear code.  The zero syndrome is implicit;
// targettotalK includes it.  A zero-energy state is expanded to a full coset-union code.
// usage: cayleyfixed2 GENFILE d seed iterations outfile targettotalK [supercodeGEN|-] [patience] [kick] [initmode] [cacheprefix|-] [uphill]
#include "gf3util.h"

struct LinearCode{
 int n=0,k=0;vector<vector<int>> rows,H;vector<int> pivots,freecols;int minweight=-1;
};
static bool readgen(const string&path,LinearCode&C){
 ifstream in(path);if(!in)return false;string line;
 while(getline(in,line)){
  if(line.empty()||line[0]=='#')continue;istringstream ss(line);string tok;
  while(ss>>tok){vector<int>r;for(char ch:tok){if(ch<'0'||ch>'2')return false;r.push_back(ch-'0');}
   if(r.empty())continue;if(C.n==0)C.n=(int)r.size();if((int)r.size()!=C.n)return false;C.rows.push_back(r);}
 }
 C.k=(int)C.rows.size();return C.k>0&&C.n>C.k;
}
static bool analyze(LinearCode&C){
 int n=C.n,k=C.k;auto a=C.rows;vector<int>piv;int rank=0;
 for(int col=0;col<n&&rank<k;col++){
  int p=-1;for(int i=rank;i<k;i++)if(a[i][col]){p=i;break;}if(p<0)continue;
  swap(a[p],a[rank]);int inv=a[rank][col]==1?1:2;
  for(int j=0;j<n;j++)a[rank][j]=a[rank][j]*inv%3;
  for(int i=0;i<k;i++)if(i!=rank&&a[i][col]){
   int z=a[i][col];for(int j=0;j<n;j++){a[i][j]=(a[i][j]-z*a[rank][j])%3;if(a[i][j]<0)a[i][j]+=3;}
  }
  piv.push_back(col);rank++;
 }
 if(rank!=k)return false;C.pivots=piv;vector<char>ip(n,0);for(int x:piv)ip[x]=1;
 for(int j=0;j<n;j++)if(!ip[j])C.freecols.push_back(j);
 int m=n-k;C.H.assign(m,vector<int>(n,0));
 for(int fi=0;fi<m;fi++){int f=C.freecols[fi];C.H[fi][f]=1;for(int j=0;j<k;j++)C.H[fi][piv[j]]=(3-a[j][f])%3;}
 for(auto&g:C.rows)for(int r=0;r<m;r++){int z=0;for(int j=0;j<n;j++)z=(z+g[j]*C.H[r][j])%3;if(z)return false;}
 int total=pow3int(k),best=n;vector<int>dig(k),cw(n);
 for(int msg=1;msg<total;msg++){
  int x=msg;for(int i=0;i<k;i++){dig[i]=x%3;x/=3;}fill(cw.begin(),cw.end(),0);
  for(int i=0;i<k;i++)if(dig[i])for(int j=0;j<n;j++)cw[j]=(cw[j]+dig[i]*C.rows[i][j])%3;
  int w=0;for(int z:cw)w+=z!=0;best=min(best,w);
 }
 C.minweight=best;return true;
}

int main(int argc,char**argv){
 if(argc<7){fprintf(stderr,"usage: cayleyfixed2 GENFILE d seed iterations outfile targettotalK [supercodeGEN|-] [patience] [kick] [initmode] [cacheprefix|-] [uphill]\n");return 2;}
 string genpath=argv[1];int d=atoi(argv[2]);uint64_t seed=strtoull(argv[3],0,10);long long iterations=atoll(argv[4]);
 string outpath=argv[5];int targettotal=atoi(argv[6]);string superpath=argc>7?argv[7]:"-";
 long long patience=argc>8?atoll(argv[8]):200000;int kicksize=argc>9?atoi(argv[9]):3;
 string initmode=argc>10?argv[10]:"seed";string cachepref=argc>11?argv[11]:"-";int uphill=argc>12?atoi(argv[12]):1;
 LinearCode C;if(!readgen(genpath,C)||!analyze(C)){fprintf(stderr,"bad generator\n");return 2;}
 int n=C.n,k=C.k,m=n-k;if(C.minweight<d){printf("BADCODE minweight=%d < d=%d\n",C.minweight,d);return 1;}
 if(m>15){fprintf(stderr,"syndrome dimension too large\n");return 2;}
 uint64_t EE=evenmask(m);size_t ts=(size_t)1<<(2*m);
 vector<uint8_t>leader(ts,255);vector<uint64_t>moves;
 for(int j=0;j<n;j++){vector<int>dg(m);for(int r=0;r<m;r++)dg[r]=C.H[r][j];uint64_t p=packdigits(dg);moves.push_back(p);moves.push_back(add3packed(p,p,EE));}
 vector<uint32_t>qv;qv.reserve(pow3int(m));leader[0]=0;qv.push_back(0);size_t head=0;
 while(head<qv.size()){uint32_t x=qv[head++];int nd=leader[x]+1;for(uint64_t mv:moves){uint64_t y=add3packed(x,mv,EE);if(leader[(size_t)y]==255){leader[(size_t)y]=nd;qv.push_back((uint32_t)y);}}}
 vector<uint32_t>good;unordered_map<uint32_t,int> id;
 for(uint32_t x:qv)if(x&&leader[x]>=d){id[x]=(int)good.size();good.push_back(x);}
 int N=(int)good.size(),T=targettotal-1,W=(N+63)/64;
 printf("CF2STATS n=%d k=%d linmin=%d m=%d syndromes=%llu good=%d targettotal=%d T=%d\n",n,k,C.minweight,m,(unsigned long long)pow3int(m),N,targettotal,T);fflush(stdout);
 if(N<T){printf("CF2RESULT impossible insufficient good vertices\n");return 1;}
 vector<uint64_t>bad;
 string cachefile=cachepref=="-"?string():cachepref+".badbin";
 bool loaded=false;
 if(!cachefile.empty()){
  ifstream in(cachefile,ios::binary);
  if(in){
   uint64_t hdr[8]={0};in.read((char*)hdr,sizeof(hdr));
   if(hdr[0]==0x4359464958474350ULL&&(int)hdr[1]==N&&(int)hdr[2]==W&&hdr[3]==(uint64_t)d&&hdr[4]==(uint64_t)n&&hdr[5]==(uint64_t)k){
    vector<uint32_t> gg(N);in.read((char*)gg.data(),(streamsize)N*4);
    if(gg==good){
     bad.assign((size_t)N*W,0);in.read((char*)bad.data(),(streamsize)bad.size()*8);
     if(in)loaded=true;
    }
   }
  }
 }
 if(!loaded){
  bad.assign((size_t)N*W,0);
  #pragma omp parallel for schedule(static)
  for(int i=0;i<N;i++){
   uint64_t*row=&bad[(size_t)i*W];
   for(int j=0;j<N;j++)if(i!=j){
    if(leader[(size_t)sub3packed(good[i],good[j],EE)]<d)row[j>>6]|=1ULL<<(j&63);
   }
  }
  if(!cachefile.empty()){
   ofstream out(cachefile,ios::binary);
   uint64_t hdr[8]={0x4359464958474350ULL,(uint64_t)N,(uint64_t)W,(uint64_t)d,(uint64_t)n,(uint64_t)k,0,0};
   out.write((char*)hdr,sizeof(hdr));out.write((char*)good.data(),(streamsize)N*4);out.write((char*)bad.data(),(streamsize)bad.size()*8);
  }
 }
 long long bedges=0;int mind=N,maxd=0;
 for(int i=0;i<N;i++){int z=0;for(int w=0;w<W;w++)z+=__builtin_popcountll(bad[(size_t)i*W+w]);bedges+=z;mind=min(mind,z);maxd=max(maxd,z);}
 bedges/=2;
 printf("CF2GRAPH badedges=%lld avgdeg=%.3f mind=%d maxd=%d cache=%d membytes=%zu\n",bedges,2.0*bedges/N,mind,maxd,(int)loaded,(size_t)N*W*8);fflush(stdout);
 auto bit=[&](int a,int b)->int{return (int)((bad[(size_t)a*W+(b>>6)]>>(b&63))&1ULL);};
 Rng rng(seed);
 vector<int>S,bestS,pos(N,-1),cnt(N,0);vector<char>in(N,0);
 auto upd=[&](int v,int delta){
  const uint64_t*row=&bad[(size_t)v*W];
  for(int w=0;w<W;w++){
   uint64_t x=row[w];
   while(x){int b=__builtin_ctzll(x);x&=x-1;cnt[w*64+b]+=delta;}
  }
 };
 int energy=0;
 auto addv=[&](int v){if(in[v])return;in[v]=1;pos[v]=(int)S.size();S.push_back(v);energy+=cnt[v];upd(v,1);};
 auto delpos=[&](int p){int u=S[p];energy-=cnt[u];in[u]=0;pos[u]=-1;int z=S.back();S[p]=z;pos[z]=p;S.pop_back();upd(u,-1);return u;};
 auto exact_energy=[&](){int e=0;for(int i=0;i<(int)S.size();i++)for(int j=i+1;j<(int)S.size();j++)e+=bit(S[i],S[j]);return e;};
 auto reset_state=[&](const vector<int>&Z){
  fill(in.begin(),in.end(),0);fill(pos.begin(),pos.end(),-1);fill(cnt.begin(),cnt.end(),0);S.clear();energy=0;
  for(int v:Z)addv(v);
 };
 auto savestate=[&](const string&tag){
  string fn=outpath+".state";
  FILE*f=fopen(fn.c_str(),"w");if(!f)return;
  fprintf(f,"# rebuild: cayleyfixed2 %s %d %llu %lld OUT %d %s %lld %d %s %s\n",genpath.c_str(),d,(unsigned long long)seed,iterations,targettotal,superpath.c_str(),patience,kicksize,initmode.c_str(),cachepref.c_str());
  fprintf(f,"# %s energy %d size %zu iterstate\n",tag.c_str(),energy,S.size());
  for(int v:bestS)fprintf(f,"%u\n",good[v]);
  fclose(f);
 };
 // Algebraic seed if requested/available.
 vector<int>seedidx;
 if(superpath!="-"){
  LinearCode SC;if(!readgen(superpath,SC)||SC.n!=n)return 2;int sk=SC.k,total=pow3int(sk);vector<int>dg(sk),cw(n);vector<uint32_t>seen;
  for(int msg=0;msg<total;msg++){
   int x=msg;for(int i=0;i<sk;i++){dg[i]=x%3;x/=3;}fill(cw.begin(),cw.end(),0);
   for(int i=0;i<sk;i++)if(dg[i])for(int j=0;j<n;j++)cw[j]=(cw[j]+dg[i]*SC.rows[i][j])%3;
   vector<int>sd(m,0);for(int r=0;r<m;r++)for(int j=0;j<n;j++)sd[r]=(sd[r]+C.H[r][j]*cw[j])%3;
   seen.push_back(packdigits(sd));
  }
  sort(seen.begin(),seen.end());seen.erase(unique(seen.begin(),seen.end()),seen.end());
  for(uint32_t x:seen)if(x){auto it=id.find(x);if(it!=id.end())seedidx.push_back(it->second);}
  printf("CF2SEED nonzero=%zu total=%zu\n",seedidx.size(),seedidx.size()+1);fflush(stdout);
 }
 auto initialize=[&](){
  reset_state({});
  vector<int> order;
  if(initmode=="seed"&&!seedidx.empty())order=seedidx;
  if(initmode=="random"||order.empty()){
   while((int)S.size()<T){int v=rng.mod(N);if(!in[v])addv(v);}
  }else{
   for(int v:order)if((int)S.size()<T&&!in[v])addv(v);
   while((int)S.size()<T){
    int bc=INT_MAX,bv=-1,ties=0;
    for(int v=0;v<N;v++)if(!in[v]){
     int c=cnt[v];
     if(c<bc){bc=c;bv=v;ties=1;}else if(c==bc&&rng.mod(++ties)==0)bv=v;
    }
    if(bv<0)break;addv(bv);
   }
  }
  energy=exact_energy();
 };
 initialize();
 bestS=S;int bestE=energy;long long bestit=0,lastimp=0;
 printf("CF2START energy=%d size=%zu mode=%s\n",energy,S.size(),initmode.c_str());fflush(stdout);
 vector<int>tabu(N,0);
 auto rebuild_best_and_kick=[&](){
  reset_state(bestS);
  int reps=max(1,kicksize);
  for(int z=0;z<reps;z++){
   int p=rng.mod((int)S.size());int uout=delpos(p);
   // Soft kick: insert the best of a small deterministic random sample rather than
   // a completely random vertex.  This diversifies without destroying the clique core.
   int bc=INT_MAX,bv=-1,ties=0;
   for(int q=0;q<48;q++){
    int v=rng.mod(N);if(in[v])continue;int c=cnt[v]-bit(uout,v);
    if(c<bc){bc=c;bv=v;ties=1;}else if(c==bc&&rng.mod(++ties)==0)bv=v;
   }
   if(bv<0)do{bv=rng.mod(N);}while(in[bv]);
   addv(bv);
  }
  fill(tabu.begin(),tabu.end(),0);
  energy=exact_energy();
 };
 long long steps=0;
 for(long long it=1;it<=iterations;it++){
  steps++;
  if(energy<bestE){bestE=energy;bestS=S;bestit=it;lastimp=it;printf("CF2BEST it=%lld energy=%d\n",it,energy);fflush(stdout);savestate("best");if(energy==0)break;}
  // Pick a selected endpoint of a current conflict.  Occasionally scan a few and use the worst.
  vector<int> badpos;badpos.reserve(T);
  for(int i=0;i<(int)S.size();i++)if(cnt[S[i]]>0)badpos.push_back(i);
  int sp;
  if(badpos.empty())sp=rng.mod((int)S.size());
  else if(rng.mod(100)<12){
   sp=badpos[0];for(int p:badpos)if(cnt[S[p]]>cnt[S[sp]])sp=p;
  }else sp=badpos[rng.mod((int)badpos.size())];
  int u=S[sp],cu=cnt[u];
  int bestv=-1,bestdelta=INT_MAX,bestav=INT_MAX,ties=0;
  int bestv_aspl=-1,bestdelta_aspl=INT_MAX,bestav_aspl=INT_MAX,tiesa=0;
  for(int v=0;v<N;v++)if(!in[v]){
   int av=cnt[v]-bit(u,v);
   int delta=av-cu;
   bool tb=tabu[v]>(int)it;
   if(!tb){
    if(delta<bestdelta){bestdelta=delta;bestv=v;bestav=av;ties=1;}
    else if(delta==bestdelta){ties++;if(rng.mod(ties)==0){bestv=v;bestav=av;}}
   }
   if(energy+delta<bestE){
    if(delta<bestdelta_aspl){bestdelta_aspl=delta;bestv_aspl=v;bestav_aspl=av;tiesa=1;}
    else if(delta==bestdelta_aspl){tiesa++;if(rng.mod(tiesa)==0){bestv_aspl=v;bestav_aspl=av;}}
   }
  }
  if(bestv_aspl>=0&&bestdelta_aspl<bestdelta){bestv=bestv_aspl;bestdelta=bestdelta_aspl;bestav=bestav_aspl;}
  if(bestv<0){fill(tabu.begin(),tabu.end(),0);continue;}
  bool accept=false;
  if(bestdelta<=0)accept=true;
  else if(uphill>=2)accept=true;
  else if(uphill==1){
   if(bestdelta==1&&rng.mod(4)==0)accept=true;
   else if(bestdelta==2&&rng.mod(25)==0)accept=true;
   else if(bestdelta<=4&&rng.mod(200)==0)accept=true;
  }else if(uphill==0){
   if(rng.mod(1000)==0&&bestdelta<=1)accept=true;
  }
  if(!accept)continue;
  int oldE=energy;
  delpos(sp);addv(bestv);
  int expected=oldE+bestdelta;
  if(energy!=expected){
   int ee=exact_energy();fprintf(stderr,"CFYMISMATCH it=%lld inc=%d expected=%d exact=%d u=%d v=%d cu=%d av=%d\n",it,energy,expected,ee,u,bestv,cu,bestav);energy=ee;
  }
  tabu[u]=(int)it+7+rng.mod(40);
  if(energy<bestE){bestE=energy;bestS=S;bestit=it;lastimp=it;printf("CF2BEST it=%lld energy=%d\n",it,energy);fflush(stdout);savestate("best");if(energy==0)break;}
  if(it-lastimp>patience){
   rebuild_best_and_kick();lastimp=it;
   printf("CF2KICK it=%lld energy=%d best=%d kick=%d\n",it,energy,bestE,kicksize);fflush(stdout);
  }
  if((it%100000)==0){
   int ee=exact_energy();
   if(ee!=energy){fprintf(stderr,"CFYENERGYMISMATCH it=%lld inc=%d exact=%d\n",it,energy,ee);energy=ee;}
   printf("CF2TRACE it=%lld energy=%d best=%d steps=%lld cu=%d delta=%d\n",it,energy,bestE,steps,cu,bestdelta);fflush(stdout);
  }
 }
 if(energy<bestE){bestE=energy;bestS=S;}
 bool ok=(bestE==0);
 printf("CF2RESULT bestenergy=%d target_nonzero=%d totaltarget=%d iterations=%lld bestit=%lld\n",bestE,T,targettotal,iterations,bestit);fflush(stdout);
 if(ok){
  vector<uint32_t>syn;syn.push_back(0);for(int v:bestS)syn.push_back(good[v]);
  bool ver=true;for(size_t i=0;i<syn.size();i++)for(size_t j=i+1;j<syn.size();j++)if(leader[(size_t)sub3packed(syn[i],syn[j],EE)]<d)ver=false;
  printf("CF2VERIFY pairwise=%d totalclique=%zu words=%llu\n",(int)ver,syn.size(),(unsigned long long)syn.size()*pow3int(k));fflush(stdout);
  if(!ver)return 3;
  vector<string>words;int totalmsg=pow3int(k);vector<int>rep(n),cw(n),dig(k);
  for(uint32_t sp:syn){
   fill(rep.begin(),rep.end(),0);auto sd=unpackdigits(sp,m);for(int r=0;r<m;r++)rep[C.freecols[r]]=sd[r];
   for(int msg=0;msg<totalmsg;msg++){
    int x=msg;for(int i=0;i<k;i++){dig[i]=x%3;x/=3;}cw=rep;
    for(int ii=0;ii<k;ii++)if(dig[ii])for(int j=0;j<n;j++)cw[j]=(cw[j]+dig[ii]*C.rows[ii][j])%3;
    string s;for(int z:cw)s.push_back(char('0'+z));words.push_back(s);
   }
  }
  sort(words.begin(),words.end());words.erase(unique(words.begin(),words.end()),words.end());
  FILE*f=fopen(outpath.c_str(),"w");if(!f){perror(outpath.c_str());return 2;}
  fprintf(f,"# rebuild: cayleyfixed2 %s %d %llu %lld OUT %d %s %lld %d %s %s\n",genpath.c_str(),d,(unsigned long long)seed,iterations,targettotal,superpath.c_str(),patience,kicksize,initmode.c_str(),cachepref.c_str());
  fprintf(f,"# generator %s coset_clique=%zu linmin=%d\n",genpath.c_str(),syn.size(),C.minweight);
  for(auto&s:words)fprintf(f,"%s\n",s.c_str());fclose(f);
  printf("CF2WROTE %s words=%zu\n",outpath.c_str(),words.size());fflush(stdout);
  return 0;
 }
 return 1;
}
