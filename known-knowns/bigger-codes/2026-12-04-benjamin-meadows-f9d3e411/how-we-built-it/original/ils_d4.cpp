#include <bits/stdc++.h>
#include <omp.h>
using namespace std;

static inline uint64_t binom(int n,int k){if(k<0||k>n)return 0;if(k>n-k)k=n-k;uint64_t r=1;for(int i=1;i<=k;++i)r=r*(n-k+i)/i;return r;}
static inline uint64_t gosper_next(uint64_t x){uint64_t c=x&-x,r=x+c;return (((r^x)>>2)/c)|r;}
static vector<uint64_t> parsecode(const string&fn,int n,int w){
 ifstream in(fn);vector<uint64_t>code;string line;bool base16=false;
 while(getline(in,line)){size_t aa=line.find_first_not_of(" \t\r\n");if(aa==string::npos)continue;line=line.substr(aa);size_t bb=line.find_last_not_of(" \t\r\n");line=line.substr(0,bb+1);if(line.empty()||line[0]=='#')continue;if(line.rfind("$BASE=16",0)==0){base16=true;continue;}if(line[0]=='$'||line[0]=='('||line=="..")continue;bool isbin=all_of(line.begin(),line.end(),[](char c){return c=='0'||c=='1';});uint64_t x=0;if(isbin&&(int)line.size()==n){for(int i=0;i<n;++i)if(line[i]=='1')x|=1ULL<<i;}else if(base16&&all_of(line.begin(),line.end(),[](char c){return isxdigit((unsigned char)c);}))x=stoull(line,nullptr,16);else continue;if(__builtin_popcountll(x)==w)code.push_back(x);}
 return code;
}
static string maskbits(uint64_t x,int n){string s(n,'0');for(int i=0;i<n;++i)if(x>>i&1)s[i]='1';return s;}

int main(int argc,char**argv){
 if(argc<7){cerr<<"usage: ils_d4 n w input outprefix seconds [perturb]\n";return 2;}
 int n=atoi(argv[1]),w=atoi(argv[2]);string input=argv[3],prefix=argv[4];double timelimit=atof(argv[5]);int pertbase=argc>6?atoi(argv[6]):12;
 vector<uint64_t> init=parsecode(input,n,w);
 uint64_t total=binom(n,w);vector<uint64_t> all;all.reserve(total);uint64_t x=(1ULL<<w)-1;
 for(uint64_t z=0;z<total;++z){all.push_back(x);if(z+1<total)x=gosper_next(x);}
 int V=all.size();int baseM=init.size();
 cerr<<"V "<<V<<" initial "<<baseM<<"\n";
 int nth=omp_get_max_threads();
 int globalbest=baseM;vector<uint64_t> globalbestcode=init;
 #pragma omp parallel
 {
  int tid=omp_get_thread_num();
  mt19937 rng(1234567+tid*100003+time(0));
  vector<uint64_t> order=all;
  shuffle(order.begin(),order.end(),rng);
  vector<int> posmask(1<<n);
  // state arrays
  vector<uint8_t> cov(1ULL<<n,0),incode(1ULL<<n,0);
  vector<uint64_t> cur;
  auto addword=[&](uint64_t x){incode[x]=1;cur.push_back(x);for(uint64_t u=x;u;u&=u-1){uint64_t b=u&-u;cov[x^b]++;}};
  auto removeword=[&](uint64_t x){incode[x]=0;for(uint64_t u=x;u;u&=u-1){uint64_t b=u&-u;cov[x^b]--;}};
  auto reset_to=[&](const vector<uint64_t>&cd){fill(cov.begin(),cov.end(),0);fill(incode.begin(),incode.end(),0);cur.clear();for(uint64_t z:cd)addword(z);};
  reset_to(init);
  vector<uint64_t> incumbent=cur;
  int bestlocal=cur.size();
  uint64_t iter=0;double t0=omp_get_wtime();int stagn=0;
  while(omp_get_wtime()-t0<timelimit){
    ++iter;
    // perturb incumbent by removing a random chunk; occasionally restart from initial
    if((stagn>2000 && (rng()&3)==0) || incumbent.empty()) reset_to(init); else reset_to(incumbent);
    int r=pertbase + (rng()% (pertbase*4+1));
    if((rng()%100)==0)r*=4;
    r=min(r,(int)cur.size());
    for(int q=0;q<r;++q){
      int idx=rng()%cur.size();uint64_t y=cur[idx];cur[idx]=cur.back();cur.pop_back();removeword(y);
    }
    // greedy refill in random cyclic shifts of several pre-shuffled orders; reshuffle occasionally
    if((iter%64)==1)shuffle(order.begin(),order.end(),rng);
    int start=rng()%V;
    for(int z=0;z<V;++z){
      uint64_t cand=order[(start+z)%V];
      if(incode[cand])continue;
      bool ok=true;
      for(uint64_t u=cand;u;u&=u-1){uint64_t b=u&-u;if(cov[cand^b]){ok=false;break;}}
      if(ok)addword(cand);
    }
    int sz=cur.size();
    if(sz>=bestlocal){
      if(sz>bestlocal)stagn=0;
      bestlocal=sz;incumbent=cur;
      #pragma omp critical
      {
        if(sz>globalbest){
          globalbest=sz;globalbestcode=cur;
          cerr<<"newbest "<<sz<<" thread "<<tid<<" iter "<<iter<<" time "<<(omp_get_wtime()-t0)<<"\n";
          ofstream out(prefix+".best.txt");
          out<<"# ILS improved n="<<n<<" w="<<w<<" size="<<sz<<"\n";
          for(uint64_t v:cur)out<<maskbits(v,n)<<"\n";
        }
      }
    }else ++stagn;
  }
  #pragma omp critical
  cerr<<"thread "<<tid<<" iters "<<iter<<" bestlocal "<<bestlocal<<"\n";
 }
 cerr<<"FINALBEST "<<globalbest<<"\n";
 ofstream out(prefix+".final.txt");
 out<<"# ILS final n="<<n<<" w="<<w<<" size="<<globalbest<<"\n";
 for(uint64_t v:globalbestcode)out<<maskbits(v,n)<<"\n";
 cout<<globalbest<<"\n";
}
