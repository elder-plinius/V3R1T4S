// Extend a fixed binary code by packing compatible planes or their duals.
#include <bits/stdc++.h>
using namespace std;
using Rows=vector<int>;
using Key=uint64_t;
int n;
Rows canon(Rows a) {
    int i=0;
    for(int p=1;p<(1<<n);p*=2){
        int j=i;
        while(j<int(a.size()) && !(a[j]&p)) j++;
        if(j==int(a.size())) continue;
        swap(a[i],a[j]);
        for(j=0;j<int(a.size());j++) if(i!=j && (a[j]&p)) a[j]^=a[i];
        i++;
    }
    assert(i==int(a.size()));
    return a;
}
Rows perp(const Rows& a) {
    int piv=0;
    for(int x:a) piv|=x&-x;
    Rows b;
    for(int p=1;p<(1<<n);p*=2) if(!(p&piv)) {
        int z=p;
        for(int x:a) if(x&p) z|=x&-x;
        b.push_back(z);
    }
    return canon(b);
}
Key key(const Rows& a) {
    Key k=0;
    for(int x:a) k=(k<<n)+x;
    return k;
}
void emit(ostream& f,const Rows& a) {
    for(size_t i=0;i<a.size();i++) {
        if(i) f<<' ';
        for(int j=0;j<n;j++) f<<((a[i]>>j)&1);
    }
    f<<'\n';
}
vector<Rows> readwords(string name) {
    ifstream f(name);
    assert(f);
    vector<Rows> w;
    string s;
    while(getline(f,s)) {
        Rows a;
        istringstream st(s);
        while(st>>s) {
            assert(int(s.size())==n);
            reverse(s.begin(),s.end());
            a.push_back(stoi(s,nullptr,2));
        }
        assert(a==canon(a));
        w.push_back(a);
    }
    return w;
}
// Coefficient matrices of all k-subspaces, each generated exactly once.
vector<Rows> lattice[11][7];
const vector<Rows>& spaces(int m,int k) {
    auto& out=lattice[m][k];
    if(out.empty()) for(int mask=0;mask<(1<<m);mask++) if(__builtin_popcount(mask)==k) {
        Rows a;
        vector<pair<int,int>> freepos;
        for(int j=1;j<(1<<m);j*=2) {
            if(mask&j) a.push_back(j);
            else for(int i=0;i<int(a.size());i++) freepos.emplace_back(i,j);
        }
        for(int v=0;v<(1<<freepos.size());v++) {
            Rows b=a;
            for(int x=v;x;x&=x-1) {
                auto [i,j]=freepos[__builtin_ctz(x)];
                b[i]|=j;
            }
            out.push_back(b);
        }
    }
    return out;
}
// RREF in coefficients stays in RREF when multiplied by an RREF basis.
template<class F> void within(const Rows& a,int k,F visit) {
    int span[1024]={};
    for(int x=1;x<(1<<a.size());x++) span[x]=span[x&(x-1)]^a[__builtin_ctz(x)];
    for(auto& b:spaces(a.size(),k)) {
        Key r=0;
        for(int x:b) r=(r<<n)+span[x];
        visit(r);
    }
}

using Graph=vector<vector<int>>;
struct Search {
    const Graph& g;
    mt19937 rng;
    vector<int> count,chosen,pos,eligible,epos,best;
    vector<int> lone, lpos;
    int uniform(int k) { return rng()%k; }
    static void erase(vector<int>& a,vector<int>& idx,int x) {
        int i=idx[x];
        if(i<0) return;
        idx[a.back()]=i;
        a[i]=a.back(); a.pop_back(); idx[x]=-1;
    }
    static void add(vector<int>& a,vector<int>& idx,int x) {
        assert(idx[x]<0);
        idx[x]=a.size(); a.push_back(x);
    }
    void change(int x,int d) {
        int was=count[x]; count[x]+=d;
        if(was==0) erase(eligible,epos,x);
        if(was==1) erase(lone,lpos,x);
        if(count[x]==0) add(eligible,epos,x);
        if(count[x]==1) add(lone,lpos,x);
    }
    void take(int x) {
        assert(count[x]==0);
        add(chosen,pos,x);
        change(x,2);
        for(int y:g[x]) change(y,1);
    }
    void drop(int x) {
        assert(pos[x]>=0);
        erase(chosen,pos,x);
        change(x,-2);
        for(int y:g[x]) change(y,-1);
    }
    // Fill free vertices. Walk across equal-size solutions by exchanging
    // one vertex for a vertex with exactly one blocker. Refill on each move.
    void fill() {
        while(!eligible.empty()) take(eligible[uniform(eligible.size())]);
        if(chosen.size()>best.size()) best=chosen;
    }
    Search(const Graph& graph,int seed):g(graph),rng(seed),count(g.size()),pos(g.size(),-1),
               epos(g.size(),-1),lpos(g.size(),-1) {
        for(int i=0;i<int(g.size());i++) add(eligible,epos,i);
    }
    vector<int> run(int steps) {
        fill();
        for(int step=0;step<steps;step++) {
            if(lone.empty() || step%5000==4999) {
                while(!chosen.empty()) drop(chosen.back());
                for(int x:best) take(x);
                int r=min(int(chosen.size()),2+uniform(15));
                while(r--) drop(chosen[uniform(chosen.size())]);
            } else {
                int x=lone[uniform(lone.size())];
                for(int y:g[x]) if(pos[y]>=0) {drop(y);break;}
                take(x);
            }
            fill();
        }
        sort(best.begin(),best.end());
        return best;
    }
};
vector<int> solve(const Graph& g,int trials,int steps) {
    size_t total=0;
    for(auto& a:g) total+=a.size();
    cerr<<"vertices "<<g.size()<<" edges "<<total/2<<" trials "<<trials<<" moves "<<steps<<endl;
    // Zero trials replays the recorded winning starts, in order.
    if(!trials) {
        static int next=0;
        const int seeds[]={29,26,12,5,9,24,15,33,11,50,47,16,9,12,45};
        assert(g.size()==44160 || next<15);
        int chosen=g.size()==44160 ? 1650 : seeds[next++];
        cerr<<"replaying seed "<<chosen<<endl;
        return Search(g,chosen).run(steps);
    }
    vector<vector<int>> opt(trials);
    #pragma omp parallel for schedule(dynamic)
    for(int i=0;i<trials;i++) opt[i]=Search(g,i+1).run(steps);
    int b=0;
    for(int i=0;i<trials;i++) if(opt[i].size()>opt[b].size()) b=i;
    cerr<<"best seed "<<b+1<<" independent "<<opt[b].size()<<endl;
    return opt[b];
}
void edge(Graph& g,int x,int y) {
    assert(x!=y);
    g[x].push_back(y); g[y].push_back(x);
}
void extend(const vector<Rows>& base,int d,const string& out,int trials,int steps) {
    vector<Rows> extras;
    unordered_map<Key,int> lower;
    Graph g;
    for(int side=0;side<2;side++) {
        if(d==4 && !side) continue; // 3 versus 4 needs more than noncontainment
        unordered_set<Key> bad;
        for(auto& a:base) {
            Rows u=side?perp(a):a;
            if(u.size()>=3 && u.size()<=5) within(u,3,[&](Key r){bad.insert(r);});
        }
        unordered_map<Key,vector<int>> bins;
        int start=extras.size();
        for(auto& t:spaces(n,3)) if(!bad.count(key(t))) {
            int id=extras.size();
            extras.push_back(side?perp(t):t);
            g.emplace_back();
            within(t,2,[&](Key r){
                auto& bin=bins[r];
                for(int prev:bin) edge(g,prev,id);
                bin.push_back(id);
            });
            if(!side) lower[key(t)]=id;
            else if(!lower.empty() && n-6<d) {
                within(extras.back(),3,[&](Key r){
                    auto p=lower.find(r);
                    if(p!=lower.end()) edge(g,id,p->second);
                });
            }
        }
        cerr<<"layer "<<(side?n-3:3)<<" available "<<extras.size()-start<<" excluded "<<bad.size()<<endl;
    }
    auto selected=solve(g,trials,steps);
    ofstream f(out);
    if(d==4) emit(f,{});  // zero-space
    for(auto& a:base) emit(f,a);
    for(int i:selected) emit(f,extras[i]);
    if(d==3) {
        emit(f,{});
        Rows full;
        for(int i=0;i<n;i++) full.push_back(1<<i);
        emit(f,full);
    } else {
        int h=1;
        for(;h<(1<<n);h++) {
            bool blocked=false;
            for(int i:selected) {
                bool inside=true;
                for(int x:extras[i]) if(__builtin_parity(x&h)) inside=false;
                if(inside) {blocked=true;break;}
            }
            if(!blocked) break;
        }
        assert(h<(1<<n));
        cerr<<"added hyperplane normal "<<h<<endl;
        emit(f,perp({h}));
    }
    assert(f);
}
