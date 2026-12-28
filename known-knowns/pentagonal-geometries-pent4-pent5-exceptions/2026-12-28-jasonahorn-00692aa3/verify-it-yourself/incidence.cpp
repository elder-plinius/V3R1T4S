// Checker B: incidence bit columns. No data from the generating graph.
#include <algorithm>
#include <bitset>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
#include <set>
using namespace std;
void must(bool b,string why){ if(!b){cout<<"REJECT "<<why<<'\n';exit(1);} }
int main(int argc,char** argv){
  must(argc==4,"arguments");const int k=stoi(argv[1]),r=stoi(argv[2]);
  must(2<=k && k<=16 && r>0 && r<=96,"parameters");
  int v=r*k-r+k+1,b=v*r/k; must(b*k==v*r && b<=8192,"shape");
  using L=bitset<8192>;vector<L> star(v);vector<vector<int>> B;string s;ifstream f(argv[3],ios::binary);must(f.good(),"file");
  while(getline(f,s)){
    int i=B.size();must(i<b,"extra");vector<int> row;size_t pos=0;
    for(int j=0;j<k;j++){
      if(j>0){must(pos<s.size() && s[pos]==' ',"separator");pos++;}
      size_t start=pos;int a=0;
      while(pos<s.size() && s[pos]>='0' && s[pos]<='9'){
        a=a*10+s[pos++]-'0'; must(a<v,"label");
      }
      must(s.substr(start,pos-start)==to_string(a),"token");must(!star[a].test(i),"repeated point"); star[a].set(i);row.push_back(a);
    }
    must(pos==s.size(),"trailing");sort(row.begin(),row.end());B.push_back(row);
  }
  must(f.eof() && !f.bad() && int(B.size())==b,"total");
  for(L t:star)must(t.count()==size_t(r),"replication");
  for(int i=0;i<b;i++)for(int j=0;j<i;j++){
    vector<int> m;set_intersection(B[i].begin(),B[i].end(),B[j].begin(),B[j].end(),back_inserter(m));must(m.size()<=1,"intersection");
  }
  set<int> images;int ordered=0;
  for(int i=0;i<v;i++){
    L common;common.set();int absent=0;
    for(int j=0;j<v;j++) if((star[i]&star[j]).none()){common&=star[j];absent++;}
    must(absent==k && common.count()==1,"opposition");ordered+=absent;
    for(int j=0;j<b;j++)if(common.test(j))images.insert(j);
  }
  cout<<"PASS B n="<<v<<" b="<<b<<" degree="<<r<<" width="<<k<<" missing_pairs="<<ordered/2<<" opposite_lines="<<images.size()<<'\n';
}
