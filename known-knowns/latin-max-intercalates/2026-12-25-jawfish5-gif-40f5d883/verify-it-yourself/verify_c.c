/* Independent verifier C: reads a square, checks Latin property, counts intercalates
   by exhaustive enumeration of row pairs and column pairs.
   Usage: verify_c square.txt n record [diagonal]
   Exit 0 if valid and count > record (and diagonal if requested). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXN 64
static int L[MAXN][MAXN];

int main(int argc, char **argv){
    if(argc<4){ fprintf(stderr,"usage: %s square.txt n record [diagonal]\n", argv[0]); return 2; }
    int n=atoi(argv[2]);
    int record=atoi(argv[3]);
    int want_diag = argc>4 && strcmp(argv[4],"diagonal")==0;
    FILE *f=fopen(argv[1],"r");
    if(!f){ printf("REJECT: cannot open %s\n", argv[1]); return 2; }
    int cnt=0, v;
    while(fscanf(f,"%d",&v)==1){
        if(cnt>=n*n){ printf("REJECT: too many entries\n"); return 1; }
        L[cnt/n][cnt%n]=v; cnt++;
    }
    fclose(f);
    if(cnt!=n*n){ printf("REJECT: expected %d entries, got %d\n", n*n, cnt); return 1; }
    for(int i=0;i<n;i++) for(int j=0;j<n;j++) if(L[i][j]<0 || L[i][j]>=n){ printf("REJECT: entry out of range at (%d,%d)\n", i,j); return 1; }
    for(int i=0;i<n;i++){
        int seen[MAXN]={0};
        for(int j=0;j<n;j++){
            if(seen[L[i][j]]){ printf("REJECT: row %d repeats symbol %d\n", i, L[i][j]); return 1; }
            seen[L[i][j]]=1;
        }
    }
    for(int j=0;j<n;j++){
        int seen[MAXN]={0};
        for(int i=0;i<n;i++){
            if(seen[L[i][j]]){ printf("REJECT: column %d repeats symbol %d\n", j, L[i][j]); return 1; }
            seen[L[i][j]]=1;
        }
    }
    if(want_diag){
        int seen[MAXN]={0};
        for(int i=0;i<n;i++){ if(seen[L[i][i]]){ printf("REJECT: main diagonal repeats symbol %d\n", L[i][i]); return 1;} seen[L[i][i]]=1; }
        memset(seen,0,sizeof(seen));
        for(int i=0;i<n;i++){ if(seen[L[i][n-1-i]]){ printf("REJECT: antidiagonal repeats symbol %d\n", L[i][n-1-i]); return 1;} seen[L[i][n-1-i]]=1; }
    }
    long long inter=0;
    for(int r1=0;r1<n;r1++) for(int r2=r1+1;r2<n;r2++)
        for(int c1=0;c1<n;c1++) for(int c2=c1+1;c2<n;c2++)
            if(L[r1][c1]==L[r2][c2] && L[r1][c2]==L[r2][c1]) inter++;
    int ub = (n%2==0) ? n*n*(n-1)/4 : n*(n-1)*(n-3)/4;
    printf("C verifier: n=%d latin=yes%s intercalates=%lld record=%d upper_bound=%d\n", n, want_diag?" diagonal=yes":"", inter, record, ub);
    if(inter>ub){ printf("REJECT: count exceeds proven upper bound\n"); return 1; }
    if(inter<=record){ printf("REJECT: intercalate count %lld does not strictly exceed record %d\n", inter, record); return 1; }
    printf("ACCEPT: %lld > %d\n", inter, record);
    return 0;
}
