#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <limits.h>

// Transpose exactly N rows of K digits. No coercion or ignored tokens.
static unsigned char a[140][2169], used[2169][140];
static void check(const char *name, int n, int k) {
    FILE *f = fopen(name, "rb");
    if(!f) { perror(name); exit(2); }
    for(int r=0; r<n; r++) for(int c=0; c<k; c++){
        int x = fgetc(f), sep=fgetc(f);
        if(x<'0'||x>'8'|| sep != (c+1==k?'\n':' ')) {
            fprintf(stderr,"bad data row=%d col=%d\n",r,c); exit(2);
        }
        a[c][r]=x-'0';
    }
    if(fgetc(f)!=EOF || ferror(f)) exit(2);
    fclose(f);
    int triples=0, private_count[2169]={0}, packed[2169]={0};
    long long singles=0;
    memset(used,0,sizeof used);
    for(int i=0;i<k;i++)for(int j=i+1;j<k;j++)for(int h=j+1;h<k;h++) {
        unsigned short count[729]={0},owner[729]={0};
        ++triples;
        for(int r=0;r<n;r++) {
            int x=(a[h][r]*9+a[i][r])*9+a[j][r];
            count[x]++;
            owner[x]=r;
        }
        for(int x=0;x<729;x++){
            if(count[x]==0) {
                fprintf(stderr,"uncovered %d %d %d code %d\n",h,i,j,x);
                exit(1);
            }
            if(count[x]!=1) continue;
            int r=owner[x];
            ++singles;
            private_count[r]++;
            if(!used[r][i]&&!used[r][j]&&!used[r][h]) {
                used[r][i]=used[r][j]=used[r][h]=1;
                packed[r]++;
            }
        }
    }
    int low=INT_MAX,minpack=INT_MAX,weak=0;
    for(int r=0;r<n;r++) {
        if(private_count[r]<low) low=private_count[r];
        if(packed[r]<minpack) minpack=packed[r];
        if(packed[r]<=k-102) {
            if(++weak<=12) printf("inconclusive packing row %d singles %d disjoint %d\n",r,private_count[r],packed[r]);
        }
    }
    printf("%s %dx%d triples %d tuple requirements %lld singleton occurrences %lld min-private %d min-disjoint %d inconclusive %d\n",
        name,n,k,triples,729LL*triples,singles,low,minpack,weak);
}
int main(void) {
    check("claim/array.txt",2168,102);
    check("claim/CA_2169_3_140_9.txt",2169,140);
    return 0;
}
