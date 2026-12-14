#include "search.hpp"

int main(int argc,char**argv){
    assert(argc==5); n=8;
    ifstream src(argv[1]); ofstream f(argv[2]);
    assert(src && f);
    unordered_set<Key> forbid[16];
    int t;string a,b,c;
    while(src>>t>>a>>b>>c){
        Rows A;
        for(string s:{a,b,c}){reverse(s.begin(),s.end());A.push_back(stoi(s,nullptr,2));}
        within(A,2,[&](Key v){assert(forbid[t].insert(v).second);});
    }
    for(int m:{4,11}){
        unordered_set<Key> used[32];
        vector<Rows> groups;
        if(m<=5)groups=spaces(m,2);
        else for(int i=0;i<m;++i)for(int j=i+1;j<m;++j)groups.push_back({1<<i,1<<j});
        for(Rows B:groups){
            Rows masks={B[0],B[1],B[0]^B[1]};
            Rows planes,slots;
            for(int x:masks){
                int p=m==4?x-1:__builtin_ctz(x);
                planes.push_back(p);slots.push_back(m<=5?x:p);
            }
            vector<Rows> pool;
            vector<int> bins[256];Graph g;
            for(auto &l:spaces(8,2)){
                Key q=key(l);
                if(any_of(planes.begin(),planes.end(),[&](int t){return forbid[t].count(q);}))continue;
                if(any_of(slots.begin(),slots.end(),[&](int t){return used[t].count(q);}))continue;
                int i=pool.size();pool.push_back(l);g.emplace_back();
                for(int x:{l[0],l[1],l[0]^l[1]}){
                    for(int other:bins[x])edge(g,other,i);
                    bins[x].push_back(i);
                }
            }
            vector<vector<int>> tries(stoi(argv[3]));
            #pragma omp parallel for schedule(dynamic)
            for(int s=0;s<int(tries.size());++s)tries[s]=Search(g,s+1).run(stoi(argv[4]));
            vector<int>best;
            for(auto &r:tries)if(r.size()>best.size())best=r;
            for(int i:best){
                for(int t:slots)used[t].insert(key(pool[i]));
                f<<m<<' '<<B[0]<<' '<<B[1]<<' '<<pool[i][0]<<' '<<pool[i][1]<<'\n';
            }
            f.flush();assert(f);
            cout<<m<<" "<<B[0]<<" "<<B[1]<<" "<<pool.size()<<" "<<best.size()<<endl;
        }
    }
}
