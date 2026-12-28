#include <array>
#include <algorithm>
#include <iostream>
#include <cassert>
#include <set>
using namespace std;
using list7=array<int,7>;
struct Mask {
 unsigned long long a[3]={};
 void add(int p) {a[p>>6]|=1ULL<<(p%64);}
 bool nonempty() const {return a[0]|a[1]|a[2];}
 int take(){int h=a[0]?0:a[1]?1:2; int t=__builtin_ctzll(a[h]);a[h]^=1ULL<<t;return 64*h+t;}
 int size() const {return __builtin_popcountll(a[0])+__builtin_popcountll(a[1])+__builtin_popcountll(a[2]);}
 Mask operator&(Mask t) const {return {{a[0]&t.a[0],a[1]&t.a[1],a[2]&t.a[2]}};}
 Mask operator-(Mask t) const {return {{a[0]&~t.a[0],a[1]&~t.a[1],a[2]&~t.a[2]}};}
};
Mask see[169],full;
int d4[8][169];
list7 path;
set<list7> ans;
void record(){
 for(auto &g:d4){
   list7 t; for(int j=0;j<7;j++) t[j]=g[path[j]];
   sort(t.begin(),t.end()); ans.insert(t);
 }
}
void enumerate(int d,Mask holes,Mask unused){
 if(!holes.nonempty()){assert(d==7);record();return;}
 if(d==6){
   while(holes.nonempty()&&unused.nonempty()) unused=unused&see[holes.take()];
   while(unused.nonempty()){path[6]=unused.take();record();}
   return;
 }
 Mask sample=holes, candidates=full;
 int low=170;
 for(int s=0;s<10 && sample.nonempty();s++){
   auto eligible=see[sample.take()]&unused;
   int count=eligible.size();
   if(count<low){low=count;candidates=eligible;}
 }
 while(candidates.nonempty()){
   int x=candidates.take();path[d]=x;
   unused.a[x/64]^=1ULL<<(x%64);
   enumerate(d+1,holes-see[x],unused);
 }
}
int main(){
 for(int p=0;p<169;p++){
  full.add(p);
  for(int k=0;k<8;k++){
   int a=p/13,b=p%13;
   if(k&1)swap(a,b);
   if(k&2)a=12-a;
   if(k&4)b=12-b;
   d4[k][p]=13*a+b;
  }
  for(int q=0;q<169;q++){
   int u=q/13-p/13,v=q%13-p%13;
   if(u*v*(u-v)*(u+v)==0)see[p].add(q);
  }
 }
 // In some orientation the smallest square of the set is the least member
 // of the earliest occupied square orbit. Allow all other members of that orbit.
 Mask rest=full;
 for(int p=0;p<169;p++){
   Mask orbit;int first=p;
   for(auto &g:d4){orbit.add(g[p]);first=min(first,g[p]);}
   if(first!=p)continue;
   Mask pivot; pivot.add(p);path[0]=p;
   enumerate(1,full-see[p],rest-pivot);
   rest=rest-orbit;
 }
 for(auto t:ans){for(auto p:t)cout<<p<<" ";cout<<"\n";}
}
