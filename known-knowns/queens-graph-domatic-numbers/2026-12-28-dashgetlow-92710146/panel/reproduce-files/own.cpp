// Claim's definition (CLAIM.md): "every square holds a queen of the set or is attacked by one".
// Search reduced by the minimum D4 orbit of a member. Make a list of ALL
// solutions by re-applying D4, deduplicating, and sorting.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <set>
#include <cstdlib>
#include <iostream>
using namespace std;
struct Set {
 uint64_t a=0,b=0,c=0;
 Set operator&(Set t)const{return {a&t.a,b&t.b,c&t.c};}
 Set operator-(Set t)const{return {a&~t.a,b&~t.b,c&~t.c};}
 bool empty()const{return !(a|b|c);}
 int first()const{assert(!empty());return a?__builtin_ctzll(a):b?64+__builtin_ctzll(b):128+__builtin_ctzll(c);}
 int take(){int x=first();if(a)a&=a-1;else if(b)b&=b-1;else c&=c-1;return x;}
 void insert(int i){(i<64?a:i<128?b:c)|=uint64_t(1)<<(i%64);}
 void erase(int i){(i<64?a:i<128?b:c)&=~(uint64_t(1)<<(i%64));}
};
const int M=169;
Set all, hits[M];
int sym[8][M],rep[M],chosen[7];
using Team=array<unsigned char,7>;
set<Team> teams;
uint64_t visits[8];
void record(int d){
 if(d<7){cerr<<"Smaller solution:";for(int j=0;j<d;j++)cerr<<" "<<chosen[j];cerr<<endl;exit(1);}
 for(auto &map:sym){
  Team t;
  for(int j=0;j<7;j++)t[j]=map[chosen[j]];
  sort(t.begin(),t.end());
  teams.insert(t);
 }
}
void search(int d,Set need,Set legal){
 ++visits[d];
 if(need.empty()){record(d);return;}
 Set next=legal&hits[need.first()];
 if(d==6){
  while(!next.empty()){
   int x=next.take();
   if((need-hits[x]).empty()){chosen[d]=x;record(7);}
  }
  return;
 }
 while(!next.empty()){
  int x=next.take();
  chosen[d]=x;
  legal.erase(x);
  search(d+1,need-hits[x],legal);
 }
}
int main(){
 for(int i=0;i<M;++i){
  all.insert(i);
  int r=i/13,c=i%13;
  rep[i]=i;
  for(int g=0;g<8;++g){
   int y=g&1?12-r:r,x=g&2?12-c:c;
   sym[g][i]=(g&4)?13*x+y:13*y+x;
   rep[i]=min(rep[i],sym[g][i]);
  }
  for(int dr=-1;dr<=1;dr++)for(int dc=-1;dc<=1;dc++)
   for(int l=0;l<13;l++){
    int y=r+dr*l,x=c+dc*l;
    if(0<=y&&y<13&&0<=x&&x<13)hits[i].insert(13*y+x);
   }
 }
 for(int i=0;i<M;i++)if(i==rep[i]){
  Set legal;
  for(int j=0;j<M;j++)if(j!=i&&rep[j]>=i)legal.insert(j);
  chosen[0]=i;
  search(1,all-hits[i],legal);
 }
 for(int d=1;d<=6;d++)cout<<"Nodes with "<<d<<" queens: "<<visits[d]<<endl;
 cout<<"No covers with 0 to 6 queens. Complete 7-queen census: "<<teams.size()<<endl;
 FILE* out=fopen("own.bin","wb");assert(out);
 for(auto t:teams)assert(fwrite(t.data(),1,7,out)==7);
 assert(!fclose(out));
}
