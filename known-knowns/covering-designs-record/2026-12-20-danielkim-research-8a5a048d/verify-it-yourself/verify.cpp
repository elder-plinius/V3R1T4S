// “b blocks, each a k-subset of a v-set (no repeated points), covering every t-subset (checked exhaustively)”
// k=24, t=7. A 7-set has exactly one representation as three highest points,
// three middle points, and a low point. Hold one bucket of highest triples at once.
#include <algorithm>
#include <array>
#include <vector>
#include <iostream>
#include <fstream>
#include <sstream>
#include <set>
#include <string>
#include <cstdint>
#include <cassert>
using namespace std;
using U=uint64_t;
using Block=array<int,24>;
struct Mask { U low, high; };
struct Item {int row, stop;};
int main(int argc,char**argv) {
 assert(argc==5);
 const int v=stoi(argv[1]), b=stoi(argv[2]), old=stoi(argv[3]);
 assert(v>=24 && v<=99);
 int64_t C[100][8]={};
 for(int i=0;i<=v;++i) {
  C[i][0]=1;
  for(int j=1;j<=min(i,7);j++) C[i][j]=C[i-1][j-1]+C[i-1][j];
 }
 const auto idx=[&](int x,int y,int z){return int(C[z][3]+C[y][2]+x);};
 int64_t L=1;
 for(int i=6;i>=0;--i){L=(L*(v-i)+23-i)/(24-i); cout<<"L"<<(7-i)<<"="<<L<<" ";}
 cout<<endl;
 assert(b>=L && b<old && C[v][7]<=5000000000LL);
 ifstream f(argv[4]); assert(f.good());
 string line;
 vector<Block> data;
 set<Block> distinct;
 U used[100]={};
 vector<vector<Item>> buckets(C[v][3]);
 vector<array<Mask,24>> prefix;
 while(getline(f,line)){
   istringstream s(line);
   Block B;
   for(int &x:B){assert(s>>x);assert(1<=x && x<=v);--x;used[x]++;}
   s>>ws; assert(s.eof());
   sort(B.begin(),B.end()); assert(adjacent_find(B.begin(),B.end())==B.end());
   assert(distinct.insert(B).second);
   array<Mask,24> P;
   Mask m={};
   for(int j=0;j<24;j++){
     P[j]=m;
     if(B[j]<64)m.low|=U(1)<<B[j];
     else m.high|=U(1)<<(B[j]-64);
   }
   prefix.push_back(P);
   for(int k=6;k<24;k++)for(int j=5;j<k;j++)for(int i=4;i<j;i++)
     buckets[idx(B[i],B[j],B[k])].push_back({int(data.size()),i});
   data.push_back(B);
 }
 assert(f.eof() && int(data.size())==b);
 for(int i=0;i<v;i++)assert(used[i]>0);
 cout<<"v="<<v<<" k=24 t=7 blocks="<<data.size()<<" distinct="<<distinct.size()<<" old="<<old<<" saved="<<old-b<<endl;
 vector<Mask> cover(C[v][3]);
 int64_t seen=0, required=0, tuples=0;
 for(int c=6;c<v;c++)for(int d=5;d<c;d++)for(int a=4;a<d;a++){
   fill_n(cover.begin(),C[a][3],Mask{});
   for(auto item:buckets[idx(a,d,c)]){
     const auto &B=data[item.row]; const auto &P=prefix[item.row];
     for(int k=3;k<item.stop;k++)for(int j=2;j<k;j++){
       auto *dst=&cover[C[B[k]][3]+C[B[j]][2]];
       for(int i=1;i<j;i++){
         auto &m=dst[B[i]];
         m.low|=P[i].low;m.high|=P[i].high;
       }
     }
   }
   for(int k=3;k<a;k++)for(int j=2;j<k;j++){
     auto *src=&cover[C[k][3]+C[j][2]];
     for(int i=1;i<j;i++){
       const auto &m=src[i];++tuples;
       seen+=__builtin_popcountll(m.low)+__builtin_popcountll(m.high);
       required+=i;
       U low=i>=64?~U(0):(U(1)<<i)-1, high=i<=64?0:(U(1)<<(i-64))-1;
       if(m.low!=low || m.high!=high){cerr<<"Failed prefix "<<c<<" "<<d<<" "<<a<<" "<<k<<" "<<j<<" "<<i<<endl;return 1;}
     }
   }
 }
 cout<<"six-tuples="<<tuples<<" required="<<required<<" covered="<<seen<<" missing="<<(required-seen)<<" incidences="<<C[24][7]*b<<endl;
 assert(required==C[v][7] && seen==required && tuples==C[v-1][6]);
}
