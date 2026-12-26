#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <algorithm>
#include <ctime>
using namespace std;
using U=uint64_t;
struct B{
 U w[3];
 void add(int i){w[i>>6]|=1ULL<<(i&63);}
 void del(int i){w[i>>6]&=~(1ULL<<(i&63));}
 B operator&(B b)const{return {w[0]&b.w[0],w[1]&b.w[1],w[2]&b.w[2]};}
 B operator-(B b)const{return {w[0]&~b.w[0],w[1]&~b.w[1],w[2]&~b.w[2]};}
 int first()const{for(int i=0;i<3;i++)if(w[i])return 64*i+__builtin_ctzll(w[i]);return -1;}
 int count()const{return __builtin_popcountll(w[0])+__builtin_popcountll(w[1])+__builtin_popcountll(w[2]);}
};
B a[144],all;
long long nodes[10],hits;
int path[10],n,k;
FILE *out;
void dfs(B h,B avail,int left){
 if((++nodes[left]&16777215)==0&&left==2){fflush(out);printf("cpu %.2f hits %lld nodes2 %lld\n",double(clock())/CLOCKS_PER_SEC,hits,nodes[2]);fflush(stdout);}
 if(h.first()<0){
   if(left){fprintf(stderr,"smaller solution\n");exit(3);}
   for(int j=k;j;j--)fprintf(out,"%d%c",path[j],j==1?'\n':' ');
   ++hits;return;
 }
 if(!left)return;
 B cand{};int best=999;
 for(B q=h;q.first()>=0;){
    int i=q.first();q.del(i);
    B b=a[i]&avail;
    if(left==1){avail=b;if(b.first()<0)return;cand=b;continue;}
    int z=b.count();if(!z)return;
    if(z<best){cand=b;best=z;}
 }
 for(int v;(v=cand.first())>=0;){
    cand.del(v);avail.del(v);path[left]=v;
    dfs(h-a[v],avail,left-1);
 }
}
int main(int argc,char**argv){
 n=atoi(argv[1]);k=atoi(argv[2]);out=fopen(argv[3],"w");
 for(int i=0;i<n*n;i++){
   all.add(i);
   for(int j=0;j<n*n;j++){
    int x=abs(i/n-j/n),y=abs(i%n-j%n);
    if(i!=j&&(!x||!y||x==y))a[i].add(j);
   }
 }
 dfs(all,all,k);
 printf("n %d k %d hits %lld cpu %.3f nodes by left",n,k,hits,double(clock())/CLOCKS_PER_SEC);
 for(int i=0;i<=k;i++)printf(" %lld",nodes[i]);puts("");fclose(out);
}
