#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <chrono>
#include <map>
#include <vector>
#include <numeric>
using namespace std;
using U=unsigned long long;
const int N=840,W=14;
using T=array<unsigned char,7>;
T a[N];bool clash[N][N];
int g[8][N];int p[20],ranks[N],order[N];
U adj[N][W];
long long countByDepth[21],solutions;
int first,last,goal,mode;
FILE*out;
auto began=chrono::steady_clock::now();
T moveTeam(T t,int i){
 for(auto&x:t){if(i&4)x=(x/12)*12+11-x%12;for(int j=0;j<(i&3);j++)x=x%12*12+11-x/12;}
 sort(t.begin(),t.end());return t;
}
void hit(){
 ++solutions;
 if(out)fwrite(p,sizeof(int),goal,out);
}
template<int L> void search(U *v,int d){
 ++countByDepth[d];
 int need=goal-d;
 // cover need-1 independent color classes, then branch on all uncolored vertices
 U c[L],q[L];for(int i=0;i<L;++i)c[i]=v[i];
 int lo=0;
 for(int j=1;j<need;++j){
  while(lo<L&&!c[lo])lo++;
  if(lo==L)return;
  for(int t=lo;t<L;t++)q[t]=c[t];
  for(int i=lo;i<L;++i)while(q[i]){
   int x=__builtin_ctzll(q[i]);int u=64*i+x;
   c[i]^=U(1)<<x;q[i]&=q[i]-1;
   for(int t=i;t<L;t++)q[t]&=~adj[u][t];
  }
 }
 for(int i=L-1;i>=lo;i--)while(c[i]){
  int x=63-__builtin_clzll(c[i]);int u=i*64+x;
  c[i]^=U(1)<<x;v[i]^=U(1)<<x;
  p[d]=order[u];
  if(need==1){hit();continue;}
  U w[L];int n=0;
  for(int t=0;t<L;t++){w[t]=v[t]&adj[u][t];n+=__builtin_popcountll(w[t]);}
  if(n>=need-1)search<L>(w,d+1);
 }
}
int main(int argc,char**argv){
 goal=atoi(argv[1]);first=atoi(argv[2]);last=atoi(argv[3]);mode=atoi(argv[4]);
 if(argc>5)out=fopen(argv[5],"wb");
 FILE*f=fopen("data/n12-k7.bin","rb");assert(f&&fread(a,7,N,f)==N);fclose(f);
 map<T,int> idx;for(int i=0;i<N;i++)idx[a[i]]=i;
 for(int i=0;i<N;i++){
  for(int h=0;h<8;h++)g[h][i]=idx.at(moveTeam(a[i],h));
  for(int j=0;j<N;j++)for(int x:a[i])for(int y:a[j])clash[i][j]|=x==y;
 }
 // D4 orbit elimination in minimum compatibility degree order
 vector<int>roots;int degree[N]={},used[N]={},q=N;
 for(int i=0;i<N;i++)for(int j=0;j<N;j++)degree[i]+=!clash[i][j];
 while(q){
  int x=-1;for(int i=0;i<N;i++)if(!used[i]&&(x<0||(mode==1?degree[i]>degree[x]:degree[i]<degree[x])))x=i;
  roots.push_back(x);
  for(int h=0;h<8;h++){int y=g[h][x];if(used[y])continue;
   used[y]=1;order[--q]=y;ranks[y]=q;
   for(int j=0;j<N;j++)degree[j]-=!clash[j][y];
  }
 }
 for(int i=0;i<N;i++)for(int j=0;j<N;j++)if(!clash[order[i]][order[j]])adj[i][j/64]|=U(1)<<(j%64);
 printf("roots %zu goal %d mode %d\n",roots.size(),goal,mode);fflush(stdout);
 for(int r=first;r<last&&r<(int)roots.size();r++){
  p[0]=roots[r];int x=ranks[p[0]];int lim=x/64;
  U v[W]={};for(int i=0;i<lim;i++)v[i]=adj[x][i];v[lim]=adj[x][lim]&((U(1)<<(x%64))-1);
  // x is first removed in its orbit, so every other member is eligible
  memset(countByDepth,0,sizeof countByDepth);
  long long pre=solutions;
  if(lim<4)search<4>(v,1);else if(lim<8)search<8>(v,1);else search<14>(v,1);
  printf("root %d x %d n %d sec %.3f hits %lld nodes",r,p[0],x,chrono::duration<double>(chrono::steady_clock::now()-began).count(),solutions-pre);
  for(int i=1;i<goal;i++)printf(" %lld",countByDepth[i]);
  puts("");fflush(stdout);if(out)fflush(out);
 }
 printf("hits total %lld\n",solutions);
}
