// Independent closed-neighborhood census. No catalogue, marked points or search symmetry as input.
// Compile with assertions enabled. Produce one sorted placement per line, row-major.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <set>
#include <vector>
using namespace std;
using Word=uint64_t;
struct Mask {
    Word a[3]{};
    void set(int j){a[j/64]|=Word(1)<<(j%64);}
    void clear(int j){a[j/64]&=~(Word(1)<<(j%64));}
    bool any()const{return a[0]||a[1]||a[2];}
    int first()const{int i=a[0]?0:a[1]?1:2;return 64*i+__builtin_ctzll(a[i]);}
    Mask operator&(Mask b)const{return {{a[0]&b.a[0],a[1]&b.a[1],a[2]&b.a[2]}};}
    Mask operator|(Mask b)const{return {{a[0]|b.a[0],a[1]|b.a[1],a[2]|b.a[2]}};}
    Mask operator~()const{return {{~a[0],~a[1],~a[2]}};}
};
Mask cover[169],full;
int limit;
array<int,7> stackQ;
set<vector<int>> results;
long long leaves=0;
void record(int d){
    vector<int> t(stackQ.begin(),stackQ.begin()+d);
    sort(t.begin(),t.end());
    assert(adjacent_find(t.begin(),t.end())==t.end());
    results.insert(t);
}
void solve(int d,Mask left,Mask legal){
    if(!left.any()){record(d);return;}
    if(d==limit)return;
    if(d==limit-1){
        Mask common=legal;
        while(left.any()&&common.any()){
            int v=left.first();left.clear(v);common=common&cover[v];
        }
        while(common.any()){
            int q=common.first();common.clear(q);stackQ[d]=q;record(d+1);
        }
        return;
    }
    Mask candidates=cover[left.first()];
    if(limit-d==2){
        ++leaves;
        // To complete with two queens, one has to cover two of any three holes.
        Mask tail=left;tail.clear(tail.first());
        if(tail.any()){
            Mask b=cover[tail.first()];tail.clear(tail.first());
            if(tail.any()){
                Mask c=cover[tail.first()];
                candidates=(candidates&b)|(candidates&c)|(b&c);
            }
        }
    }
    candidates=candidates&legal;
    while(candidates.any()){
        int q=candidates.first(); candidates.clear(q);
        // Branch by the first element of this candidate mask used in the completion.
        legal.clear(q);stackQ[d]=q;solve(d+1,left&~cover[q],legal);
    }
}
int main(int argc,char** argv){
    assert(argc==3);int n=atoi(argv[1]);limit=atoi(argv[2]);
    assert(n>=1 && n<=13 && limit>=1 && limit<=7);
    // Number holes by anti-diagonal order, alternating the two ends of the board.
    vector<int> order;
    for(int s=0;s<=2*n-2;s++)for(int i=0;i<n;i++)if(s-i>=0&&s-i<n)order.push_back(i*n+s-i);
    for(int i=0;i<n*n;i++){
        full.set(i);
        int p=order[i%2? n*n-1-i/2:i/2];
        for(int q=0;q<n*n;q++){
            int r=p/n,c=p%n,u=q/n,v=q%n;
            if(r==u || c==v || r+c==u+v || r-c==u-v)cover[i].set(q);
        }
    }
    // For recursion, cover[q] must mark holes too. Use the same order on both axes.
    vector<int> idx;
    for(int i=0;i<n*n;i++)idx.push_back(order[i%2? n*n-1-i/2:i/2]);
    for(int i=0;i<n*n;i++){
        Mask m;
        for(int j=0;j<n*n;j++)if(cover[i].a[idx[j]/64]>>(idx[j]%64)&1)m.set(j);
        cover[i]=m;
    }
    for(int i=0;i<n*n;i++)for(int j=0;j<n*n;j++)
        assert(((cover[i].a[j/64]>>(j%64))&1)==((cover[j].a[i/64]>>(i%64))&1));
    solve(0,full,full);
    cerr<<"n="<<n<<" cap="<<limit<<" distinct="<<results.size()<<" two-left nodes="<<leaves<<"\n";
    for(auto t:results){
        for(auto& p:t)p=idx[p];
        sort(t.begin(),t.end());
        for(int p:t)cout<<p<<" ";
        cout<<"\n";
    }
}
