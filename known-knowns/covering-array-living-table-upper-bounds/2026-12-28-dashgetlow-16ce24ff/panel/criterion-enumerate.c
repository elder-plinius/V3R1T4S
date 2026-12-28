#include <stdio.h>

enum { N=343, K=38, V=5, TUPLES=V*V*V };
static unsigned char x[K][N];
int main(void) {
    for (int r=0;r<N;++r) {
        for (int c=0;c<K;++c) {
            int digit=getchar();
            if (digit<'0' || digit>='0'+V) return 2;
            x[c][r]=digit-'0';
            if (getchar()!=(c==K-1?'\n':' ')) return 2;
        }
    }
    if (getchar()!=EOF || ferror(stdin)) return 2;
    int subsets=0, missing=0, singletons=0;
    for (int c=2;c<K;++c)
    for (int b=1;b<c;++b)
    for (int a=0;a<b;++a) {
        unsigned counts[TUPLES]={0};
        for (int r=0;r<N;++r)
            ++counts[x[a][r]+V*(x[b][r]+V*x[c][r])];
        for (int t=0;t<TUPLES;++t) {
            missing+=counts[t]==0;
            singletons+=counts[t]==1;
        }
        ++subsets;
    }
    printf("subsets=%d tests=%d singletons=%d missing=%d\n",
           subsets,subsets*TUPLES,singletons,missing);
    return missing!=0 || subsets!=8436;
}
