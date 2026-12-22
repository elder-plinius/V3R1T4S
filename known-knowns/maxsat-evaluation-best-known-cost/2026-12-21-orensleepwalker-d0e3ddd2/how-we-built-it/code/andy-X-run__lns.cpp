// lns: improve an order-chain (min-max) file from a known answer by re-planning part of the decision variables.
// usage: lns file.cnf(hard only, from atco_hard.py) groups.txt start.sol seed seconds outprefix
// groups.txt: one line per decision variable: controller day lit lit ...
#include "../../../../cairn/tools/cadical/src/cadical.hpp"
#include <bits/stdc++.h>
using namespace std; double T0; double now(){return chrono::duration<double>(chrono::steady_clock::now().time_since_epoch()).count();}
int main(int c,char**v){ T0=now(); CaDiCaL::Solver s; s.set("quiet",1); ifstream f(v[1]); string w; int nv,nc,ns; f>>nv>>nc>>ns; vector<int> chain(ns); for(int&x:chain) f>>x; s.resize(nv); int x; while(f>>x) s.add(x);
  struct D{int c,d; vector<int> l;}; vector<D> ds; { ifstream g(v[2]); string l; while(getline(g,l)){ istringstream t(l); D d; t>>d.c>>d.d; while(t>>x) d.l.push_back(x); ds.push_back(d);} }
  vector<char> cur(nv+1,0); auto load=[&](const string&p){ ifstream g(p); string t; while(g>>t){ if(t=="v") continue; long q=atol(t.c_str()); if(q>0&&q<=nv) cur[q]=1; else if(q<0&&-q<=nv) cur[-q]=0; } }; if(string(v[3])!="-") load(v[3]); else { int q=s.solve(); if(q!=10) return 1; for(int i=1;i<=nv;i++) cur[i]=s.val(i)>0; }
  auto cost=[&]{ for(int i=0;i<ns;i++) if(cur[chain[i]]) return i; return ns; }; int hi=cost(); mt19937 r(atoi(v[4])); double lim=atof(v[5]); string out=v[6]; int NC=0,ND=0; for(auto&d:ds){NC=max(NC,d.c+1);ND=max(ND,d.d+1);} 
  printf("start %d, controllers %d days %d\n",hi,NC,ND); fflush(stdout); long it=0,nsat=0,nun=0,nlim=0; double size=0.35; double rep=now();
  for(auto&d:ds) for(int l:d.l) s.phase(cur[abs(l)]==(l>0)?l:-l);
  while(now()-T0<lim&&hi>0){ it++; if(it%20==0){ ifstream g(out+".best"); int b; string p; if(g>>b>>p&&b<hi){ load(p); hi=cost(); printf("took %d from the other run\n",hi); } }
    bool imp=r()%3!=0; set<int> fc; int type=r()%3; int k=0; vector<char> fr(ds.size(),0);
    if(type==0){ k=max(2,(int)lround(size*NC)+(int)(r()%3)-1); while((int)fc.size()<min(k,NC)) fc.insert(r()%NC); for(size_t i=0;i<ds.size();i++) fr[i]=fc.count(ds[i].c); }
    else if(type==1){ k=max(3,(int)lround(size*ND)+(int)(r()%5)-2); int a=r()%max(1,ND-k+1); for(size_t i=0;i<ds.size();i++) fr[i]=ds[i].d>=a&&ds[i].d<a+k; }
    else { int kc=max(3,(int)lround(sqrt(size)*NC)), kd=max(5,(int)lround(sqrt(size)*ND)); while((int)fc.size()<min(kc,NC)) fc.insert(r()%NC); int a=r()%max(1,ND-kd+1); for(size_t i=0;i<ds.size();i++) fr[i]=fc.count(ds[i].c)&&ds[i].d>=a&&ds[i].d<a+kd; }
    int target=imp?hi-1:hi; s.assume(chain[target]); for(size_t i=0;i<ds.size();i++){ if(!fr[i]) for(int l:ds[i].l) s.assume(cur[abs(l)]==(l>0)?l:-l); else if(!imp) for(int l:ds[i].l) s.phase(r()%2?l:-l); }
    s.limit("conflicts",imp?15000:3000); int q=s.solve();
    if(q==10){ nsat++; for(int i=1;i<=nv;i++) cur[i]=s.val(i)>0; for(auto&d:ds) for(int l:d.l) s.phase(cur[abs(l)]==(l>0)?l:-l); int z=cost(); if(z<hi){ hi=z; char b[300]; sprintf(b,"%s_%d.sol",out.c_str(),hi); ofstream g(b); for(int i=1;i<=nv;i++) g<<(cur[i]?i:-i)<<' '; g<<'\n'; g.close(); ofstream h(out+".best"); h<<hi<<' '<<b<<'\n'; printf("%.0fs cost %d (type %d, free part %.2f)\n",now()-T0,hi,type,size); fflush(stdout);} }
    else if(q==20){ nun++; if(imp) size=min(0.9,size*1.01); } else { nlim++; if(imp) size=max(0.1,size*0.985); }
    if(now()-rep>60){ rep=now(); printf("%.0fs best %d, rounds %ld, sat %ld unsat %ld limit %ld, free part %.2f\n",now()-T0,hi,it,nsat,nun,nlim,size); fflush(stdout);} } }
