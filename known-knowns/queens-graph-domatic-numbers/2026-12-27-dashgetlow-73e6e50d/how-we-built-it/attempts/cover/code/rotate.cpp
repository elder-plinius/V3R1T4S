#include <algorithm>
#include <vector>
#include <array>
#include <cstdio>
#include <cassert>
#include <random>
using namespace std;
using U=unsigned long long;
using B=__uint128_t;
using V=vector<int>;
int rot(int x){return x%12*12+11-x/12;}
V turn(V a,int s){for(int&i:a)for(int t=0;t<s;t++)i=rot(i);sort(a.begin(),a.end());return a;}
int ord;
struct Item{B m;V a;int f;};
vector<Item> items[13];vector<Item> fixed8;
int id[144],dim;
B full;
long long nodes=0, cap;int found;
vector<V> pick;
void load(int k){
 char file[80];snprintf(file,sizeof(file),"data/n12-k%d.bin",k);FILE*f=fopen(file,"rb");assert(f);
 unsigned char b[12];
 while(fread(b,1,k,f)==(size_t)k){
  V a(b,b+k);B m=0;for(int x:a)m|=B(1)<<id[x];
  if(ord==2&&k==8&&turn(a,2)==a)fixed8.push_back({m,a,1});
  if(__builtin_popcountll(m)+__builtin_popcountll(m>>64)!=k)continue;
  bool keep=true;for(int s=4/ord;s<4;s+=4/ord)if(turn(a,s)<a)keep=false;
  if(keep)items[k].push_back({m,a,ord});
 }
 fclose(f);
 printf("k %d eligible %zu invariant8 %zu\n",k,items[k].size(),fixed8.size());
}
void push(const Item&i){for(int s=0;s<i.f;s++)pick.push_back(turn(i.a,s*4/i.f));}
void save(const char*name,int k){
 assert((int)pick.size()==k);
 int a[144];fill(a,a+144,-1);
 for(int i=0;i<k;i++)for(int x:pick[i]){assert(a[x]<0);a[x]=i;}
 FILE*f=fopen(name,"w");assert(f);
 for(int i=0;i<144;i++){assert(a[i]>=0);fprintf(f,"%d%c",a[i],i%12==11?'\n':' ');}
 fclose(f);found++;
 printf("complete %s nodes %lld\n",name,nodes);fflush(stdout);
}
int residuals=0,best=99;
void quarter(int i,int d,B used){
 nodes++;
 if(!d){
  residuals++;int near=8;bool ok=false;
  for(auto&t:items[8]){
   int dist=__builtin_popcountll(t.m&used);near=min(near,dist);
   if(!dist){ok=true;break;}
  }
  best=min(best,near);
  printf("residual %d missing orbits %d\n",residuals,near);
  if(ok)for(auto&t:items[8])if(!(t.m&used)){push(t);save("attempts/cover/quarter20.txt",20);pick.resize(16);break;}
  return;
 }
 auto&q=items[7];
 for(;i<(int)q.size();i++)if(!(used&q[i].m)){
  push(q[i]);quarter(i+1,d-1,used|q[i].m);pick.resize(pick.size()-4);
 }
}
int low(B x){return U(x)?__builtin_ctzll(x):64+__builtin_ctzll(x>>64);}
V edges[72];long long trials=0,local=0;int depth=0;
bool close(B left,int d,int k,const char*name){
 ++nodes;if(++local>cap)return false;
 if(!left){assert(!d);save(name,k);return true;}
 depth=max(depth,(int)pick.size());
 auto &v=items[8];
 int mn=1000000,p=-1;
 for(B a=left;a;a&=a-1){
  int x=low(a),cnt=0;
  for(int i:edges[x])if(!(v[i].m&~left)&&++cnt>=mn)break;
  if(cnt<mn){if(!cnt)return false;mn=cnt;p=x;}
 }
 for(int i:edges[p]){
  auto &t=v[i];
  if(t.m&~left)continue;
  push(t);
  if(close(left^t.m,d-1,k,name))return true;
  pick.resize(pick.size()-ord);
  if(local>cap)return false;
 }
 return false;
}
int main(int argc,char**argv){
 ord=atoi(argv[1]);assert(ord==1||ord==2||ord==4);
 mt19937 rng(atoi(argv[2]));cap=atoll(argv[3]);
 fill(id,id+144,-1);
 for(int i=0;i<144;i++)if(id[i]<0){int y=i;for(int j=0;j<ord;j++){id[y]=dim;for(int z=0;z<4/ord;z++)y=rot(y);}dim++;}
 if(ord==1){puts("use separate free solver");return 1;}
 full=(B(1)<<dim)-1;load(7);load(8);
 if(ord==4){quarter(0,4,0);printf("quarter checks %d best %d hits %d\n",residuals,best,found);return 0;}
 int k=atoi(argv[4]),n7=4*k-72,n8=k/2-n7;
 for(int t=0;t<atoi(argv[5]);t++){
  pick.clear();B used=0;
  if(k%2){auto&f=fixed8[rng()%fixed8.size()];push(f);used=f.m;}
  auto &g=items[7];shuffle(g.begin(),g.end(),rng);int l=0;
  for(auto&i:g)if(!(i.m&used)){push(i);used|=i.m;if(++l==n7)break;}
  if(l<n7)continue;
  for(auto&x:edges)x.clear();
  auto &v=items[8];
  for(int i=0;i<(int)v.size();i++)if(!(v[i].m&used))for(B z=v[i].m;z;z&=z-1)edges[low(z)].push_back(i);
  trials++;local=0;
  if(close(full^used,n8,k,argv[6]))break;
  if(trials%500==0){printf("step %d trials %lld nodes %lld max-picked %d\n",t,trials,nodes,depth);fflush(stdout);}
 }
 printf("trials %lld nodes %lld max-picked %d hits %d\n",trials,nodes,depth,found);
}
