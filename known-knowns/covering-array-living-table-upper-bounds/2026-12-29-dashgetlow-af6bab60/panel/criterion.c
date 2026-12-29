/* cc -O3 -std=c11 criterion.c -o criterion_check && ./criterion_check from panel */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static uint8_t col[192][3971],used[3971][192];
static int pack[3971], unique[3971], pair_code[3971];
static void require(int yes) { if (!yes) { fputs("inconsistent input or count\n",stderr); exit(2); } }
static void run(const char *name,int n,int k){
 FILE *f=fopen(name,"rb"); require(f!=NULL);
 for(int r=0;r<n;r++) for(int c=0;c<k;c++) {
    int x=fgetc(f)-'0', end=fgetc(f);
    require(x>=0 && x<=9);
    if(x==1 && end=='0'){x=10;end=fgetc(f);}
    require(end==(c+1==k?'\n':' '));
    col[c][r]=x;
 }
 require(fgetc(f)==EOF && !ferror(f)); fclose(f);
 memset(pack,0,sizeof pack);memset(used,0,sizeof used);memset(unique,0,sizeof unique);
 long long triples=0, singles=0;
 for(int a=0;a<k;a++) for(int b=a+1;b<k;b++){
    for(int r=0;r<n;r++)pair_code[r]=col[a][r]+11*col[b][r];
    for(int c=b+1;c<k;c++){
        triples++;
        int16_t hits[1331]={0},last[1331];
        for(int r=0;r<n;r++){
            int p=pair_code[r]+121*col[c][r];
            hits[p]++;last[p]=r;
        }
        for(int p=0;p<1331;p++){
            if(!hits[p]){fprintf(stderr,"missing %d on %d,%d,%d\n",p,a,b,c);exit(1);}
            if(hits[p]==1){
                int r=last[p];singles++;unique[r]++;
                if(!(used[r][a]|used[r][b]|used[r][c])){
                    used[r][a]=used[r][b]=used[r][c]=1;
                    pack[r]++;
                }
            }
        }
    }
 }
 require(triples==k*(k-1)*(k-2)/6);
 int lo=triples, minpack=k;
 for(int r=0;r<n;r++){
    if(unique[r]<lo)lo=unique[r];
    if(pack[r]<minpack)minpack=pack[r];
 }
 printf("%s N=%d k=%d triples=%lld cells=%lld missing=0 singles=%lld min_singles_per_row=%d min_disjoint_per_row=%d\n",name,n,k,triples,1331*triples,singles,lo,minpack);
}
int main(void){
 run("../claim/array.txt",3970,146);
 run("../claim/yuan.txt",3971,192);
 return 0;
}
