// Independent Q12 audit. No input files. Requires assertions.
#include <array>
#include <bitset>
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <cassert>
#include <iostream>
#include <set>
#include <map>
#include <vector>
using namespace std;
#ifdef NDEBUG
#error assertions required
#endif
using Board=bitset<144>;
using Group=vector<int>;
using Pack=array<int,16>;
using U=unsigned long long;
Board ray[144];
vector<Group> seven;
vector<Board> small[144][144];
int neight=0;
Group path;
Board makeboard(const Group&t){Board b; for(int i:t)b.set(i);return b;}
// The free squares have no attack from any chosen queen.
// Choose queens in strictly increasing order. Maximal iff free is empty.
void generate(int i,Board free){
 if(free.none()){
  assert(path.size()==7||path.size()==8);
  if(path.size()==7)seven.push_back(path);else ++neight;
  small[path[0]][path[1]].push_back(makeboard(path));return;
 }
 if(path.size()==8)return;
 for(int x=i;x<144;x++)if(free[x]){
  path.push_back(x);generate((x/12+1)*12,free & ~ray[x]);path.pop_back();
 }
}
int sym[8][840],ord[840];
Board teams[840];
set<Pack> full;
Pack cur;
long long branches=0,npair=0,ntriple=0;
set<pair<Pack,Group>> tails;
void finish(){
 ++branches; Board holes;holes.set();
 for(int v:cur){assert((teams[v]&holes)==teams[v]);holes^=teams[v];}
 assert(holes.count()==32);
 // Any four teams covering 32 squares have at least two of size <=8.
 vector<Board> choices;
 for(int x=0;x<144;x++)if(holes[x])for(int y=x+1;y<144;y++)if(holes[y])
  for(const auto &t:small[x][y])if((holes&t)==t)choices.push_back(t);
 for(int h=0;h<8;h++){
  Pack p;for(int j=0;j<16;j++)p[j]=sym[h][cur[j]];
  sort(p.begin(),p.end());full.insert(p);
 }
 for(int a=0;a<(int)choices.size();a++)for(int b=0;b<a;b++){
  Board pairunion=choices[a]|choices[b];
  if((choices[a]&choices[b]).any())continue;
  ++npair;
  // Any completion involving another seven would give a disjoint small pair with a seven.
  assert(pairunion.count()==16);
  for(int c=0;c<b;c++)if((choices[c]&pairunion).none()){
   assert(choices[c].count()==8);++ntriple;
   Board last=holes ^ pairunion ^ choices[c],seen;
   int attacks=0;
   for(int x=0;x<144;x++)if(last[x]){seen|=ray[x];attacks+=(last&ray[x]).count()-1;}
   assert(last.count()==8);
   if(!attacks && seen.all()){cerr<<"COUNTEREXAMPLE"<<endl;exit(2);}
   for(int h=0;h<8;h++){
    Pack p;for(int j=0;j<16;j++)p[j]=sym[h][cur[j]];
    sort(p.begin(),p.end());Group g;
    for(int x=0;x<144;x++)if(last[x]){
     int r=x/12,s=x%12;if(h&1)swap(r,s);if(h&2)r=11-r;if(h&4)s=11-s;
     g.push_back(12*r+s);
    }
    sort(g.begin(),g.end());tails.emplace(p,g);
   }
  }
 }
}
struct Pool{
 U w[14]={};
 void add(int i){w[i/64]|=1ULL<<(i%64);}
 void erase(int i){w[i/64]&=~(1ULL<<(i%64));}
 int first(int i=0)const{
  for(;i<14;++i)if(w[i])return i*64+__builtin_ctzll(w[i]);
  return -1;
 }
 int last()const{for(int i=13;i>=0;--i)if(w[i])return 64*i+63-__builtin_clzll(w[i]);return -1;}
 int count()const{int n=0;for(auto x:w)n+=__builtin_popcountll(x);return n;}
};
Pool ok[840];
void pack(Pool legal,int need){
 if(legal.count()<need)return;
 Pool extra=legal;
 // Remove up to need-1 families of mutually intersecting teams.
 // A packing must contain one of the remaining teams.
 for(int q=1;q<need;q++){
  Pool family=extra;
  int k=family.first();
  if(k<0)return;
  while(k>=0){
   extra.erase(k);family.erase(k);
   for(int j=k/64;j<14;j++)family.w[j]&=~ok[k].w[j];
   k=family.first(k/64);
  }
 }
 for(int v=extra.last();v>=0;v=extra.last()){
  extra.erase(v);legal.erase(v);cur[need-1]=ord[v];
  if(need==1)finish();
  else{
   Pool left;
   for(int j=0;j<14;j++)left.w[j]=legal.w[j]&ok[v].w[j];
   pack(left,need-1);
  }
 }
}
int main(){
 for(int x=0;x<144;x++)for(int y=0;y<144;y++)
 if(x/12==y/12||x%12==y%12||abs(x/12-y/12)==abs(x%12-y%12))ray[x].set(y);
 Board all;all.set();generate(0,all);
 cout<<"No teams below seven. Sevens "<<seven.size()<<" eights "<<neight<<endl;
 assert(seven.size()==840&&neight==287088);
 map<Group,int> id;
 for(int i=0;i<840;i++){id[seven[i]]=i;teams[i]=makeboard(seven[i]);}
 assert(id.size()==840);
 for(int i=0;i<840;i++)for(int h=0;h<8;h++){
  Group t;
  for(int x:seven[i]){int r=x/12,s=x%12;if(h&1)swap(r,s);if(h&2)r=11-r;if(h&4)s=11-s;t.push_back(12*r+s);}
  sort(t.begin(),t.end());sym[h][i]=id.at(t);
 }
 set<int> unused;int deg[840]={},n=840;
 for(int i=0;i<840;i++){unused.insert(i);for(int j=0;j<840;j++)deg[i]+=(teams[i]&teams[j]).none();}
 vector<int> roots;
 while(unused.size()){
  int i=*min_element(unused.begin(),unused.end(),[&](int a,int b){return deg[a]<deg[b];});
  roots.push_back(n-1);
  for(int h=0;h<8;h++){
   int j=sym[h][i];if(!unused.erase(j))continue;
   ord[--n]=j;for(int u:unused)deg[u]-=(teams[j]&teams[u]).none();
  }
 }
 assert(n==0);
 for(int i=0;i<840;i++)for(int j=0;j<840;j++)if((teams[ord[i]]&teams[ord[j]]).none())ok[i].add(j);
 // First orbit met: send one chosen team to its representative. All other
 // members of this orbit and all later orbits stay eligible.
 int done=0;
 for(int root:roots){
  cur[15]=ord[root];Pool cand;
  for(int j=0;j<root;j++)if((teams[cur[15]]&teams[ord[j]]).none())cand.add(j);
  pack(cand,15);++done;
  if(done%5==0||done==1)cout<<"roots "<<done<<"/"<<roots.size()<<" unique expanded "<<full.size()<<endl;
 }
 cout<<"Representatives visited "<<branches<<", small pairs "<<npair<<", small triples "<<ntriple<<endl;
 cout<<"Labelled packings "<<full.size()<<" distinct (prefix,forced remainder) "<<tails.size()<<endl;
 for(const auto& e:tails){cout<<"tail";for(int x:e.second)cout<<" "<<x;cout<<endl;}
 cout<<"PASS no 20-team completion"<<endl;
 return 0;
}
