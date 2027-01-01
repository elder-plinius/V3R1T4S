// Unicost set-cover local search (row weighting, RWLS style), written for the pre-panel attack on gen_mult_4_6_9999. Never sees our answer.
// usage: rwls INST.plain-wcnf SECS SEED OUT
#include <bits/stdc++.h>
using namespace std; typedef long long ll;
int main(int c,char**v){ ifstream f(v[1]); double T=atof(v[2]); mt19937_64 R(atoi(v[3])); string l; vector<vector<int>> cl; int n=0,softs=0; string top="h";
 while(getline(f,l)){ if(l.empty()||l[0]=='c')continue; stringstream s(l); string w; s>>w; if(w=="p"){string q,a,b; s>>q>>a>>b>>top; continue;} vector<int>a;int x; while(s>>x&&x)a.push_back(x); bool h=(w==top||w=="h");
  if(!h){ if(a.size()!=1||a[0]>0||w!="1"){puts("unexpected soft");return 1;} n=max(n,-a[0]); softs++; continue;} for(int y:a){if(y<0){puts("negative literal in a hard clause");return 1;} n=max(n,y);} cl.push_back(a);}
 int m=cl.size(); vector<vector<int>> oc(n+1); for(int i=0;i<m;i++)for(int y:cl[i])oc[y].push_back(i); fprintf(stderr,"n %d m %d soft %d\n",n,m,softs);
 vector<ll> w(m,1),sc(n+1,0),ts(n+1,0); vector<int> cov(m,0),xo(m,0),in(n+1,0),can(n+1,1),sol,pos(n+1,-1),un,up(m,-1); for(int j=1;j<=n;j++)sc[j]=oc[j].size();
 auto addu=[&](int i){up[i]=un.size();un.push_back(i);}; auto delu=[&](int i){int p=up[i],q=un.back();un[p]=q;up[q]=p;un.pop_back();up[i]=-1;}; for(int i=0;i<m;i++)addu(i);
 // sc: gain if outside, loss if inside (positive)
 auto add=[&](int j){in[j]=1;pos[j]=sol.size();sol.push_back(j);sc[j]=0; for(int i:oc[j]){ if(cov[i]==0){delu(i);sc[j]+=w[i]; for(int k:cl[i])if(k!=j){sc[k]-=w[i];can[k]=1;}} else if(cov[i]==1)sc[xo[i]]-=w[i]; xo[i]^=j; cov[i]++;}};
 auto rem=[&](int j){in[j]=0;int p=pos[j],q=sol.back();sol[p]=q;pos[q]=p;sol.pop_back();pos[j]=-1;sc[j]=0;can[j]=0; for(int i:oc[j]){cov[i]--; if(cov[i]==0){addu(i);sc[j]+=w[i]; for(int k:cl[i])if(k!=j){sc[k]+=w[i];can[k]=1;}} else if(cov[i]==1)sc[xo[i]^j]+=w[i]; xo[i]^=j;}};
 auto t0=chrono::steady_clock::now(); auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 while(un.size()){ll b=-1;int bj=0,cnt=0;for(int j=1;j<=n;j++)if(!in[j]){if(sc[j]>b){b=sc[j];bj=j;cnt=1;}else if(sc[j]==b&&R()%++cnt==0)bj=j;}add(bj);}
 vector<int> best; int tabu=0; ll it=0;
 auto pick=[&](int av){int bj=0;for(int k=0;k<(int)sol.size();k++){int j=sol[k];if(j==av)continue;if(!bj||sc[j]<sc[bj]||(sc[j]==sc[bj]&&ts[j]<ts[bj]))bj=j;}return bj;};
 while(true){ while(un.empty()){ best=sol; if(best.size()<352){ofstream o(v[4]); vector<char> x(n+1,0); for(int j:best)x[j]=1; o<<"v"; for(int j=1;j<=n;j++)o<<' '<<(x[j]?j:-j); o<<"\n";} fprintf(stderr,"t=%.1f it %lld best %zu\n",el(),it,best.size()); rem(pick(0)); }
  if((it&1023)==0&&el()>T)break; it++; int a=pick(tabu); rem(a); ts[a]=it; int i=un[R()%un.size()]; int b=0; for(int k:cl[i])if(can[k]&&!in[k]&&(!b||sc[k]>sc[b]||(sc[k]==sc[b]&&ts[k]<ts[b])))b=k; if(!b)b=cl[i][R()%cl[i].size()]; add(b); ts[b]=it; tabu=b; for(int i:un){w[i]++; for(int k:cl[i])sc[k]++;} }
 vector<char> x(n+1,0); for(int j:best)x[j]=1; ofstream o(v[4]); o<<"v"; for(int j=1;j<=n;j++)o<<' '<<(x[j]?j:-j); o<<"\n"; printf("final %zu it %lld t %.0f\n",best.size(),it,el()); }
