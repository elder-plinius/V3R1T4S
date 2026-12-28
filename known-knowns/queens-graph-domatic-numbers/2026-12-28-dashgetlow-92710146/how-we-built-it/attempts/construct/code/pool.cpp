#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
typedef unsigned long long u64;
struct Bits{
 u64 x[3];
 bool empty() const{return !(x[0]|x[1]|x[2]);}
 int count()const{return __builtin_popcountll(x[0])+__builtin_popcountll(x[1])+__builtin_popcountll(x[2]);}
 int pop(){int i=x[0]?0:(x[1]?1:2);int j=__builtin_ctzll(x[i]);x[i]&=x[i]-1;return 64*i+j;}
 void put(int i){x[i/64]|=u64(1)<<(i%64);}
 void erase(int i){x[i/64]&=~(u64(1)<<(i%64));}
 Bits operator-(const Bits&y)const{return {{x[0]&~y.x[0],x[1]&~y.x[1],x[2]&~y.x[2]}};}
 Bits operator&(const Bits&y)const{return {{x[0]&y.x[0],x[1]&y.x[1],x[2]&y.x[2]}};}
};
Bits attack[169];int n,L;
using Set=array<unsigned char,13>;
Set path;vector<Set> teams[14];
long long visits[14];
void run(int d,Bits uncovered,Bits available){
 ++visits[d];
 if(uncovered.empty()){Set t=path;sort(t.begin(),t.begin()+d);fill(t.begin()+d,t.end(),0);teams[d].push_back(t);return;}
 if(d==L)return;
 // Every completion hits every uncovered closed neighborhood. Split on the first chosen hit.
 Bits test=uncovered,choices={};int mn=999;
 if(d==L-1){
  while(!test.empty()&&!available.empty())available=available&attack[test.pop()];
  while(!available.empty()){path[d]=available.pop();run(d+1,{},{});}
  return;
 }
 while(!test.empty()){
  int i=test.pop();Bits q=available&attack[i];int c=q.count();
  if(!c)return;
  if(c<mn){mn=c;choices=q;}
 }
 while(!choices.empty()){
  int x=choices.pop();available.erase(x);path[d]=x;
  run(d+1,uncovered-attack[x],available);
 }
}
int main(int argc,char**argv){
 assert(argc==2);n=13;L=8;int root=atoi(argv[1]);
 Bits board={};
 for(int i=0;i<n*n;i++){
  board.put(i);
  for(int j=0;j<n*n;j++){
   int u=abs(i/n-j/n),v=abs(i%n-j%n);if(!u||!v||u==v)attack[i].put(j);
  }
 }
 Bits avail=board;avail.erase(84);
 FILE*f=fopen("data/roots.txt","r"); assert(f);
 for(int i=0;i<=root;i++)for(int j=0;j<56;j++){
  int v;assert(fscanf(f,"%d",&v)==1);if(i==root)avail.erase(v);
 }
 fclose(f);assert(avail.count()==112);run(0,board,avail);
 for(int j=0;j<=L;j++){
  auto&v=teams[j];sort(v.begin(),v.end());assert(adjacent_find(v.begin(),v.end())==v.end());
  printf("n %d k %d visited %lld found %zu\n",n,j,visits[j],v.size());
  if(!v.empty()){
   char name[100];snprintf(name,100,"data/root-%d-%d.bin",root,j);FILE*f=fopen(name,"wb");assert(f);
   for(auto&t:v)fwrite(t.data(),1,j,f);
   fclose(f);
  }
 }
}
