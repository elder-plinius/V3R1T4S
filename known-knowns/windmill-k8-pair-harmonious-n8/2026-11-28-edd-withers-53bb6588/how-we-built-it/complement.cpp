#include <string>
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>
using U=uint64_t;
struct Blade{U sums,labels;bool operator<(Blade const& b)const{return sums<b.sums;}};
int n,q,k;U full;std::vector<Blade> blades;std::vector<int> chosen;
auto started=std::chrono::steady_clock::now();uint64_t nodes=0;
void visit(int first,U sums,U labels){
 if((++nodes&65535)==0 && std::chrono::duration<double>(std::chrono::steady_clock::now()-started).count()>90)throw std::runtime_error("TIMEOUT");
 if((int)chosen.size()==k){blades.push_back({sums,labels});return;}
 int need=k-(int)chosen.size();
 for(int x=first;x<=q-need;++x){
  U added=U(1)<<x;if(sums&added)continue;bool ok=true;
  for(int a:chosen){U bit=U(1)<<((a+x)%q);if((sums|added)&bit){ok=false;break;}added|=bit;}
  if(!ok)continue;
  chosen.push_back(x);visit(x+1,sums|added,labels|(U(1)<<x));chosen.pop_back();
 }
}
void labels(U x){bool first=true;std::cout<<"[";for(int i=0;i<q;++i)if(x&(U(1)<<i)){if(!first)std::cout<<",";std::cout<<i;first=false;}std::cout<<"]";}
int main(int argc,char**argv){try{
 if(argc<2){std::cerr<<"usage: complement N [--dump]\n";return 1;}
 n=std::stoi(argv[1]);q=n*(n-1);k=n-1;if(q>63||n<3)throw std::runtime_error("domain");full=(U(1)<<q)-1;
 visit(1,0,0);std::sort(blades.begin(),blades.end());
 if(argc>2 && std::string(argv[2])=="--dump"){for(auto const&b:blades)std::cout<<b.labels<<" "<<b.sums<<"\n";return 0;}
 uint64_t matches=0;
 for(auto const&a:blades){U wanted=full^a.sums;Blade key{wanted,0};auto it=std::lower_bound(blades.begin(),blades.end(),key);
  for(;it!=blades.end()&&it->sums==wanted;++it){++matches;if(!(a.labels&it->labels)){
   std::cout<<"{\"n\":"<<n<<",\"verdict\":\"FOUND\",\"blade_count\":"<<blades.size()<<",\"X\":";labels(a.labels);std::cout<<",\"Y\":";labels(it->labels);std::cout<<"}"<<std::endl;return 0;}}
 }
 std::cout<<"{\"n\":"<<n<<",\"verdict\":\"EXHAUSTIVE_NONE\",\"blade_count\":"<<blades.size()<<",\"complement_pairs_directed\":"<<matches<<",\"nodes\":"<<nodes<<",\"seconds\":"<<std::chrono::duration<double>(std::chrono::steady_clock::now()-started).count()<<"}"<<std::endl;
}catch(std::exception const&e){std::cout<<"{\"verdict\":\"UNKNOWN\",\"reason\":\""<<e.what()<<"\"}"<<std::endl;return 1;}}
