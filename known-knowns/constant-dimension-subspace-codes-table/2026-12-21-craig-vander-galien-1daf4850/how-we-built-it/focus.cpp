// Fixed-target search, varying which short orbits are prescribed.
// Build with the unmodified geometry.hpp and fixed.hpp of round one.
#include <cassert>
#include "fixed.hpp"
int main(int argc,char **argv) {
    assert(argc==6);
    int action=atoi(argv[1]),mask=atoi(argv[2]),seed=atoi(argv[3]),budget=atoi(argv[4]);
    string stem=argv[5]; Geometry g;
    vector<Perm> gen;
    if(action==63 || action==630)gen={blocks({{6,1},{2,action==63}})};
    else if(action==75 || action==750)gen={blocks({{4,1},{4,action==75}}),blocks({{4,0},{4,3}})};
    else if(action==85)gen={semilinear(3,0)};
    else abort();
    int length=action>255?action/10:action;
    Packing p(g,gen),a=p;
    a.orbit.clear();a.row.clear();for(auto& r:a.incident)r.clear();
    Code frozen;
    set<int> occupied;
    int b=0;
    for(int j=0;j<(int)p.orbit.size();j++)if((int)p.orbit[j].size()<length){
        if(mask&(1<<b)){
            for(int l:p.row[j])assert(occupied.insert(l).second);
            frozen.insert(frozen.end(),p.orbit[j].begin(),p.orbit[j].end());
        }
        ++b;
    }
    assert(mask<(1<<b));
    for(int j=0;j<(int)p.orbit.size();j++)if((int)p.orbit[j].size()==length){
        bool good=true;
        for(int l:p.row[j])if(occupied.count(l))good=false;
        if(!good)continue;
        for(int l:p.row[j])a.incident[l].push_back(a.orbit.size());
        a.row.push_back(p.row[j]);a.orbit.push_back(p.orbit[j]);
    }
    int k=(1333-int(frozen.size())+length-1)/length;
    if(length==63)run<22>(g,a,k,seed,budget,stem);
    else run<17>(g,a,k,seed,budget,stem);
    Code C=g.read(stem+".rows");
    C.insert(C.end(),frozen.begin(),frozen.end());
    vector<bool> covered(10795);
    for(int i:C)for(int l:g.lines[i]){assert(!covered[l]);covered[l]=true;}
    g.save(C,stem+".full");
    if(C.size()>=1333)cout<<"HIT "<<stem<<" "<<C.size()<<endl;
}
