#include <array>
#include <algorithm>
#include <random>
#include <cmath>
#include <iostream>
#include <fstream>
#include <vector>
using namespace std;
struct Setup{
 int pre[7][5];int p[3][7][5],s[3][5],g[20][2];
};
using M=unsigned __int128;
M mask[14][5],one[5],bit[95];
int val[95][15];
int d(int a){return (a+15)%5;}
struct Coef{int k,u,v;};
vector<Coef> sec[7][7];
int cost(Setup&v,int n){
 for(int h=0;h<3;h++)for(int i=0;i<7;i++){
  int b=i/2==h?-1:v.s[h][i<2*h?i:i-2];
  for(int x=0;x<5;x++)for(int y=0;y<5;y++){
   auto &r=val[25*h+5*x+y];r[2*i]=v.p[h][i][b<0?x:(y+b*x)%5];r[2*i+1]=(r[2*i]+h+2)%5;r[14]=x;
  }
 }
 for(int x=0;x<5;x++)for(int t=1;t<=4;t++){
 int k=4*x+t-1;auto&r=val[75+k];
 for(int i=0;i<6;i++){r[2*i]=v.p[i/2][i][(x+(1+i%2)*t)%5];r[2*i+1]=(r[2*i]+2+i/2)%5;}
 r[12]=v.g[k][0];r[13]=v.g[k][1];r[14]=x;
 }
 M m[15][5]={};
 for(int i=0;i<95;i++)for(int j=0;j<15;j++)m[j][val[i][j]]|=bit[i];

 int c=0;int req[31][5]={},rev[31][5]={};
 for(int t=0;t<n;t++){
 M a[14];for(int i=0;i<14;i++)a[i]=m[i][i<12?0:t];
 for(int i=0;i<14;i++){
  M b=a[i]&m[14][t];c+=!b;
  for(int j=0;j<(i/2)*2;j++)if(!(b&a[j])){
   int x=v.pre[j/2][d(-(j%2))],y=v.pre[i/2][d((i>=12?t:0)-i%2)];
   for(auto [k,u,z]:sec[j/2][i/2])if(k>=7){
    int h=(x*u+y*z)%5;
    if((req[k][t]&&req[k][t]!=h+1)||(rev[k][h]&&rev[k][h]!=t+1))c++;
    else{req[k][t]=h+1;rev[k][h]=t+1;}
   }
  }
 }
 for(int h:{0,4})for(int i=h;i<h+2;i++)for(int j=h+2;j<h+4;j++)for(int k:{12,13})if(!(a[i]&a[j]&a[k])){
  auto z=sec[i/2][j/2].front();
  c+=((z.u*v.pre[i/2][d(-i%2)]+z.v*v.pre[j/2][d(-j%2)])%5!=v.pre[6][d(t-k%2)]);
 }
 }
 return c;
}
int main(int argc,char**argv){
 for(int i=0;i<95;i++)bit[i]=M(1)<<i;
 ifstream f("attempts/orbit/coeff.in");int i,j,k,u,w;while(f>>i>>j>>k>>u>>w)sec[i][j].push_back({k,u,w});mt19937 g(110232);auto R=[&](int n){return int(g()%n);};
 for(int n=2;n<5;n++){
 int best=1000;
 for(int seed=0;seed<12&&best;seed++){
 Setup v{};for(auto&u:v.pre)for(int i=0;i<5;i++)u[i]=i;
 for(int h=0;h<3;h++){
 for(int i=0;i<7;i++)for(int u=0;u<5;u++)v.p[h][i][u]=i/2==h?d(-(2+h)*u*(i%2?3:1)+100):d(-(h+2)*(i%2?1-u:u)+100);
 for(int i=0;i<5;i++)v.s[h][i]=i;
 }
 int score=cost(v,n);
 for(int z=1;z<=200000&&best;z++){
 Setup w=v;int type=R(12),h=R(3);
 if(type<6){int* p=w.p[h][R(7)];swap(p[R(5)],p[R(5)]);}
 else if(type<8){swap(w.s[h][R(5)],w.s[h][R(5)]);}
 else if(type>=10){int*p=w.pre[R(7)];swap(p[R(5)],p[R(5)]);}else w.g[R(20)][R(2)]=R(5);
 int c=cost(w,n);double T=(seed%2?1.3:0.65)*pow(.035,(z%40000)/40000.);
 if(c<=score||exp((score-c)/T)>R(1000000)*1.e-6){score=c;v=w;}
 if(score<best){best=score;cout<<n<<" "<<seed<<" "<<z<<" "<<score;
 for(auto&t:v.pre){cout<<" ";for(int h:t)cout<<h;}cost(v,n);for(auto&r:val){cout<<" ";for(int u:r)cout<<u;}cout<<endl;}
 }
 if(best)cout<<"checkpoint "<<n<<" "<<seed<<" "<<best<<endl;
 }
 if(best)break;
 }}
