// Fold about a cell. Top and bottom rows after the equator are independent tilings of the same footprint.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <array>
#include <cassert>
#include <cmath>
#include <algorithm>
#include <cstdint>
#include <string>
#include <utility>
#include <ctime>
using namespace std;using U=uint64_t;
using Pt=pair<int,int>;using Tile=array<Pt,7>;
int W,H,r; U limit,vis,hit,memo,prune,tips,seeds,seedcap;int mode;vector<Tile> os,tiles;struct C{U a,b;Tile t;};vector<C> cross_[16];vector<U> begin_[16];vector<U> need[16][66];
struct Entry {U a,b;int x,available;};const int NB=1<<20;vector<Entry> tab;
U hashit(U x){x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;return x^(x>>31);}
void addtile(U f,int x,int y,int sign){Tile t;int i=0;while(f){int j=__builtin_ctzll(f);f&=f-1;t[i++]={sign*((x+j)%W-r),sign*(y+(x+j)/W)};}assert(i==7);tiles.push_back(t);}
bool support(U occupied,int x,int target){for(U m:need[x][target])if(!(occupied&m))return true;return false;}
// Every bit here denotes an occupied cell of a tiling, not a mandated member of the outline.
bool tail_(U a,U b,int x,int y){
 if(a==b){tips++;return true;}
 if(vis>=limit||vis-seedcap>=hit)return false;
 if((a&b)&1){int skip=__builtin_ctzll(~(a&b));a>>=skip;b>>=skip;x+=skip;y+=x/W;x%=W;if(a==b){tips++;return true;}}
 vis++;if(y>H||x+(63-__builtin_clzll(a|b))>=(H+1-y)*W){prune++;return false;}
 U lo=min(a,b),hi=max(a,b);U hv=hashit(lo*1099511628211ULL+(hi^U(x+1)*16777259))&(NB-1);Entry &e=tab[hv];
 if(e.a==lo && e.b==hi && e.x==x && e.available>=H-y){memo++;return false;}e={lo,hi,x,H-y};
 U dif=a^b;
 while(dif){int i=__builtin_ctzll(dif);dif&=dif-1;if(!support(((a>>i)&1)?b:a,x,i)){prune++;return false;}}
 int nx=(x+1)%W,ny=y+(x==W-1);
 if((a|b)&1){int swap=bool(a&1);U empty=swap?b:a;
    for(U f:begin_[x])if(!(f&empty)){
      if(tail_((a|(swap?0:f))>>1,(b|(swap?f:0))>>1,nx,ny)){addtile(f,x,y,swap?-1:1);return true;}
      if(vis>=limit||vis-seedcap>=hit)return false;
    }
 }else{
    if(tail_(a>>1,b>>1,nx,ny))return true;
    for(U f:begin_[x])if(!(a&f))for(U g:begin_[x])if(f!=g&&!(b&g)){
      if((mode&1) && !((f&b)|(g&a)))continue;
      if(tail_((a|f)>>1,(b|g)>>1,nx,ny)){addtile(f,x,y,1);addtile(g,x,y,-1);return true;}
      if(vis>=limit||vis-seedcap>=hit)return false;
    }
 }
 return false;
}
bool middle(U a,U b,int j){
 if(vis>=limit)return false;
 if(j>r){seeds++;seedcap=vis;return tail_(a>>W,b>>W,0,1);}
 int u=r+j,v=r-j;
 if((a>>u)&1){if((a>>v)&1)return middle(a,b,j+1);std::swap(u,v);}
 else if(!((a>>v)&1)){
   U mark=(1ULL<<u)|(1ULL<<v);if(middle(a|mark,b|mark,j+1))return true;
 }
 for(auto &q:cross_[u])if(!(q.a&a)&&!(q.b&b)){
    if(middle(a|q.a,b|q.b,j)){tiles.push_back(q.t);return true;}
    if(vis>=limit)return false;
 }
 return false;
}
void form(string s){Tile t;int n=0,x=0,y=0;for(char c:s){if(c=='/'){y++;x=0;continue;}if(c=='#')t[n++]={x,y};x++;}assert(n==7);
 for(int i=0;i<8;i++){
   Tile u=t;int X=99,Y=99;for(auto [a,b]:u){X=min(a,X);Y=min(b,Y);}for(auto&[a,b]:u){a-=X;b-=Y;}sort(u.begin(),u.end());if(find(os.begin(),os.end(),u)==os.end())os.push_back(u);
   for(auto&[a,b]:t){swap(a,b);a=-a;if(i==3)b=-b;}
 }
 for(Tile o:os){int w=0,h=0;for(auto [a,b]:o){w=max(w,a+1);h=max(h,b+1);}assert(h<=5);
  for(int x=0;x+w<=W;x++){
   U bits=0;for(auto [a,b]:o)bits|=1ULL<<(x+a+b*W);int low=__builtin_ctzll(bits);begin_[low].push_back(bits>>low);
   for(int y=1-h;y<=0;y++){C z={0,0,o};for(auto&[a,b]:z.t){a+=x-r;b+=y;if(b>=0)z.a|=1ULL<<(a+r+b*W);if(b<=0)z.b|=1ULL<<(r-a-b*W);}
    for(auto [a,b]:z.t)if(b==0)cross_[a+r].push_back(z);
   }
  }
 }
 for(int x=0;x<W;x++)for(int i=0;i<5*W;i++)for(U f:begin_[(x+i)%W]){U g=f<<i;while(g){int pos=__builtin_ctzll(g);g&=g-1;need[x][pos].push_back(f<<i);}}
}
int main(int argc,char**argv){assert(argc==7);W=atoi(argv[2]);r=W/2;H=atoi(argv[3]);limit=atoll(argv[4]);hit=atoll(argv[5]);mode=atoi(argv[6]);assert(W%2&&W<=11&&H>0&&H<=80);tab.resize(NB);form(argv[1]);bool win=false;auto now=clock();
 for(auto& c:cross_[r])if(middle(c.a,c.b,1)){win=true;tiles.push_back(c.t);break;}
 printf("%s W=%d H=%d max=%llu seedcap=%llu mode=%d calls=%llu cache=%llu prune=%llu seeds=%llu cpu=%.6f hit=%zu\n",argv[1],W,H,(long long)limit,(long long)hit,mode,(long long)vis,(long long)memo,(long long)prune,(long long)seeds,double(clock()-now)/CLOCKS_PER_SEC,tiles.size());
 if(win)for(auto t:tiles){for(auto [x,y]:t)printf("%d %d ",x,y);puts("");}return 0;}
