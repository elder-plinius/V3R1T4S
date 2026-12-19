#include <array>
#include <vector>
#include <cstdint>
#include <string>
#include <fstream>
#include <iostream>
#include <chrono>
#include <map>
#include <algorithm>
#include <random>
#include <cassert>
#include <cmath>
#include <set>
#include <tuple>
using namespace std;
using W=uint64_t;
#ifndef SLOT_INPUTS
#define SLOT_INPUTS 42
#endif
const int K=5, Limit=K*64;
#ifdef DYNAMIC_SOURCES
int Sources=SLOT_INPUTS;
#else
const int Sources=SLOT_INPUTS;
#endif
using Value=array<int8_t,65>;
struct Set{
 W b[K]{};
 int count()const{int x=0;for(int i=0;i<K;i++)x+=__builtin_popcountll(b[i]);return x;}
 bool at(int j)const{return (b[j/64]>>(j%64))&1;}
 void add(int j){b[j/64]|=1ULL<<(j%64);}
 void del(int j){b[j/64]&=~(1ULL<<(j%64));}
 void flip(int j){b[j/64]^=1ULL<<(j%64);}
 bool contains(const Set&s)const{for(int i=0;i<K;i++)if(s.b[i]&~b[i])return false;return true;}
 bool operator==(const Set&s)const{for(int i=0;i<K;i++)if(b[i]!=s.b[i])return false;return true;}
 bool operator<(const Set&s)const{for(int i=0;i<K;i++)if(b[i]!=s.b[i])return b[i]<s.b[i];return false;}
 void clear(const Set&s){for(int i=0;i<K;i++)b[i]&=~s.b[i];}
 void add(const Set&s){for(int i=0;i<K;i++)b[i]|=s.b[i];}
 void XOR(const Set&s){for(int i=0;i<K;i++)b[i]^=s.b[i];}
 int top()const{for(int i=K-1;i>=0;i--)if(b[i])return i*64+63-__builtin_clzll(b[i]);return -1;}
 static Set fixed(int n){Set z;for(int j=Sources;j<n;j++)z.add(j);return z;}
};
struct Rank{
 Set row[Limit];int d=0;
 bool insert(Set z,bool do_add=true){
   while(true){
    int u=z.top();
    if(u<0)return false;
    if(!row[u].at(u)){
     if(do_add){row[u]=z;d++;}
     return true;
    }
    z.XOR(row[u]);
   }
 }
 bool independent(int u){
   Set t;t.add(u);
   return insert(t,false);
 }
};
struct Edge{
 Set mask;
 int n=0;
 int v[5]{},sg[5]{};
 void push(int x,int s){
   v[n]=x;sg[n]=s;n++;
   if(x>=Sources)mask.add(x);
 }
};
struct Opt{
 int v,edge;
};
struct Model{
 int n,required,seed;
 array<Value,Limit> xs{};
 Set mandatory;
 vector<Edge> edges;
 vector<int> incidence[Limit];
 int bounds[5]{};
 string stem;
 mt19937_64 rng;
 Model(string path,W z):stem(path),rng(z){
   ifstream f(path+".txt");f>>n>>required>>seed;assert(f&&n<=Limit&&seed<=n);
   for(int i=0;i<n;i++)for(int d=0;d<Sources;d++){int t;f>>t;assert(abs(t)<100);xs[i][d]=t;}
   mandatory=Set::fixed(required);
 }
 struct Pair{int i,j,sign,nxt;W h;};
 static constexpr int Bucket=(1<<18);
 static int hashkey(W x){return x>>(64-18);}
 void generate(){
#ifdef BINARY_ONLY
#include "xor.inc"
#else
    mt19937_64 prng(949184);
    W mul[Sources];for(auto&f:mul)f=prng();
    W h[Limit]={};for(int i=0;i<n;i++)for(int d=0;d<Sources;d++)h[i]+=mul[d]*xs[i][d];
    vector<int> next(Bucket,-1);vector<Pair> values;values.reserve(n*n);
    for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)for(int s:{-1,1}){
      W key=h[i]+s*h[j];assert(key);
      int b=hashkey(key);
      values.push_back({i,j,s,next[b],key});next[b]=values.size()-1;
    }
    auto hit=[&](int x,int y,int z,int e,int f,W target){
       for(int g:{1,-1}){
        W key=g*target;
        for(int u=next[hashkey(key)];u>=0;u=values[u].nxt){
          auto &p=values[u];if(p.h!=key||p.j>=x)continue;
          Edge t;t.push(p.i,1);t.push(p.j,p.sign);t.push(x,-g);if(y>=0)t.push(y,-g*e);if(z>=0)t.push(z,-g*f);
          bool eq=true;
          for(int d=0;d<Sources;d++){
            int tot=0;for(int i=0;i<t.n;i++)tot+=xs[t.v[i]][d]*t.sg[i];
            if(tot){eq=false;break;}
          }
          if(eq)edges.push_back(t);
        }
       }
    };
    for(int x=0;x<n;x++)hit(x,-1,-1,0,0,h[x]);
    bounds[1]=edges.size();
    for(int x=0;x<n;x++)for(int y=x+1;y<n;y++)for(int e:{-1,1})hit(x,y,-1,e,0,h[x]+e*h[y]);
    bounds[2]=edges.size();
    for(int x=0;x<n;x++)for(int y=x+1;y<n;y++)for(int z=y+1;z<n;z++)for(int e:{-1,1})for(int f:{-1,1})hit(x,y,z,e,f,h[x]+e*h[y]+f*h[z]);
#endif
    bounds[3]=edges.size();
    for(int k=0;k<(int)edges.size();k++){
      auto&e=edges[k];for(int p=0;p<e.n;p++)incidence[e.v[p]].push_back(k);
    }
    cout<<stem<<" vertices "<<n<<" mandatory "<<required<<" base "<<seed<<" relation counts";
    for(int k=1;k<=3;k++)cout<<" "<<bounds[k]-bounds[k-1];
    cout<<endl;
 }
 struct Cost{int lower,deficit,r1,r2,gap;};
 Cost estimate(Set all,Set done={}){
    Rank basis;
    int lower=0,j=0,d[4]={};
    int remaining=all.count()-done.count();
    for(int k=1;k<=3;k++){
      for(;j<bounds[k];j++){
        auto &e=edges[j];if(!all.contains(e.mask))continue;
        Set r=e.mask;r.clear(done);
        if(basis.insert(r)){lower+=k;if(basis.d==remaining)break;}
      }
      d[k]=basis.d;if(basis.d==remaining){for(int t=k+1;t<=3;t++)d[t]=remaining;break;}
    }
    int miss=remaining-basis.d;
    return {lower+4*miss,miss,d[1],d[2],remaining};
 }
 int writeSol(vector<Opt>const& order,string path){
    ofstream file(path);int cost=0;
    for(auto [u,k]:order){
      auto&e=edges[k];int s=0;
      for(int j=0;j<e.n;j++)if(e.v[j]==u)s=-e.sg[j];
      assert(s);
      file<<u;
      for(int j=0;j<e.n;j++)if(e.v[j]!=u)file<<" "<<s*e.sg[j]*(e.v[j]+1);
      file<<"\n";cost+=e.n-2;
    }
    return cost;
 }
 int schedule(Set all,vector<Opt>&order,int strategy){
    order.clear();
    Set done;
    int cost=0;
    int amt=all.count();
    while((int)order.size()<amt){
       int best=9;vector<Opt> can;bool changed=false;
       for(int i=0;i<bounds[3];i++){
         auto&e=edges[i];int weight=e.n-2;
         if(weight>best && !strategy)break;
         if(changed&&weight>1)break;
         if(!all.contains(e.mask))continue;
         Set rest=e.mask;rest.clear(done);if(rest.count()!=1)continue;
         int u=rest.top();
         if(weight==1){order.push_back({u,i});done.add(u);cost++;changed=true;continue;}
         if(weight<best){best=weight;can.clear();}
         can.push_back({u,i});
       }
       if(changed)continue;
       if(can.empty())return 10000;
       Opt choose=can[rng()%can.size()];
       if(strategy){
         int low=10000;
         for(auto opt:can){
           Set state=done;state.add(opt.v);
           int k=edges[opt.edge].n-2;
           auto c=estimate(all,state);
           int p=(c.lower+k)*1000+k*90+int(rng()%80);
           if(p<low||low==10000){low=p;choose=opt;}
         }
       }
       order.push_back(choose);done.add(choose.v);cost+=edges[choose.edge].n-2;
    }
    return cost;
 }
 void diagnose(){
    for(int size:{required,seed,n}){
      Set all=Set::fixed(size);auto c=estimate(all);
      vector<Opt> ord;
      int run=schedule(all,ord,1);
      cout<<"size "<<size<<" rank costs "<<c.r1<<" "<<c.r2<<" deficit "<<c.deficit<<" lower "<<c.lower<<" greedy "<<run<<" scheduled "<<ord.size()<<endl;
      if(size==seed&&run<9000)writeSol(ord,stem+"-base.sol");
    }
 }
};
#ifndef NO_RESIDENT_MAIN
int main(int argc,char**argv){
 for(int i=1;i<argc;i++){
  Model t(argv[i],1345);t.generate();t.diagnose();
 }
}
#endif
