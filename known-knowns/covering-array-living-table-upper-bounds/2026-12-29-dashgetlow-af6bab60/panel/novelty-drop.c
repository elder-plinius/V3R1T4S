/* For every source row, exhibit many column-disjoint triples for which
   the projected tuple occurs just there. Any deletion must hit them all. */
#include <stdio.h>
#include <assert.h>
#include <stdlib.h>
#include <stdint.h>
#define COLS 192
#define ROWS 3971
static unsigned char M[COLS][ROWS], taken[ROWS][COLS];
static int count[ROWS], order[COLS], histogram[65];
static unsigned int seed=123;
static unsigned int rng(void){seed=1664525u*seed+1013904223u; return seed;}
int main(int argc,char **argv){
 assert(argc==4);
 int n=atoi(argv[2]),k=atoi(argv[3]), goal= k-146+1;
 FILE*fp=fopen(argv[1],"r");assert(fp && n<=ROWS && k<=COLS && goal>0);
 for(int r=0;r<n;r++) for(int j=0;j<k;j++){int x;assert(fscanf(fp,"%d",&x)==1 && x>=0 && x<11); M[j][r]=x;}
 int x;assert(fscanf(fp,"%d",&x)==EOF);fclose(fp);
 for(int j=0;j<k;j++)order[j]=j;
 int pending=n;
 for(int t=0;t<2500 && pending;t++){
   for(int i=1;i<k;i++){int j=rng()%(i+1),u=order[i];order[i]=order[j];order[j]=u;}
   for(int j=2;j<k;j+=3){
     int a=order[j],b=order[j-1],c=order[j-2];
     int hist[1331]={0},row[ROWS];
     for(int r=0;r<n;r++){row[r]=121*M[a][r]+11*M[b][r]+M[c][r];hist[row[r]]++;}
     for(int r=0;r<n;r++)if(count[r]<goal && hist[row[r]]==1 && !(taken[r][a]|taken[r][b]|taken[r][c])){
       taken[r][a]=taken[r][b]=taken[r][c]=1;
       if(++count[r]==goal)pending--;
     }
   }
 }
 printf("%s target %d triples per row. Rows short %d\n",argv[1],goal,pending);
 for(int r=0;r<n;r++)histogram[count[r]]++;
 for(int j=0;j<=goal;j++)if(histogram[j])printf("%d:%d ",j,histogram[j]);puts("");
}
