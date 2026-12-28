#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <algorithm>
#include <cassert>
using namespace std;
int n,K,all; long long hit[14],seen[14]; unsigned char board[13];
FILE *out[14];
void rec(int i,int used,int cols,int plus,int minus,int holes){
 // plus bit row+col, minus bit n-1-row+col
 ++seen[used];
 bool ok=true;
 for(int r=holes | (all & -(1<<i));r;r&=r-1){
  int j=__builtin_ctz(r);
  if(all & ~(cols | (plus>>j) | (minus>>(n-1-j)))){ok=false;break;}
 }
 if(ok){
  hit[used]++;
  if(out[used]) fwrite(board,1,used,out[used]);
  return;
 }
 if(used==K)return;
 for(int row=i;row<n;row++){
  int free=all & ~(cols | (plus>>row) | (minus>>(n-1-row)));
  while(free){
   int v=free&-free;free-=v;
   board[used]=row*n+__builtin_ctz(v);
   rec(row+1,used+1,cols|v,plus|(v<<row),minus|(v<<(n-1-row)),holes);
  }
  holes|=1<<row;
 }
}
int main(int argc,char**argv){
 n=atoi(argv[1]);K=atoi(argv[2]);assert(1<=K && K<=n&&n<=13);
 all=(1<<n)-1;
 for(int i=3;i<argc;i++){int k=atoi(argv[i]);char name[100];sprintf(name,"data/n%d-k%d.bin",n,k);out[k]=fopen(name,"wb");assert(out[k]);}
 rec(0,0,0,0,0,0);
 for(int i=0;i<=K;i++)printf("%d size %d independent %lld maximal %lld\n",n,i,seen[i],hit[i]);
}
