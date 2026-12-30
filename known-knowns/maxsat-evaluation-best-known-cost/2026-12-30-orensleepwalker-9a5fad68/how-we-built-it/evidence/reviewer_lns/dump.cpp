// NOVELTY reviewer's own local search from a published assignment.
// Graph construction (soft-variable conflict graph through implications) follows the logic of
// claim/evidence/polish2.cpp; the search and the final check are new.
// Moves: (w,1)-insertions (insert v, drop its solution neighbours, if it gains), greedy (1,*)-swaps,
// and ILS perturbation (force 1..3 random vertices in), simulated-annealing-like acceptance with undo.
// Final result is verified independently by streaming the WCNF again (all hard clauses, cost).
// Usage: ils inst.wcnf.xz start(MSE log or .sol.xz) seconds seed [out.sol]
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <string>
#include <vector>
#include <algorithm>
#include <random>
#include <chrono>
using namespace std;
typedef long long ll;
static FILE* xzopen(const char* p){ string c=string("xz -dc '")+p+"'"; return popen(c.c_str(),"r"); }
static bool endswith(const string&s,const string&t){return s.size()>=t.size()&&s.compare(s.size()-t.size(),t.size(),t)==0;}
int n=0; vector<ll> w; vector<int> negS,negD,impS,impD; ll other=0; ll topv=-1;
void readInst(const char* path){
  FILE* f=xzopen(path); char*l=NULL; size_t cap=0; ssize_t r; vector<ll> t;
  while((r=getline(&l,&cap,f))>0){
    if(l[0]=='c'||l[0]=='\n') continue;
    if(l[0]=='p'){ char a[16],b[16]; ll nv,nc,tp; sscanf(l,"%s %s %lld %lld %lld",a,b,&nv,&nc,&tp); n=nv; topv=tp; continue; }
    bool hard=false; char*s=l; t.clear();
    if(l[0]=='h'){hard=true; s=l+1;}
    while(true){ char*e; ll v=strtoll(s,&e,10); if(e==s) break; t.push_back(v); s=e; }
    ll wt=0; size_t b=0;
    if(!hard){ wt=t[0]; b=1; if(topv>0&&wt>=topv) hard=true; }
    vector<ll> lits(t.begin()+b,t.end()-1);
    for(ll x:lits) if(llabs(x)>n) n=llabs(x);
    if(hard){
      if(lits.size()==2&&lits[0]<0&&lits[1]<0){negS.push_back(-lits[0]);negD.push_back(-lits[1]);}
      else if(lits.size()==2&&((lits[0]<0)!=(lits[1]<0))){ ll x=lits[0]<0?-lits[0]:-lits[1]; ll a=lits[0]>0?lits[0]:lits[1]; impS.push_back(x); impD.push_back(a);}
      else other++;
    } else {
      if(lits.size()==1&&lits[0]>0){ if((ll)w.size()<=lits[0]) w.resize(lits[0]+1,0); w[lits[0]]+=wt; } else other++;
    }
  }
  pclose(f); w.resize(n+1,0);
}
struct CSR{ vector<ll> st; vector<int> a; void build(int n,const vector<int>&S,const vector<int>&D,bool sym){ vector<ll> c(n+2,0); for(size_t i=0;i<S.size();i++){c[S[i]]++; if(sym)c[D[i]]++;} st.assign(n+2,0); for(int i=1;i<=n+1;i++) st[i]=st[i-1]+c[i-1]; a.resize(st[n+1]); vector<ll> p(st); for(size_t i=0;i<S.size();i++){a[p[S[i]]++]=D[i]; if(sym)a[p[D[i]]++]=S[i];} }
  ll b(int v)const{return st[v];} ll e(int v)const{return st[v+1];} };

// independent check: stream WCNF, full assignment X (1-based, char), returns cost, counts violated hard
ll checkFull(const char* path, const vector<char>& X, ll& violHard){
  FILE* f=xzopen(path); char*l=NULL; size_t cap=0; ssize_t r; ll top=-1; ll cost=0; violHard=0; vector<ll> t;
  while((r=getline(&l,&cap,f))>0){
    if(l[0]=='c'||l[0]=='\n') continue;
    if(l[0]=='p'){ char a[16],b[16]; ll nv,nc,tp; sscanf(l,"%s %s %lld %lld %lld",a,b,&nv,&nc,&tp); top=tp; continue; }
    bool hard=false; char*s=l; t.clear(); if(l[0]=='h'){hard=true; s=l+1;}
    while(true){ char*e; ll v=strtoll(s,&e,10); if(e==s) break; t.push_back(v); s=e; }
    ll wt=0; size_t b=0; if(!hard){ wt=t[0]; b=1; if(top>0&&wt>=top) hard=true; }
    bool sat=false; for(size_t i=b;i+1<t.size();i++){ ll x=t[i]; bool val=X[llabs(x)]; if((x>0)==val){sat=true;break;} }
    if(!sat){ if(hard) violHard++; else cost+=wt; }
  }
  pclose(f); return cost;
}

int main(int argc,char**argv){
  if(argc<3){fprintf(stderr,"usage\n");return 1;}
  
  double secs=0; unsigned seed=0;
  readInst(argv[1]);
  if(other){printf("unsupported clause shapes\n");return 2;}
  CSR neg; neg.build(n,negS,negD,true); CSR imp; imp.build(n,impS,impD,false);
  vector<int>().swap(negS); vector<int>().swap(negD); vector<int>().swap(impS); vector<int>().swap(impD);
  vector<char> soft(n+1,0); for(int v=1;v<=n;v++) soft[v]=w[v]>0;
  vector<int> mark(n+1,0); int stamp=0;
  vector<int> TS,TD; vector<char> bad(n+1,0);
  for(int x=1;x<=n;x++){ if(!soft[x]) continue; stamp++; vector<int> stk{x}; mark[x]=stamp;
    while(!stk.empty()){int p=stk.back();stk.pop_back(); TS.push_back(x);TD.push_back(p); for(ll k=imp.b(p);k<imp.e(p);k++){int a=imp.a[k]; if(mark[a]!=stamp){mark[a]=stamp;stk.push_back(a);}}}
  }
  CSR T; T.build(n,TS,TD,false); CSR Inv; Inv.build(n,TD,TS,false); vector<int>().swap(TS); vector<int>().swap(TD);
  CSR G; vector<ll> cnt(n+2,0);
  for(int pass=0;pass<2;pass++){
    if(pass==1){ G.st.assign(n+2,0); for(int i=1;i<=n+1;i++) G.st[i]=G.st[i-1]+cnt[i-1]; G.a.resize(G.st[n+1]); }
    for(int x=1;x<=n;x++){ if(!soft[x]) continue; stamp++; mark[x]=stamp; ll c=0; ll pos= pass?G.st[x]:0;
      for(ll k=T.b(x);k<T.e(x);k++){int p=T.a[k]; for(ll j=neg.b(p);j<neg.e(p);j++){int q=neg.a[j];
          for(ll i=Inv.b(q);i<Inv.e(q);i++){int y=Inv.a[i]; if(y==x){ bad[x]=1; continue;} if(mark[y]!=stamp){mark[y]=stamp; if(pass) G.a[pos++]=y; else c++;}}}}
      if(!pass) cnt[x]=c;
    }
    if(pass==0){ ll tot=0; for(int v=1;v<=n;v++) tot+=cnt[v]; if(tot>300000000LL){printf("too big\n");return 3;} }
  }
  { CSR().st.swap(neg.st); vector<int>().swap(neg.a); vector<int>().swap(Inv.a); vector<ll>().swap(Inv.st); vector<int>().swap(imp.a); vector<ll>().swap(imp.st);}
  { FILE* o=fopen(argv[2],"wb"); fwrite(&n,4,1,o); ll m=G.st[n+1]; fwrite(&m,8,1,o);
    fwrite(w.data(),8,n+1,o); vector<char> fl(n+1,0); for(int v=1;v<=n;v++) fl[v]=(soft[v]?1:0)|(bad[v]?2:0); fwrite(fl.data(),1,n+1,o);
    fwrite(G.st.data(),8,n+2,o); fwrite(G.a.data(),4,m,o); fclose(o); printf("dumped n=%d m=%lld\n",n,m); return 0; }
  printf("n=%d soft=%lld edges(dir)=%lld\n",n,(ll)count(soft.begin(),soft.end(),1),G.st[n+1]); fflush(stdout);
  auto B=[&](int v){return G.st[v];}; auto E=[&](int v){return G.st[v+1];}; auto& adj=G.a;
  // start
  vector<char> A(n+1,0);
  if(string(argv[2])!="none"){ string sp=argv[2]; char*l=NULL; size_t cap=0; ssize_t r;
    if(endswith(sp,".sol.xz")||endswith(sp,".sol")){ FILE* g=endswith(sp,".xz")?xzopen(argv[2]):fopen(argv[2],"r"); while((r=getline(&l,&cap,g))>0) if(l[0]=='v'){char*s=l+1; while(true){char*e; ll v=strtoll(s,&e,10); if(e==s)break; s=e; if(v>0&&v<=n)A[v]=1;}} if(endswith(sp,".xz"))pclose(g); else fclose(g);}
    else { FILE* g=endswith(sp,".xz")?xzopen(argv[2]):fopen(argv[2],"r"); int i=0; while((r=getline(&l,&cap,g))>0) if(l[0]=='v'&&l[1]==' '){ for(char*s=l+2;*s&&*s!='\n';s++) if(*s=='0'||*s=='1'){i++; if(i<=n)A[i]=(*s=='1');} } if(endswith(sp,".xz"))pclose(g); else fclose(g); if(i==0){printf("no v-line\n");return 4;} }
  }
  for(int v=1;v<=n;v++) if(!soft[v]) A[v]=0;
  vector<int> tight(n+1,0); vector<ll> nbw(n+1,0); ll cost=0;
  for(int v=1;v<=n;v++) if(soft[v]){ if(A[v]){ for(ll k=B(v);k<E(v);k++){tight[adj[k]]++; nbw[adj[k]]+=w[v];} } else cost+=w[v]; }
  ll viol=0; for(int v=1;v<=n;v++) if(A[v]&&(tight[v]||bad[v])) viol++;
  printf("start cost=%lld viol=%lld\n",cost,viol); fflush(stdout);
  if(viol){ printf("start infeasible in graph model\n"); return 5; }
  // undo log
  vector<int> logv; bool logging=false;
  auto add=[&](int v){A[v]=1; cost-=w[v]; for(ll k=B(v);k<E(v);k++){tight[adj[k]]++; nbw[adj[k]]+=w[v];} if(logging) logv.push_back(v);};
  auto rem=[&](int v){A[v]=0; cost+=w[v]; for(ll k=B(v);k<E(v);k++){tight[adj[k]]--; nbw[adj[k]]-=w[v];} if(logging) logv.push_back(-v);};
  vector<char> inq(n+1,0); vector<int> Q;
  auto push=[&](int v){ if(soft[v]&&!bad[v]&&!inq[v]){inq[v]=1;Q.push_back(v);} };
  auto pushN=[&](int v){ push(v); for(ll k=B(v);k<E(v);k++) push(adj[k]); };
  // local search on queue: (w,1) insertion for non-solution v; (1,*) greedy swap for solution u
  auto LS=[&](){
    while(!Q.empty()){ int v=Q.back(); Q.pop_back(); inq[v]=0;
      if(!A[v]){ if(w[v]>nbw[v]){ vector<int> R; for(ll k=B(v);k<E(v);k++) if(A[adj[k]]) R.push_back(adj[k]);
          for(int u:R){ rem(u);} add(v); for(int u:R) pushN(u); pushN(v); } }
      else { int u=v; vector<int> C; for(ll k=B(u);k<E(u);k++){int x=adj[k]; if(!A[x]&&!bad[x]&&tight[x]==1) C.push_back(x);} if(C.empty()) continue;
        sort(C.begin(),C.end(),[&](int a,int b){return w[a]>w[b];});
        ll bg=0; vector<int> bS; int seeds=min<int>(C.size(),32);
        for(int si=0;si<seeds;si++){ stamp++; vector<int> S; ll ws=0;
          auto ta=[&](int x){ if(mark[x]==stamp) return; S.push_back(x); ws+=w[x]; mark[x]=stamp; for(ll k=B(x);k<E(x);k++) mark[adj[k]]=stamp; };
          ta(C[si]); for(int x:C) ta(x); if(ws-w[u]>bg){bg=ws-w[u]; bS=S;} }
        if(bg>0){ rem(u); for(int x:bS) add(x); pushN(u); for(int x:bS) pushN(x); } }
    }
  };
  vector<int> softv; for(int v=1;v<=n;v++) if(soft[v]&&!bad[v]) softv.push_back(v);
  for(int v:softv) push(v);
  LS(); ll startLS=cost; printf("after LS cost=%lld\n",cost); fflush(stdout);
  vector<char> bestA=A; ll best=cost;
  mt19937_64 rng(seed); auto t0=chrono::steady_clock::now(); ll it=0, acc=0, imprv=0;
  double avgw=0; for(int v:softv) avgw+=w[v]; avgw/=softv.size();
  while(true){
    if((it&255)==0){ double el=chrono::duration<double>(chrono::steady_clock::now()-t0).count(); if(el>secs) break; }
    it++; ll before=cost; logv.clear(); logging=true;
    int k=1; double rr=uniform_real_distribution<double>(0,1)(rng); if(rr<0.25) k=2; if(rr<0.05) k=3;
    int v0=softv[rng()%softv.size()]; if(A[v0]) { // pick a non-solution neighbour instead
      vector<int> nb; for(ll q=B(v0);q<E(v0);q++) if(!A[adj[q]]&&!bad[adj[q]]) nb.push_back(adj[q]); if(nb.empty()){logging=false; continue;} v0=nb[rng()%nb.size()]; }
    vector<int> force{v0};
    for(int j=1;j<k;j++){ // a nearby second vertex: non-neighbour within distance 2
      int a=force.back(); if(E(a)==B(a)) break; int b=adj[B(a)+rng()%(E(a)-B(a))]; if(E(b)==B(b)) break; int c=adj[B(b)+rng()%(E(b)-B(b))];
      bool ok=!A[c]&&!bad[c]; for(int f:force){ if(c==f) ok=false; for(ll q=B(f);q<E(f)&&ok;q++) if(adj[q]==c) ok=false; } if(ok) force.push_back(c); }
    for(int f:force){ vector<int> R; for(ll q=B(f);q<E(f);q++) if(A[adj[q]]) R.push_back(adj[q]); for(int u:R) rem(u); add(f); for(int u:R) pushN(u); }
    // LS but forbid immediately removing forced vertices: run LS, forced may be swapped out later (fine)
    for(int f:force) for(ll q=B(f);q<E(f);q++) push(adj[q]);
    LS(); logging=false;
    ll d=cost-before;
    bool accept = d<=0 || uniform_real_distribution<double>(0,1)(rng) < exp(-(double)d/(0.5*avgw));
    if(cost<best){ best=cost; bestA=A; imprv++; }
    if(!accept){ // undo
      for(int i=(int)logv.size()-1;i>=0;i--){ int x=logv[i]; if(x>0) rem(x); else add(-x); } logv.clear();
    } else acc++;
    if(cost>best+(ll)(20*avgw)){ // drift too far: restart from best
      for(int v:softv){ if(A[v]&&!bestA[v]) rem(v);} for(int v:softv){ if(!A[v]&&bestA[v]) add(v);} }
  }
  printf("ils: iters=%lld accepted=%lld improvements=%lld startLS=%lld best=%lld\n",it,acc,imprv,startLS,best); fflush(stdout);
  // independent verification of best
  vector<char> full(n+1,0); for(int v=1;v<=n;v++) if(soft[v]&&bestA[v]) for(ll k=T.b(v);k<T.e(v);k++) full[T.a[k]]=1;
  ll vh; ll c=checkFull(argv[1],full,vh);
  printf("verify: cost=%lld hard_violations=%lld\n",c,vh);
  if(argc>5){ FILE* o=fopen(argv[5],"w"); fprintf(o,"v"); for(int v=1;v<=n;v++) fprintf(o," %d",full[v]?v:-v); fprintf(o,"\n"); fclose(o); }
  return 0;
}
