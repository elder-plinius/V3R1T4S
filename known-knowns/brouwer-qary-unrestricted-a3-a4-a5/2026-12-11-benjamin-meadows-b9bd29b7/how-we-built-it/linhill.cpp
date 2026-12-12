// Deterministic incremental hill-climbing for systematic ternary linear codes [I|A].
// Usage: linhill n k dmin seed steps outfile [objective] [noise]
// objective: deficit (default), countdef, powpen
// noise: integer uphill acceptance probability denominator for +1-score moves (0=never)
#include "gf3util.h"

int main(int argc,char**argv){
    if(argc<7){fprintf(stderr,"usage: linhill n k dmin seed steps outfile [objective] [noise]\n");return 2;}
    int n=atoi(argv[1]),k=atoi(argv[2]),dmin=atoi(argv[3]);
    uint64_t seed=strtoull(argv[4],0,10); long long steps=atoll(argv[5]);
    string outpath=argv[6]; string objective=argc>7?argv[7]:"deficit"; int noise=argc>8?atoi(argv[8]):0;
    int m=n-k,total=1;for(int i=0;i<k;i++)total*=3;
    if(k>14||m<=0||m>20){fprintf(stderr,"bad dimensions\n");return 2;}
    Rng rng(seed);
    vector<vector<int>> affected(k);
    vector<uint8_t> digflat((size_t)total*k), msgwt(total);
    for(int x=0;x<total;x++){
        int y=x,w=0;
        for(int i=0;i<k;i++){int z=y%3;y/=3;digflat[(size_t)x*k+i]=z;w+=z!=0;if(z)affected[i].push_back(x);}
        msgwt[x]=w;
    }
    vector<uint8_t> A(k*m);
    for(auto &z:A)z=rng.mod(3);
    vector<uint8_t> parity((size_t)total*m,0);
    vector<uint16_t> wt(total,0);
    for(int x=0;x<total;x++){
        wt[x]=msgwt[x];
        for(int c=0;c<m;c++){
            int v=0;for(int i=0;i<k;i++)v+=digflat[(size_t)x*k+i]*A[i*m+c];
            parity[(size_t)x*m+c]=v%3;
            wt[x]+=v%3!=0;
        }
    }
    auto penalty=[&](int w)->long long{
        if(w>=dmin)return 0;
        if(objective=="powpen")return 1LL<<(dmin-w);
        return dmin-w;
    };
    auto countpen=[&](int w)->long long{return w<dmin;};
    long long score=0,viol=0;
    for(int x=1;x<total;x++){score+=penalty(wt[x]);viol+=wt[x]<dmin;}
    vector<uint8_t> bestA=A; long long bestscore=score,bestviol=viol; int bestmin=0;long long beststep=0;
    auto scalar2=[&](long long sc,long long vi)->long long{
        if(objective=="countdef")return sc+vi*1000000LL;
        return sc;
    };
    long long bestscalar=scalar2(score,viol);
    int curmin=n;
    for(int x=1;x<total;x++)curmin=min(curmin,(int)wt[x]);
    bestmin=curmin;
    long long lastimprove=0;
    if(viol==0)goto writeout;
    for(long long step=1;step<=steps;step++){
        int row=rng.mod(k),col=rng.mod(m);
        int oldv=A[row*m+col],add=1+rng.mod(2),newv=(oldv+add)%3;
        int diff=(newv-oldv+3)%3;
        long long dsc=0,dv=0;
        // Affected codewords have a nonzero digit in this row.
        for(int x:affected[row]){
            int u=digflat[(size_t)x*k+row];
            int inc=u*diff%3;
            size_t pc=(size_t)x*m+col;
            int od=parity[pc],nd=(od+inc)%3;
            int dw=(od==0&&nd!=0)?1:((od!=0&&nd==0)?-1:0);
            if(dw){
                int ow=wt[x],nw=ow+dw;
                dsc += penalty(nw)-penalty(ow);
                dv += countpen(nw)-countpen(ow);
            }
        }
        long long newscore=score+dsc,newviol=viol+dv;
        bool accept=false;
        if(newscore<score || (newscore==score&&newviol<=viol))accept=true;
        else if(noise>0 && newscore-score==1 && rng.mod(noise)==0)accept=true;
        // Occasional very small random restart-free kick: accept a +1 move rarely even in countdef mode.
        if(accept){
            for(int x:affected[row]){
                int u=digflat[(size_t)x*k+row];
                int inc=u*diff%3;
                size_t pc=(size_t)x*m+col;
                int od=parity[pc],nd=(od+inc)%3;
                int dw=(od==0&&nd!=0)?1:((od!=0&&nd==0)?-1:0);
                parity[pc]=nd; wt[x]+=dw;
            }
            A[row*m+col]=newv;score=newscore;viol=newviol;
        }
        if(step%256==0 || accept){
            curmin=n; for(int x=1;x<total;x++)curmin=min(curmin,(int)wt[x]);
            long long sca=scalar2(score,viol);
            if(sca<bestscalar){bestscalar=sca;bestA=A;bestscore=score;bestviol=viol;bestmin=curmin;beststep=step;lastimprove=step;}
        }
        if(viol==0){bestA=A;bestmin=dmin;bestscore=score;bestviol=viol;beststep=step;break;}
        // A deterministic restart after a long plateau.  The step budget still fully determines the run.
        if(step-lastimprove>100000){
            for(auto &z:A)z=rng.mod(3);
            for(int x=0;x<total;x++){
                wt[x]=msgwt[x];
                for(int c=0;c<m;c++){
                    int v=0;for(int i=0;i<k;i++)v+=digflat[(size_t)x*k+i]*A[i*m+c];
                    parity[(size_t)x*m+c]=v%3;wt[x]+=v%3!=0;
                }
            }
            score=0;viol=0;for(int x=1;x<total;x++){score+=penalty(wt[x]);viol+=wt[x]<dmin;}
            lastimprove=step;
        }
    }
writeout:
    curmin=0;
    // Reconstruct exact current or best minimum by direct enumeration of bestA.
    int directmin=n, nonzero=0;
    vector<uint8_t> cw(n);
    for(int x=1;x<total;x++){
        fill(cw.begin(),cw.end(),0);
        int xx=x;
        for(int i=0;i<k;i++){int z=xx%3;xx/=3;if(z)for(int j=0;j<k;j++)cw[j]=(cw[j]+z*(i==j))%3;}
        xx=x;
        for(int i=0;i<k;i++){int z=xx%3;xx/=3;if(z)for(int c=0;c<m;c++)cw[k+c]=(cw[k+c]+z*bestA[i*m+c])%3;}
        int w=0;for(int z:cw)w+=z!=0;directmin=min(directmin,w);nonzero++;
    }
    printf("RESULT n=%d k=%d dmin=%d seed=%llu steps=%lld beststep=%lld objective=%s noise=%d minweight=%d score=%lld viol=%lld\n",n,k,dmin,(unsigned long long)seed,steps,beststep,objective.c_str(),noise,directmin,bestscore,bestviol);
    if(directmin>=dmin){
        FILE *f=fopen(outpath.c_str(),"w");if(!f){perror(outpath.c_str());return 2;}
        fprintf(f,"# systematic ternary generator [I|A], n=%d k=%d minimum_weight=%d\n",n,k,directmin);
        fprintf(f,"# produced by: linhill n=%d k=%d dmin=%d seed=%llu steps=%lld objective=%s noise=%d stopped_step=%lld\n",n,k,dmin,(unsigned long long)seed,steps,objective.c_str(),noise,beststep);
        for(int i=0;i<k;i++){
            for(int j=0;j<n;j++){
                int v=j<k?(i==j):bestA[i*m+(j-k)];
                fputc('0'+v,f);
            }
            fputc('\n',f);
        }
        fclose(f);
        return 0;
    }
    return 1;
}
