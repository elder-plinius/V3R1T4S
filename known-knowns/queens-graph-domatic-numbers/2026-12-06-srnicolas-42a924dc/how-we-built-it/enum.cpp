#include <bits/stdc++.h>
using namespace std;
struct B{
 array<uint64_t,3>a={};
 B operator&(B b)const{return {{a[0]&b.a[0],a[1]&b.a[1],a[2]&b.a[2]}};}
 B operator|(B b)const{return {{a[0]|b.a[0],a[1]|b.a[1],a[2]|b.a[2]}};}
 B operator^(B b)const{return {{a[0]^b.a[0],a[1]^b.a[1],a[2]^b.a[2]}};}
 bool any()const{return a[0]||a[1]||a[2];}
 int pop()const{return __builtin_popcountll(a[0])+__builtin_popcountll(a[1])+__builtin_popcountll(a[2]);}
 void toggle(int i){a[i>>6]^=1ULL<<(i&63);}
 int take(){for(int j=0;j<3;j++)if(a[j]){int k=j*64+__builtin_ctzll(a[j]);a[j]&=a[j]-1;return k;}return -1;}
};
B adj[192],closed[192];
int K,n,mode;
long long visits=0,counted=0;
array<int,20> path;
ofstream out;
void emit(int num){
  ++counted;vector<int> v(path.begin(),path.begin()+num);sort(v.begin(),v.end());
  for(int x:v)out<<x<<" ";
  out<<'\n';
}
void walk(B left,B cand,int need,int num){
 ++visits;
 if(!need){if(!left.any())emit(num);return;}
 if(cand.pop()<need)return;
 if(need==1){
  for(B z=left;z.any();){int l=z.take();cand=cand&adj[l];if(!cand.any())return;}
  while(cand.any()){path[num]=cand.take();emit(num+1);}
  return;
 }
 if(!left.any()){
  while(cand.any()){int x=cand.take();path[num]=x;
   walk(left,mode==2?cand^(cand&closed[x]):cand,need-1,num+1);
  }
  return;
 }
 B opt,un=left;int least=1000;
 while(un.any()){
  int l=un.take();B s=cand&adj[l];int c=s.pop();
  if(!c)return;
  if(c<least){opt=s;least=c;if(c==1)break;}
 }
 while(opt.any()){
  int x=opt.take();cand.toggle(x);path[num]=x;
  walk(left^(left&adj[x]),mode==2?cand^(cand&closed[x]):cand,need-1,num+1);
 }
}
int main(int argc,char**argv){
 n=atoi(argv[1]);mode=atoi(argv[2]); K=atoi(argv[3]);
 for(int i=0;i<n*n;i++)for(int j=0;j<n*n;j++){
  bool ok=i/n==j/n||i%n==j%n||abs(i/n-j/n)==abs(i%n-j%n);
  if(ok){closed[i].toggle(j);if(mode!=1||i!=j)adj[i].toggle(j);}
 }
 B all;for(int i=0;i<n*n;i++)all.toggle(i);
 out.open("q"+to_string(n)+"-m"+to_string(mode)+"-k"+to_string(K)+".txt");
 walk(all,all,K,0);cerr<<"finished n "<<n<<" mode "<<mode<<" k "<<K<<" count "<<counted<<" nodes "<<visits<<endl;
}
