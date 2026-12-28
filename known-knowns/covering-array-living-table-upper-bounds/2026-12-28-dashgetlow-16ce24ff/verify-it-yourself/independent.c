/* Standalone certificate checker. Input format fixed by the supplied witness. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
enum {N=343,K=38,V=5,Q=125};
static int x[K][N];

static int bad(const char *error) {
    printf("reject: %s\n", error);
    return 2;
}
int main(void) {
    for (int r=0;r<N;r++) {
        for (int c=0;c<K;c++) {
            int digit=getchar();
            if (digit<'0'||digit>'4') return bad("symbol");
            x[c][r]=digit-'0';
            if (getchar()!=(c+1==K?'\n':' ')) return bad("shape or delimiter");
        }
    }
    if(getchar()!=EOF || ferror(stdin)) return bad("extra data or read error");
    int triples=0, defective=0, total=0, counts[N+1]={0};
    for(int hi=2; hi<K; hi++)
        for(int mid=1; mid<hi; mid++)
            for(int lo=0; lo<mid; lo++) {
                int seen[Q]={0};
                triples++;
                for(int r=0;r<N;r++) {
                    ++seen[x[lo][r]+5*x[mid][r]+25*x[hi][r]];
                    total++;
                }
                int miss=0;
                for (int q=0;q<Q;q++) {
                    counts[seen[q]]++;
                    if(!seen[q]) {
                        if(counts[0]==1)
                            printf("first missing (zero-based) cols=(%d,%d,%d) tuple=(%d,%d,%d)\n",
                                   lo,mid,hi,q%5,q/5%5,q/25);
                        miss++;
                    }
                }
                defective+=(miss!=0);
            }
    int bins=0, weighted=0;
    printf("shape=%dx%d alphabet=0..4 triples=%d row_projections=%d defective_triples=%d missing=%d\n",
        N,K,triples,total,defective,counts[0]);
    printf("multiplicity:frequency");
    for(int i=0;i<=N;i++) {
        bins+=counts[i]; weighted+=i*counts[i];
        if(counts[i]) printf(" %d:%d",i,counts[i]);
    }
    printf("\nrequirements=%d weighted=%d\n",bins,weighted);
    if (triples!=8436 || total!=8436*N || weighted!=total || bins!=8436*Q) return 3;
    return counts[0]!=0;
}
