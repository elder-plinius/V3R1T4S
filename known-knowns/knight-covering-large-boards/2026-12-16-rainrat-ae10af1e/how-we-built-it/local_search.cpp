// local_search.cpp: simulated-annealing / targeted-swap local search for a knight
// dominating set of fixed size K on an R x C board.  Finds zero-uncovered sets.
#include <bits/stdc++.h>
using namespace std;
static const int MVS[8][2] = {{1,2},{1,-2},{-1,2},{-1,-2},{2,1},{2,-1},{-2,1},{-2,-1}};
struct RNG {
    using result_type = uint64_t;
    static constexpr result_type min(){ return 0; }
    static constexpr result_type max(){ return ~0ULL; }
    uint64_t s;
    RNG(uint64_t seed=1){ s = seed ? seed : 88172645463325252ULL; for(int i=0;i<10;i++) next(); }
    inline result_type operator()(){ return next(); }
    inline uint64_t next(){ s ^= s >> 12; s ^= s << 25; s ^= s >> 27; return s * 2685821657736338717ULL; }
    inline uint32_t u32(uint32_t n){ return (uint32_t)(next() % n); }
    inline double uni(){ return (next() >> 11) * (1.0/9007199254740992.0); }
};
int main(int argc, char** argv){
    if(argc < 8){
        fprintf(stderr, "usage: local_search R C K seed seconds outprefix [seed_patterns.txt] [mode]\n");
        return 2;
    }
    int R=atoi(argv[1]), C=atoi(argv[2]), K=atoi(argv[3]);
    uint64_t seed=strtoull(argv[4],0,10);
    double secs=atof(argv[5]);
    string outp=argv[6];
    string patfile=argc>7? argv[7] : "";
    string mode=argc>8? argv[8] : "sa";
    int N=R*C;
    vector<vector<int>> cover(N), coverers(N);
    auto inside=[&](int r,int c){ return r>=0&&r<R&&c>=0&&c<C; };
    for(int r=0;r<R;r++) for(int c=0;c<C;c++){
        int id=r*C+c; cover[id].push_back(id);
        for(int m=0;m<8;m++){ int rr=r+MVS[m][0], cc=c+MVS[m][1]; if(inside(rr,cc)) cover[id].push_back(rr*C+cc); }
    }
    for(int i=0;i<N;i++) for(int u: cover[i]) coverers[u].push_back(i);
    RNG rng(seed);
    vector<char> sel(N,0);
    vector<int> selected;
    // initial: if pattern file provided, read coords, sample/trim to K; else random K
    vector<int> pat;
    if(!patfile.empty()){
        ifstream f(patfile); int r,c,pr,pc;
        if(f>>pr>>pc){ while(f>>r>>c){ if(r>=0&&r<R&&c>=0&&c<C) pat.push_back(r*C+c); } }
        // unique
        sort(pat.begin(),pat.end()); pat.erase(unique(pat.begin(),pat.end()),pat.end());
    }
    if((int)pat.size()>=K){
        // remove random/choose subset if needed; if exactly K+1 drop one at random (can also prefer low unique coverage later)
        vector<int> p=pat;
        shuffle(p.begin(),p.end(),rng);
        int drop = (int)p.size()-K;
        // if one extra, try dropping among end? random
        for(int i=0;i<K;i++){ sel[p[i]]=1; selected.push_back(p[i]); }
    } else {
        // random K
        vector<int> p(N); iota(p.begin(),p.end(),0); shuffle(p.begin(),p.end(),rng);
        for(int i=0;i<K;i++){ sel[p[i]]=1; selected.push_back(p[i]); }
    }
    vector<int> cnt(N,0);
    int unc=0;
    for(int i: selected) for(int u: cover[i]) cnt[u]++;
    for(int u=0;u<N;u++) if(cnt[u]==0) unc++;
    int bestUnc=unc;
    vector<int> bestSel=selected;
    int posSel[N]; fill(posSel,posSel+N,-1);
    for(int idx=0;idx<(int)selected.size();idx++) posSel[selected[idx]]=idx;
    auto write_solution=[&](const vector<int>& s, int u){
        char fn[1024]; snprintf(fn,sizeof fn,"%s.best.txt",outp.c_str());
        FILE* f=fopen(fn,"w"); if(!f) return;
        fprintf(f,"# R=%d C=%d K=%d uncovered=%d\n",R,C,K,u);
        for(int id: s) fprintf(f,"%d %d\n",id/C,id%C);
        fclose(f);
        char jf[1024]; snprintf(jf,sizeof jf,"%s.best.json",outp.c_str());
        FILE* g=fopen(jf,"w"); if(!g) return;
        fprintf(g,"{\"R\":%d,\"C\":%d,\"K\":%d,\"uncovered\":%d,\"knights\":[",R,C,K,u);
        for(size_t i=0;i<s.size();i++){ int id=s[i]; fprintf(g,"[%d,%d]%s",id/C,id%C,i+1<s.size()?",":""); }
        fprintf(g,"]}\n"); fclose(g);
    };
    write_solution(bestSel,bestUnc);
    auto now=[](){ struct timespec t; clock_gettime(CLOCK_MONOTONIC,&t); return t.tv_sec + t.tv_nsec*1e-9; };
    double t0=now(), tlast=t0;
    long long iters=0, acc=0, bestT=0;
    double Tstart = (mode=="sa"? 1.5 : 0.0), Tmin=0.02;
    // SA with reheating cycles
    double T=Tstart;
    while(true){
        double t=now(); if(t-t0>=secs) break;
        if(t-tlast>=10.0){
            tlast=t;
            fprintf(stderr,"t=%.0f iters=%lld acc=%lld unc=%d best=%d T=%.3f\n",t-t0,iters,acc,unc,bestUnc,T);
        }
        iters++;
        // choose move: targeted (70%) or random (30%)
        int i=-1, j=-1;
        if((rng.next()%100)<70){
            // pick random uncovered cell u
            // reservoir sample uncovered
            int u=-1, seen=0;
            for(int x=0;x<N;x++) if(cnt[x]==0){ seen++; if((uint32_t)(rng.next()%seen)==0) u=x; }
            if(u<0){ // solved!
                bestUnc=0; bestSel=selected; write_solution(bestSel,0); break;
            }
            // choose unselected j covering u (random among coverers[u])
            vector<int> cand;
            for(int v: coverers[u]) if(!sel[v]) cand.push_back(v);
            if(cand.empty()){
                // all covering u selected? impossible if u uncovered.
                j = rng.u32(N);
            } else j = cand[rng.u32(cand.size())];
            // choose selected i: sample a few and take one minimizing removal cost (unique covered count)
            int bestI=-1, bestCost=INT_MAX;
            int samples = min((int)selected.size(), 8);
            for(int s=0;s<samples;s++){ int idx=rng.u32(selected.size()); int ii=selected[idx]; int cost=0; for(int x: cover[ii]) if(cnt[x]==1) cost++; if(cost<bestCost){bestCost=cost;bestI=ii;} }
            i=bestI;
            if(i<0 || sel[j]) { i = selected[rng.u32(selected.size())]; do { j = rng.u32(N); } while(sel[j]); }
        } else {
            i = selected[rng.u32(selected.size())];
            do { j = rng.u32(N); } while(sel[j]);
        }
        if(i==j || i<0 || j<0 || !sel[i] || sel[j]) continue;
        // exact delta uncovered
        int unique_i=0;
        for(int x: cover[i]) if(cnt[x]==1) unique_i++;
        int unc_j=0, shared=0;
        for(int x: cover[j]){ if(cnt[x]==0) unc_j++; else if(cnt[x]==1 && binary_search(cover[i].begin(),cover[i].end(),x)){ } }
        // compute shared = cells in cover[i] with cnt==1 and also in cover[j]
        // cover lists small; use loop over cover[i]
        for(int x: cover[i]) if(cnt[x]==1 && find(cover[j].begin(),cover[j].end(),x)!=cover[j].end()) shared++;
        int delta = unique_i - unc_j - shared;
        double prob = 1.0;
        if(delta>0){
            if(mode=="sa") prob = exp(-delta/T);
            else if(mode=="greedy") prob = 0.0;
            else prob = (rng.next()%1000 < 20)?1.0:0.0;
        }
        if(delta<=0 || rng.uni() < prob){
            // perform swap
            for(int x: cover[i]) cnt[x]--;
            for(int x: cover[j]) cnt[x]++;
            unc += delta;
            // update selected list and sel
            int idx=posSel[i]; selected[idx]=j; posSel[i]=-1; posSel[j]=idx; sel[i]=0; sel[j]=1;
            acc++;
            if(unc<bestUnc){ bestUnc=unc; bestSel=selected; bestT=iters; write_solution(bestSel,bestUnc); if(bestUnc==0){ fprintf(stderr,"SOLVED t=%.3f iters=%lld\n",now()-t0,iters); break; } }
        }
        // temperature update / reheat periodically
        if(mode=="sa"){
            T = Tstart * exp(- (t-t0) / max(1.0, secs/4.0)) + Tmin;
            if((iters & 0xFFFFF)==0 && T < Tmin*1.2) T = Tstart*0.6;
        }
    }
    double el=now()-t0;
    fprintf(stderr,"end t=%.2f s iters=%lld acc=%lld best=%d T=%.3f\n",el,iters,acc,bestUnc,T);
    printf("{\"R\":%d,\"C\":%d,\"K\":%d,\"seed\":%llu,\"mode\":\"%s\",\"iters\":%lld,\"best_uncovered\":%d,\"seconds\":%.2f}\n",R,C,K,(unsigned long long)seed,mode.c_str(),iters,bestUnc,el);
    return 0;
}
