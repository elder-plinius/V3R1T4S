// No dihedral pruning. Independent family generation over the second input.
// Greedily place candidates into bins of mutually intersecting teams.
// A feasible extension has distinct bin numbers. Split by its last element.
#include <algorithm>
#include <array>
#include <iostream>
#include <fstream>
#include <vector>
#include <numeric>
#include <cassert>
#include <chrono>
#include <cstdlib>
#include <cstdint>
#include <cstring>
using namespace std;
const int M=840;
using Team=array<unsigned char,7>;
using Id=uint16_t;
Team t[M];
unsigned char share[M][M];
struct Frame {
 Id queue[M], bybin[M], head[M+1], next[M], label[M];
 int used;
};
Frame stackbuf[21];
int depthGoal;
long long ctr[21],npack;
Id path[21];
ofstream output;
auto start=chrono::steady_clock::now();
double seconds(){return chrono::duration<double>(chrono::steady_clock::now()-start).count();}
void deliver(){
 for(int i=0;i<depthGoal;i++){if(i)output<<' ';output<<path[i];}output<<'\n';npack++;
}
template<bool Root>
void extend(int level,int size){
 int need=depthGoal-level;
 ctr[level]++;
 auto&f=stackbuf[level];
 auto &child=stackbuf[level+1];
 int bins=0;
 // First-fit in descending static degree, re-using parent bin order
 for(int j=0;j<size;j++){
  Id u=f.queue[j];
  int b=1;
  for(;b<=bins;b++){
   int h=f.head[b];
   while(h>=0 && share[u][f.queue[h]])h=(int16_t)f.next[h];
   if(h<0)break;
  }
  if(b>bins){bins++;f.head[b]=65535;}
  f.next[j]=f.head[b];f.head[b]=j;
  if(bins+size-j-1<need)return;
 }
 if(bins<need)return;
 int n=0,base=-1;
 for(int j=1;j<=bins;j++){
  if(j==need)base=n;
  int l=n;
  for(int h=f.head[j];h!=65535;h=f.next[h]){
   f.bybin[n]=f.queue[h];f.label[n++]=j;
  }
  reverse(f.bybin+l,f.bybin+n);
 }
 assert(n==size&&base>=0);
 for(int i=n-1;i>=base;i--){
  int x=f.bybin[i];path[level]=x;
  if(need==1){deliver();continue;}
  int cnt=0;
  for(int j=0;j<i;j++){
   int y=f.bybin[j];
   child.queue[cnt]=y;cnt+=!share[x][y];
  }
  if(cnt>=need-1)extend<false>(level+1,cnt);
  if(Root){
   output.flush();
   long long total=accumulate(ctr,ctr+21,0LL);
   cout<<"remaining "<<i-base<<" pivot "<<x<<" seconds "<<seconds()<<" calls "<<total<<" packs "<<npack<<endl;
  }
 }
}
int main(int argc,char**argv){
 assert(argc==5);
 ifstream data(argv[1],ios::binary);assert(data.read((char*)t,sizeof t));assert(data.peek()==EOF);
 output.open(argv[2]);assert(output);
 depthGoal=atoi(argv[3]);assert(depthGoal<=19&&depthGoal>1);
 int count=atoi(argv[4]);assert(count<=M&&count>0);
 vector<int>d(count,0);auto &s=stackbuf[0];
 for(int i=0;i<count;i++){
  s.queue[i]=i;
  for(int j=0;j<count;j++){
   for(int q:t[i])if(find(t[j].begin(),t[j].end(),q)!=t[j].end()){share[i][j]=1;break;}
   d[i]+=!share[i][j];
  }
 }
 // Smallest-last order
 vector<bool> moved(count,false);
 for(int j=count-1;j>=0;j--){
  int x=-1;
  for(int i=0;i<count;i++)if(!moved[i]&&(x<0||d[i]<d[x]))x=i;
  s.queue[j]=x;moved[x]=true;
  for(int y=0;y<count;y++)if(!share[x][y])--d[y];
 }
 cout<<"start "<<count<<" target "<<depthGoal<<endl;
 extend<true>(0,count);
 cout<<"completed "<<npack<<" in "<<seconds()<<" visits";for(int i=0;i<depthGoal;i++)cout<<" "<<ctr[i];cout<<endl;
 output.close();assert(output.good());
}
