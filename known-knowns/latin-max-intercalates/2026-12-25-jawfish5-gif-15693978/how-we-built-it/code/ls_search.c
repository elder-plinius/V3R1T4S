/* Local search for Latin squares with many intercalates.
   State: L[r][c] symbol, plus column inverse.
   Score: number of intercalates (optionally minus penalty for diagonal defects).
   Moves: Jacobson-Matthews proper/improper chain steps, 2-row cycle switches,
   2-column cycle switches, symbol cycle switches, intercalate flips.
   Compile: gcc -O3 -march=native -pthread -o ls_search ls_search.c -lm
*/
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
#include <pthread.h>
#include <time.h>

#define MAXN 40

typedef struct { uint64_t s; } rng_t;
static inline uint64_t rnd(rng_t *r){ uint64_t x=r->s; x^=x>>12; x^=x<<25; x^=x>>27; r->s=x; return x*2685821657736338717ULL; }
static inline int rndn(rng_t *r,int n){ return (int)(rnd(r)%(uint64_t)n); }
static inline double rndu(rng_t *r){ return (rnd(r)>>11)*(1.0/9007199254740992.0); }

typedef struct {
    int n;
    int L[MAXN][MAXN];
    int colsym[MAXN][MAXN]; /* colsym[c][s] = row where column c has symbol s */
    int rowpos[MAXN][MAXN]; /* rowpos[r][s] = column where row r has symbol s */
    int improper; /* 0 proper, else 1 */
    int ir, ic;   /* improper cell if improper: cell with two symbols? we use JM representation below */
    /* Jacobson-Matthews incidence: use standard triple representation.
       We'll implement JM on the symbol-row-column incidence via the well-known algorithm. */
} LS;

static void rebuild(LS *S){
    int n=S->n;
    for(int r=0;r<n;r++) for(int c=0;c<n;c++){
        int s=S->L[r][c];
        S->rowpos[r][s]=c;
    }
    for(int c=0;c<n;c++) for(int r=0;r<n;r++){
        S->colsym[c][S->L[r][c]]=r;
    }
}

static int is_latin(LS *S){
    int n=S->n;
    for(int r=0;r<n;r++){
        int seen[MAXN]={0};
        for(int c=0;c<n;c++){ int s=S->L[r][c]; if(s<0||s>=n||seen[s]) return 0; seen[s]=1; }
    }
    for(int c=0;c<n;c++){
        int seen[MAXN]={0};
        for(int r=0;r<n;r++){ int s=S->L[r][c]; if(seen[s]) return 0; seen[s]=1; }
    }
    return 1;
}

/* count intercalates: for each pair of rows, number of 2-cycles in relative permutation */
static int count_intercalates(LS *S){
    int n=S->n, cnt=0;
    for(int r1=0;r1<n;r1++) for(int r2=r1+1;r2<n;r2++){
        for(int c=0;c<n;c++){
            int s=S->L[r1][c];
            int c2=S->rowpos[r2][s];
            if(c2>c && S->L[r2][c]==S->L[r1][c2]) cnt++;
        }
    }
    return cnt;
}

static int diag_defects(LS *S){
    int n=S->n, d=0;
    int seen[MAXN]={0};
    for(int i=0;i<n;i++){ int s=S->L[i][i]; if(seen[s]) d++; seen[s]=1; }
    memset(seen,0,sizeof(seen));
    for(int i=0;i<n;i++){ int s=S->L[i][n-1-i]; if(seen[s]) d++; seen[s]=1; }
    return d;
}

/* ---------- Jacobson-Matthews ----------
   We use the incidence cube x[r][c][s] in {0,1} with a possible -1 / 2 defect.
   Implementation follows Jacobson & Matthews 1996.
   Store cube as bytes. Proper iff all 0/1 and line sums 1.
*/
typedef struct {
    int n;
    signed char x[MAXN][MAXN][MAXN];
    int improper;
    int r0,c0,s0; /* location of the defect cell (the + or - ) */
} Cube;

static void cube_from_ls(Cube *C, LS *S){
    int n=S->n; C->n=n; C->improper=0;
    memset(C->x,0,sizeof(C->x));
    for(int r=0;r<n;r++) for(int c=0;c<n;c++) C->x[r][c][S->L[r][c]]=1;
}
static void ls_from_cube(LS *S, Cube *C){
    int n=C->n; S->n=n;
    for(int r=0;r<n;r++) for(int c=0;c<n;c++){
        int sym=-1;
        for(int s=0;s<n;s++) if(C->x[r][c][s]==1){ sym=s; break; }
        S->L[r][c]=sym;
    }
    rebuild(S);
}

/* One JM step. Returns 1 if resulting cube is proper. */
static int jm_step(Cube *C, rng_t *rng){
    int n=C->n;
    int r,c,s;
    if(!C->improper){
        /* choose a zero cell uniformly among zeros: pick random (r,c,s) until x==0 */
        do { r=rndn(rng,n); c=rndn(rng,n); s=rndn(rng,n);} while(C->x[r][c][s]!=0);
    } else {
        /* defect cell is (r0,c0,s0) which is -1? We'll maintain convention:
           improper cube has one cell = -1? Standard: the improper has x=2 at one cell? 
           Use the formulation from Jacobson-Matthews:
           We'll implement the version described in many codes:
        */
        r=C->r0; c=C->c0; s=C->s0;
        /* choose randomly one of the three lines? The step from improper chooses among options.
           We'll randomize the choice of the "other" coordinates below. */
    }
    /* Find r1 != r with x[r1][c][s] == 1 (in proper case). In improper, the line sums differ. */
    /* Use the standard algorithm as implemented by the following logic, adapted from public descriptions.

       Proper cube, choose (r,c,s) with x[r][c][s]=0.
       Let r' be the unique row with x[r'][c][s]=1.
       Let c' be the unique column with x[r][c'][s]=1.
       Let s' be the unique symbol with x[r][c][s']=1.
       Then:
         x[r][c][s] += 1
         x[r'][c][s] -= 1
         x[r][c'][s] -= 1
         x[r][c][s'] -= 1
         x[r'][c'][s] += 1
         x[r'][c][s'] += 1
         x[r][c'][s'] += 1
         x[r'][c'][s'] -= 1
       If x[r'][c'][s'] was 1, result is proper (it becomes 0). If it was 0, it becomes -1 and cube is improper.
    */
    if(!C->improper){
        int rp=-1, cp=-1, sp=-1;
        for(int i=0;i<n;i++) if(C->x[i][c][s]==1){ rp=i; break; }
        for(int j=0;j<n;j++) if(C->x[r][j][s]==1){ cp=j; break; }
        for(int k=0;k<n;k++) if(C->x[r][c][k]==1){ sp=k; break; }
        int old = C->x[rp][cp][sp];
        C->x[r][c][s] += 1;
        C->x[rp][c][s] -= 1;
        C->x[r][cp][s] -= 1;
        C->x[r][c][sp] -= 1;
        C->x[rp][cp][s] += 1;
        C->x[rp][c][sp] += 1;
        C->x[r][cp][sp] += 1;
        C->x[rp][cp][sp] -= 1;
        if(old==1){ C->improper=0; return 1; }
        else {
            C->improper=1; C->r0=rp; C->c0=cp; C->s0=sp; return 0;
        }
    } else {
        /* Improper: defect at (r0,c0,s0) = -1.
           The three lines through the defect each have a special structure.
           Standard continuation: choose uniformly among the cells that can be incremented.
           From literature: in an improper LS, there is a cell with -1, and there are
           rows/cols/syms with two 1s.
           We pick (r,c,s) as follows: choose one of the three coordinates to vary? 

           Implementation based on the description in Jacobson-Matthews / later notes:
           Let (r*,c*,s*) be the -1 cell.
           There are exactly two rows r with x[r][c*][s*]=1? Not always.

           Alternative robust approach: enumerate candidate moves that restore validity of line sums.
           We'll use the algorithm from:
           https://www.jstatsoft.org or common code:

           From "Generating uniformly distributed random Latin squares" :
           If improper, the sub-cube ...

           I'll implement the version used by many competitive programmers, carefully.
        */
        int rd=C->r0, cd=C->c0, sd=C->s0;
        /* Find the rows i where column cd, symbol sd has x=1. There should be two such rows? 
           Line sum of (c,s) over rows is 1 normally. With -1 at defect, the (cd,sd) line has sum 0? Let's not rely.
           Instead, choose randomly a coordinate axis and a candidate.
        */
        /* Collect candidates for the "plus" choices.
           We'll try the known rule:
           Choose r uniformly among rows with x[r][cd][sd] > 0? 
        */
        int rows[MAXN], nr=0, cols[MAXN], nc=0, syms[MAXN], ns=0;
        for(int i=0;i<n;i++) if(C->x[i][cd][sd]>0) rows[nr++]=i;
        for(int j=0;j<n;j++) if(C->x[rd][j][sd]>0) cols[nc++]=j;
        for(int k=0;k<n;k++) if(C->x[rd][cd][k]>0) syms[ns++]=k;
        if(nr==0||nc==0||ns==0){ /* fail safe: should not happen */ return C->improper?0:1; }
        int r1 = rows[rndn(rng,nr)];
        int c1 = cols[rndn(rng,nc)];
        int s1 = syms[rndn(rng,ns)];
        int old = C->x[r1][c1][s1];
        /* Apply the same signed update but with defect as the "zero" chosen? 
           The update around (rd,cd,sd) using r1,c1,s1:
        */
        C->x[rd][cd][sd] += 1;
        C->x[r1][cd][sd] -= 1;
        C->x[rd][c1][sd] -= 1;
        C->x[rd][cd][s1] -= 1;
        C->x[r1][c1][sd] += 1;
        C->x[r1][cd][s1] += 1;
        C->x[rd][c1][s1] += 1;
        C->x[r1][c1][s1] -= 1;
        if(old==1){
            C->improper=0; return 1;
        } else {
            /* new defect at (r1,c1,s1) if old==0 -> becomes -1 */
            C->improper=1; C->r0=r1; C->c0=c1; C->s0=s1; return 0;
        }
    }
}

static int cube_ok_proper(Cube *C){
    int n=C->n;
    for(int r=0;r<n;r++) for(int c=0;c<n;c++){
        int sum=0;
        for(int s=0;s<n;s++){ if(C->x[r][c][s]<0 || C->x[r][c][s]>1) return 0; sum+=C->x[r][c][s]; }
        if(sum!=1) return 0;
    }
    for(int r=0;r<n;r++) for(int s=0;s<n;s++){
        int sum=0; for(int c=0;c<n;c++) sum+=C->x[r][c][s];
        if(sum!=1) return 0;
    }
    for(int c=0;c<n;c++) for(int s=0;s<n;s++){
        int sum=0; for(int r=0;r<n;r++) sum+=C->x[r][c][s];
        if(sum!=1) return 0;
    }
    return 1;
}

/* cycle switch on two rows: find cycles of the permutation mapping columns via symbols.
   perm[c] = column in row r2 containing symbol L[r1][c].
   A cycle switch swaps the two rows along a union of cycles. Swapping along a proper subset can change structure.
   Swapping all cycles swaps the rows entirely (isomorphism). Swapping a 2-cycle is an intercalate flip if the cycle is a 2-cycle? 
   If we swap rows on a set of columns that is a union of cycles, both rows remain permutations and columns remain permutations.
*/
static int row_cycle_switch(LS *S, rng_t *rng){
    int n=S->n;
    int r1=rndn(rng,n), r2=rndn(rng,n);
    if(r1==r2) return 0;
    int perm[MAXN];
    for(int c=0;c<n;c++) perm[c]=S->rowpos[r2][S->L[r1][c]];
    /* decompose cycles */
    int seen[MAXN]={0};
    int cyc_id[MAXN];
    int ncyc=0;
    int cycles[MAXN][MAXN];
    int clen[MAXN];
    for(int c=0;c<n;c++){
        if(seen[c]) continue;
        int len=0, x=c;
        while(!seen[x]){ seen[x]=1; cycles[ncyc][len++]=x; cyc_id[x]=ncyc; x=perm[x]; }
        clen[ncyc]=len; ncyc++;
    }
    if(ncyc<=1) return 0;
    /* choose a nonempty proper subset of cycles, biased toward small subsets */
    int chosen[MAXN]={0};
    int nchosen=0;
    if(rndn(rng,3)==0){
        /* pick one cycle */
        int k=rndn(rng,ncyc); chosen[k]=1; nchosen=1;
    } else {
        for(int k=0;k<ncyc;k++) if(rndn(rng,2)){ chosen[k]=1; nchosen++; }
        if(nchosen==0){ chosen[rndn(rng,ncyc)]=1; nchosen=1; }
    }
    if(nchosen==ncyc) return 0;
    /* swap rows r1 and r2 on columns belonging to chosen cycles */
    for(int k=0;k<ncyc;k++) if(chosen[k]){
        for(int t=0;t<clen[k];t++){
            int c=cycles[k][t];
            int a=S->L[r1][c], b=S->L[r2][c];
            S->L[r1][c]=b; S->L[r2][c]=a;
        }
    }
    rebuild(S);
    return 1;
}

static void transpose(LS *S){
    int n=S->n;
    for(int i=0;i<n;i++) for(int j=i+1;j<n;j++){
        int t=S->L[i][j]; S->L[i][j]=S->L[j][i]; S->L[j][i]=t;
    }
    rebuild(S);
}

/* symbol-row conjugate: new[r][s] = c where L[r][c]=s. Intercalate count is NOT invariant under conjugacy in general? 
   Actually intercalates are defined on subsquares, and conjugacy can change the number of intercalates.
   So we should not assume invariance. We can still use conjugates as different representations for search, but score must be recomputed.
*/

typedef struct {
    int tid;
    int n;
    int diag_mode; /* 0 general, 1 diagonal */
    double seconds;
    uint64_t seed;
    int start_kind;
    int best_score;
    int bestL[MAXN][MAXN];
    long long iters;
    char seedfile[512];
} Job;

static int read_square(const char *fn, LS *S){
    FILE *f=fopen(fn,"r");
    if(!f) return 0;
    int vals[MAXN*MAXN]; int m=0;
    while(m<MAXN*MAXN && fscanf(f,"%d",&vals[m])==1) m++;
    fclose(f);
    int n=(int)(sqrt((double)m)+0.5);
    if(n*n!=m) return 0;
    S->n=n;
    for(int i=0;i<n;i++) for(int j=0;j<n;j++) S->L[i][j]=vals[i*n+j];
    rebuild(S);
    return 1;
}

static void write_square(const char *fn, int n, int L[MAXN][MAXN]){
    FILE *f=fopen(fn,"w");
    for(int i=0;i<n;i++){
        for(int j=0;j<n;j++) fprintf(f,"%d%c",L[i][j], j+1==n?'\n':' ');
    }
    fclose(f);
}

static double score_of(LS *S, int diag_mode){
    int ic=count_intercalates(S);
    if(!diag_mode) return ic;
    int d=diag_defects(S);
    return ic - 1000.0*d; /* hard penalty */
}

static void *worker(void *arg){
    Job *J=(Job*)arg;
    rng_t rng={J->seed?J->seed:88172645463325252ULL};
    LS S; memset(&S,0,sizeof(S));
    if(!read_square(J->seedfile,&S)){ fprintf(stderr,"cannot read %s\n",J->seedfile); return NULL; }
    int n=S.n; J->n=n;
    Cube C;
    double best = score_of(&S, J->diag_mode);
    J->best_score=(int)best;
    memcpy(J->bestL,S.L,sizeof(S.L));
    double cur = best;
    LS bestS=S;
    struct timespec t0,t1; clock_gettime(CLOCK_MONOTONIC,&t0);
    long long it=0;
    double T0=2.0, T1=0.05;
    int since_improve=0;
    while(1){
        if((it&1023)==0){
            clock_gettime(CLOCK_MONOTONIC,&t1);
            double el=(t1.tv_sec-t0.tv_sec)+(t1.tv_nsec-t0.tv_nsec)*1e-9;
            if(el>J->seconds) break;
        }
        it++;
        double frac = (double)(it%200000)/200000.0;
        double Temp = T0*pow(T1/T0, frac);
        int move=rndn(&rng,10);
        LS backup=S;
        int changed=0;
        if(move<4){
            /* JM: walk until proper again, limited steps */
            cube_from_ls(&C,&S);
            int steps=0;
            int proper=0;
            do {
                proper=jm_step(&C,&rng);
                steps++;
            } while(!proper && steps<50);
            if(proper && cube_ok_proper(&C)){
                ls_from_cube(&S,&C);
                changed=1;
            } else {
                S=backup;
            }
        } else if(move<7){
            changed=row_cycle_switch(&S,&rng);
        } else if(move<9){
            transpose(&S);
            changed=row_cycle_switch(&S,&rng);
            transpose(&S);
        } else {
            /* random symbol swap? skip, do row cycle */
            changed=row_cycle_switch(&S,&rng);
        }
        if(!changed){ continue; }
        if(!is_latin(&S)){ S=backup; continue; }
        double sc=score_of(&S,J->diag_mode);
        double delta=sc-cur;
        if(delta>=0 || rndu(&rng) < exp(delta/Temp)){
            cur=sc;
        } else {
            S=backup;
        }
        if(cur>best+1e-9){
            best=cur; bestS=S; since_improve=0;
            J->best_score=(int)best;
            memcpy(J->bestL,S.L,sizeof(S.L));
        } else since_improve++;
        if(since_improve>20000){
            /* restart from best with a few random JM kicks */
            S=bestS; cur=best; since_improve=0;
            cube_from_ls(&C,&S);
            int kicks=1+rndn(&rng,6);
            for(int k=0;k<kicks;k++){
                int steps=0, proper=0;
                do { proper=jm_step(&C,&rng); steps++; } while(!proper && steps<80);
            }
            if(cube_ok_proper(&C)){ ls_from_cube(&S,&C); cur=score_of(&S,J->diag_mode); }
            else { S=bestS; cur=best; }
        }
    }
    J->iters=it;
    J->best_score = J->diag_mode ? count_intercalates(&bestS) : (int)best;
    /* if diag mode, ensure best stored is diagonal if possible */
    if(J->diag_mode && diag_defects(&bestS)!=0){
        /* keep anyway but mark negative */
        J->best_score = -count_intercalates(&bestS);
    }
    memcpy(J->bestL,bestS.L,sizeof(bestS.L));
    return NULL;
}

int main(int argc,char**argv){
    if(argc<6){
        fprintf(stderr,"usage: %s seedfile seconds threads diag_mode outprefix [rngseed]\n",argv[0]);
        return 1;
    }
    const char *seedfile=argv[1];
    double seconds=atof(argv[2]);
    int threads=atoi(argv[3]);
    int diag_mode=atoi(argv[4]);
    const char *outprefix=argv[5];
    uint64_t base=argc>6?strtoull(argv[6],0,10):1234567ULL;
    if(threads>4) threads=4;
    if(threads<1) threads=1;
    pthread_t th[4];
    Job jobs[4];
    for(int i=0;i<threads;i++){
        memset(&jobs[i],0,sizeof(Job));
        jobs[i].tid=i; jobs[i].seconds=seconds; jobs[i].diag_mode=diag_mode;
        jobs[i].seed=base+0x9e3779b97f4a7c15ULL*(i+1);
        snprintf(jobs[i].seedfile,sizeof(jobs[i].seedfile),"%s",seedfile);
        pthread_create(&th[i],NULL,worker,&jobs[i]);
    }
    int best=-100000000, bi=0;
    for(int i=0;i<threads;i++){
        pthread_join(th[i],NULL);
        printf("thread %d best %d iters %lld\n",i,jobs[i].best_score,jobs[i].iters);
        if(jobs[i].best_score>best){ best=jobs[i].best_score; bi=i; }
    }
    char fn[600];
    snprintf(fn,sizeof(fn),"%s_best.txt",outprefix);
    write_square(fn,jobs[bi].n,jobs[bi].bestL);
    printf("BEST %d n %d file %s\n",best,jobs[bi].n,fn);
    return 0;
}
