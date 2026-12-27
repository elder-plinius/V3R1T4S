// Recompute A's 34,414 domains via maximal cliques of non-attacking holes.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <fstream>
#include <vector>
#include <bitset>
using namespace std;
using M=uint32_t;
using Grid=bitset<144>;
M compatible[32];
Grid line[144];
vector<M> valid;
int square[32];
int pc(M x){return __builtin_popcount(x);}
M low(M x){return x&(-x);}
void visit(M chosen, M possible, M excluded, Grid unseen){
 if(pc(chosen)>11)return;
 if(!possible){
  if(!excluded&&unseen.none())valid.push_back(chosen);
  return;
 }
 int u=__builtin_ctz(possible|excluded);
 // A maximal clique either includes this pivot or a non-neighbor of it.
 M branch=possible & ~compatible[u];
 while(branch){
  M bit=low(branch);int i=__builtin_ctz(bit);
  visit(chosen|bit,possible&compatible[i],excluded&compatible[i],unseen&~line[square[i]]);
  possible^=bit; excluded|=bit;branch^=bit;
 }
}
int main(){
 for(int a=0;a<144;a++)for(int b=0;b<144;b++)
  if(a/12==b/12||a%12==b%12||abs(a/12-b/12)==abs(a%12-b%12))line[a].set(b);
 ifstream cat("data/n12-k7.bin",ios::binary),source("attempts/packing/A16.bin",ios::binary),support("proof/A/supports.txt");
 Grid teams[840];for(auto&t:teams)for(int i=0;i<7;i++)t.set(cat.get());
 int prefix[16],checked=0,covered=0,options=0;
 while(source.read((char*)prefix,sizeof prefix)){
  Grid taken;
  for(int i:prefix){assert(i>=0&&i<840&&(taken&teams[i]).none());taken|=teams[i];}
  assert(taken.count()==112);
  int j=0;for(int a=0;a<144;a++)if(!taken[a])square[j++]=a;
  for(int a=0;a<32;a++){
   compatible[a]=0;for(int b=0;b<32;b++)if(!line[square[a]][square[b]])compatible[a]|=M(1)<<b;
  }
  valid.clear();Grid all;all.set();visit(0,~M(0),0,all);
  int id,n;assert(support>>id>>n);assert(id==checked&&n==int(valid.size()));++checked;options+=n;
  vector<M> reference(n);for(auto&v:reference)assert(support>>v);
  sort(reference.begin(),reference.end());sort(valid.begin(),valid.end());assert(valid==reference);
  int m=12;for(M v:valid)m=min(m,pc(v));assert(m>=7);
  M cover=0,only[32]={};int cnt[32]={};
  for(M v:valid)if(pc(v)+3*m<=32){
   cover|=v;for(M w=v;w;w^=low(w)){int a=__builtin_ctz(w);cnt[a]++;only[a]=v;}
  }
  if(cover!=~M(0))continue;
  ++covered;
  bool conflict=false;
  for(int i=0;i<32&&!conflict;i++)if(cnt[i]==1)for(int k=i+1;k<32;k++)
   if(cnt[k]==1&&only[i]!=only[k]&&(only[i]&only[k])){
    conflict=true;
    cout<<"prefix "<<id<<" squares "<<square[i]<<" and "<<square[k]<<" force distinct teams overlapping at";
    for(M w=only[i]&only[k];w;w^=low(w))cout<<" "<<square[__builtin_ctz(w)];
    cout<<endl;break;
   }
  assert(conflict);
 }
 assert(source.eof()&&!source.gcount()&&checked==34414&&covered==3);
 cout<<"PASS "<<checked<<" prefixes, "<<options<<" exact support entries, "<<checked-covered<<" fail coverage, "<<covered<<" force overlap"<<endl;
}
