#include <stdio.h>
#include <stdlib.h>
#include <assert.h>
#include <stdint.h>
static uint16_t symbols[146][3970],pair[3970];
int main(void){
  int x;
  FILE *in=fopen("claim/array.txt","r");assert(in);
  for(int i=0;i<3970;i++)for(int j=0;j<146;j++){
     assert(fscanf(in,"%d",&x)==1&& x>=0 && x<=10);
     symbols[j][i]=x;
  }
  assert(fscanf(in,"%d",&x)==EOF);fclose(in);
  int stamps[1331]={0},ctr=0;
  for(int i=0;i<146;i++)for(int j=0;j<i;j++){
    for(int r=0;r<3970;r++)pair[r]=121*symbols[i][r]+11*symbols[j][r];
    for(int k=0;k<j;k++){
      ++ctr;
      for(int r=0;r<3970;r++)stamps[pair[r]+symbols[k][r]]=ctr;
      for(int z=0;z<1331;z++)assert(stamps[z]==ctr);
    }
  }
  printf("%d sets, %lld projections, missing 0\n",ctr,(long long)ctr*3970);
}
