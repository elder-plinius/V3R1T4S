#include <fstream>
#include <sstream>
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <cmath>
#include <random>
using namespace std;
using B=__uint128_t;
int wh,C;
B same[5],exceptional,mixed;
struct Point{
 int d[3],p[3][5],line[5],ord[3],gs[20],freeB[20],u,v;
 B z[2],a[2][2];
 int get(int i,int r,int j){
  if(r<25)return line[(i?r/5+(i-1)*(r%5):r%5)%5];
  if(r<100){
   int h=(r-25)/25,x=r/5%5,y=r%5;
   return (p[h][h==i?x:(y+(i-(i>h))*x)%5]+j*d[h])%5;
  }
  int k=r-100,t=k/4;
  if(i>=3)return j?freeB[k]:gs[k];
  int l=gs[k];
  if(t<3)l+=l>=t;
  else if(i==wh)l=l==0?7-t:ord[l-1];
  else l=l==3?7-t:ord[l];
  return (p[i][l]+j*d[i])%5;
 }
 void calc(int i){
  for(int j:{0,1}){
   z[j]=a[0][j]=a[1][j]=0;
   for(int r=0;r<120;r++){
    int w=get(i,r,j);B bit=B(1)<<r;
    if(!w)z[j]|=bit;
    if(w==(u+j)%5)a[0][j]|=bit;
    if(w==(v+j)%5)a[1][j]|=bit;
   }
  }
 }
 void out(){
  cout<<" "<<u<<v;
  for(int x:line)cout<<x;for(int x:d)cout<<x;
  for(auto&r:p)for(int x:r)cout<<x;for(int x:ord)cout<<x;
  for(int x:gs)cout<<x;for(int x:freeB)cout<<x;
 }
};
struct State{
 Point s[6];
 int score(int f=-1){
  int n=0;
  for(int i=0;i<6;i++){
   if(f<0||i==f)for(B x:s[i].a[1])n+=!(x&mixed);
   for(int j=i+1;j<6;j++){

    if(f<0||f==i||f==j){
     int tb=0,ports=0;
     for(int b:{0,1})for(int d:{0,1}){
      B y=s[i].z[b]&s[j].z[d];
      bool ia=(s[i].u+b)%5==0,ib=(s[i].v+b)%5==0,ja=(s[j].u+d)%5==0,jb=(s[j].v+d)%5==0;
      bool sec=i==0&&j==2;
      for(int t=0;t<4;t++){
       bool miss=!(y&same[t]);
       if(t==3){
        if(sec){
         if(miss&&ib&&jb)n++;
         miss=!(y&exceptional);
        }else{
         if(i!=0&&i!=2&&j!=2)n+=!(y&exceptional);
         n+=miss;continue;
        }
       }
       if(!miss)continue;
       int flag=b*2+d;
       if(j>=3||ia==ja||ib==jb||(tb>>t&1)||(ports>>flag&1)||(ports>>(3-flag)&1))n++;
       else{tb|=1<<t;ports|=1<<flag;}
      }
     }
    }
    for(int k=j+1;k<6;k++)if(f<0||i==f||j==f||k==f)
     for(int e:{0,1})for(B x:s[i].a[e])for(B y:s[j].a[e])for(B z:s[k].a[e])n+=!(x&y&z);
   }
  }
  return n;
 }
};

int main(int argc,char**argv){
 ifstream ff("attempts/orbit/three.out");string ln;int seed0=atoi(argv[1]),low0=999;State start;
 while(getline(ff,ln)){
  istringstream f(ln);int sd,z,n;
  if(!(f>>sd>>z>>n)||sd!=seed0||n>=low0)continue;
  f>>wh>>C;low0=n;
  for(auto&p:start.s){string t;f>>t;int k=0;auto nx=[&](){return t[k++]-48;};
   p.u=nx();p.v=nx();for(auto&x:p.line)x=nx();for(auto&x:p.d)x=nx();for(auto&t:p.p)for(auto&x:t)x=nx();
   for(auto&x:p.ord)x=nx();for(auto&x:p.gs)x=nx();for(auto&x:p.freeB)x=nx();assert(k==68);}
 }
 for(int seed=0;seed<20;seed++){
 mt19937 g(659+seed+200*seed0);auto R=[&](int n){return int(g()%n);};
 exceptional=mixed=0;fill_n(same,5,0);
  for(int r=25;r<120;r++){
   int t=r<100?r/5%5:(r-100)/4;bool sw=t>=3&&(r<100?(r-25)/25==wh:r%4<C);
   B bit=B(1)<<r;same[t]|=bit;if((sw?7-t:t)==3)exceptional|=bit;if(sw&&t==3)mixed|=bit;
  }

  State v=start;for(int i=0;i<6;i++)v.s[i].calc(i);
  int score=v.score(),low=score;State best=v;assert(low==low0);
  int tabu[6][128]={};
   auto emit=[&](int n){assert(best.score()==low);cout<<seed<<" "<<n<<" "<<low<<" "<<wh<<" "<<C;for(auto&b:best.s)b.out();cout<<endl;};
  emit(0);

  for(int step=1;step<=5000;step++){
   if(step%200==0){v=best;score=low;}
   if(step%500==0)cout<<"checkpoint "<<seed<<" "<<step<<" "<<low<<endl;
   int cur=100000,idx=-1,sv,code;Point chosen;
   int modes=seed%2?10:5;
   for(int r=0;r<6;r++){
    int i=(r+step)%6;
    if(r>0&&cur<score*100)break;
    int orig=v.score(i);auto&p=v.s[i];auto init=p;
    auto check=[&](int id){
     p.calc(i);int n=score+v.score(i)-orig;
     int val=100*n+(n<low?0:(tabu[i][id]>step?230:0)+R(step%11==0?300:100));
     if(val<cur){cur=val;sv=n;code=id;idx=i;chosen=p;}
     p=init;
    };
    int a=0;
    for(int h=0;h<3;h++)for(int x=0;x<5;x++)for(int y=0;y<x;y++){swap(p.p[h][x],p.p[h][y]);check(a++);}
    for(int x=0;x<3;x++)for(int y=0;y<x;y++){swap(p.d[x],p.d[y]);check(a++);swap(p.ord[x],p.ord[y]);check(a++);}
    for(int x=1;x<5;x++)for(int y=1;y<x;y++){swap(p.line[x],p.line[y]);check(a++);}
    if(i<3){for(int t=0;t<5;t++)for(int x=0;x<4;x++)for(int y=0;y<x;y++)if(t<3||(x<C)==(y<C)){swap(p.gs[4*t+x],p.gs[4*t+y]);check(a++);}}
    else for(int y=0;y<20;y++)for(int j:{0,1}){
     for(int w:{0,(p.u+j)%5,(p.v+j)%5}){
      int &x=j?p.freeB[y]:p.gs[y];if(x!=w){x=w;check(a);}
     }a++;
    }
    if(i==0||i==2){p.u=p.v=4-p.v;check(a++);}
    else for(int x=0;x<5;x++)for(int y=0;y<5;y++)if(x!=y){
      p.u=x;p.v=y;check(a++);}
   }
   v.s[idx]=chosen;tabu[idx][code]=step+R(15)+2;score=sv;
   if(score<low){low=score;best=v;emit(step);if(!low)return 0;}
   if(R(modes)==0){int i=R(6);auto&p=v.s[i];int h=R(3);swap(p.p[h][R(5)],p.p[h][R(5)]);p.calc(i);score=v.score();}
  }
  cout<<"end "<<seed<<" "<<low<<endl;
 }
}
