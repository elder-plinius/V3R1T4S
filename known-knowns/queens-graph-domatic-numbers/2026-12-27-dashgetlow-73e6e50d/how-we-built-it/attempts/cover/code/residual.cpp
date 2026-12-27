#include <algorithm>
#include <array>
#include <cstdio>
#include <cassert>
#include <cstdlib>
#include <map>
#include <vector>
using namespace std;
using V=vector<int>;
using U=unsigned long long;
using Set=array<U,3>;
Set board[144];V prefix[840];
struct Option{V a;U m;};
vector<Option> options;
V holes;
int taken[144],seq[12],row[20][12];
int sub[144];U covers[144];int upper=11;
long long calls=0,leaves=0,hit=0;
FILE*file;
void enumerate(int k,U available,Set need,U mask){
 ++calls;
 if(!(need[0]|need[1]|need[2])){
  V a(seq,seq+k);sort(a.begin(),a.end());options.push_back({a,mask});return;
 }
 if(k>=upper)return;
 int best=99;U choice=0;
 for(int w=0;w<3;w++)for(U z=need[w];z;z&=z-1){
  int x=w*64+__builtin_ctzll(z);U q=available&covers[x];int m=__builtin_popcountll(q);
  if(!m)return;
  if(m<best)best=m,choice=q;
 }
 for(U z=choice;z;z&=z-1){
  int u=__builtin_ctzll(z),x=holes[u];seq[k]=x;
  U bit=U(1)<<u;available^=bit;
  Set left;
  for(int w=0;w<3;w++)left[w]=need[w]&~board[x][w];
  enumerate(k+1,available&~covers[x],left,mask|bit);
 }
}
int rest[4];long long exact[5];int instance;
void solve(U left,int d){
 exact[d]++;
 if(!left){
  if(d!=4)return;
  int b[144];fill(b,b+144,-1);
  for(int i=0;i<16;i++)for(int x:prefix[taken[i]])b[x]=i;
  for(int i=0;i<4;i++)for(int x:options[rest[i]].a){assert(b[x]<0);b[x]=i+16;}
  char name[100];snprintf(name,100,"candidates/full20-%lld.txt",hit++);FILE*o=fopen(name,"w");assert(o);
  for(int x=0;x<144;x++){assert(b[x]>=0);fprintf(o,"%d%c",b[x],x%12==11?'\n':' ');}
  fclose(o);printf("full %d saved %s\n",instance,name);return;
 }
 if(d>=4)return;
 U bit=left&-left;
 for(int i=0;i<(int)options.size();i++){
  auto &e=options[i];
  if((e.m&bit)&&!(e.m&~left)){rest[d]=i;solve(left^e.m,d+1);}
 }
}
long long hist[13],hist7[1000],hist8[1000],miss[33],countAll[5000];
int main(int argc,char**argv){
 assert(argc==4);upper=atoi(argv[3]);assert(upper<=12);
 FILE*f=fopen("data/n12-k7.bin","rb");assert(f);
 for(auto&v:prefix)for(int j=0;j<7;j++){int a=fgetc(f);assert(0<=a&&a<144);v.push_back(a);}
 assert(fgetc(f)==EOF);fclose(f);
 for(int x=0;x<144;x++)for(int y=0;y<144;y++){
  int a=abs(x/12-y/12),b=abs(x%12-y%12);
  if(!a||!b||a==b)board[x][y/64]|=U(1)<<(y%64);
 }
 file=fopen(argv[2],"w");assert(file);f=fopen(argv[1],"rb");assert(f);
 while(fread(taken,sizeof(int),16,f)==16){
  bool used[144]={};holes.clear();options.clear();
  for(int i=0;i<16;i++){
   assert(taken[i]>=0&&taken[i]<840);
   for(int x:prefix[taken[i]]){assert(!used[x]);used[x]=true;}
  }
  for(int x=0;x<144;x++)if(!used[x])holes.push_back(x);
  assert(holes.size()==32);
  for(int x=0;x<144;x++){
   covers[x]=0;for(int y=0;y<32;y++){
    int i=holes[y];if((board[x][i/64]>>(i%64))&1)covers[x]|=U(1)<<y;
   }
  }
  U left=0xffffffffu;enumerate(0,left,{~0ULL,~0ULL,65535},0);
  sort(options.begin(),options.end(),[](auto&x,auto&y){return x.a<y.a;});
  fprintf(file,"%d %zu",instance,options.size());int c7=0,c8=0;U all=0;
  for(auto&t:options){
   int k=t.a.size();assert(k>=7&&k<=upper);hist[k]++;c7+=k==7;c8+=k==8;all|=t.m;
   fprintf(file," %llu",t.m);
  }
  assert(options.size()<5000&&c7<1000&&c8<1000);
  hist7[c7]++;hist8[c8]++;miss[32-__builtin_popcountll(all)]++;countAll[options.size()]++;
  fputc('\n',file);solve(left,0);
  ++instance;
  if(instance%5000==0){printf("processed %d nodes %lld\n",instance,calls);fflush(stdout);}
 }
 assert(feof(f));fclose(f);fclose(file);
 auto show=[](const char*name,long long*p,int n){printf("%s",name);for(int i=0;i<n;i++)if(p[i])printf(" %d:%lld",i,p[i]);puts("");};
 show("sizes",hist,13);show("number of sevens",hist7,1000);show("number of eights",hist8,1000);show("number of options",countAll,5000);
 show("holes with no support",miss,33);show("depth",exact,5);printf("processed %d nodes %lld complete %lld\n",instance,calls,hit);
}
