// groupils: implicit-graph orbit ILS for A(25,6,11) under an arbitrary full permutation group.
// Only full-size self-compatible orbits are vertices. Neighbour lists are generated lazily from close words,
// avoiding the huge explicit orbit graph. Deterministic for fixed arguments.
// usage: groupils permfile startcode outprefix --seed S --iters I [--threads T] [--chunk C]
#include "/inputs/src/cwlib64.hpp"
#include <thread>
#include <mutex>
#include <array>
#include <set>
#include <sstream>

static Cell C;
typedef array<int,26> Perm;
struct Elem { Perm p; u64 tab[4][128]; };
static vector<Elem> GRP;
static int Gs=0;
static inline u64 app(const Elem&e,u64 x){
    return e.tab[0][x&127]|e.tab[1][(x>>7)&127]|e.tab[2][(x>>14)&127]|e.tab[3][(x>>21)&127];
}
static vector<int> orbitOf;   // word rank -> full valid vertex id; -1 unprocessed, -2 excluded
static vector<u64> rep;       // vertex -> least representative
static vector<u64> ow;        // vertex-major flat orbit words, Gs per vertex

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

static vector<u64> orbit_words(u64 x){
    vector<u64> v;v.reserve(Gs);for(auto&e:GRP)v.push_back(app(e,x));
    sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());return v;
}
static void enumerate_orbits(){
    u64 N=BIN[25][11];orbitOf.assign(N,-1);u64 x=(1ULL<<11)-1;
    for(u64 k=0;k<N;k++){
        u64 rx=rank_word(x);
        if(orbitOf[rx]==-1){
            vector<u64> ws=orbit_words(x);bool ok=true;
            for(u64 y:ws)if(y!=x&&pc(x&y)>=9)ok=false;
            if(ok&&(int)ws.size()==Gs){
                int id=rep.size();for(u64 y:ws)orbitOf[rank_word(y)]=id;rep.push_back(x);
                // store in group order, not sorted order: either is a complete orbit
                for(auto&e:GRP)ow.push_back(app(e,x));
            }else{
                for(u64 y:ws)orbitOf[rank_word(y)]=-2;
            }
        }
        if(k+1<N){u64 lo=x&-x,r=x+lo;x=(((r^x)>>2)/lo)|r;}
    }
}
static inline bool compatible(int a,int b){
    for(int t=0;t<Gs;t++)if(pc(rep[a]&ow[(size_t)b*Gs+t])>=9)return false;
    return true;
}

static int GAPLIM=2;
struct ImpILS {
    mt19937_64& rng;
    vector<char> inS,inStack;
    vector<int> tight,sol,solPos,fr,frPos,oneT,mark;
    vector<long long> age; long long clk=0;
    vector<int> stack_; int stamp=0;
    vector<pair<int,char>> log_; bool logging=false;
    vector<vector<int>> cache; vector<char> hascache;
    ImpILS(mt19937_64& R):rng(R) {
        int V=rep.size();
        inS.assign(V,0);inStack.assign(V,0);tight.assign(V,0);solPos.assign(V,-1);frPos.assign(V,-1);
        age.assign(V,0);mark.assign(V,0);cache.assign(V,{});hascache.assign(V,0);
        for(int v=0;v<V;v++)addFree(v);
    }
    inline void addFree(int v){if(frPos[v]<0){frPos[v]=fr.size();fr.push_back(v);}}
    inline void delFree(int v){int p=frPos[v];if(p<0)return;int l=fr.back();fr[p]=l;frPos[l]=p;fr.pop_back();frPos[v]=-1;}
    inline const vector<int>& neighbors(int v) {
        if(!hascache[v]){
            vector<int> out;
            for_ball(C,rep[v],[&](u64 y){
                int o=orbitOf[rank_word(y)];
                if(o>=0&&o!=v)out.push_back(o);
            });
            sort(out.begin(),out.end());out.erase(unique(out.begin(),out.end()),out.end());
            cache[v]=out;hascache[v]=1;
        }
        return cache[v];
    }
    void insert(int v) {
        inS[v]=1;delFree(v);solPos[v]=sol.size();sol.push_back(v);age[v]=++clk;
        const vector<int>& L=neighbors(v);
        for(int u:L)if(tight[u]++==0)delFree(u);
        if(logging)log_.push_back({v,1});
    }
    void remove(int v) {
        inS[v]=0;int p=solPos[v],l=sol.back();sol[p]=l;solPos[l]=p;sol.pop_back();solPos[v]=-1;age[v]=++clk;
        const vector<int>& L=neighbors(v);
        for(int u:L){
            if(--tight[u]==0)addFree(u);else if(tight[u]==1)oneT.push_back(u);
        }
        if(tight[v]==0)addFree(v);
        if(logging)log_.push_back({v,0});
    }
    void push(int v){if(inS[v]&&!inStack[v]){inStack[v]=1;stack_.push_back(v);}}
    void fillFree(){while(!fr.empty()){int v=fr[rng()%fr.size()];insert(v);push(v);}}
    void flushOneTight(){
        for(int u:oneT){
            if(inS[u]||tight[u]!=1)continue;
            const vector<int>& L=neighbors(u);
            for(int w:L)if(inS[w]){push(w);break;}
        }
        oneT.clear();
    }
    bool trySwap(int x) {
        const vector<int>& L0=neighbors(x);vector<int> L;
        for(int u:L0)if(!inS[u]&&tight[u]==1)L.push_back(u);
        if(L.size()<2)return false;
        for(size_t a=0;a+1<L.size();a++)for(size_t b=a+1;b<L.size();b++){
            int u=L[a],v=L[b];
            if(!compatible(u,v))continue;
            remove(x);insert(u);insert(v);push(u);push(v);return true;
        }
        return false;
    }
    void localSearch(){
        for(;;){
            fillFree();flushOneTight();
            if(stack_.empty())return;
            int x=stack_.back();stack_.pop_back();inStack[x]=0;
            if(inS[x])trySwap(x);
        }
    }
    void forceInsert(int v){
        const vector<int>& L=neighbors(v);
        for(int u:L)if(inS[u])remove(u);
        insert(v);push(v);
    }
    int pickOld(){
        int best=-1;
        for(int k=0,tries=0;k<4&&tries<64;tries++){
            int v=rng()%rep.size();if(inS[v])continue;k++;
            if(best<0||age[v]<age[best])best=v;
        }
        return best;
    }
    void undo(){
        logging=false;
        for(size_t i=log_.size();i-- >0;){
            if(log_[i].second)remove(log_[i].first);else insert(log_[i].first);
        }
        log_.clear();oneT.clear();for(int v:stack_)inStack[v]=0;stack_.clear();logging=true;
    }
    vector<int> run(const vector<int>& start,long long iters){
        for(int v:start)if(!inS[v])insert(v);
        for(int v:start)push(v);
        localSearch();logging=true;log_.clear();size_t best=sol.size();
        for(long long it=0;it<iters&&(int)sol.size()<(int)rep.size();it++){
            int k=(rng()%16==0)?2+(int)(rng()%3):1;
            for(int j=0;j<k;j++){int v=pickOld();if(v>=0)forceInsert(v);}
            localSearch();
            if(sol.size()>=best){best=sol.size();log_.clear();continue;}
            size_t gap=best-sol.size();
            if(gap>=GAPLIM||(rng()&1)||log_.size()>200000)undo();
        }
        if(sol.size()<best)undo();
        logging=false;vector<int> out=sol;sort(out.begin(),out.end());return out;
    }
};


static vector<u64> expand_code(const vector<int>& sol) {
    vector<u64> code;
    for(int v:sol)for(int t=0;t<Gs;t++)code.push_back(ow[(size_t)v*Gs+t]);
    sort(code.begin(),code.end());return code;
}

int main(int argc,char**argv){
    init_binom();C=make_cell(25,6,11);
    if(argc<5){fprintf(stderr,"usage: groupils permfile startcode outprefix --seed S --iters I [--threads T] [--chunk C]\n");return 2;}
    const char* groupfile=argv[1];const char* startfile=argv[2];string pre=argv[3];
    u64 seed=1;long long iters=100000,chunk=1000;int threads=1;
    for(int i=4;i+1<argc;i+=2){
        string a=argv[i];
        if(a=="--seed")seed=strtoull(argv[i+1],0,10);
        else if(a=="--iters")iters=atoll(argv[i+1]);
        else if(a=="--threads")threads=atoi(argv[i+1]);
        else if(a=="--gap")GAPLIM=atoi(argv[i+1]);
        else if(a=="--chunk")chunk=atoll(argv[i+1]);
        else {fprintf(stderr,"bad option %s\n",a.c_str());return 2;}
    }
    if((argc-4)%2){fprintf(stderr,"bad trailing options\n");return 2;}
    read_group(groupfile);enumerate_orbits();
    printf("group %s order %d full self-compatible vertices %zu orbitwords %zu\n",groupfile,Gs,rep.size(),ow.size());fflush(stdout);
    vector<u64> startwords;string err;
    if(!read_code(startfile,C,startwords,err)||!check_code(C,startwords,err)){printf("INVALID start %s\n",err.c_str());return 3;}
    sort(startwords.begin(),startwords.end());
    vector<int> inc;{vector<char> seen(rep.size(),0);for(u64 x:startwords){int o=orbitOf[rank_word(x)];if(o<0||seen[o])continue;seen[o]=1;bool all=true;for(int t=0;t<Gs;t++)if(!binary_search(startwords.begin(),startwords.end(),ow[(size_t)o*Gs+t])){all=false;break;}if(all)inc.push_back(o);}sort(inc.begin(),inc.end());}
    printf("start %zu words, full orbits inside %zu (%zu words)\n",startwords.size(),inc.size(),inc.size()*(size_t)Gs);fflush(stdout);
    mutex mu;vector<vector<int>> tb(threads);vector<thread> th;
    string hdr=string("groupils <group> <start> <out>");
    for(int i=4;i<argc;i++)hdr+=string(" ")+argv[i];
    for(int t=0;t<threads;t++)th.emplace_back([&,t]{
        mt19937_64 rng(seed*1000003ULL+t);ImpILS s(rng);vector<int> cur=inc;
        size_t mybest=0;bool first=true;string tf=pre+".t"+to_string(t)+".txt";
        for(long long c=0;c*chunk<iters;c++){
            cur=s.run(cur,chunk);
            if(first||cur.size()>mybest){
                first=false;mybest=cur.size();tb[t]=cur;vector<u64> code=expand_code(cur);string er;
                if(!check_code(C,code,er)){lock_guard<mutex> lk(mu);printf("BUG invalid %s\n",er.c_str());exit(5);}
                write_code(tf.c_str(),C,code,hdr+" | thread "+to_string(t)+" chunk "+to_string(c)+" orbits "+to_string(cur.size())+" M="+to_string(code.size()));
                lock_guard<mutex> lk(mu);printf("IMPROVE thread %d chunk %lld orbits %zu words %zu\n",t,c,cur.size(),code.size());fflush(stdout);
            }
            lock_guard<mutex> lk(mu);printf("thread %d chunk %lld size %zu best %zu\n",t,c,cur.size(),mybest);fflush(stdout);
        }
    });
    for(auto&x:th)x.join();
    int bt=0;for(int t=0;t<threads;t++)if(tb[t].size()>tb[bt].size())bt=t;
    vector<u64> code=expand_code(tb[bt]);string er;
    if(!check_code(C,code,er)){printf("BUG best invalid %s\n",er.c_str());return 5;}
    write_code((pre+".best.txt").c_str(),C,code,hdr+" | best thread "+to_string(bt)+" orbits "+to_string(tb[bt].size())+" M="+to_string(code.size()));
    printf("RESULT best thread %d orbits %zu words %zu\n",bt,tb[bt].size(),code.size());
}
