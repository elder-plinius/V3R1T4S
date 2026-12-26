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
void dfs(B h,B avail,int left,int slack){
 if((++nodes[left]&16777215)==0&&left==2){fflush(out);printf("cpu %.2f hits %lld nodes2 %lld\n",double(clock())/CLOCKS_PER_SEC,hits,nodes[2]);fflush(stdout);}
 if(left==0&&h.count()<=slack){
   for(int j=k;j;j--)fprintf(out,"%d%c",path[j],j==1?'\n':' ');
   ++hits;return;
 }
 if(!left)return;
 if(left==1){
    for(int i;(i=avail.first())>=0;){
       avail.del(i);
       if((h-a[i]).count()<=slack){path[1]=i;dfs(h-a[i],avail,0,slack);}
    }
    return;
 }
 if(h.first()<0){fprintf(stderr,"loose prefix omitted\n");return;}
 B cand{};int best=999,pivot=-1;
 for(B q=h;q.first()>=0;){
    int i=q.first();q.del(i);
    B b=a[i]&avail;
    if(!slack&&left==1){avail=b;if(b.first()<0)return;cand=b;continue;}
    int z=b.count();if(!z&&!slack)return;
    if(z<best){cand=b;best=z;pivot=i;}
 }
 if(slack){B q=h;q.del(pivot);dfs(q,avail-a[pivot],left,slack-1);}
 for(int v;(v=cand.first())>=0;){
    cand.del(v);avail.del(v);path[left]=v;
    dfs(h-a[v],avail,left-1,slack);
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
 
 B used{};int index=0;
 for(int x=0;x<6;x++)for(int y=x;y<6;y++){
    int v=x*12+y;path[k]=v;
    for(int a:{x,11-x})for(int b:{y,11-y}){used.add(a*12+b);used.add(b*12+a);}
    B avail=all-used; // restore larger members of the same minimum orbit
    for(int a:{x,11-x})for(int b:{y,11-y}){
      if(a*12+b>v)avail.add(a*12+b);
      if(b*12+a>v)avail.add(b*12+a);
    }
    if(index>=atoi(argv[4])&&index<atoi(argv[5])){
      dfs(all-a[v],avail,k-1,atoi(argv[6]));fflush(out);
      printf("finished %d anchor %d cpu %.2f hits %lld\n",index,v,double(clock())/CLOCKS_PER_SEC,hits);fflush(stdout);
    }
    index++;
 }

 printf("n %d k %d hits %lld cpu %.3f nodes by left",n,k,hits,double(clock())/CLOCKS_PER_SEC);
 for(int i=0;i<=k;i++)printf(" %lld",nodes[i]);puts("");fclose(out);
}
