// Multi-lane deterministic hybrid iterated local search in a low-conflict candidate graph.
// The conflict graph and owner incidence tables are built once and shared by independent seeded lanes.
// Each lane uses low-arity-biased filling plus owner-connected compatible hyperbatch perturbations.
// usage: poolmisfhymt18 n d w codefile lowfile outprefix seed0 lanes iters maxc [progress] [pickmode] [filltries] [hyperppm] [maxlen] [samples] [batchtries]
#include "cwlib.hpp"
#include <iostream>
#include <sstream>
#include <unordered_set>
#include <thread>
#include <mutex>
#include <functional>

static vector<u64> readcode2hy(const char*path,int n,int w){
    ifstream in(path); if(!in){fprintf(stderr,"cannot open %s\n",path);exit(2);} vector<u64>a; string l;
    while(getline(in,l)){
        if(l.empty()||l[0]=='#')continue; string s; for(char c:l)if(c=='0'||c=='1')s.push_back(c);
        if((int)s.size()!=n)continue; u64 x=0; for(int i=0;i<n;i++)if(s[i]=='1')x|=1ULL<<i;
        if(pc(x)==w)a.push_back(x);
    }
    sort(a.begin(),a.end()); a.erase(unique(a.begin(),a.end()),a.end()); return a;
}

struct LaneRes{
    size_t best=0; bool improved=false; long long hitit=-1; vector<u64> outwords;
    long long hyperN=0,hyperLen=0,hyperFull=0,hyperProfitSum=0,hyperProfitMax=-1000000;
};

int main(int argc,char**argv){
    if(argc<11){fprintf(stderr,"usage: poolmisfhymt18 n d w codefile lowfile outprefix seed0 lanes iters maxc [progress] [pickmode] [filltries] [hyperppm] [maxlen] [samples] [batchtries]\n");return 2;}
    init_binom();
    int n=atoi(argv[1]),d=atoi(argv[2]),w=atoi(argv[3]),q=w-d/2;
    const char* codepath=argv[4]; const char* lowpath=argv[5]; const char* outprefix=argv[6];
    u64 seed0=strtoull(argv[7],0,10); int lanes=atoi(argv[8]); long long iters=atoll(argv[9]); int maxc=atoi(argv[10]);
    long long progress=argc>11?atoll(argv[11]):100000;
    int argpick=argc>12?atoi(argv[12]):0; int argfill=argc>13?atoi(argv[13]):6;
    int hyperppm=argc>14?atoi(argv[14]):700000; int maxlen=argc>15?atoi(argv[15]):20; int samples=argc>16?atoi(argv[16]):50;
    int batchtries=argc>17?max(1,atoi(argv[17])):1;
    int growc=argc>18?max(1,atoi(argv[18])):4;
    unordered_set<u64> unionwords;
    if(argc>19&&string(argv[19])!="none"){ifstream ui(argv[19]);string ul;while(getline(ui,ul)){if(ul.empty()||ul[0]=='#')continue;string z;for(char c:ul)if(c=='0'||c=='1')z.push_back(c);if((int)z.size()==n){u64 x=0;for(int i=0;i<n;i++)if(z[i]=='1')x|=1ULL<<i;if(pc(x)==w)unionwords.insert(x);}}}
    int hubmin=argc>20?max(2,atoi(argv[20])):5;
    int rolearg=argc>21?atoi(argv[21]):-1;
    if(lanes<1||lanes>16){fprintf(stderr,"bad lanes\n");return 2;}
    Cell cell=make_cell(n,d,w);
    vector<u64> code=readcode2hy(codepath,n,w); int M=code.size();
    string err; if(!check_code(cell,code,err)){printf("INVALID base %s\n",err.c_str());return 3;}
    vector<u64> words=code; vector<int> cconf; vector<vector<int>> candown; vector<vector<int>> incid(M),incid1(M);
    ifstream in(lowpath); if(!in){fprintf(stderr,"cannot open %s\n",lowpath);return 2;} string line;
    long long typehist[17]={0};
    unordered_set<u64> have(words.begin(),words.end());
    while(getline(in,line)){
        if(line.empty()||line[0]=='#')continue; istringstream z(line); string bits; int c; z>>bits>>c;
        if(!z||c<0||c>maxc)continue; if((int)bits.size()!=n)continue; vector<int> ows;int oo;while(z>>oo)ows.push_back(oo);
        u64 x=0; for(int i=0;i<n;i++)if(bits[i]=='1')x|=1ULL<<i;
        if(pc(x)!=w||have.count(x))continue; have.insert(x); words.push_back(x); cconf.push_back(c); int cid=candown.size(); candown.push_back(ows); typehist[c]++;
        for(int o:ows)if(o>=0&&o<M){incid[o].push_back(cid);if(c==1)incid1[o].push_back(cid);}
    }
    int P=words.size()-M;
    vector<vector<int>> byc(maxc+1);
    for(int j=0;j<P;j++)if(cconf[j]>=1&&cconf[j]<=maxc)byc[cconf[j]].push_back(j);
    vector<int> ownerhot(M,0);
    for(int o=0;o<M;o++)ownerhot[o]=(int)incid[o].size();
    vector<u64> cumhot1,cumcomp1;
    if(!byc[1].empty()){
        u64 acc=0,acccomp=0;
        for(int cid:byc[1]){
            int oo=candown[cid].empty()?0:candown[cid][0];
            acc+=(oo>=0&&oo<M?max(1,ownerhot[oo]):1);
            cumhot1.push_back(acc);
            int sc=1;
            if(oo>=0&&oo<M){
                u64 xw=words[M+cid];
                for(int yid:incid[oo]){
                    if(yid==cid||cconf[yid]>3)continue;
                    if(pc(xw&words[M+yid])<=q)sc++;
                }
            }
            acccomp+=(u64)sc;
            cumcomp1.push_back(acccomp);
        }
    }
    // High-arity hub anchoring.  Extracted positive cores often contain one central arity-7/8
    // candidate whose owners carry several terminal c1 leaves.  Ordinary lanes never anchor on
    // such a hub because anchoring is restricted to c1/c2; build a weighted hub table here.
    vector<int> hubids; vector<double> cumhub;
    {
        double acc=0;
        for(int cid=0;cid<P;cid++){
            if(cconf[cid]<hubmin||cconf[cid]>maxc)continue;
            u64 xh=words[M+cid];unordered_set<int> leafowners;
            for(int oo:candown[cid]){
                if(oo<0||oo>=M)continue;
                for(int lcid:incid1[oo]){
                    if(pc(xh&words[M+lcid])<=q)leafowners.insert(oo);
                }
            }
            double ww=pow((double)leafowners.size()+0.2,3.0); if(!unionwords.empty()&&!unionwords.count(xh))ww*=100.0;
            hubids.push_back(cid);acc+=ww;cumhub.push_back(acc);
        }
    }
    fprintf(stderr,"hubids %zu cumweight %.1f\n",hubids.size(),hubids.empty()?0.0:cumhub.back());
    fprintf(stderr,"poolmisfhymt18 base %d pool %d vertices %zu hist",M,P,words.size());
    for(int i=0;i<=maxc;i++)fprintf(stderr," c%d=%lld",i,typehist[i]); fprintf(stderr,"\n");
    Graph g=build_graph(cell,words);
    long long edges=0; int maxdeg=0;
    for(int v=0;v<g.V;v++){int dg=g.deg(v);edges+=dg;maxdeg=max(maxdeg,dg);}
    edges/=2;
    printf("GRAPH V %d E %lld avgdeg %.3f maxdeg %d\n",g.V,edges,g.V?2.0*edges/g.V:0,maxdeg);fflush(stdout);
    int ABW=(g.V+63)/64;
    // Exact maximum-cardinality refill, with novelty count maximized exactly among
    // maximum-cardinality independent sets.  The cardinality alpha is computed by the
    // ordinary exact solver; the second recursion is cardinality-constrained and uses
    // the trivial all-remaining-novel upper bound.  Closures here are at most 64 vertices.
    auto mis_exact_novel=[&](const Graph&lg,const vector<int>&allv){
        vector<int> base=mis_exact(lg);
        int alpha=(int)base.size();
        vector<u64> nb(lg.V,0);
        for(int v=0;v<lg.V;v++)for(int ii=lg.off[v];ii<lg.off[v+1];ii++)nb[v]|=1ULL<<lg.adj[ii];
        vector<char> isnv(lg.V,0);
        for(int v=0;v<lg.V;v++)if(!unionwords.empty()&&!unionwords.count(words[allv[v]]))isnv[v]=1;
        int bestnov=-1;u64 bestset=0;
        std::function<void(u64,int,int,u64)> rec=[&](u64 P,int sz,int nov,u64 cur){
            if(sz+pc(P)<alpha)return;
            if(nov+pc(P)<=bestnov)return;
            if(P==0){
                if(sz==alpha&&nov>bestnov){bestnov=nov;bestset=cur;}
                return;
            }
            int v=-1,vd=-1;
            for(u64 qq=P;qq;qq&=qq-1){int u=__builtin_ctzll(qq),du=pc(nb[u]&P);if(du>vd){vd=du;v=u;}}
            if(vd==0){
                int add=pc(P);int nn=nov;u64 cc=cur;
                for(u64 qq=P;qq;qq&=qq-1){int u=__builtin_ctzll(qq);cc|=1ULL<<u;if(isnv[u])nn++;}
                if(sz+add==alpha&&nn>bestnov){bestnov=nn;bestset=cc;}
                return;
            }
            rec(P&~nb[v]&~(1ULL<<v),sz+1,nov+(isnv[v]?1:0),cur|(1ULL<<v));
            rec(P&~(1ULL<<v),sz,nov,cur);
        };
        u64 all=lg.V==64?~0ULL:((1ULL<<lg.V)-1);
        rec(all,0,0,0);
        vector<int> out;
        if(bestnov>=0){for(int v=0;v<lg.V;v++)if((bestset>>v)&1)out.push_back(v);}
        else out=base;
        return out;
    };
    vector<u64> adjbits((size_t)g.V*ABW,0);
    for(int v=0;v<g.V;v++){
        u64*row=adjbits.data()+(size_t)v*ABW;
        for(int i=g.off[v];i<g.off[v+1];i++)row[g.adj[i]>>6]|=1ULL<<(g.adj[i]&63);
    }
    fprintf(stderr,"adjbits %.1f MiB\n",double(adjbits.size())*8/1048576.0);

    vector<int> fillscore(g.V,1),pickscore(g.V,1);
    for(int i=0;i<M;i++){fillscore[i]=8;pickscore[i]=8;}
    for(int j=0;j<P;j++){int cc=cconf[j];int sc=(cc<=1?100:(cc==2?50:(cc==3?20:(cc==4?8:2))));if(!unionwords.empty()&&!unionwords.count(words[M+j]))sc+=30;fillscore[M+j]=sc;pickscore[M+j]=sc;}
    string hdrbase=string("rebuild: src/poolmisfhymt18");for(int i=1;i<argc;i++){hdrbase+=' ';hdrbase+=argv[i];}
    mutex logmu; vector<thread> ts; vector<LaneRes> res(lanes);

    for(int li=0;li<lanes;li++)ts.emplace_back([&,li]{
        u64 seed=seed0+(u64)li;
        int role=(rolearg>=0?rolearg:li);
        mt19937_64 rng(seed);
        vector<int> start(M);for(int i=0;i<M;i++)start[i]=i;
        ILS ls(g,rng);
        ls.filltries=argfill;ls.pickmode=argpick;ls.fillscore=fillscore;ls.pickscore=pickscore;
        int extranov=(role==0?10:(role==1?50:130));
        if(!unionwords.empty())for(int j=0;j<P;j++)if(!unionwords.count(words[M+j])){ls.fillscore[M+j]+=extranov;ls.pickscore[M+j]+=extranov;}
        for(int v:start)if(!ls.inS[v])ls.insert(v);
        for(int v:start)ls.push(v);
        ls.localSearch();
        ls.logging=true;ls.log_.clear();
        size_t best=ls.sol.size();long long bestit=-1;
        {
            lock_guard<mutex> lk(logmu);
            printf("lane %llu START sol %zu base %d\n",(unsigned long long)seed,ls.sol.size(),M);fflush(stdout);
        }
        string laneout=string(outprefix)+"-s"+to_string(seed)+".txt";
        string hdr=hdrbase+" | lane seed "+to_string(seed);
        auto snapshot=[&](){
            vector<u64> out;for(int v:ls.sol)out.push_back(words[v]);sort(out.begin(),out.end());return out;
        };
        auto writesnap=[&](const vector<u64>&out,const char*path,long long it){
            for(size_t a=0;a<out.size();a++)for(size_t b=a+1;b<out.size();b++)if(pc(out[a]&out[b])>q){fprintf(stderr,"internal invalid output lane %d\n",li);exit(4);}
            string h=hdr+" | iteration "+to_string(it)+" M="+to_string(out.size());
            if(!write_code(path,cell,out,h)){fprintf(stderr,"cannot write %s\n",path);exit(1);}
        };
        auto adjacent=[&](int a,int b){
            return (adjbits[(size_t)a*ABW+(b>>6)]>>(b&63))&1ULL;
        };
        vector<int> batch;vector<int> owmark(M,0);int owstamp=0;vector<int> zmark(P,0);int zstamp=0;
        long long hyperN=0,hyperLen=0,hyperFull=0,hyperProfitSum=0,hyperProfitMax=-1000000;
        auto compatibleBatch=[&](int v){
            for(int u:batch)if(adjacent(u,v))return false;
            return true;
        };
        auto makeBatch=[&](vector<int>& out){
            out.clear();batch.clear();owstamp++;
            int v0=-1;
            // Lane-diversified anchor arity.  The validated small positive core is most
            // constrained when started at one of its arity-1 terminal leaves: such a leaf
            // often forces the correct first connector, while starting at a central
            // connector diffuses into neutral chains.  Lane0 therefore anchors on c1
            // candidates, lane1 on c1/c2, and lane2 keeps the original age-based sample.
            if(role==2&&!hubids.empty()){
                for(int z=0;z<64&&v0<0;z++){
                    double rrhot=uniform_real_distribution<double>(0.0,cumhub.back())(rng);
                    int hi=(int)(lower_bound(cumhub.begin(),cumhub.end(),rrhot)-cumhub.begin());
                    if(hi<0||hi>=(int)hubids.size())hi=(int)(rng()%hubids.size());
                    int cid=hubids[hi];int vv=M+cid;
                    if(!ls.inS[vv])v0=vv;
                }
            }else if(role==0&&!byc[1].empty()){
                bool usecomp=false;
                const vector<u64>&cumsel=(usecomp?cumcomp1:cumhot1);
                if(!cumsel.empty()&&cumsel.back()>0){
                    for(int z=0;z<64&&v0<0;z++){
                        u64 rrhot=rng()%cumsel.back();
                        int hi=(int)(lower_bound(cumsel.begin(),cumsel.end(),rrhot+1)-cumsel.begin());
                        if(hi<0||hi>=(int)byc[1].size())hi=(int)(rng()%byc[1].size());
                        int cid=byc[1][hi];int vv=M+cid;
                        if(!ls.inS[vv])v0=vv;
                    }
                }
                if(v0<0)for(int z=0;z<64&&v0<0;z++){int cid=byc[1][rng()%byc[1].size()];int vv=M+cid;if(!ls.inS[vv])v0=vv;}
            }else if(role==1&&(!byc[1].empty()||(maxc>=2&&!byc[2].empty()))){
                long long bestage=-1;
                for(int z=0;z<20;z++){
                    int wantc=1;
                    int rr2=rng()%100;
                    if(maxc>=2&&!byc[2].empty())wantc=(rr2<55?1:2);
                    if(byc[wantc].empty())wantc=(wantc==1?2:1);
                    if(wantc>maxc||byc[wantc].empty())continue;
                    int cid=byc[wantc][rng()%byc[wantc].size()];int vv=M+cid;
                    if(ls.inS[vv])continue;
                    if(v0<0||(long long)ls.age[vv]<bestage){v0=vv;bestage=ls.age[vv];}
                }
            }
            if(v0<0){
                for(int z=0;z<12;z++){int vv=ls.pickOld();if(vv>=M){v0=vv;break;}if(v0<0)v0=vv;}
            }
            if(v0<0)return 0;
            batch.push_back(v0);
            if(v0>=M)for(int o:candown[v0-M])if(o>=0&&o<M)owmark[o]=owstamp;
            vector<int> covered; if(v0>=M)covered=candown[v0-M];
            int target=2;
            int rr=rng()%100;
            int ml=maxlen;
            if(role==1)ml=max(8,(maxlen*3)/5);else if(role==2)ml=maxlen;
            
            if(ml<=8){
                if(rr<30)target=2;else if(rr<55)target=3;else if(rr<75)target=4;else if(rr<88)target=5;else if(rr<96)target=6;else target=8;
            }else if(ml>=30){
                target=ml;
            }else{
                if(rr<10)target=2;else if(rr<25)target=3;else if(rr<40)target=4;else if(rr<55)target=5;else if(rr<65)target=6;else if(rr<75)target=8;else if(rr<88)target=max(8,ml/2);else target=ml;
            }
            if(target>ml)target=ml;if(target<2)target=2;
        while((int)batch.size()<target&&!covered.empty()){
            int bestv=-1,bestmarg=-1000000,bestnw=1000,bestov=-1;long long ties=0;
            for(int ss=0;ss<samples;ss++){
                int o=covered[rng()%covered.size()];
                if(o<0||o>=M||incid[o].empty())continue;
                int cid=incid[o][rng()%incid[o].size()];int v=M+cid;
                if(cconf[cid]>growc)continue;
                if(ls.inS[v])continue;
                bool dup=false;for(int u:batch)if(u==v){dup=true;break;}if(dup)continue;
                if(!compatibleBatch(v))continue;
                int nw=0;for(int oo:candown[cid])if(oo>=0&&oo<M&&owmark[oo]!=owstamp)nw++;
                int ov=(int)candown[cid].size()-nw;
                // Immediate terminal-leaf lookahead.  In tree-like positive cores the marginal
                // profit of a connector is 1-(new owners)+(compatible new c1 leaves); this
                // measure discriminates the historically correct connectors much better than
                // owner incidence or arity alone.
                int leafadd=0;
                for(int oo:candown[cid]){
                    if(oo<0||oo>=M||owmark[oo]==owstamp)continue;
                    for(int lcid:incid1[oo]){
                        int lv=M+lcid;
                        if(ls.inS[lv]||lv==v)continue;
                        if(!adjacent(lv,v)){
                            bool comp=true;
                            for(int u:batch)if(adjacent(lv,u)){comp=false;break;}
                            if(comp)leafadd++;
                        }
                    }
                }
                int marg=1-nw+leafadd;
                if(marg>bestmarg||(marg==bestmarg&&nw<bestnw)||(marg==bestmarg&&nw==bestnw&&ov>bestov)){bestmarg=marg;bestnw=nw;bestov=ov;bestv=v;ties=1;}
                else if(marg==bestmarg&&nw==bestnw&&ov==bestov&&rng()%++ties==0)bestv=v;
            }
            if(bestv<0)break;
            batch.push_back(bestv);int cid=bestv-M;
            for(int o:candown[cid])if(o>=0&&o<M&&owmark[o]!=owstamp){owmark[o]=owstamp;covered.push_back(o);}
        }
        // Exact zero-cost completion: any candidate whose owners are all already covered
        // adds one word without adding an owner, regardless of its original conflict arity.
        vector<int> av;zstamp++;
        for(int o:covered){
            if(o<0||o>=M)continue;
            for(int cid:incid[o]){
                if(zmark[cid]==zstamp)continue;zmark[cid]=zstamp;
                bool zero=true;
                for(int oo:candown[cid])if(oo>=0&&oo<M&&owmark[oo]!=owstamp){zero=false;break;}
                if(!zero)continue;
                int v=M+cid;
                if(ls.inS[v])continue;
                bool dup=false;for(int u:batch)if(u==v){dup=true;break;}if(dup)continue;
                if(compatibleBatch(v))av.push_back(v);
            }
        }
        if(!av.empty()){
            // Exact fixed-region refill.  The connector batch only serves to propose the
            // covered owner region; every zero-cost candidate inside that region (including
            // the backbone candidates themselves) is then treated as removable.  For small
            // closures this finds the true maximum refill instead of committing to lucky
            // greedy connector choices.  The older conditional completion is retained for
            // large closures.
            vector<int> allv=batch;
            for(int v:av){
                bool dup=false;for(int u:allv)if(u==v){dup=true;break;}if(!dup)allv.push_back(v);
            }
            if((int)allv.size()<=64){
                vector<pair<int,int>> ee;
                for(int i=0;i<(int)allv.size();i++)for(int j=i+1;j<(int)allv.size();j++)if(adjacent(allv[i],allv[j]))ee.push_back({i,j});
                Graph lg=graph_from_edges((int)allv.size(),ee);
                vector<int> mis=mis_exact_novel(lg,allv);
                vector<int> nb;
                for(int z:mis)nb.push_back(allv[z]);
                // Novelty-preserving variant: also solve the same small closure with the
                // original anchor forced.  Prefer the larger refill, but on ties keep the
                // forced-anchor refill so high-arity novel hubs are not silently discarded.
                vector<int> remid;
                for(int ii=1;ii<(int)allv.size();ii++)if(!adjacent(allv[0],allv[ii]))remid.push_back(ii);
                vector<pair<int,int>> fe;
                for(int ii=0;ii<(int)remid.size();ii++)for(int jj=ii+1;jj<(int)remid.size();jj++)if(adjacent(allv[remid[ii]],allv[remid[jj]]))fe.push_back({ii,jj});
                Graph fg=graph_from_edges((int)remid.size(),fe);
                vector<int> fvals;for(int zz:remid)fvals.push_back(allv[zz]);
                vector<int> fm=mis_exact_novel(fg,fvals);
                vector<int> fb;fb.push_back(allv[0]);for(int z:fm)fb.push_back(allv[remid[z]]);
                if((int)fb.size()>=(int)batch.size()&&(int)fb.size()>=(int)nb.size())batch=fb;
                else if((int)nb.size()>=(int)batch.size())batch=nb;
            }else{
                vector<int> chosen;
                vector<int> deg(av.size(),0);
                for(int i=0;i<(int)av.size();i++)for(int j=i+1;j<(int)av.size();j++)if(adjacent(av[i],av[j])){deg[i]++;deg[j]++;}
                vector<int> ord(av.size());for(int i=0;i<(int)av.size();i++)ord[i]=i;
                sort(ord.begin(),ord.end(),[&](int a,int b){return deg[a]!=deg[b]?deg[a]<deg[b]:av[a]<av[b];});
                vector<char> bad(av.size(),0);
                for(int z:ord)if(!bad[z]){chosen.push_back(av[z]);for(int y=0;y<(int)av.size();y++)if(y!=z&&adjacent(av[z],av[y]))bad[y]=1;}
                for(int v:chosen)if(compatibleBatch(v))batch.push_back(v);
            }
        }
            int unioncnt=0;
            for(int o=0;o<M;o++)if(owmark[o]==owstamp)unioncnt++;
            int bp=(int)batch.size()-unioncnt;
            out=batch;
            hyperN++;hyperLen+=batch.size();if((int)batch.size()==target)hyperFull++;hyperProfitSum+=bp;if(bp>hyperProfitMax)hyperProfitMax=bp;
            return bp;
        };
        auto hyperPerturb=[&](){
            vector<int> bestbatch,trybatch;int bestbp=-1000000;
            for(int t=0;t<batchtries;t++){
                int bp=makeBatch(trybatch);
                if(trybatch.empty())continue;
                if(bestbatch.empty()||bp>bestbp||(bp==bestbp&&(rng()&1))){bestbp=bp;bestbatch=trybatch;}
            }
            for(int v:bestbatch)ls.forceInsert(v);
            return (int)bestbatch.size();
        };
        bool improved=false;
        long long laneiters=iters;
        if(lanes==2&&li==0)laneiters*=4;
        if(lanes==3)laneiters=(laneiters*8)/5;
        for(long long it=0;it<laneiters;it++){
            if((int)(rng()%1000000)<hyperppm)hyperPerturb();
            else{
                int k=(rng()%16==0)?2+(int)(rng()%3):1;
                for(int j=0;j<k;j++){int v=ls.pickOld();if(v>=0)ls.forceInsert(v);}
            }
            ls.localSearch();
            if(ls.sol.size()>=best){
                bool isnew=ls.sol.size()>best;
                best=ls.sol.size();bestit=it;ls.log_.clear();
                if(isnew){
                    {
                        lock_guard<mutex> lk(logmu);
                        printf("lane %llu BEST iteration %lld size %zu gain %+ld\n",(unsigned long long)seed,it,best,(long)best-M);fflush(stdout);
                    }
                    if((int)best>M){writesnap(snapshot(),laneout.c_str(),it);improved=true;}
                }
                if(progress>0&&((it+1)%progress)==0){
                    lock_guard<mutex> lk(logmu);
                    printf("lane %llu progress it %lld cur %zu best %zu gain %+ld log %zu hy %.2f bp %.2f/%lld\n",(unsigned long long)seed,it+1,ls.sol.size(),best,(long)best-M,ls.log_.size(),hyperN?double(hyperLen)/hyperN:0.0,hyperN?double(hyperProfitSum)/hyperN:0.0,hyperProfitMax);fflush(stdout);
                }
                continue;
            }
            size_t gap=best-ls.sol.size();
            if(gap>=2||(rng()%2==0)||ls.log_.size()>200000)ls.undo();
            if(progress>0&&((it+1)%progress)==0){
                lock_guard<mutex> lk(logmu);
                printf("lane %llu progress it %lld cur %zu best %zu gain %+ld log %zu hy %.2f bp %.2f/%lld\n",(unsigned long long)seed,it+1,ls.sol.size(),best,(long)best-M,ls.log_.size(),hyperN?double(hyperLen)/hyperN:0.0,hyperN?double(hyperProfitSum)/hyperN:0.0,hyperProfitMax);fflush(stdout);
            }
        }
        if(ls.sol.size()<best)ls.undo();
        ls.logging=false;
        vector<u64> finalwords=snapshot();
        if((int)best>=M)writesnap(finalwords,laneout.c_str(),laneiters);
        res[li].best=best;res[li].improved=improved;res[li].hitit=bestit;res[li].outwords=finalwords;
        res[li].hyperN=hyperN;res[li].hyperLen=hyperLen;res[li].hyperFull=hyperFull;res[li].hyperProfitSum=hyperProfitSum;res[li].hyperProfitMax=hyperProfitMax;
        lock_guard<mutex> lk(logmu);
        printf("lane %llu RESULT base %d best %zu gain %+ld improved %d iterations %lld hy %.2f bp %.2f/%lld\n",(unsigned long long)seed,M,best,(long)best-M,(int)improved,laneiters,hyperN?double(hyperLen)/hyperN:0.0,hyperN?double(hyperProfitSum)/hyperN:0.0,hyperProfitMax);fflush(stdout);
    });
    for(auto&t:ts)t.join();
    int win=0;
    for(int i=1;i<lanes;i++){
        if(res[i].best>res[win].best||(res[i].best==res[win].best&&res[i].hitit>=0&&(res[win].hitit<0||res[i].hitit<res[win].hitit)))win=i;
    }
    string finalpath=string(outprefix)+".txt";
    string h=hdrbase+" | winner lane seed "+to_string(seed0+win)+" M="+to_string(res[win].outwords.size());
    if(!write_code(finalpath.c_str(),cell,res[win].outwords,h)){fprintf(stderr,"cannot write %s\n",finalpath.c_str());return 1;}
    printf("RESULT winner lane %d seed %llu best %zu gain %+ld wrote %s\n",win,(unsigned long long)(seed0+win),res[win].best,(long)res[win].best-M,finalpath.c_str());
    return (int)res[win].best>M?0:1;
}
