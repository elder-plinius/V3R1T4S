// Maximal cliques in the graph connecting mutually compatible positions.
// Prefix T, unseen P, previously processed X. All of P|X can extend T.
#include <bitset>
#include <array>
#include <iostream>
#include <fstream>
#include <algorithm>
#include <vector>
#include <cassert>
#include <cstdlib>
using namespace std;
using S=bitset<169>;
S compatible[169];
long long visits[8]={};
vector<int> t;
vector<vector<int>> hits;
int last(const S& b) {
 for(int j=168;j>=0;--j) if(b.test(j)) return j;
 abort();
}
void enumerate(S p,S x) {
 ++visits[t.size()];
 S remaining=p|x;
 if(remaining.none()) {
   auto q=t;
   sort(q.begin(),q.end());
   hits.push_back(q);
   return;
 }
 if(t.size()==7 || p.none())return;
 int pivot=-1, most=-1;
 // maximize number of P-neighbors among up to 12 sampled U vertices;
 // any pivot works. All branches P outside N(pivot) covered.
 int seen=0;
 for(int i=168;i>=0;i--)if(remaining[i]){
   int effective=(p&compatible[i]).count();
   if(effective>most){pivot=i;most=effective;}
   if(++seen==12)break;
 }
 S candidates=p & ~compatible[pivot];
 while(candidates.any()){
   int q=last(candidates);
   candidates.reset(q);
   p.reset(q);
   if(t.size()<6 || (remaining&compatible[q]).none()){
     t.push_back(q);
     enumerate(p&compatible[q],x&compatible[q]);
     t.pop_back();
   }
   x.set(q);
 }
}
int main(){
 for(int i=0;i<169;i++)for(int j=0;j<169;j++){
   int a=i/13-j/13,b=i%13-j%13;
   compatible[i][j]=a*b*(a+b)*(a-b)!=0;
 }
 enumerate(~S{},S{});
 sort(hits.begin(),hits.end());
 for(int k=0;k<=7;k++) cout<<"depth "<<k<<" nodes "<<visits[k]<<endl;
 ofstream f("teams.txt");
 for(auto& v:hits){
   for(auto q:v)f<<q<<" ";
   f<<"\n";
 }
 cout<<"total "<<hits.size()<<endl;
}
