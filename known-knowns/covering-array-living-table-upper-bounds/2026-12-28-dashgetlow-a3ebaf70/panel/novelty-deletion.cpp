#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
using namespace std;
constexpr int R=2169, C=140;
static int a[C][R], found[R];
static bool used[R][C];
int main(){
 for (int r=0;r<R;r++) for(int i=0;i<C;i++){
  int v; cin>>v; assert(cin&&v>=0&&v<9); a[i][r]=v;
 }
 int extra; assert(!(cin>>extra));
 int togo=R;
 for(int i=0;i<C && togo;i++)for(int j=i+1;j<C && togo;j++)for(int k=j+1;k<C && togo;k++){
  int f[729]={}, code[R];
  for(int r=0;r<R;r++) ++f[code[r]=81*a[i][r]+9*a[j][r]+a[k][r]];
  for(int r=0;r<R;r++)if(found[r]<39 && !used[r][i]&&!used[r][j]&&!used[r][k]&&f[code[r]]==1){
   used[r][i]=used[r][j]=used[r][k]=true;
   if(++found[r]==39)--togo;
  }
 }
 cout<<"Rows missing a packing of 39 private triples: "<<togo<<". Smallest packing: "<<*min_element(found,found+R)<<"\n";
}
