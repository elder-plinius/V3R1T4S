/* walk_hg.c — weighted min-conflicts (breakout) for a general NAE hypergraph.
 *
 * Input file format:
 *   <ncells> <ncons> <arity> <ncolours>
 *   <key ints for cell 0>          (arity+1 ints, only for the certificate)
 *   ...
 *   <cell indices of constraint 0> (arity ints)
 *   ...
 *
 * Build: cc -O3 -march=native -o walk_hg walk_hg.c
 * Usage: ./walk_hg input.hg seconds seed out.cert
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

static int NC, NK, AR, R;
static int *keys;          /* NC*(AR+1) */
static int *consv;         /* NK*AR cell indices */
static int *adj_start, *adj_list;
static int *colour, *cnt, *viol, *vlist, *vpos, *weight;
static long nviol;

static uint64_t rs;
static inline uint64_t rnd(void){ uint64_t x=rs; x^=x<<13; x^=x>>7; x^=x<<17; return rs=x; }
static inline int rndint(int m){ return (int)(rnd()%(uint64_t)m); }

static int is_viol(int c){ for(int k=0;k<R;k++) if(cnt[c*R+k]==AR) return 1; return 0; }
static void build_adj(void){
    int *deg=calloc(NC,sizeof(int));
    for(int c=0;c<NK;c++) for(int i=0;i<AR;i++) deg[consv[(size_t)c*AR+i]]++;
    adj_start=malloc(sizeof(int)*(NC+1)); adj_start[0]=0;
    for(int i=0;i<NC;i++) adj_start[i+1]=adj_start[i]+deg[i];
    adj_list=malloc(sizeof(int)*adj_start[NC]);
    int *fill=calloc(NC,sizeof(int));
    for(int c=0;c<NK;c++) for(int i=0;i<AR;i++){ int cell=consv[(size_t)c*AR+i];
        adj_list[adj_start[cell]+fill[cell]++]=c; }
    free(fill); free(deg);
}
static void set_viol(int c,int v){
    if(v&&!viol[c]){ vpos[c]=(int)nviol; vlist[nviol++]=c; viol[c]=1; }
    else if(!v&&viol[c]){ int p=vpos[c]; int last=vlist[--nviol]; vlist[p]=last; vpos[last]=p; viol[c]=0; }
}
static void recount(void){
    memset(cnt,0,sizeof(int)*(size_t)NK*R);
    for(int c=0;c<NK;c++) for(int i=0;i<AR;i++) cnt[(size_t)c*R+colour[consv[(size_t)c*AR+i]]]++;
    nviol=0;
    for(int c=0;c<NK;c++){ viol[c]=0; set_viol(c,is_viol(c)); }
}
static long delta_w(int cell,int nc){
    int old=colour[cell]; long d=0;
    for(int p=adj_start[cell];p<adj_start[cell+1];p++){
        int c=adj_list[p]; int before=viol[c]; int *cc=cnt+(size_t)c*R;
        cc[old]--; cc[nc]++; int after=is_viol(c); cc[old]++; cc[nc]--;
        d += (long)weight[c]*(after-before);
    }
    return d;
}
static void do_flip(int cell,int nc){
    int old=colour[cell];
    for(int p=adj_start[cell];p<adj_start[cell+1];p++){
        int c=adj_list[p]; int *cc=cnt+(size_t)c*R; cc[old]--; cc[nc]++; set_viol(c,is_viol(c));
    }
    colour[cell]=nc;
}
static void save(const char *out){
    FILE *f=fopen(out,"w"); if(!f) return;
    for(int i=0;i<NC;i++){
        for(int j=0;j<AR+1;j++) fprintf(f,"%d ",keys[(size_t)i*(AR+1)+j]);
        fprintf(f,"%d\n",colour[i]);
    }
    fclose(f);
}
static int read_hg(const char *path){
    FILE *f=fopen(path,"r"); if(!f){ perror(path); return 0; }
    if(fscanf(f,"%d %d %d %d",&NC,&NK,&AR,&R)!=4) return 0;
    keys=malloc(sizeof(int)*(size_t)NC*(AR+1));
    consv=malloc(sizeof(int)*(size_t)NK*AR);
    for(int i=0;i<NC;i++) for(int j=0;j<AR+1;j++) if(fscanf(f,"%d",&keys[(size_t)i*(AR+1)+j])!=1) return 0;
    for(int c=0;c<NK;c++) for(int i=0;i<AR;i++) if(fscanf(f,"%d",&consv[(size_t)c*AR+i])!=1) return 0;
    fclose(f); return 1;
}
int main(int argc,char **argv){
    if(argc<5){ fprintf(stderr,"usage: %s in.hg seconds seed out.cert\n",argv[0]); return 2; }
    if(!read_hg(argv[1])){ fprintf(stderr,"bad input\n"); return 2; }
    double secs=atof(argv[2]); int seed=atoi(argv[3]); const char *out=argv[4];
    colour=malloc(sizeof(int)*NC); cnt=malloc(sizeof(int)*(size_t)NK*R);
    viol=malloc(sizeof(int)*NK); vlist=malloc(sizeof(int)*NK); vpos=malloc(sizeof(int)*NK);
    weight=malloc(sizeof(int)*NK);
    rs=0x9E3779B97F4A7C15ULL^(uint64_t)seed;
    build_adj();
    fprintf(stderr,"cells=%d cons=%d arity=%d r=%d\n",NC,NK,AR,R);
    clock_t t0=clock(); long iters=0, restarts=0, best=1L<<30;
    double elapsed=0;
    while((elapsed=(double)(clock()-t0)/CLOCKS_PER_SEC)<secs){
        for(int i=0;i<NK;i++) weight[i]=1;
        for(int i=0;i<NC;i++) colour[i]=rndint(R);
        recount(); restarts++;
        long stall=0;
        while(stall<1000000L){
            if(nviol<best){ best=nviol;
                if(best<=5){ char tmp[4096]; snprintf(tmp,sizeof tmp,"%s.best",out); save(tmp); }
                if(best==0){ fprintf(stderr,"SOLVED restarts=%ld iters=%ld\n",restarts,iters); save(out); return 0; }
            }
            int c=vlist[rndint((int)nviol)];
            long bd=1L<<60; int bc=-1,bcol=-1;
            for(int i=0;i<AR;i++){
                int cell=consv[(size_t)c*AR+i]; int old=colour[cell];
                for(int nc=0;nc<R;nc++){ if(nc==old) continue;
                    long d=delta_w(cell,nc);
                    if(d<bd||(d==bd&&rndint(2)==0)){ bd=d; bc=cell; bcol=nc; }
                }
            }
            if(bc<0){ stall++; continue; }
            if(rnd()%100<2){
                int cell=consv[(size_t)c*AR+rndint(AR)]; int old=colour[cell],nc;
                do{ nc=rndint(R); }while(nc==old&&R>1);
                bc=cell; bcol=nc;
            } else if(bd>=0){
                for(long j=0;j<nviol;j++) weight[vlist[j]]++;
                if((iters&1023)==0) for(int i=0;i<NK;i++) if(weight[i]>64) weight[i]=1+(weight[i]>>1);
            }
            do_flip(bc,bcol); iters++;
            if(bd<0) stall=0; else stall++;
            if((iters&8191)==0 && (double)(clock()-t0)/CLOCKS_PER_SEC>=secs) break;
        }
    }
    fprintf(stderr,"FAILED restarts=%ld iters=%ld cur=%ld best=%ld elapsed=%.1f\n",restarts,iters,nviol,best,elapsed);
    return 1;
}
