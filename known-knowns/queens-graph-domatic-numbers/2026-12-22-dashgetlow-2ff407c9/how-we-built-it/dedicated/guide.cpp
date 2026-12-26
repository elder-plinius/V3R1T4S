// CaDiCaL 2.1.3 public API. Only cb_decide chooses branch order.
// The input is parsed once by CaDiCaL. It alone supplies all clauses,
// propagations, learned clauses, the solve result, and the DRAT trace.
#include "cadical.hpp"
#include <algorithm>
#include <array>
#include <bitset>
#include <cstdio>
#include <cstdlib>
#include <csignal>
#include <ctime>
#include <fstream>
#include <string>
#include <vector>
using namespace std;
using Mask=bitset<144>;
static volatile sig_atomic_t stopnow=0;
static void stop(int){stopnow=1;}
struct End:CaDiCaL::Terminator {bool terminate() override{return stopnow!=0;}};
struct Order:CaDiCaL::ExternalPropagator {
    string mode;
    vector<int> observed,level,trail,sugg,order,rep;
    vector<signed char> val;
    array<Mask,144> sees;
    long long decisions=0, fallback=0;
    size_t next=0;
    int flag=0;
    Order(string m,int n,const char* hint):mode(m), val(n+1,0){
        for(int i=0;i<144;i++){
            order.push_back(i);
            for(int j=0;j<144;j++){
                int r=abs(i/12-j/12),c=abs(i%12-j%12);
                if(i!=j&&(!r||!c||r==c))sees[i].set(j);
            }
        }
        stable_sort(order.begin(),order.end(),[&](int a,int b){return sees[a].count()<sees[b].count();});
        if(m=="A"){
            if(n!=36105)abort();
            flag=2881;
            for(int i=flag;i<=flag+720;i++)observed.push_back(i);
            for(int x=0;x<144;x++){
                int r=(x%12)*12+11-x/12;
                if(x==min({x,143-x,r,143-r}))rep.push_back(x);
            }
        }else if(m=="B"){
            if(n!=35357)abort();
            flag=1;
            for(int i=1;i<=145;i++)observed.push_back(i);
            for(int r=0;r<6;r++){
                for(int c=r+1;c<6;c++)rep.push_back(12*r+c);
                rep.push_back(13*r);
            }
        }else if(m=="control"){
            if(!hint)abort();
            ifstream f(hint);int v;
            for(int i=1;i<=n;i++){
                if(!(f>>v)||abs(v)!=i)abort();
                sugg.push_back(v);observed.push_back(i);
            }
            if(!(f>>v)||v)abort();
        }else if(m!="tiny")abort();
    }
    void notify_assignment(const vector<int>&ls) override{
        for(int x:ls){
            int v=abs(x);
            if(v<=0||v>=(int)val.size())abort();
            if(val[v]==0)trail.push_back(v);
            val[v]=x>0?1:-1;
        }
    }
    void notify_new_decision_level() override{level.push_back((int)trail.size());}
    void notify_backtrack(size_t to) override{
        while(level.size()>to){
            while((int)trail.size()>level.back()){
                int x=trail.back();trail.pop_back();val[x]=0;
                if(!sugg.empty())next=min(next,size_t(x-1));
            }
            level.pop_back();
        }
    }
    bool cb_check_found_model(const vector<int>&) override{return true;}
    bool cb_has_external_clause(bool&) override{return false;}
    int cb_add_external_clause_lit() override{abort();}
    int chooseA(){
        if(!val[flag])return -flag;
        Mask hit;
        for(int d=0;d<5;d++){
            int base=flag+1+d*144;
            int sel=0;
            while(sel<144&&val[base+sel]!=1)sel++;
            if(sel!=144){hit|=sees[sel];continue;}
            if(!d){for(int x:rep)if(!val[base+x])return base+x;}
            else for(int u:order)if(!hit[u]){
                for(int x=0;x<144;x++)if(sees[u][x]&&!val[base+x])return base+x;
                break;
            }
            for(int x=0;x<144;x++)if(!val[base+x])return base+x;
        }
        return 0;
    }
    int chooseB(){
        if(!val[1])return -1;
        bool has=false;
        for(int x:rep)if(val[x+2]>0){has=true;break;}
        if(!has)for(int x:rep)if(!val[x+2])return x+2;
        Mask hit,avail,cand;
        for(int i=0;i<144;i++){
            if(val[i+2]>0)hit|=sees[i];
            else if(!val[i+2])avail.set(i);
        }
        int best=145;
        for(int u:order)if(!hit[u]){
            auto a=sees[u]&avail;
            int k=int(a.count());
            if(k&&k<best){best=k;cand=a;}
        }
        for(int x=0;x<144;x++)if(cand[x])return x+2;
        return 0;
    }
    int cb_decide() override{
        int x=0;
        if(!sugg.empty()){
            while(next<sugg.size()&&val[next+1])next++;
            if(next<sugg.size())x=sugg[next];
        }else if(flag==1)x=chooseB();
        else if(flag)x=chooseA();
        if(!x)fallback++;
        if(++decisions==1||decisions%50000==0){
            printf("c branches %lld fallback %lld cpu_seconds %.2f mode_literal %d\n",decisions,fallback,double(clock())/CLOCKS_PER_SEC,int(val[flag]));
            fflush(stdout);
        }
        return x;
    }
};
int main(int argc,char**argv){
    if(argc<4||argc>5)return 2;
    if((string(argv[1])=="control")!=(argc==5))return 2;
    signal(SIGTERM,stop);signal(SIGINT,stop);
    End end;CaDiCaL::Solver solver;
    printf("c library %s decision mode %s\n",solver.signature(),argv[1]);
    if(!solver.configure("plain"))return 3;
    for(const char *name:{"chrono","restart","walk","stabilize","lucky","rephase","inprocessing"})
        if(!solver.set(name,0)){fprintf(stderr,"option error %s\n",name);return 4;}
    if(!solver.set("binary",1)||!solver.trace_proof(argv[3]))return 5;
    int n=0;
    const char*error=solver.read_dimacs(argv[2],n,1);
    if(error){fprintf(stderr,"%s\n",error);return 6;}
    Order order(argv[1],n,argc==5?argv[4]:nullptr);
    solver.connect_terminator(&end);
    solver.connect_external_propagator(&order);
    for(int x:order.observed)solver.add_observed_var(x);
    printf("c loaded %d variables observed %zu\n",n,order.observed.size());fflush(stdout);
    int result=solver.solve();
    solver.close_proof_trace();
    printf("c CaDiCaL solve returned %d decisions %lld fallback %lld\n",result,order.decisions,order.fallback);
    puts(result==20?"s UNSATISFIABLE":result==10?"s SATISFIABLE":"s UNKNOWN");
    if(result==10){printf("v");for(int i=1;i<=n;i++)printf(" %d",solver.val(i));puts(" 0");}
    solver.statistics();fflush(stdout);
    solver.disconnect_external_propagator();
    solver.disconnect_terminator();
    return result;
}
