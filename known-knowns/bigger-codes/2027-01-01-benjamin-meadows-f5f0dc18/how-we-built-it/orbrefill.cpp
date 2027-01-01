// Orbit-aligned refill scan for a nearly invariant code.
// Remove one complete group orbit at a time from the invariant core, enumerate every word compatible
// with the remaining fixed core, and search that exact filler graph starting from the incumbent filler
// plus the removed orbit. Any filler alpha above the incumbent size improves the whole code by one or more.
// usage: orbrefill code group outfile --seed S --iters I --scan Z --startat A --threads T
#include "/inputs/src/cwlib64.hpp"
#include <array>
#include <thread>
#include <mutex>
#include <atomic>
#include <sstream>

static Cell C;
typedef array<int,26> Perm;
struct Elem { Perm p; u64 tab[4][128]; };
static vector<Elem> GRP;
static int Gs=0;
static inline u64 app(const Elem&e,u64 x){
    return e.tab[0][x&127]|e.tab[1][(x>>7)&127]|e.tab[2][(x>>14)&127]|e.tab[3][(x>>21)&127];
}
static void read_group(const char*path){
    ifstream f(path);if(!f){fprintf(stderr,"cannot open group\n");exit(2);}
    string line;int ln=0;
    while(getline(f,line)){
        ln++;if(line.empty()||line[0]=='#')continue;istringstream ss(line);Perm p;bool bad=false;
        for(int i=0;i<25;i++)if(!(ss>>p[i]))bad=true;int z=0;if(ss>>z)bad=true;
        if(bad){fprintf(stderr,"bad group line %d\n",ln);exit(2);}
        vector<char> seen(25,0);for(int i=0;i<25;i++){if(p[i]<0||p[i]>=25||seen[p[i]]){fprintf(stderr,"nonperm line %d\n",ln);exit(2);}seen[p[i]]=1;}
        Elem el;el.p=p;
        for(int c=0;c<4;c++)for(int v=0;v<128;v++){u64 y=0;for(int i=0;i<7;i++)if((v>>i)&1&&c*7+i<25)y|=1ULL<<p[c*7+i];el.tab[c][v]=y;}
        GRP.push_back(el);
    }
    if(GRP.empty()){fprintf(stderr,"empty group\n");exit(2);}Gs=GRP.size();
}

struct Shared{
    vector<u64> code, core, filler, basefree;
    vector<vector<u64>> orbits;
    vector<unsigned char> cnt;
    int N;
};

int main(int argc,char**argv){
    init_binom();C=make_cell(25,6,11);
    if(argc<4){fprintf(stderr,"usage: orbrefill code group outfile --seed S --iters I --scan Z --startat A --threads T\n");return 2;}
    u64 seed=1;long long iters=1000;int scan=20,startat=0,threads=1,writeequal=0;string listfile;
    for(int i=4;i+1<argc;i+=2){
        string a=argv[i];
        if(a=="--seed")seed=strtoull(argv[i+1],0,10);
        else if(a=="--iters")iters=atoll(argv[i+1]);
        else if(a=="--scan")scan=atoi(argv[i+1]);
        else if(a=="--startat")startat=atoi(argv[i+1]);
        else if(a=="--threads")threads=atoi(argv[i+1]);
        else if(a=="--list")listfile=argv[i+1];
        else if(a=="--writeequal")writeequal=atoi(argv[i+1]);
        else {fprintf(stderr,"bad option %s\n",a.c_str());return 2;}
    }
    if((argc-4)%2){fprintf(stderr,"bad trailing options\n");return 2;}
    read_group(argv[2]);
    Shared sh;sh.N=BIN[25][11];
    string er;if(!read_code(argv[1],C,sh.code,er)||!check_code(C,sh.code,er)){fprintf(stderr,"bad code %s\n",er.c_str());return 2;}
    sort(sh.code.begin(),sh.code.end());
    vector<char> present(1u<<25,0),assigned(1u<<25,0);
    for(u64 x:sh.code)present[x]=1;
    // Split input into complete group orbits and leftover filler.
    for(u64 x:sh.code){
        if(assigned[x])continue;
        vector<u64> o;for(auto&e:GRP)o.push_back(app(e,x));
        sort(o.begin(),o.end());o.erase(unique(o.begin(),o.end()),o.end());
        bool full=true;for(u64 y:o)if(!present[y])full=false;
        if(full){
            int id=sh.orbits.size();(void)id;
            sh.orbits.push_back(o);
            for(u64 y:o){assigned[y]=1;sh.core.push_back(y);}
        }
    }
    for(u64 x:sh.code)if(!assigned[x])sh.filler.push_back(x);
    sort(sh.core.begin(),sh.core.end());sort(sh.filler.begin(),sh.filler.end());
    printf("input %zu core %zu complete orbits %zu orbit sizes",sh.code.size(),sh.core.size(),sh.orbits.size());
    for(size_t i=0;i<3&&i<sh.orbits.size();i++)printf(" %zu",sh.orbits[i].size());printf(" filler %zu\n",sh.filler.size());fflush(stdout);
    // Global conflict counts against the complete-orbit core.
    sh.cnt.assign(sh.N,0);
    for(u64 z:sh.core)for_ball(C,z,[&](u64 y){sh.cnt[rank_word(y)]++;});
    // Exact words compatible with the full core.
    vector<char> iscore(1u<<25,0);for(u64 x:sh.core)iscore[x]=1;
    u64 xx=(1ULL<<11)-1;
    for(int kk=0;kk<sh.N;kk++){
        if(!iscore[xx]&&sh.cnt[kk]==0)sh.basefree.push_back(xx);
        if(kk+1<sh.N){u64 lo=xx&-xx,r=xx+lo;xx=(((r^xx)>>2)/lo)|r;}
    }
    printf("base free words %zu\n",sh.basefree.size());fflush(stdout);
    vector<vector<int>> orbsets;
    if(!listfile.empty()){
        ifstream lf(listfile);string line;
        while(getline(lf,line)){if(line.empty()||line[0]=='#')continue;istringstream ls(line);vector<int> v;int z;while(ls>>z)v.push_back(z);if(!v.empty())orbsets.push_back(v);}
        if(orbsets.empty()){fprintf(stderr,"empty list\n");return 2;}
    }
    mutex mu;atomic<bool> found(false);atomic<int> nexti(startat);
    int end=listfile.empty()?min(startat+scan,(int)sh.orbits.size()):(int)orbsets.size();
    vector<thread> ths;
    for(int ti=0;ti<threads;ti++)ths.emplace_back([&,ti]{
        mt19937_64 rng(seed*1000003ULL+ti);
        vector<int> seenrank(sh.N,0);int seenstamp=0;
        for(;;){
            if(found.load())return;
            int pos=nexti.fetch_add(1);
            if(pos>=end)return;
            int oi=listfile.empty()?pos:orbsets[pos][0];
            vector<u64> remstore;
            if(listfile.empty()){
                if(oi<0||oi>=(int)sh.orbits.size()){fprintf(stderr,"bad orbit index %d\n",oi);exit(2);}
                remstore=sh.orbits[oi];
            }else{
                for(int q:orbsets[pos]){
                    if(q<0||q>=(int)sh.orbits.size()){fprintf(stderr,"bad orbit index %d\n",q);exit(2);}
                    remstore.insert(remstore.end(),sh.orbits[q].begin(),sh.orbits[q].end());
                }
                sort(remstore.begin(),remstore.end());remstore.erase(unique(remstore.begin(),remstore.end()),remstore.end());
            }
            const vector<u64>& rem=remstore;
            // Candidate union: words close to a removed-orbit word, plus every word already free of the full core.
            vector<u64> all;all.reserve(rem.size()*5160+sh.basefree.size());
            seenstamp++;
            for(u64 z:rem)for_ball(C,z,[&](u64 y){u64 rr=rank_word(y);if(seenrank[rr]!=seenstamp){seenrank[rr]=seenstamp;all.push_back(y);}});
            for(u64 y:sh.basefree){u64 rr=rank_word(y);if(seenrank[rr]!=seenstamp){seenrank[rr]=seenstamp;all.push_back(y);}}
            vector<u64> K;K.reserve(all.size());
            for(u64 y:all){
                int cr=0;
                for(u64 z:rem)if(y==z||pc(y&z)>=9)cr++;
                int rest=(int)sh.cnt[rank_word(y)]-cr;
                if(rest==0)K.push_back(y);
            }
            sort(K.begin(),K.end());
            // Incumbent filler words plus the removed orbit form the baseline independent set.
            vector<int> start;bool miss=false;
            for(u64 y:sh.filler){auto it=lower_bound(K.begin(),K.end(),y);if(it==K.end()||*it!=y)miss=true;else start.push_back(it-K.begin());}
            for(u64 y:rem){auto it=lower_bound(K.begin(),K.end(),y);if(it==K.end()||*it!=y)miss=true;else start.push_back(it-K.begin());}
            int need=(int)sh.filler.size()+(int)rem.size()+1;
            {
                lock_guard<mutex> lk(mu);
                printf("orbit %d K %zu baseline %zu need %d miss %d\n",oi,K.size(),start.size(),need,(int)miss);fflush(stdout);
            }
            if(miss){fprintf(stderr,"BUG incumbent not in candidates\n");exit(5);}
            if(iters<0){
                lock_guard<mutex> lk(mu);
                printf("sizeonly orbit %d K %zu baseline %zu\n",oi,K.size(),start.size());fflush(stdout);
                continue;
            }
            Graph g=build_graph(C,K);
            vector<int> I=max_independent(g,start,rng,iters);
            {
                lock_guard<mutex> lk(mu);
                printf("orbit %d alpha/heur %zu baseline %zu E %lld\n",oi,I.size(),start.size(),(long long)g.adj.size()/2);fflush(stdout);
            }
            if((int)I.size()>=need||(writeequal&&(int)I.size()==need-1)){
                vector<u64> out;
                vector<char> removeword(1u<<25,0);for(u64 y:rem)removeword[y]=1;
                for(u64 y:sh.core)if(!removeword[y])out.push_back(y);
                for(int v:I)out.push_back(K[v]);
                sort(out.begin(),out.end());
                if(!check_code(C,out,er)){lock_guard<mutex>lk(mu);fprintf(stderr,"BUG invalid %s\n",er.c_str());exit(5);}
                string path=argv[3];
                if((int)I.size()<need)path=string(argv[3])+".eq"+to_string(pos)+"-"+to_string(oi);
                write_code(path.c_str(),C,out,"orbrefill orbit refill orbit "+to_string(oi));
                lock_guard<mutex> lk(mu);
                if((int)I.size()>=need){printf("RESULT improve orbit %d M %zu\n",oi,out.size());fflush(stdout);found.store(true);return;}
                else printf("EQUALWRITE orbit %d pos %d M %zu\n",oi,pos,out.size());fflush(stdout);
            }
        }
    });
    for(auto&t:ths)t.join();
    if(!found.load())printf("RESULT no improvement scanned [%d,%d)\n",startat,end);
}
