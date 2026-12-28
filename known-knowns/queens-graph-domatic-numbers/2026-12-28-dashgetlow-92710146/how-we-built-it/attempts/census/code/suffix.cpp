// Enumerate first five positions in increasing order; solve last pair by ray intersection.
#include <cstdio>
#include <cassert>
#include <algorithm>
#include <array>
#include <vector>
using namespace std;
using word=unsigned long long;
struct set169{
 word a,b,c;
 set169 operator&(set169 t)const{return {a&t.a,b&t.b,c&t.c};}
 set169 operator-(set169 t)const{return {a&~t.a,b&~t.b,c&~t.c};}
 bool any()const{return a||b||c;}
 int first()const{return a?__builtin_ctzll(a):b?64+__builtin_ctzll(b):128+__builtin_ctzll(c);}
 void drop(){if(a)a&=a-1;else if(b)b&=b-1;else c&=c-1;}
 void add(int i){(i<64?a:i<128?b:c)|=1ull<<(i%64);}
};
set169 full,ray[169],after[169];
array<unsigned char,7> t;vector<decltype(t)> found;
long long prefixes;
void visit(int j,int s,set169 holes){
 if(j<5){
  for(int i=s;i<=162+j;i++){
   t[j]=i;visit(j+1,i+1,holes-ray[i]);
   if(!j&&i%10==0){printf("first %d prefixes %lld found %zu\n",i,prefixes,found.size());fflush(stdout);}
  }
  return;
 }
 prefixes++;assert(holes.any());
 auto allowed=after[s-1],w=ray[holes.first()];
 for(auto q=w&allowed;q.any();q.drop()){
  int y=q.first();auto z=allowed-(w-after[y]);
  for(auto u=holes-ray[y];u.any()&&z.any();u.drop())z=z&ray[u.first()];
  for(;z.any();z.drop()){
   int x=z.first();assert(y!=x);
   t[5]=min(x,y);t[6]=max(x,y);found.push_back(t);
  }
 }
}
int main(){
 for(int i=168;i>=0;i--){
  after[i]=full;full.add(i);ray[i].add(i);
  for(int dx=-1;dx<=1;dx++)for(int dy=-1;dy<=1;dy++)if(dx||dy)
   for(int x=i%13+dx,y=i/13+dy;x>=0&&x<13&&y>=0&&y<13;x+=dx,y+=dy)ray[i].add(13*y+x);
 }
 visit(0,0,full);
 sort(found.begin(),found.end());assert(adjacent_find(found.begin(),found.end())==found.end());
 FILE*f=fopen("data/suffix.bin","wb");assert(f);
 for(auto a:found){
  for(int x:a){auto h=full;for(int y:a)if(y!=x)h=h-ray[y];assert(h.any());}
  assert(fwrite(a.data(),1,7,f)==7);
 }
 assert(!fclose(f));printf("prefixes %lld distinct %zu deletable 0\n",prefixes,found.size());
}
