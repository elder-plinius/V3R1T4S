// Extend each (unreduced) 16-family by two further teams of size at most 8.
// Use closed-neighborhood catalogue B. No use of A or of board symmetry.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
#include <map>
#include <set>
using namespace std;
struct Mask{
 unsigned long long a=0,b=0,c=0;
 void set(int i){if(i<64)a|=1ULL<<i;else if(i<128)b|=1ULL<<(i-64);else c|=1ULL<<(i-128);}
 bool has(int i)const{if(i<64)return (a>>i)&1;if(i<128)return (b>>(i-64))&1;return (c>>(i-128))&1;}
 bool meets(const Mask&m)const{return (a&m.a)|(b&m.b)|(c&m.c);}
 void add(const Mask&m){a|=m.a;b|=m.b;c|=m.c;}
};
vector<Mask> db;
vector<vector<int>> lists(144);
using Row=array<int,18>;
int main(){
 for(int k:{7,8}){
  ifstream f("data/pivot-12-"+to_string(k)+".bin",ios::binary);assert(f);
  unsigned char a[8];
  while(f.read((char*)a,k)){
   Mask u;
   for(int i=0;i<k;i++){assert(a[i]<144&&!u.has(a[i]));u.set(a[i]);}
   lists[a[0]].push_back(db.size());db.push_back(u);
  }
  if(k==7)assert(db.size()==840);
 }
 assert(db.size()==287928);
 ifstream f("attempts/packing/B16.txt");assert(f);
 Row r;int n=0,viable=0;long long extensions=0;
 set<Row> groups;
 map<int,int> freq;
 while(f>>r[0]){
  Mask m;
  for(int j=0;j<16;j++){if(j)assert(f>>r[j]);assert(0<=r[j]&&r[j]<840&&!m.meets(db[r[j]]));m.add(db[r[j]]);}
  n++;vector<int> sub;
  for(int x=0;x<144;x++)if(!m.has(x))for(int j:lists[x])if(!m.meets(db[j]))sub.push_back(j);
  bool ok=false;
  for(int a:sub)for(int b:sub)if(a<b&&!db[a].meets(db[b])){
   extensions++;ok=true;r[16]=a;r[17]=b;auto g=r;sort(g.begin(),g.end());groups.insert(g);
  }
  freq[sub.size()]++;viable+=ok;
  if(n%20000==0)cout<<"read "<<n<<" viable "<<viable<<" distinct "<<groups.size()<<endl;
 }
 assert(f.eof());
 cout<<"prefixes "<<n<<" viable "<<viable<<" pairs "<<extensions<<" distinct "<<groups.size()<<endl;
 ofstream o("proof/B/groups.txt");map<int,int>sizes;
 for(auto&r:groups){int s=0;for(int j:r){s+=j<840;o<<j<<" ";}o<<'\n';sizes[s]++;}
 for(auto p:sizes)cout<<"sevens "<<p.first<<" rows "<<p.second<<endl;
 for(auto p:freq)cout<<"compatible "<<p.first<<" rows "<<p.second<<endl;
 o.close();assert(o.good());
}
