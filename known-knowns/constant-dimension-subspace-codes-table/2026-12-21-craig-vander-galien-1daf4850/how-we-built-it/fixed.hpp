#include "geometry.hpp"
// Fixed number of distinct orbits. A conflict is a pair of incompatible orbits.
// Bit-sliced parallel computation of vertices with 0, 1, or 2 conflicts.
// A step ejects a conflict endpoint then inserts a minimum-conflict non-tabu vertex.
using U=uint64_t;
template<int N> struct Bits {
    U b[N];
    void set(int x){b[x/64]|=U(1)<<(x%64);}
    void clear(int x){b[x/64]&=~(U(1)<<(x%64));}
    bool test(int x)const{return b[x/64]>>(x%64)&1;}
    int pick(mt19937& rng) const {
        int n=0; for(U x:b)n+=__builtin_popcountll(x);
        if(!n)return -1;
        int i=rng()%n;
        for(int j=0;j<N;++j) {
            int k=__builtin_popcountll(b[j]);
            if(i<k) {
                U x=b[j]; while(i-->0)x&=x-1;
                return 64*j+__builtin_ctzll(x);
            }
            i-=k;
        }
        abort();
    }
};
template<int N> void run(const Geometry& g,const Packing& p,int k,int seed,int budget,string stem,bool quiet=false) {
    using B=Bits<N>;
    int n=p.orbit.size();
    assert(n<=64*N);
    vector<B> adj(n);
    for(auto &row:p.incident)for(int v:row)for(int w:row) if(v!=w) adj[v].set(w);
    mt19937 rng(seed);
    vector<int> chosen, deg(n),ban(n);
    B allowed{};
    deque<pair<int,int>> release;
    long long near=0; int best=INT_MAX; int collisions=0;
    auto add=[&](int v){
        allowed.clear(v); deg[v]=0;
        for(int w:chosen) if(adj[v].test(w)){++deg[w];++deg[v];++collisions;}
        chosen.push_back(v);
    };
    auto remove=[&](int i,int until){
        int v=chosen[i]; chosen[i]=chosen.back(); chosen.pop_back();
        ban[v]=until; release.emplace_back(until,v);
        for(int w:chosen) if(adj[v].test(w)){--deg[w];--collisions;}
    };
    int it=0;
    for(;it<budget;++it) {
        if(it%50000==0){
            release.clear();chosen.clear();collisions=0;
            for(int j=0;j<n;j++) allowed.set(j);
        }
        while(!release.empty() && release.front().first<=it) {
            auto [t,v]=release.front(); release.pop_front();
            if(ban[v]==t)allowed.set(v);
        }
        if((int)chosen.size()==k) {
            if(collisions<best){
                best=collisions;
                Code selected;
                for(int v:chosen) {
                    bool ok=true;for(int w:selected)if(adj[v].test(w))ok=false;
                    if(ok)selected.push_back(v);
                }
                g.save(p.expand(selected),stem+".rows");
                if(!best)break;
            }
            near+=collisions==1;
            int worst=-1,idx=-1,ties=0;
            for(int j=0;j<k;j++){
                int d=deg[chosen[j]];
                if(d>worst){worst=d; idx=j; ties=1;}
                else if(d==worst && rng()%(++ties)==0)idx=j;
            }
            if(rng()%10==0)idx=rng()%k;
            remove(idx,it+4+seed%15);
        }
        B z=allowed,o{},two{};
        for(int w:chosen) {
            const auto& x=adj[w];
            for(int j=0;j<N;j++){
                two.b[j]=(two.b[j]&~x.b[j])|(o.b[j]&x.b[j]);
                o.b[j]=(o.b[j]&~x.b[j])|(z.b[j]&x.b[j]);
                z.b[j]&=~x.b[j];
            }
        }
        int v=z.pick(rng);
        if(v<0)v=o.pick(rng);
        if(v<0)v=two.pick(rng);
        if(v<0)v=allowed.pick(rng);
        add(v);
    }
    if(!quiet)cout<<n<<" "<<k<<" "<<seed<<" "<<budget<<" "<<it<<" "<<near<<" "<<best<<" "<<stem<<endl;
}
