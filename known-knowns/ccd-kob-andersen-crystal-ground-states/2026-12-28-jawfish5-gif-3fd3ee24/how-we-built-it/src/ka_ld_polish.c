#define _POSIX_C_SOURCE 200809L
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#include <float.h>

typedef long double LD;
static int N, D;
static int *T;
static LD H[3][3], H0[3][3], inv0[3][3], *s, *x;
static LD *gr, *g, *gn, *xt;
static LD maxf, maxs, rmin;
static LD SIG[2][2]={{1.0L,0.8L},{0.8L,0.88L}};
static LD EPS[2][2]={{1.0L,1.5L},{1.5L,0.5L}};
static LD c2,c0, scaleH;
static const int HA[6]={0,0,1,0,1,2}, HB[6]={0,1,1,2,2,2};

typedef struct { int i,j,n[3]; } Pair;
static Pair *pairs; static int np, cap;
static LD Href[3][3], *sref;
static const LD SKIN=0.15L;
static LD *pw, *pk, (*pds)[3], (*pd)[3];
static int pcap;

static double now(void){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+1e-9*t.tv_nsec;}
static LD *alloc(int n){LD *p=calloc(n,sizeof(LD));if(!p){fprintf(stderr,"out of memory\n");exit(2);}return p;}
static LD dot(const LD *a,const LD *b){LD z=0;for(int i=0;i<D;i++)z+=a[i]*b[i];return z;}

static void invert_upper(LD A[3][3],LD I[3][3]){
 memset(I,0,9*sizeof(LD));
 for(int k=0;k<3;k++)I[k][k]=1/A[k][k];
 I[0][1]=-A[0][1]/(A[0][0]*A[1][1]);
 I[1][2]=-A[1][2]/(A[1][1]*A[2][2]);
 I[0][2]=(A[0][1]*A[1][2]/(A[0][0]*A[1][1]*A[2][2]))-A[0][2]/(A[0][0]*A[2][2]);
}

static int load(const char *path){
 FILE *f=fopen(path,"r");if(!f)return -1;
 char line[1024];LD a[3],b[3];
 if(!fgets(line,sizeof line,f)){fclose(f);return -1;}
 N=atoi(line);if(N<=0){fclose(f);return -1;}
 if(!fgets(line,sizeof line,f)||sscanf(line,"%Lf %Lf %Lf",&a[0],&a[1],&a[2])!=3){fclose(f);return -1;}
 if(!fgets(line,sizeof line,f)||sscanf(line,"%Lf %Lf %Lf",&b[0],&b[1],&b[2])!=3){fclose(f);return -1;}
 memset(H,0,sizeof H);
 H[0][0]=a[0];H[0][1]=a[1];H[1][1]=a[2];
 H[0][2]=b[0];H[1][2]=b[1];H[2][2]=b[2];
 LD I[3][3];invert_upper(H,I);
 s=alloc(3*N);T=calloc(N,sizeof(int));
 int idx=0;
 while(idx<N&&fgets(line,sizeof line,f)){
  char *p=line;while(*p==' '||*p=='\t')p++;
  if(*p=='#'||*p=='\n'||!*p)continue;
  LD r[3];char sp[16];
  if(sscanf(p,"%Lf %Lf %Lf %15s",&r[0],&r[1],&r[2],sp)!=4){fclose(f);return -1;}
  for(int k=0;k<3;k++){LD v=I[k][0]*r[0]+I[k][1]*r[1]+I[k][2]*r[2];s[3*idx+k]=v-floorl(v);}
  T[idx]=(sp[0]=='B'||sp[0]=='b');idx++;
 }
 fclose(f);return idx==N?0:-1;
}

static void build(void){
 np=0;LD rc=2.5L+SKIN,rc2=rc*rc;
 memcpy(Href,H,sizeof H);memcpy(sref,s,3*N*sizeof(LD));
 for(int i=0;i<N;i++)for(int j=i;j<N;j++){
  LD b[3];for(int k=0;k<3;k++)b[k]=s[3*j+k]-s[3*i+k];
  int zl=(int)ceill(-rc/H[2][2]-b[2]),zh=(int)floorl(rc/H[2][2]-b[2]);
  for(int z=zl;z<=zh;z++){
   LD dz=H[2][2]*(b[2]+z),ry=rc2-dz*dz;if(ry<0)continue;ry=sqrtl(ry);
   int yl=(int)ceill((-ry-H[1][2]*(b[2]+z))/H[1][1]-b[1]);
   int yh=(int)floorl(( ry-H[1][2]*(b[2]+z))/H[1][1]-b[1]);
   for(int y=yl;y<=yh;y++){
    LD dy=H[1][1]*(b[1]+y)+H[1][2]*(b[2]+z),rx=rc2-dz*dz-dy*dy;if(rx<0)continue;rx=sqrtl(rx);
    LD off=H[0][1]*(b[1]+y)+H[0][2]*(b[2]+z);
    int xl=(int)ceill((-rx-off)/H[0][0]-b[0]),xh=(int)floorl((rx-off)/H[0][0]-b[0]);
    for(int xx=xl;xx<=xh;xx++){
     if(i==j&&(xx<0||(xx==0&&(y<0||(y==0&&z<=0)))))continue;
     LD dx=H[0][0]*(b[0]+xx)+off;
     if(dx*dx+dy*dy+dz*dz>=rc2)continue;
     if(np==cap){cap=cap?2*cap:65536;pairs=realloc(pairs,cap*sizeof(Pair));if(!pairs)exit(2);}
     pairs[np++]=(Pair){i,j,{xx,y,z}};
    }
   }
  }
 }
 if(pcap<np){
  free(pw);free(pk);free(pds);free(pd);pcap=cap;
  pw=alloc(pcap);pk=alloc(pcap);pds=calloc(pcap,sizeof *pds);pd=calloc(pcap,sizeof *pd);
 }
}

static void ensure(void){
 LD I[3][3],eta=0,m=0;invert_upper(Href,I);
 for(int a=0;a<3;a++)for(int b=0;b<3;b++){
  LD v=0;for(int k=0;k<3;k++)v+=(H[a][k]-Href[a][k])*I[k][b];
  eta+=v*v;
 }
 eta=sqrtl(eta);
 for(int i=0;i<N;i++){
  LD q=0;
  for(int a=0;a<3;a++){LD v=0;for(int k=0;k<3;k++)v+=H[a][k]*(s[3*i+k]-sref[3*i+k]);q+=v*v;}
  q=sqrtl(q);if(q>m)m=q;
 }
 if(eta>0.1L || (2.5L+2*m)/(1-eta)>2.5L+SKIN-1e-6L)build();
}

/* Atomic variables are Cartesian displacements in the reference cell H0.
   Cell variables are the six upper-triangular entries of H, scaled by sqrt(N). */
static void unpack(const LD *v){
 for(int i=0;i<N;i++)for(int k=0;k<3;k++){
  LD q=0;for(int a=0;a<3;a++)q+=inv0[k][a]*v[3*i+a];
  s[3*i+k]=q;
 }
 for(int k=0;k<6;k++)H[HA[k]][HB[k]]=v[3*N+k]*scaleH;
}

static void init_constants(void){
 LD sr=1/2.5L,sr2=sr*sr,sr6=sr2*sr2*sr2,sr12=sr6*sr6;
 c2=6*sr12-3*sr6;c0=-(7*sr12-4*sr6);
}

static LD evaluate(const LD *v,LD *out){
 unpack(v);
 if(H[0][0]<=0.2L||H[1][1]<=0.2L||H[2][2]<=0.2L)return 1e18L;
 ensure();
 memset(gr,0,3*N*sizeof(LD));
 LD vir[3][3]={{0}},gh[3][3]={{0}},E=0,comp=0,rm2=1e18L;
 for(int p=0;p<np;p++){
  Pair *q=&pairs[p];int i=q->i,j=q->j;
  LD ds[3],d[3];
  for(int k=0;k<3;k++)ds[k]=s[3*j+k]-s[3*i+k]+q->n[k];
  for(int a=0;a<3;a++)d[a]=H[a][0]*ds[0]+H[a][1]*ds[1]+H[a][2]*ds[2];
  LD r2=d[0]*d[0]+d[1]*d[1]+d[2]*d[2];
  LD sig=SIG[T[i]][T[j]],eps=EPS[T[i]][T[j]],rc=2.5L*sig;
  pw[p]=0;pk[p]=0;
  for(int k=0;k<3;k++){pds[p][k]=ds[k];pd[p][k]=d[k];}
  if(r2>=rc*rc)continue;
  if(r2<1e-6L)return 1e18L;
  if(r2<rm2)rm2=r2;
  LD ir=1/r2,u2=sig*sig*ir,u6=u2*u2*u2,u12=u6*u6,irc=1/(rc*rc);
  LD phi=4*eps*(u12-u6+c2*r2*irc+c0);
  LD y=phi-comp,t=E+y;comp=(t-E)-y;E=t;
  LD w=4*eps*((-12*u12+6*u6)*ir+2*c2*irc);
  pw[p]=w;pk[p]=2*4*eps*(84*u12-24*u6)*ir*ir;
  for(int a=0;a<3;a++){
   LD f=w*d[a];
   if(i!=j){gr[3*i+a]-=f;gr[3*j+a]+=f;}
   for(int b=0;b<3;b++){vir[a][b]+=f*d[b];gh[a][b]+=f*ds[b];}
  }
 }
 /* Convert gradients from fractional atomic coordinates to reference Cartesian variables. */
 for(int i=0;i<N;i++){
  LD gs[3];
  for(int k=0;k<3;k++){gs[k]=0;for(int a=0;a<3;a++)gs[k]+=H[a][k]*gr[3*i+a];}
  for(int a=0;a<3;a++){LD z=0;for(int k=0;k<3;k++)z+=inv0[k][a]*gs[k];out[3*i+a]=z;}
 }
 for(int k=0;k<6;k++)out[3*N+k]=gh[HA[k]][HB[k]]*scaleH;
 maxf=0;maxs=0;rmin=sqrtl(rm2);
 LD vol=fabsl(H[0][0]*H[1][1]*H[2][2]);
 for(int i=0;i<N;i++){
  LD f=sqrtl(gr[3*i]*gr[3*i]+gr[3*i+1]*gr[3*i+1]+gr[3*i+2]*gr[3*i+2]);
  if(f>maxf)maxf=f;
 }
 for(int a=0;a<3;a++)for(int b=0;b<3;b++){LD z=fabsl(vir[a][b]/vol);if(z>maxs)maxs=z;}
 return E;
}

static LD *dsv;
static void hessian(const LD *v,LD *hv){
 LD dH[3][3]={{0}};
 for(int k=0;k<6;k++)dH[HA[k]][HB[k]]=v[3*N+k]*scaleH;
 for(int i=0;i<N;i++)for(int k=0;k<3;k++){
  LD z=0;for(int a=0;a<3;a++)z+=inv0[k][a]*v[3*i+a];dsv[3*i+k]=z;
 }
 memset(hv,0,D*sizeof(LD));
 /* hv atomic part temporarily stores fractional-coordinate gradient. */
 LD ch[3][3]={{0}};
 for(int p=0;p<np;p++){
  if(pw[p]==0&&pk[p]==0)continue;
  Pair *q=&pairs[p];int i=q->i,j=q->j;
  LD ds[3],dd[3],K[3],dotv=0;
  for(int k=0;k<3;k++)ds[k]=dsv[3*j+k]-dsv[3*i+k];
  for(int a=0;a<3;a++){
   dd[a]=0;
   for(int k=0;k<3;k++)dd[a]+=dH[a][k]*pds[p][k]+H[a][k]*ds[k];
   dotv+=pd[p][a]*dd[a];
  }
  for(int a=0;a<3;a++)K[a]=pw[p]*dd[a]+pk[p]*pd[p][a]*dotv;
  for(int k=0;k<3;k++){
   LD z=0;
   for(int a=0;a<3;a++)z+=H[a][k]*K[a]+dH[a][k]*pw[p]*pd[p][a];
   if(i!=j){hv[3*i+k]-=z;hv[3*j+k]+=z;}
  }
  for(int k=0;k<6;k++){
   int a=HA[k],b=HB[k];
   ch[a][b]+=K[a]*pds[p][b]+pw[p]*pd[p][a]*ds[b];
  }
 }
 for(int i=0;i<N;i++){
  LD z[3]={hv[3*i],hv[3*i+1],hv[3*i+2]};
  for(int a=0;a<3;a++){LD t=0;for(int k=0;k<3;k++)t+=inv0[k][a]*z[k];hv[3*i+a]=t;}
 }
 for(int k=0;k<6;k++)hv[3*N+k]=ch[HA[k]][HB[k]]*scaleH;
}

static int save(const char *path,LD E){
 FILE *f=fopen(path,"w");if(!f)return -1;
 fprintf(f,"%d\n",N);
 fprintf(f,"%.17g %.17g %.17g\n",(double)H[0][0],(double)H[0][1],(double)H[1][1]);
 fprintf(f,"%.17g %.17g %.17g\n",(double)H[0][2],(double)H[1][2],(double)H[2][2]);
 fprintf(f,"# Energy (SF, cutoff=2.5): %.17g\n",(double)(E/N));
 for(int i=0;i<N;i++){
  LD w[3],r[3];
  for(int k=0;k<3;k++)w[k]=s[3*i+k]-floorl(s[3*i+k]);
  for(int a=0;a<3;a++)r[a]=H[a][0]*w[0]+H[a][1]*w[1]+H[a][2]*w[2];
  fprintf(f,"%.17g %.17g %.17g %c\n",(double)r[0],(double)r[1],(double)r[2],T[i]?'B':'A');
 }
 return fclose(f);
}

int main(int argc,char **argv){
 if(argc<3){fprintf(stderr,"usage: %s input output [seconds]\n",argv[0]);return 1;}
 double start=now(),limit=argc>3?atof(argv[3]):30;
 if(load(argv[1])){fprintf(stderr,"failed to load input\n");return 1;}
 init_constants();D=3*N+6;scaleH=1/sqrtl((LD)N);
 memcpy(H0,H,sizeof H);invert_upper(H0,inv0);
 x=alloc(D);g=alloc(D);gn=alloc(D);xt=alloc(D);gr=alloc(3*N);dsv=alloc(3*N);
 sref=alloc(3*N);
 LD *dir=alloc(D),*res=alloc(D),*pc=alloc(D),*hp=alloc(D);
 for(int i=0;i<N;i++)for(int a=0;a<3;a++)
  x[3*i+a]=H0[a][0]*s[3*i]+H0[a][1]*s[3*i+1]+H0[a][2]*s[3*i+2];
 for(int k=0;k<6;k++)x[3*N+k]=H[HA[k]][HB[k]]/scaleH;
 build();
 LD E=evaluate(x,g);
 printf("initial: E/N=%.18Lf max|F|=%.3Le max|S|=%.3Le pairs=%d LDBL_MANT_DIG=%d\n",E/N,maxf,maxs,np,LDBL_MANT_DIG);
 int iter=0;
 for(;iter<30;iter++){
  if(maxf<1e-12L&&maxs<1e-12L)break;
  if(now()-start>limit)break;
  memset(dir,0,D*sizeof(LD));
  for(int k=0;k<D;k++){res[k]=-g[k];pc[k]=res[k];}
  LD rr=dot(res,res),rr0=rr;
  int cg=0;
  for(;cg<600;cg++){
   if(rr<=rr0*1e-12L || rr<1e-30L)break;
   if(now()-start>limit)break;
   hessian(pc,hp);
   LD curv=dot(pc,hp);
   if(curv<=0){if(cg==0)for(int k=0;k<D;k++)dir[k]=-g[k]/100;break;}
   LD alpha=rr/curv;
   for(int k=0;k<D;k++){dir[k]+=alpha*pc[k];res[k]-=alpha*hp[k];}
   LD rn=dot(res,res),beta=rn/rr;
   for(int k=0;k<D;k++)pc[k]=res[k]+beta*pc[k];
   rr=rn;
  }
  LD slope=dot(g,dir);
  if(slope>=0){for(int k=0;k<D;k++)dir[k]=-g[k]/100;slope=dot(g,dir);}
  LD md=0;for(int k=0;k<D;k++)if(fabsl(dir[k])>md)md=fabsl(dir[k]);
  LD step=md>0.1L?0.1L/md:1;
  int ok=0;LD En=E;
  for(int ls=0;ls<30;ls++){
   for(int k=0;k<D;k++)xt[k]=x[k]+step*dir[k];
   En=evaluate(xt,gn);
   if(En<=E+1e-4L*step*slope || (maxf<1e-12L&&maxs<1e-12L)){ok=1;break;}
   step*=0.5L;
  }
  if(!ok){E=evaluate(x,g);printf("line search stopped\n");break;}
  LD *tmp=x;x=xt;xt=tmp;tmp=g;g=gn;gn=tmp;E=En;
  printf("iter=%d cg=%d step=%.3Lf E/N=%.18Lf max|F|=%.3Le max|S|=%.3Le time=%.2f\n",iter+1,cg,step,E/N,maxf,maxs,now()-start);
  fflush(stdout);
 }
 unpack(x);
 if(save(argv[2],E)){fprintf(stderr,"failed to save\n");return 1;}
 printf("final: E/N=%.18Lf max|F|=%.3Le max|S|=%.3Le rmin=%.12Lf elapsed=%.2f\n",E/N,maxf,maxs,rmin,now()-start);
 return 0;
}
