#include <algorithm>
#include <array>
#include <chrono>
#include <climits>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <string>
#include <utility>
#include <vector>
using namespace std;
static inline uint64_t splitmix64(uint64_t &x){uint64_t z=(x+=0x9e3779b97f4a7c15ULL);z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;return z^(z>>31);}
struct RNG{uint64_t s;RNG(uint64_t x=1):s(x){}uint32_t next(){return (uint32_t)(splitmix64(s)>>32);}uint32_t below(uint32_t n){return next()%n;}double uniform(){return (next()+0.5)/4294967296.0;}};
// Solve the quotient coset graph for N(3,11,3) construction from Brouwer HTML comment.
const int A[6][5]={{1,1,0,0,0},{1,0,1,0,0},{0,1,1,0,0},{2,1,1,0,0},{1,2,1,0,0},{1,1,2,0,0}};

int main(int argc,char**argv){
 int target=56;double seconds=30;uint64_t seed=1;string outfile="cosets.txt";
 for(int i=1;i<argc;i++){string a=argv[i];auto need=[&](){return string(argv[++i]);};if(a=="--target")target=stoi(need());else if(a=="--seconds")seconds=stod(need());else if(a=="--seed")seed=stoull(need());else if(a=="--out")outfile=need();}
 // enumerate base ternary words (6 information digits + 5 redundancy digits)
 vector<array<int,11>> base;
 for(int num=0;num<729;num++){
  int x=num;array<int,11> w{};int u[6];
  for(int i=5;i>=0;i--){u[i]=x%3;x/=3;}
  for(int i=0;i<6;i++)w[i]=u[i];
  for(int j=0;j<5;j++){int s=0;for(int i=0;i<6;i++)s=(s+u[i]*A[i][j])%3;w[6+j]=s;}
  base.push_back(w);
 }
 // coset min weight for each suffix z (ternary redundancy label), representative first six zeros.
 vector<int> zmin(243,99);
 for(int znum=0;znum<243;znum++){
  int x=znum,z[5];for(int i=4;i>=0;i--){z[i]=x%3;x/=3;}
  for(auto &bw:base){
   int wt=0;for(int i=0;i<6;i++)wt+=bw[i]!=0;
   for(int j=0;j<5;j++)wt+=((bw[6+j]+z[j])%3)!=0;
   if(wt<zmin[znum])zmin[znum]=wt;
  }
 }
 int V=8*243;vector<vector<int>> adj(V);adj.assign(V,{});
 auto zdigits=[&](int znum){array<int,5>z;for(int i=4;i>=0;i--){z[i]=znum%3;znum/=3;}return z;};
 vector<array<int,5>> zdigs(243);for(int z=0;z<243;z++)zdigs[z]=zdigits(z);
 auto zindex=[&](array<int,5> z){int x=0;for(int a:z)x=x*3+a;return x;};
 // labels: bm*243+z. Difference in binary part plus ternary coset minimum.
 for(int a=0;a<V;a++){
  int bm1=a/243,z1=a%243;
  for(int b=a+1;b<V;b++){
   int bm2=b/243,z2=b%3==z1%3?z1:0; // overwritten below
   z2=b%243;
   array<int,5> dz;for(int t=0;t<5;t++)dz[t]=(zdigs[z1][t]-zdigs[z2][t]+9)%3;
   int cost=__builtin_popcount((unsigned)(bm1^bm2))+zmin[zindex(dz)];
   if(cost<3){adj[a].push_back(b);adj[b].push_back(a);}
  }
 }
 int E=0;for(auto &v:adj)E+=v.size();E/=2;
 cerr<<"built coset graph V="<<V<<" E="<<E<<" target="<<target<<"\n";

 // --- variable-size ARW-style independent-set search ---
 RNG rng(seed);
 {
 vector<int> cnt2(V,0),pos2(V,-1),S;vector<char> in2(V,0);
 auto add=[&](int x){if(in2[x])return;in2[x]=1;pos2[x]=S.size();S.push_back(x);for(int y:adj[x])cnt2[y]++;};
 auto rem=[&](int x){if(!in2[x])return;int pp=pos2[x],z=S.back();S[pp]=z;pos2[z]=pp;S.pop_back();pos2[x]=-1;in2[x]=0;for(int y:adj[x])cnt2[y]--;};
 // random greedy initial
 vector<int> ord(V);iota(ord.begin(),ord.end(),0);for(int i=V-1;i>0;i--)swap(ord[i],ord[rng.below(i+1)]);
 for(int x:ord)if(cnt2[x]==0)add(x);
 vector<int> bestS=S;
 auto greedyfill=[&](){vector<int> oo(V);iota(oo.begin(),oo.end(),0);for(int i=V-1;i>0;i--)swap(oo[i],oo[rng.below(i+1)]);for(int x:oo)if(!in2[x]&&cnt2[x]==0)add(x);};
 auto tt0=chrono::steady_clock::now();long long mv=0;int since=0;
 double arwtime=seconds/2;
 while(chrono::duration<double>(chrono::steady_clock::now()-tt0).count()<arwtime && (int)bestS.size()<target){
  greedyfill();
  if((int)S.size()>=target){bestS=S;break;}
  // pick selected vertex with one-tight neighbor
  int selx=-1;vector<int> tight;
  for(int tr=0;tr<64;tr++){
   int z=S[rng.below(S.size())];tight.clear();
   for(int y:adj[z])if(!in2[y]&&cnt2[y]==1)tight.push_back(y);
   if(!tight.empty()){selx=z;break;}
  }
  if(selx<0){for(int z=0;z<3&&!S.empty();z++)rem(S[rng.below(S.size())]);mv++;continue;}
  int x=tight[rng.below(tight.size())];rem(selx);add(x);mv++;
  if((int)S.size()>(int)bestS.size()){bestS=S;since=0;cerr<<"ARW best "<<bestS.size()<<" mv "<<mv<<"\n";}else since++;
  if(since>200000){S.clear();fill(in2.begin(),in2.end(),0);fill(cnt2.begin(),cnt2.end(),0);fill(pos2.begin(),pos2.end(),-1);for(int z:bestS)add(z);since=0;}
 }
 cerr<<"ARW final best="<<bestS.size()<<" moves="<<mv<<"\n";
 if((int)bestS.size()>=target){
  ofstream fo(outfile);for(int x:bestS)fo<<(x/243)<<" "<<(x%243)<<"\n";
  cerr<<"SUCCESS_ARW wrote "<<outfile<<"\n";return 0;
 }
 }
 // fixed-M min-conflict / annealing using incremental cnt
 vector<int> sel,pos(V,-1),cnt(V,0),tabu(V,-1);vector<char> inS(V,0);
 while((int)sel.size()<target){int x=rng.below(V);if(!inS[x]){inS[x]=1;pos[x]=sel.size();sel.push_back(x);for(int y:adj[x])cnt[y]++;}}
 long long total=0;for(int x:sel)total+=cnt[x];total/=2;
 long long iter=0,best=total;auto t0=chrono::steady_clock::now();
 while(true){
  double el=chrono::duration<double>(chrono::steady_clock::now()-t0).count();if(el>seconds)break;
  if(total==0)break;
  // pick conflicted selected
  int oi=-1,bc=-1;for(int t=0;t<20;t++){int z=rng.below(target);if(cnt[sel[z]]>bc){bc=cnt[sel[z]];oi=z;}if(bc>0&&(rng.next()&1))break;}
  if(bc<=0){for(int z=0;z<target;z++)if(cnt[sel[z]]>0){oi=z;break;}}
  if(oi<0)break;
  int out=sel[oi],cOut=cnt[out];
  // remove counts
  for(int y:adj[out])cnt[y]--;
  int bestx=-1,bestc=INT_MAX;
  int R=64;
  for(int z=0;z<R;z++){
   int x=rng.below(V);if(inS[x]||tabu[x]>(int)iter)continue;
   if(cnt[x]<bestc||(cnt[x]==bestc&&(rng.next()&1))){bestc=cnt[x];bestx=x;if(bestc==0)break;}
  }
  if(bestx<0)bestx=out;
  sel[oi]=bestx;inS[out]=0;inS[bestx]=1;
  int cNew=cnt[bestx];for(int y:adj[bestx])cnt[y]++;
  total+=(long long)cNew-cOut;tabu[out]=iter+5+rng.below(20);iter++;
  if(total<best){best=total;}
  // random kick if stuck long
  if((iter%2000000)==0 && total>0){
   // no-op; tabu/random walk is enough here
  }
 }
 double el=chrono::duration<double>(chrono::steady_clock::now()-t0).count();
 cerr<<"total="<<total<<" best="<<best<<" iter="<<iter<<" elapsed="<<el<<"\n";
 if(total==0){
  // write selected coset labels
  ofstream fo(outfile);for(int x:sel)fo<<(x/243)<<" "<<(x%243)<<"\n";
  cerr<<"SUCCESS wrote "<<outfile<<"\n";return 0;
 }
 return 1;
}
