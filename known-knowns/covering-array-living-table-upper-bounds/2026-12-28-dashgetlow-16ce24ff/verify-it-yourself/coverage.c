/* Standalone C11 checker. Columns are taken in increasing order. */
#include <stdio.h>
#include <stddef.h>
enum { N=343, K=38 };
static unsigned char x[K][N];
static int read_matrix(void) {
    for (int r=0; r<N; r++) for (int j=0; j<K; j++) {
        int c=getchar();
        if (c<'0'||c>'4'||getchar()!=(j==K-1?'\n':' ')) return 0;
        x[j][r]=(unsigned char)(c-'0');
    }
    return getchar()==EOF && !ferror(stdin);
}
static unsigned missing(int copy, int first) {
    unsigned total=0;
    for(int i=0;i<K;i++) for(int j=i+1;j<K;j++) for(int k=j+1;k<K;k++){
        unsigned char seen[125]={0};
        int col=(copy && k==K-1)?0:k;
        for(int r=first;r<N;r++) seen[x[i][r]+5*x[j][r]+25*x[col][r]]=1;
        for(int t=0;t<125;t++) total+=1-seen[t];
    }
    return total;
}
int main(void){
    if (!read_matrix()){fputs("Invalid dimensions, separators or symbols\n",stderr);return 2;}
    unsigned original=missing(0,0), duplicate=missing(1,0), deleted=missing(0,1);
    printf("343 x 38, 5 symbols. Missing %u. Controls: copy column 1 over 38: %u. Delete row 1: %u.\n",original,duplicate,deleted);
    return original==0 && duplicate==3600 && deleted>0 ? 0:1;
}
