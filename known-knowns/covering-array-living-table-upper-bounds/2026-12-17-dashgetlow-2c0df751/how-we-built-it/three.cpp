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
 int global=999;
 for(int seed=atoi(argv[1]);seed<atoi(argv[2]);seed++){
  mt19937 g(650013+seed);auto R=[&](int n){return int(g()%n);};
  wh=seed%3;C=1+seed/3%3;exceptional=mixed=0;fill_n(same,5,0);
  for(int r=25;r<120;r++){
   int t=r<100?r/5%5:(r-100)/4;bool sw=t>=3&&(r<100?(r-25)/25==wh:r%4<C);
   B bit=B(1)<<r;same[t]|=bit;if((sw?7-t:t)==3)exceptional|=bit;if(sw&&t==3)mixed|=bit;
  }
  State v{};
  for(int i=0;i<6;i++){
   auto &b=v.s[i];b.u=i==0?4:i==2?0:R(5);b.v=i==0||i==2?b.u:(b.u+1+R(4))%5;
   for(int j=0;j<5;j++)b.line[j]=j;
   for(int h=0;h<3;h++){b.ord[h]=h;b.d[h]=h+2;for(int j=0;j<5;j++)b.p[h][j]=j;}
   if(i<3)for(int j=0;j<20;j++)b.gs[j]=j%4;
   b.calc(i);
  }
  int score=v.score(),low=score;State best=v;
  auto emit=[&](int n){assert(best.score()==low);cout<<seed<<" "<<n<<" "<<low<<" "<<wh<<" "<<C;for(auto&b:best.s)b.out();cout<<endl;};
  emit(0);
  for(int step=1;step<=atoi(argv[3]);step++){
   if(!(step%60000)){cout<<"checkpoint "<<seed<<" "<<step<<" "<<low<<endl;v=best;score=low;}
   int i=R(6),op=R(16),h=R(3);auto &p=v.s[i];auto before=p;int old=v.score(i);
   if(op<6)swap(p.p[h][R(5)],p.p[h][R(5)]);
   else if(op<8)swap(p.d[h],p.d[R(3)]);
   else if(op<10)swap(p.line[1+R(4)],p.line[1+R(4)]);
   else if(op==10){
    if(i==0||i==2)p.u=p.v=4*R(2);else if(R(2))p.u=R(5);else p.v=R(5);if(i!=0&&i!=2&&p.u==p.v){p=before;continue;}
   }else if(i>=3){
    int j=R(2),w=R(3);(j?p.freeB:p.gs)[R(20)]=w==0?0:((w==1?p.u:p.v)+j)%5;
   }else if(R(5)==0)swap(p.ord[R(3)],p.ord[R(3)]);
   else{
    int t=R(5),x=R(4),y=R(4);if(t>=3&&(x<C)!=(y<C))continue;
    swap(p.gs[4*t+x],p.gs[4*t+y]);
   }
   p.calc(i);int delta=v.score(i)-old;
   double T=(seed/9%2?.80:1.03)*pow(.043,(step%60000)/60000.);
   if(delta>0&&exp(-delta/T)>-1&&exp(-delta/T)<R(1000000)*1e-6)p=before;
   else score+=delta;
   if(score<low){best=v;low=score;if(low<global||low<5){global=min(global,low);emit(step);}if(!low)return 0;}
  }
  emit(atoi(argv[3]));
 }
}
