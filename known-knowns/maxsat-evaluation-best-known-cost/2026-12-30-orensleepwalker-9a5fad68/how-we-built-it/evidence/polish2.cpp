// Generalised polish check. Hard clauses allowed: (-a v -b) and (-x v a) (implication x->a).
// Soft: positive unit clauses. Builds the conflict graph on soft variables (aux variables set
// minimally: a true iff some selected soft var implies it), then runs the same ARW-style polish
// (free adds + (1,*)-swaps) from a given start assignment. Usage:
//   polish2 inst.wcnf.xz start_file ours.sol.xz [out.sol]
// start_file: MSE log with a 'v 0101..' line, or a .sol.xz with signed literals (detected by name).
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>
#include <algorithm>
using namespace std;
typedef long long ll;
static FILE* xzopen(const char* p){ string c=string("xz -dc '")+p+"'"; return popen(c.c_str(),"r"); }
static bool endswith(const string&s,const string&t){return s.size()>=t.size()&&s.compare(s.size()-t.size(),t.size(),t)==0;}

int n=0; vector<ll> w; vector<int> negS,negD,impS,impD; ll other=0;
void readInst(const char* path){
  FILE* f=xzopen(path); char*l=NULL; size_t cap=0; ssize_t r; ll top=-1; vector<ll> t;
  while((r=getline(&l,&cap,f))>0){
    if(l[0]=='c'||l[0]=='\n') continue;
    if(l[0]=='p'){ char a[16],b[16]; ll nv,nc,tp; sscanf(l,"%s %s %lld %lld %lld",a,b,&nv,&nc,&tp); n=nv; top=tp; continue; }
    bool hard=false; char*s=l; t.clear();
    if(l[0]=='h'){hard=true; s=l+1;}
    while(true){ char*e; ll v=strtoll(s,&e,10); if(e==s) break; t.push_back(v); s=e; }
    ll wt=0; size_t b=0;
    if(!hard){ wt=t[0]; b=1; if(top>0&&wt>=top) hard=true; }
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

int main(int argc,char**argv){
  if(argc<4){fprintf(stderr,"usage\n");return 1;}
  readInst(argv[1]);
  printf("n=%d neg=%zu imp=%zu other=%lld\n",n,negS.size(),impS.size(),other);
  if(other){printf("unsupported clause shapes\n");return 2;}
  CSR neg; neg.build(n,negS,negD,true); CSR imp; imp.build(n,impS,impD,false);
  vector<int>().swap(negS); vector<int>().swap(negD);
  // closure T(x) for soft x; inverse lists
  vector<char> soft(n+1,0); for(int v=1;v<=n;v++) soft[v]=w[v]>0;
  vector<int> mark(n+1,0); int stamp=0;
  vector<int> TS,TD; // pairs (x, p) with p in T(x)
  vector<char> bad(n+1,0);
  for(int x=1;x<=n;x++){ if(!soft[x]) continue; stamp++; vector<int> stk{x}; mark[x]=stamp;
    while(!stk.empty()){int p=stk.back();stk.pop_back(); TS.push_back(x);TD.push_back(p); for(ll k=imp.b(p);k<imp.e(p);k++){int a=imp.a[k]; if(mark[a]!=stamp){mark[a]=stamp;stk.push_back(a);}}}
  }
  CSR T; T.build(n,TS,TD,false); CSR Inv; Inv.build(n,TD,TS,false); vector<int>().swap(TS); vector<int>().swap(TD);
  // expanded conflict graph on soft vars: two passes
  vector<ll> cnt(n+2,0);
  for(int pass=0;pass<2;pass++){
    static CSR G; if(pass==1){ G.st.assign(n+2,0); for(int i=1;i<=n+1;i++) G.st[i]=G.st[i-1]+cnt[i-1]; G.a.resize(G.st[n+1]); printf("expanded edges(dir)=%lld\n",G.st[n+1]); fflush(stdout);}
    ll selfbad=0;
    for(int x=1;x<=n;x++){ if(!soft[x]) continue; stamp++; mark[x]=stamp; ll c=0; ll pos= pass?G.st[x]:0;
      for(ll k=T.b(x);k<T.e(x);k++){int p=T.a[k]; for(ll j=neg.b(p);j<neg.e(p);j++){int q=neg.a[j];
          for(ll i=Inv.b(q);i<Inv.e(q);i++){int y=Inv.a[i]; if(y==x){ bad[x]=1; continue;} if(mark[y]!=stamp){mark[y]=stamp; if(pass) G.a[pos++]=y; else c++;}}}}
      if(!pass) cnt[x]=c; if(bad[x]) selfbad++;
    }
    if(pass==0){ ll tot=0; for(int v=1;v<=n;v++) tot+=cnt[v]; printf("expanded size=%lld selfbad=%lld\n",tot,selfbad); if(tot>300000000LL){printf("too big\n");return 3;} }
    if(pass==1){
      // ---- polish ----
      auto& adj=G.a; auto B=[&](int v){return G.st[v];}; auto E=[&](int v){return G.st[v+1];};
      vector<char> P(n+1,0),O(n+1,0);
      string sp=argv[2];
      { char*l=NULL; size_t cap=0; ssize_t r;
        if(endswith(sp,".sol.xz")){ FILE* g=xzopen(argv[2]); while((r=getline(&l,&cap,g))>0) if(l[0]=='v'){char*s=l+1; while(true){char*e; ll v=strtoll(s,&e,10); if(e==s)break; s=e; if(v>0&&v<=n)P[v]=1;}} pclose(g);}
        else { FILE* g=fopen(argv[2],"r"); int i=0; while((r=getline(&l,&cap,g))>0) if(l[0]=='v'&&l[1]==' '){ for(char*s=l+2;*s&&*s!='\n';s++) if(*s=='0'||*s=='1'){i++; if(i<=n)P[i]=(*s=='1');} } fclose(g); if(i==0){printf("no v-line\n");return 4;} }
        FILE* g=xzopen(argv[3]); while((r=getline(&l,&cap,g))>0) if(l[0]=='v'){char*s=l+1; while(true){char*e; ll v=strtoll(s,&e,10); if(e==s)break; s=e; if(v>0&&v<=n)O[v]=1;}} pclose(g);
      }
      auto eval=[&](vector<char>&A,ll&cost,ll&viol){cost=0;viol=0; for(int v=1;v<=n;v++){ if(!soft[v]) continue; if(!A[v]) cost+=w[v]; else { if(bad[v]) viol++; for(ll k=B(v);k<E(v);k++) if(adj[k]>v&&A[adj[k]]) viol++; } } };
      for(int v=1;v<=n;v++) if(!soft[v]){P[v]=0;O[v]=0;}
      ll cp,vp,co,vo; eval(P,cp,vp); eval(O,co,vo);
      ll pmo=0,omp=0; for(int v=1;v<=n;v++) if(soft[v]){ if(P[v]&&!O[v])pmo++; if(O[v]&&!P[v])omp++; }
      printf("start cost=%lld viol=%lld | ours cost=%lld viol=%lld | start\\ours=%lld ours\\start=%lld\n",cp,vp,co,vo,pmo,omp);
      if(vp){printf("start infeasible in soft-graph model\n"); return 5;}
      vector<char> A=P; vector<int> tight(n+1,0);
      for(int v=1;v<=n;v++) if(A[v]) for(ll k=B(v);k<E(v);k++) tight[adj[k]]++;
      auto add=[&](int v){A[v]=1; for(ll k=B(v);k<E(v);k++) tight[adj[k]]++;};
      auto rem=[&](int v){A[v]=0; for(ll k=B(v);k<E(v);k++) tight[adj[k]]--;};
      bool imp_=true; int rounds=0; ll adds=0,swaps=0;
      while(imp_){ imp_=false; rounds++;
        vector<int> fr; for(int v=1;v<=n;v++) if(soft[v]&&!bad[v]&&!A[v]&&tight[v]==0) fr.push_back(v);
        sort(fr.begin(),fr.end(),[&](int a,int b){return w[a]>w[b];});
        for(int v:fr) if(!A[v]&&tight[v]==0){add(v);adds++;imp_=true;}
        for(int u=1;u<=n;u++){ if(!A[u]) continue; vector<int> C;
          for(ll k=B(u);k<E(u);k++){int v=adj[k]; if(!A[v]&&!bad[v]&&tight[v]==1) C.push_back(v);} if(C.empty()) continue;
          sort(C.begin(),C.end(),[&](int a,int b){return w[a]>w[b];});
          ll bg=0; vector<int> bS; int seeds=min<int>(C.size(),64);
          for(int si=0;si<seeds;si++){ stamp++; vector<int> S; ll ws=0;
            auto ta=[&](int v){ if(mark[v]==stamp) return; S.push_back(v); ws+=w[v]; mark[v]=stamp; for(ll k=B(v);k<E(v);k++) mark[adj[k]]=stamp; };
            ta(C[si]); for(int v:C) ta(v); if(ws-w[u]>bg){bg=ws-w[u]; bS=S;} }
          if(bg>0){ rem(u); for(int v:bS) add(v); swaps++; imp_=true; }
        }
      }
      ll cf,vf; eval(A,cf,vf);
      printf("polish: rounds=%d adds=%lld swaps=%lld final=%lld viol=%lld ours=%lld -> %s\n",rounds,adds,swaps,cf,vf,co,cf<=co?"POLISH REACHES OURS":"does not reach ours");
      if(argc>4){ vector<char> full(n+1,0); for(int v=1;v<=n;v++) if(soft[v]&&A[v]) for(ll k=T.b(v);k<T.e(v);k++) full[T.a[k]]=1;
        FILE* o=fopen(argv[4],"w"); fprintf(o,"v"); for(int v=1;v<=n;v++) fprintf(o," %d",full[v]?v:-v); fprintf(o,"\n"); fclose(o); printf("wrote %s\n",argv[4]); }
    }
  }
  return 0;
}
