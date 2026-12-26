#define LIB
#include "../../structure/code/probe.cpp"
#include <cassert>
int main(int argc,char**argv){
 int n=atoi(argv[1]);
 auto pool=read(argv[2],n);vector<B>a;
 for(auto b:pool)for(int d=0;d<8;d++)a.push_back(sym(b,d));
 sort(a.begin(),a.end());a.erase(unique(a.begin(),a.end(),[](B x,B y){return !(x<y||y<x);}),a.end());
 B A[144];for(int i=0;i<144;i++)for(int j=0;j<144;j++)if(i!=j&&(i/12==j/12||i%12==j%12||abs(i/12-j/12)==abs(i%12-j%12)))A[i].add(j);
 int h[145]={};FILE*f=fopen(argv[3],"w");
 for(auto t:a){
    assert(t.count()==n);int z=0;for(auto q:A)z+=!(t*q);h[z]++;
    int k=n;
    for(int i=0;i<144;i++)if(t.has(i))fprintf(f,"%d%c",i,--k?' ':'\n');
 }
 fclose(f);
 printf("total %zu\n",a.size());for(int i=0;i<=144;i++)if(h[i])printf("defects %d: %d\n",i,h[i]);
}
