// Operator independent exhaustive combination walk, no prefix collision pruning.
#include <iostream>
#include <fstream>
#include <vector>
#include <algorithm>
#include <cstdint>
#include <chrono>
int main(int argc,char**argv){
 if(argc!=2){std::cerr<<"usage: unpruned OUTPUT_FILE\n";return 1;}
 int a[7]={1,2,3,4,5,6,7};uint64_t tried=0,valid=0;std::vector<std::pair<uint64_t,uint64_t>> rows;
 auto start=std::chrono::steady_clock::now();
 for(;;){
  ++tried;bool used[56]={};bool ok=true;
  for(int i=0;i<7;i++)used[a[i]]=true;
  for(int i=0;i<7&&ok;i++)for(int j=i+1;j<7;j++){int s=(a[i]+a[j])%56;if(used[s]){ok=false;break;}used[s]=true;}
  if(ok){uint64_t sums=0,labels=0;for(int i=0;i<56;i++)if(used[i])sums|=uint64_t(1)<<i;for(int i=0;i<7;i++)labels|=uint64_t(1)<<a[i];rows.emplace_back(labels,sums);++valid;}
  int pos=6;while(pos>=0 && a[pos]==55-(6-pos))--pos;if(pos<0)break;++a[pos];for(int j=pos+1;j<7;j++)a[j]=a[j-1]+1;
  if((tried&1048575)==0 && std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()>110){std::cerr<<"UNKNOWN timeout\n";return 2;}
 }
 std::sort(rows.begin(),rows.end());std::ofstream out(argv[1]);for(auto r:rows)out<<r.first<<" "<<r.second<<"\n";
 std::cout<<"{\"combinations_tested\":"<<tried<<",\"valid_blades\":"<<valid<<",\"seconds\":"<<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<"}"<<std::endl;
}
