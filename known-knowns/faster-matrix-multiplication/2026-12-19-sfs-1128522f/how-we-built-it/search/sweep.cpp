#define NO_RESIDENT_MAIN
#include "resident.cpp"
struct Sweep: Model{
  using Model::Model;
  int best=9999,minbound=9999,visits=0,at_min=0,passed=0,fail=0;
  Set chosen,champion;
  int val=0;
  struct Inc{
   vector<int> e,slot;
   void init(int n){slot.assign(n,-1);}
   void add(int i){
     assert(slot[i]<0);slot[i]=e.size();e.push_back(i);
   }
   void drop(int i){
     assert(slot[i]>=0);
     int j=e.back();e[slot[i]]=j;slot[j]=slot[i];slot[i]=-1;e.pop_back();
   }
  } rows[3];
  vector<int> shortInc[Limit];
  void start(){
    generate();
    for(int j=0;j<3;j++)rows[j].init(bounds[2]);
    for(int i=0;i<n;i++)for(int j:incidence[i])if(j<bounds[2])shortInc[i].push_back(j);
    chosen=Set::fixed(seed);
    for(int j=0;j<bounds[2];j++)if(chosen.contains(edges[j].mask))rows[edges[j].n-2].add(j);
    val=lower();try_sol();champion=chosen;
  }
  void toggle(int v){
    if(chosen.at(v)){
      for(int j:shortInc[v]){
        auto &t=rows[edges[j].n-2];if(t.slot[j]>=0)t.drop(j);
      }
      chosen.del(v);
    }else{
      chosen.add(v);
      for(int j:shortInc[v])if(chosen.contains(edges[j].mask))rows[edges[j].n-2].add(j);
    }
  }
  void change(Set s){
    for(int i=required;i<n;i++)if(chosen.at(i)!=s.at(i))toggle(i);
    val=lower();
  }
  int lower(){
    ++visits;
    Rank base;
    for(int j:rows[1].e)base.insert(edges[j].mask);
    int cnt=3*chosen.count()-base.d;
    for(int j:rows[2].e)base.insert(edges[j].mask);
    return cnt-base.d;
  }
  string show(Set a){
    string z;
    for(int i=required;i<n;i++)if(a.at(i))z+=" "+to_string(i);
    return z;
  }
  set<Set> tested;
  void try_sol(){
    if(val<minbound){minbound=val;at_min=0;cout<<"lower "<<val<<" at "<<visits<<show(chosen)<<endl;}
    if(val==minbound)at_min++;
    if(val>=best||!tested.insert(chosen).second)return;
    auto c=estimate(chosen);
    if(c.deficit||c.lower>=best){fail++;return;}
    vector<Opt> ord;
    for(int j=0;j<2;j++){
      int u=schedule(chosen,ord,j);
      if(u<best){
        passed++;best=u;champion=chosen;
        cout<<"schedule "<<best<<" lower "<<val<<" at "<<visits<<show(chosen)<<endl;
        int cost=writeSol(ord,stem+"-sweep.sol");assert(cost==best);
      }
      if(u>=9000||u==val)break;
    }
  }
  void local(int k){
    vector<int> opt;for(int i=required;i<n;i++)opt.push_back(i);
    Set saved=chosen;
    int v=val;
    map<int,int> hist;
    for(int i:opt){
      toggle(i);
      if(k==1){
       val=lower();hist[val]++;try_sol();
      }else for(int j:opt)if(j>i){
       toggle(j);val=lower();hist[val]++;try_sol();toggle(j);
      }
      toggle(i);
    }
    assert(chosen==saved);val=v;
    cout<<"neighborhood "<<k;for(auto[t,x]:hist)cout<<" "<<t<<":"<<x;cout<<endl;
  }
  void walk(int times,int mode){
    auto start=chrono::steady_clock::now();
    uniform_real_distribution<double> unit(0,1);
    vector<int> opt;for(int i=required;i<n;i++)opt.push_back(i);
    for(int t=0;t<times;t++){
      const int period=3000;
      if(t%period==0)change(champion);
      double phase=1-double(t%period)/period,temperature=(0.14+0.27*phase*phase);
      int i=required+rng()%opt.size();
      int j=(rng()%5==0?required+rng()%opt.size():i);
      toggle(i);
      if(j!=i)toggle(j);
      int fresh=lower(),delta=fresh-val;
      bool accept=delta<0 || (delta==0&&unit(rng)<0.9) || (delta>0&&unit(rng)<exp(-delta/temperature));
      if(accept){val=fresh;try_sol();}
      else {if(j!=i)toggle(j);toggle(i);}
      if((t+1)%25000==0||t==times-1){
       double tm=chrono::duration<double>(chrono::steady_clock::now()-start).count();
       cout<<"progress trials "<<visits<<" seconds "<<tm<<" min "<<minbound<<" at-min "<<at_min<<" best "<<best<<" improved "<<passed<<" rejected "<<fail<<" checked "<<tested.size()<<endl;
       if(tm>30)break;
      }
    }
  }
};
#ifndef NO_SWEEP_MAIN
int main(int argc,char**argv){
 Sweep s(argv[1],stoull(argv[2]));
 s.start();
 s.local(1);s.local(2);s.walk(atoi(argv[3]),0);return 0;
}
#endif
