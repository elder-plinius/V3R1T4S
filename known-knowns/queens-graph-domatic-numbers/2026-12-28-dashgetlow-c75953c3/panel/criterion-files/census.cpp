// Count every maximal independent set with <=7 queens. No catalogue input.
#include <bitset>
#include <cassert>
#include <cstdio>
#include <algorithm>
using Mask = std::bitset<169>;
Mask nbr[169], mark;
int path[7], counts[8];
long long visits;
void explore(Mask needs, Mask choices, int d){
    ++visits;
    if(needs.none()){
        ++counts[d];
        int z[7];
        std::copy(path,path+d,z);
        std::sort(z,z+d);
        int hits=0;
        for(int i=0; i<d; ++i){
            printf("%d%c",z[i],i+1==d?'\n':' ');
            hits += mark[z[i]];
        }
        assert(hits && d==7);
        return;
    }
    // Among the first and last outstanding squares, use the scarcer.
    int i=0,j=168;
    while(!needs[i])++i;
    while(!needs[j])--j;
    Mask a=choices & nbr[i], b=choices & nbr[j];
    if(d==6){
        a &= b;
        for(int p=i+1;p<j && a.any();++p)if(needs[p])a &= nbr[p];
    }else if(b.count()<a.count())a=b;
    // Split by the least chosen witness to the selected demand.
    for(int p=0;a.any();++p)if(a[p]){
        path[d]=p;
        a.reset(p); choices.reset(p);
        explore(needs & ~nbr[p], choices & ~nbr[p],d+1);
    }
}
int main(){
    for(int p=0;p<169;++p){
        int r=p/13,c=p%13;
        if(((r==0||r==12)&&(c==0||c==12))||p==84)mark.set(p);
        for(int x=-1;x<=1;++x)for(int y=-1;y<=1;++y)
          for(int t=0;t<13;++t){
            int i=r+t*x,j=c+t*y;
            if(i<0||i>12||j<0||j>12)break;
            nbr[p].set(13*i+j);
          }
    }
    explore(~Mask(),~Mask(),0);
    fprintf(stderr,"Visited %lld states, counts for sizes 0 through 7",visits);
    for(int n:counts)fprintf(stderr," %d",n);
    fprintf(stderr,"\n");
}
