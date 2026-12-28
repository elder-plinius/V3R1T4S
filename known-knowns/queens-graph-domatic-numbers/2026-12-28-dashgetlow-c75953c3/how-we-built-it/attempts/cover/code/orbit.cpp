#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <vector>
#include <string>
using namespace std;
using W=__uint128_t;using U=unsigned long long;
using T=vector<int>;
struct Row{W mask;T t;};
int order,id[169],m;
int rot(int x){return x%13*13+12-x/13;}
T turn(T t){for(int&x:t)for(int j=0;j<4/order;j++)x=rot(x);sort(t.begin(),t.end());return t;}
int weight(W x){return __builtin_popcountll(x)+__builtin_popcountll(x>>64);}
int first(W x){assert(x);return U(x)?__builtin_ctzll(x):64+__builtin_ctzll(x>>64);}
W mask(const T&t){W z=0;for(int x:t)z|=W(1)<<id[x];return z;}
vector<Row> fix[10],freeorb[10];
void read(int k){
 char path[80];snprintf(path,80,"data/pivot-13-%d.bin",k);
 FILE*f=fopen(path,"rb");assert(f);
 unsigned char b[9];int nf=0,period2=0;
 while(fread(b,1,k,f)==size_t(k)){
  T t(b,b+k);W a=mask(t);
  if(k==9&&find(t.begin(),t.end(),84)==t.end())continue;
  T u=turn(t);
  if(t==u){++nf;fix[k].push_back({a,t});continue;}
  if(order==4&&turn(u)==t)++period2;
  if(k==9||weight(a)!=k||(a>>id[84]))continue;
  bool ok=true;
  for(int j=1;j<order;j++,u=turn(u))if(u<t)ok=false;
  if(ok)freeorb[k].push_back({a,t});
 }
 fclose(f);
 printf("order %d size %d fixed %d period2-teams %d free %zu\n",order,k,nf,period2,freeorb[k].size());
}
vector<T> chosen;string dest;
long long total,local,cap;int deep;long long depths[12];
void save(){
 int label[169];fill(label,label+169,-1);
 assert(chosen.size()==21);
 for(int i=0;i<21;i++)for(int x:chosen[i]){assert(label[x]<0);label[x]=i;}
 FILE*f=fopen(dest.c_str(),"wx");assert(f);
 for(int x=0;x<169;x++){assert(label[x]>=0);fprintf(f,"%d%c",label[x],x%13==12?'\n':' ');}
 fclose(f);
 printf("full board at %lld\n",total);
}
vector<int> incident[85];
bool rec(W left,int d){
 if(++local>cap)return false;
 ++total;++depths[d];deep=max(deep,d);
 if(!left){save();return true;}
 auto& rows=freeorb[8];
 int pivot=-1,limit=999999;
 for(W z=left;z;z&=z-1){
  int x=first(z),c=0;
  for(int i:incident[x])if(!(rows[i].mask&~left)&&++c>=limit)break;
  if(!c)return false;
  if(c<limit)pivot=x,limit=c;
 }
 assert(pivot>=0);
 for(int i:incident[pivot]){
  auto&r=rows[i];if(r.mask&~left)continue;
  T t=r.t;for(int j=0;j<order;j++,t=turn(t))chosen.push_back(t);
  if(rec(left^r.mask,d+1))return true;
  chosen.resize(chosen.size()-order);
  if(local>cap)break;
 }
 return false;
}
int main(int argc,char**argv){
 assert(argc==6);order=atoi(argv[1]);assert(order==2||order==4);
 mt19937 rng(atoi(argv[2]));cap=atoll(argv[3]);int roots=atoi(argv[4]);dest=argv[5];
 fill(id,id+169,-1);
 for(int i=0;i<169;i++)if(i!=84&&id[i]<0){
  int z=i;
  for(int j=0;j<order;j++){
   assert(id[z]<0);id[z]=m;
   for(int s=0;s<4/order;s++)z=rot(z);
  }
  assert(z==i);m++;
 }
 id[84]=m++;
 assert((m-1)*order==168);
 for(int k:{7,8,9})read(k);
 auto&rows=freeorb[8];shuffle(rows.begin(),rows.end(),rng);
 shuffle(fix[9].begin(),fix[9].end(),rng);
 int done=0,capped=0;bool won=false;
 for(auto&center:fix[9]){
  if(done+capped>=roots)break;
  assert(center.mask>>id[84]);chosen={center.t};
  for(auto&v:incident)v.clear();
  for(int i=0;i<int(rows.size());i++)if(!(rows[i].mask&center.mask)){
   for(W z=rows[i].mask;z;z&=z-1)incident[first(z)].push_back(i);
  }
  local=0;won=rec(((W(1)<<m)-1)^center.mask,0);
  if(won)break;
  if(local>cap)capped++;else done++;
  if((done+capped)%10==0){printf("roots %d capped %d nodes %lld depth %d\n",done,capped,total,deep);fflush(stdout);}
 }
 printf("completed %d capped %d total %lld deep %d found %d nodes by depth",done,capped,total,deep,won);
 for(auto x:depths)printf(" %lld",x);puts("");
}
