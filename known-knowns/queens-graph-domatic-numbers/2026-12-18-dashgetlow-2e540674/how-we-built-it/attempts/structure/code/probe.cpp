#include <cstdio>
#include <array>
#include <vector>
#include <algorithm>
#include <map>
#include <cstring>
#include <cstdlib>
using namespace std;
using U=unsigned long long;
struct B {
 U a=0,b=0,c=0;
 void add(int x){(x<64?a:x<128?b:c)|=1ULL<<(x%64);}
 bool has(int x)const{return ((x<64?a:x<128?b:c)>>(x%64))&1;}
 bool operator*(B x)const{return (a&x.a)|(b&x.b)|(c&x.c);}
 B operator|(B x)const{return {a|x.a,b|x.b,c|x.c};}
 B operator-(B x)const{return {a&~x.a,b&~x.b,c&~x.c};}
 B operator&(B x)const{return {a&x.a,b&x.b,c&x.c};}
 int count()const{return __builtin_popcountll(a)+__builtin_popcountll(b)+__builtin_popcountll(c);}
 int first()const{return a?__builtin_ctzll(a):b?64+__builtin_ctzll(b):c?128+__builtin_ctzll(c):-1;}
 bool operator<(B x)const{return a!=x.a?a<x.a:b!=x.b?b<x.b:c<x.c;}
};
vector<B> read(const char* path,int n){
 FILE*f=fopen(path,"r");vector<B> v;
 int x;
 while(fscanf(f,"%d",&x)==1){B t;t.add(x);for(int j=1;j<n;j++){if(fscanf(f,"%d",&x)!=1)abort();t.add(x);}v.push_back(t);}
 fclose(f);return v;
}
B full{~0ULL,~0ULL,65535};
B sym(B t,int d){
 B u;
 for(int i=0;i<144;i++)if(t.has(i)){
   int x=i/12,y=i%12;
   if(d&1)swap(x,y);if(d&2)x=11-x;if(d&4)y=11-y;
   u.add(12*x+y);
 }
 return u;
}
vector<B>seven=read("attempts/structure/seven",7),eight=read("attempts/structure/eight",8);
map<B,vector<int>> reps;
void gen(int k,int start,B mask,vector<int>&p){
 if(p.size()==k){
   for(int d=1;d<8;d++)if(sym(mask,d)<mask)return;
   reps[mask]=p;return;
 }
 for(int i=start;i<72;i++)if(!(mask*seven[i])){
   p.push_back(i);gen(k,i+1,mask|seven[i],p);p.pop_back();
 }
}
#ifndef LIB
long long cc[12],ok[12];int maxd;
void probe(vector<B>&v,B free,int d){
 ++cc[d];maxd=max(maxd,d);
 int need=free.count()/8;int surplus=free.count()%8;
 B u{};
 for(auto t:v)u=u|t;
 if((free-u).count()<=surplus)++ok[d];
 if(d==5)return;
 for(int i=0;i<v.size();i++){
    vector<B> w;
    for(int j=i+1;j<v.size();j++)if(!(v[i]*v[j]))w.push_back(v[j]);
    probe(w,free-v[i],d+1);
 }
}
int main(int argc,char**argv){
 vector<int> p;
 int k=atoi(argv[1]);gen(k,0,{},p);
 printf("k %d distinct D4 residuals %zu\n",k,reps.size());fflush(stdout);
 int i=0;long long tot=0;int mn=1<<20,mx=0;
 for(auto &[mask,v]:reps){
   vector<B> w;
   for(auto t:eight)if(!(mask*t))w.push_back(t);
   mn=min(mn,(int)w.size());mx=max(mx,(int)w.size());tot+=w.size();
   if(k>=11)probe(w,full-mask,0);
   if(++i==atoi(argv[2]))break;
 }
 printf("tested %d residual 8s min %d max %d total %lld\n",i,mn,mx,tot);
 for(int j=0;j<=maxd;j++)printf("%d %lld compatible eight packs\n",j,cc[j]);
}
#endif
