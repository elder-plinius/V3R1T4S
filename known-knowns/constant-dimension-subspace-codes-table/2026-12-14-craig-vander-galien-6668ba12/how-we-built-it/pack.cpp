#include "search.hpp"

#ifdef NDEBUG
#error Assertions required
#endif
int main(int argc,char** argv){
    assert(argc==6);
    n=8;
    int trials=stoi(argv[3]),steps=stoi(argv[4]),layers=stoi(argv[5]);
    auto base=readwords(argv[1]); assert(base.size()==5005);
    if(!layers){extend(base,3,argv[2],trials,steps); return 0;}
    unordered_set<Key> used;
    for(auto &u:base)within(u,3,[&](Key v){assert(used.insert(v).second);});
    ofstream f(argv[2]); assert(f);
    for(int t=0;t<layers;++t){
        Graph g;
        unordered_map<Key,vector<int>> bins;
        vector<Rows> pool;
        for(auto &u:spaces(n,3))if(!used.count(key(u))){
            int i=pool.size(); pool.push_back(u); g.emplace_back();
            within(u,2,[&](Key v){
                for(int j:bins[v])edge(g,i,j);
                bins[v].push_back(i);
            });
        }
        if(g.empty())break;
        auto opt=solve(g,trials,steps);
        for(int j:opt){
            assert(used.insert(key(pool[j])).second);
            f<<t<<" "; emit(f,pool[j]);
        }
        f.flush();assert(f);
        cerr<<"layer "<<t<<" count "<<opt.size()<<" used "<<used.size()<<endl;
    }
}
