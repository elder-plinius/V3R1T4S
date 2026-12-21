#pragma once
#include <bits/stdc++.h>
using namespace std;
using Basis = array<int,3>;
using Lines = array<int,7>;
using Perm = array<int,256>;
using Code = vector<int>;

// Least pivot values in the three successive binary cosets.
Basis basis(int a,int b,int c) {
    int v[]={a,b,c,a^b,a^c,b^c,a^b^c};
    sort(v,v+7);
    return {v[0],v[1],v[2]==(v[0]^v[1]) ? v[3] : v[2]};
}
int enc(Basis v) { return (v[0]<<16)|(v[1]<<8)|v[2]; }
struct Geometry {
    vector<Basis> planes;
    vector<Lines> lines;
    unordered_map<int,int> ids;
    vector<Basis> triples;
    int lid[256][256]{};
    Geometry() {
        for(int a=1;a<256;++a) for(int b=a+1;b<256;++b) if(b<(a^b)) {
            Basis triple={a,b,a^b};
            for(int x:triple) for(int y:triple) if(x!=y) lid[x][y]=triples.size();
            triples.push_back(triple);
        }
        for(auto [a,b,d]:triples) for(int c=b+1;c<256;++c) {
            if(c>=(a^c)||c>=(b^c)||c>=(d^c)) continue;
            ids.emplace(enc({a,b,c}),planes.size());
            planes.push_back({a,b,c});
            lines.push_back({lid[a][b],lid[a][c],lid[b][c],lid[d][c],
                             lid[a][b^c],lid[b][a^c],lid[d][a^c]});
        }
        assert(planes.size()==97155 && triples.size()==10795 && ids.size()==planes.size());
    }
    int image(int i,const Perm& g) const {
        auto [a,b,c]=planes[i];
        return ids.at(enc(basis(g[a],g[b],g[c])));
    }
    Code read(string file) const {
        ifstream f(file); Code C; int a,b,c;
        while(f>>a>>b>>c) C.push_back(ids.at(enc(basis(a,b,c))));
        assert(f.eof() && !C.empty());
        return C;
    }
    void save(const Code& C,string file) const {
        ofstream out(file+".part");
        for(int i:C) { auto [a,b,c]=planes.at(i); out<<a<<" "<<b<<" "<<c<<"\n"; }
        out.close(); if(!out || rename((file+".part").c_str(),file.c_str())) abort();
    }
};

// Polynomial basis, x^8 + x^4 + x^3 + x^2 + 1. x has order 255.
Perm semilinear(int mul,int frob) {
    int p[255], a=1; Perm perm{};
    for(int i=0;i<255;i++) {
        p[i]=a; a<<=1; if(a&256) a^=0x11d;
        assert((a==1)==(i==254));
    }
    for(int i=0;i<255;i++) perm[p[i]]=p[((i<<frob)+mul)%255];
    return perm;
}
struct Packing {
    vector<Code> orbit;
    vector<vector<int>> row;
    vector<vector<int>> incident;
    Packing(const Geometry &g,const vector<Perm>& gens) {
        vector<int> seen(g.planes.size()),marks(g.triples.size(),-1),label(g.triples.size(),-1);
        for(int i=0;i<(int)label.size();i++) if(label[i]<0) {
            vector<int> q={i}; int id=incident.size();
            incident.emplace_back(); label[i]=id;
            for(size_t j=0;j<q.size();j++) for(auto &p:gens) {
                auto [a,b,c]=g.triples[q[j]]; int r=g.lid[p[a]][p[b]];
                if(label[r]<0) {label[r]=id; q.push_back(r);}
            }
        }
        for(int i=0;i<(int)seen.size();i++) if(!seen[i]) {
            Code q={i}; seen[i]=1; bool good=true;
            vector<int> R;
            for(size_t j=0;j<q.size();j++) {
                for(int l:g.lines[q[j]]) {
                    if(marks[l]==i) good=false;
                    marks[l]=i; R.push_back(label[l]);
                }
                for(auto &p:gens) {
                    int r=g.image(q[j],p);
                    if(!seen[r]) {seen[r]=1; q.push_back(r);}
                }
            }
            if(!good) continue;
            sort(R.begin(),R.end()); R.erase(unique(R.begin(),R.end()),R.end());
            for(int l:R) incident[l].push_back(orbit.size());
            row.push_back(move(R)); orbit.push_back(move(q));
        }
    }
    Code expand(const Code& I) const {
        Code ans;
        for(int i:I) ans.insert(ans.end(),orbit[i].begin(),orbit[i].end());
        return ans;
    }
};

// Direct sums of irreducible scalar actions. Each step is an exponent
// of x in a primitive polynomial basis for the indicated summand.
Perm blocks(initializer_list<pair<int,int>> fields){
    Perm p{};
    int poly[]={0,3,7,11,19,37,67,131,285};
    int offset=0;
    for(auto [dim,step]:fields) {
        int b=1<<dim;
        for(int i=0;i<256;i++){
            int v=(i>>offset)&(b-1);
            for(int j=0;j<step;j++){v<<=1;if(v&b)v^=poly[dim];}
            p[i]|=v<<offset;
        }
        offset+=dim;
    }
    assert(offset==8);return p;
}
