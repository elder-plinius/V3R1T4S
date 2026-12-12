// Randomised Paar (cancellation-free CSE) for an XOR straight-line program (V3R1T4S run, TARS).
// Input (stdin): P m, then m lines "k i1 ... ik" (column indices 0..P-1). Args: seed iters
// Runs `iters` randomised restarts (ties broken at random, optional random choice among top pairs), prints the best:
// first line "COST c", then gates "g a b" (new col g = a ^ b), then for each row "R r c1 c2 ..." (remaining cols).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static uint64_t rs; static inline uint64_t rnd(void){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
int P,m; int **row0; int *len0;
int main(int argc,char**argv){
  rs=strtoull(argv[1],0,10)*0x9E3779B97F4A7C15ull+7; int iters=atoi(argv[2]); double slack=argc>3?atof(argv[3]):0;
  if(scanf("%d %d",&P,&m)!=2) return 1;
  row0=malloc(sizeof(int*)*m); len0=malloc(sizeof(int)*m);
  int maxC=P; for(int r=0;r<m;r++){scanf("%d",&len0[r]); row0[r]=malloc(sizeof(int)*len0[r]); for(int j=0;j<len0[r];j++) scanf("%d",&row0[r][j]); maxC+=len0[r];}
  int C0=maxC; unsigned short *cnt=calloc((size_t)C0*C0,sizeof(unsigned short));
  char **in=malloc(sizeof(char*)*m); for(int r=0;r<m;r++) in[r]=calloc(C0,1);
  int bestcost=1<<30; int *bg=malloc(sizeof(int)*3*C0), nbg=0; int **brow=malloc(sizeof(int*)*m); int *blen=malloc(sizeof(int)*m);
  int *ga=malloc(sizeof(int)*C0),*gb=malloc(sizeof(int)*C0);
  int *cand=malloc(sizeof(int)*2*4000000);
  for(int it=0;it<iters;it++){
    for(int r=0;r<m;r++){memset(in[r],0,C0); for(int j=0;j<len0[r];j++) in[r][row0[r][j]]=1;}
    int C=P, ng=0;
    // working rows as lists
    int **rw=malloc(sizeof(int*)*m); int *rl=malloc(sizeof(int)*m);
    for(int r=0;r<m;r++){rw[r]=malloc(sizeof(int)*(len0[r]+1)); memcpy(rw[r],row0[r],sizeof(int)*len0[r]); rl[r]=len0[r];}
    while(1){
      int mx=0;
      for(int r=0;r<m;r++) for(int x=0;x<rl[r];x++) for(int y=x+1;y<rl[r];y++){int a=rw[r][x],b=rw[r][y]; if(a>b){int t=a;a=b;b=t;} size_t k=(size_t)a*C0+b; int v=++cnt[k]; if(v>mx)mx=v;}
      if(mx<2){ for(int r=0;r<m;r++) for(int x=0;x<rl[r];x++) for(int y=x+1;y<rl[r];y++){int a=rw[r][x],b=rw[r][y]; if(a>b){int t=a;a=b;b=t;} cnt[(size_t)a*C0+b]=0;} break;}
      int thr = mx; if(slack>0 && mx>2 && (rnd()%1000)<slack*1000) thr=mx-1;
      int nc=0;
      for(int r=0;r<m;r++) for(int x=0;x<rl[r];x++) for(int y=x+1;y<rl[r];y++){int a=rw[r][x],b=rw[r][y]; if(a>b){int t=a;a=b;b=t;} size_t k=(size_t)a*C0+b; if(cnt[k]>=thr && nc<4000000){cand[2*nc]=a;cand[2*nc+1]=b;nc++; cnt[k]=0xFFFF-cnt[k]+0;} }
      // reset counts
      for(int r=0;r<m;r++) for(int x=0;x<rl[r];x++) for(int y=x+1;y<rl[r];y++){int a=rw[r][x],b=rw[r][y]; if(a>b){int t=a;a=b;b=t;} cnt[(size_t)a*C0+b]=0;}
      int pick=rnd()%nc; int a=cand[2*pick],b=cand[2*pick+1]; int g=C++;
      ga[ng]=a; gb[ng]=b; ng++;
      for(int r=0;r<m;r++) if(in[r][a]&&in[r][b]){ in[r][a]=in[r][b]=0; in[r][g]=1; int k=0; for(int x=0;x<rl[r];x++) if(rw[r][x]!=a&&rw[r][x]!=b) rw[r][k++]=rw[r][x]; rw[r][k++]=g; rl[r]=k; }
    }
    int cost=ng; for(int r=0;r<m;r++) cost+= rl[r]>0? rl[r]-1:0;
    if(cost<bestcost){bestcost=cost; nbg=ng; for(int i=0;i<ng;i++){bg[2*i]=ga[i];bg[2*i+1]=gb[i];} for(int r=0;r<m;r++){free(brow[r]==0?NULL:NULL); brow[r]=malloc(sizeof(int)*(rl[r]+1)); memcpy(brow[r],rw[r],sizeof(int)*rl[r]); blen[r]=rl[r];} fprintf(stderr,"it %d cost %d\n",it,cost);}
    for(int r=0;r<m;r++) free(rw[r]); free(rw); free(rl);
  }
  printf("COST %d\n",bestcost);
  for(int i=0;i<nbg;i++) printf("g %d %d %d\n",P+i,bg[2*i],bg[2*i+1]);
  for(int r=0;r<m;r++){printf("R %d",r); for(int j=0;j<blen[r];j++) printf(" %d",brow[r][j]); printf("\n");}
  return 0;
}
