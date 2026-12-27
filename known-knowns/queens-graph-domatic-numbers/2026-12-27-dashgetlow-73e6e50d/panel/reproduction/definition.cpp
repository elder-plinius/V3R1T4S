// From CLAIM.md. Enumerate every independent dominating class visiting rows
// in increasing order, by iterating subsets of rows implicitly in the DFS.
#include <array>
#include <vector>
#include <iostream>
#include <fstream>
#include <cassert>
#include <algorithm>
#include <cstdlib>
#include <string>
using namespace std;
using Set = vector<int>;
constexpr int n=12, m=n*n;
bool attack(int x,int y){
    int r=abs(x/n-y/n), c=abs(x%n-y%n);
    return x!=y && (!r || !c || r==c);
}
bool good(const Set& a){
    for(int x:a) for(int y:a) if(attack(x,y))return false;
    for(int z=0;z<m;z++){
        bool seen=false;
        for(int x:a)if(z==x || attack(z,x)){seen=true;break;}
        if(!seen)return false;
    }
    return true;
}
void partition(const vector<Set>& sets,int k){
    assert((int)sets.size()==k);
    array<int,m> seen{};
    for(auto& s:sets){
        for(int x:s) assert(0<=x && x<m && ++seen[x]==1);
        assert(good(s));
    }
    for(int q:seen)assert(q==1);
}
using Bits=unsigned __int128;
Bits cover[m][2];
constexpr Bits leftfull=~Bits(0),rightfull=(Bits(1)<<(m-128))-1;
array<long long,n+1> cnt{};
Set selected;
void visitRows(int start, Bits l,Bits r,int limit){
    if(l==leftfull && r==rightfull){
        ++cnt[selected.size()];
        assert(good(selected));
        for(int x:selected)cout<<x<<" ";
        cout<<"\n";
        return;
    }
    if((int)selected.size()==limit)return;
    for(int row=start;row<n;row++){
        for(int x=row*n;x<(row+1)*n;x++){
            if(((x<128 ? l:r)>>(x%128))&1)continue;
            selected.push_back(x);
            visitRows(row+1,l|cover[x][0],r|cover[x][1],limit);
            selected.pop_back();
        }
    }
}
int main(int argc,char**argv){
    if(argc>=3){
        int k=atoi(argv[1]);vector<Set> sets(k);ifstream f(argv[2]);int c;
        for(int i=0;i<m;i++){assert(f>>c);assert(0<=c&&c<k);sets[c].push_back(i);}
        string more;assert(!(f>>more));partition(sets,k);
        cout<<"valid "<<k<<"\n";return 0;
    }
    for(int i=0;i<m;i++)for(int j=0;j<m;j++)
        if(i==j||attack(i,j))cover[i][j/128]|=Bits(1)<<(j%128);
    visitRows(0,0,0,argc==2?atoi(argv[1]):8);
    for(int i=0;i<=n;i++)cerr<<i<<" "<<cnt[i]<<"\n";
}
