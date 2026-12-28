#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define REQUIRE(x) do{if(!(x)){fprintf(stderr,"invalid input or invariant at line %d\n",__LINE__);return 2;}}while(0)
int main(int argc,char **argv){
 REQUIRE(argc==4);
 int n=atoi(argv[2]),k=atoi(argv[3]);
 REQUIRE(n>=1 && n<=3000 && k>=3 && k<=102);
 FILE *f=fopen(argv[1],"rb"); REQUIRE(f);
 static unsigned char col[102][3000];
 for(int r=0;r<n;r++)for(int i=0;i<k;i++){
  int c=getc(f); REQUIRE(c>='0' && c<='8');col[i][r]=c-'0';
  REQUIRE(getc(f)==(i+1==k?'\n':' '));
 }
 REQUIRE(getc(f)==EOF && feof(f) && !ferror(f)); fclose(f);
 uint64_t triples=0, hist[3001]={0},rows=0;
 for(int i=0;i<k;i++)for(int j=i+1;j<k;j++)for(int l=j+1;l<k;l++){
  uint16_t v[729]={0}; triples++;
  for(int r=0;r<n;r++)v[81*col[i][r]+9*col[j][r]+col[l][r]]++;
  for(int m=0;m<729;m++){
   if(!v[m]&&!hist[0])printf("first missing at %d %d %d values %d %d %d\n",i,j,l,m/81,m/9%9,m%9);
   hist[v[m]]++;rows+=v[m];
  }
 }
 REQUIRE(triples==(uint64_t)k*(k-1)*(k-2)/6 && rows==triples*n);
 printf("N=%d k=%d range=0..8 triples=%llu values=729 requirements=%llu missing=%llu total_hits=%llu\n",n,k,(unsigned long long)triples,(unsigned long long)triples*729,(unsigned long long)hist[0],(unsigned long long)rows);
 for(int h=0;h<=n;h++)if(hist[h])printf("%d %llu\n",h,(unsigned long long)hist[h]);
 return hist[0]?1:0;
}
