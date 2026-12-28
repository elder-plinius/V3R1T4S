/* From claim/criterion.json, statement:
"A covering array CA(N;t,k,v) is an N x k array over v symbols in which every choice of t columns shows all v^t tuples in some row; CAN(t,k,v) is the least such N."
*/
#include <stdint.h>
#include <inttypes.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
enum { N=2168, K=102, V=9, Q=V*V*V };
static unsigned char a[K][N];
static uint64_t freq[N+1];
int main(int argc,char **argv){
  if(argc!=2) return 2;
  FILE *f=fopen(argv[1],"rb");
  if(!f){perror(argv[1]);return 2;}
  for(int r=0;r<N;r++) for(int c=0;c<K;c++){
    int v=fgetc(f);
    if(v<'0'||v>'8'||fgetc(f)!=(c+1==K?'\n':' ')){
      fprintf(stderr,"invalid symbol or separator at row=%d col=%d (zero-based)\n",r,c);return 2;
    }
    a[c][r]=(unsigned char)(v-'0');
  }
  if(fgetc(f)!=EOF||ferror(f)||fclose(f)){fprintf(stderr,"extra bytes or read failure\n");return 2;}
  uint64_t triples=0, codes=0,rows=0;
  int singleton=0;
  for(int i=0;i<K;i++)for(int j=i+1;j<K;j++)for(int k=j+1;k<K;k++){
    unsigned short count[Q]={0};
    for(int r=0;r<N;r++) count[a[i][r]+V*(a[j][r]+V*a[k][r])]++;
    triples++;
    for(int s=0;s<Q;s++){
      if(!count[s]&&!freq[0]) printf("first gap: columns %d %d %d tuple %d %d %d (zero-based)\n",i,j,k,s%V,(s/V)%V,s/(V*V));
      if(count[s]==1&&!singleton){
        for(int r=0;r<N;r++)if(a[i][r]+V*(a[j][r]+V*a[k][r])==s)
          printf("first singleton: row %d columns %d %d %d tuple %d %d %d (zero-based)\n",r,i,j,k,a[i][r],a[j][r],a[k][r]);
        singleton=1;
      }
      freq[count[s]]++;
    }
  }
  for(int h=0;h<=N;h++){
    codes+=freq[h];rows+=freq[h]*h;
    if(freq[h]) printf("multiplicity %d: %" PRIu64 "\n",h,freq[h]);
  }
  printf("shape %d x %d triples %" PRIu64 " codes %" PRIu64 " row projections %" PRIu64 " missing %" PRIu64 "\n",N,K,triples,codes,rows,freq[0]);
  if(triples!=(uint64_t)K*(K-1)*(K-2)/6||codes!=triples*Q||rows!=triples*N) return 3;
  return freq[0]!=0;
}
