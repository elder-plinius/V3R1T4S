// Depth-3 two-feature oblique tree search on heart.csv (1025 rows). Exact best line split for one node given the rest (rotating sweep), coordinate descent, annealed restarts.
// usage: odt heart.csv SECS SEED OUT      Starts from nothing; never reads any earlier tree.
#include <bits/stdc++.h>
using namespace std; typedef long long ll;
int N; vector<array<ll,13>> X; vector<int> Y; mt19937_64 R;
struct Pair{int a,b,u; vector<int> id; vector<int> ord0; vector<array<int,2>> ev; vector<char> last; vector<pair<ll,ll>> pt;}; // events: reversals (start,len); last: closes a direction
vector<Pair> P;
void build(Pair&p){ map<pair<ll,ll>,int> m; p.id.resize(N); for(int i=0;i<N;i++)m[{X[i][p.a],X[i][p.b]}]=0; int k=0; for(auto&q:m){q.second=k++;p.pt.push_back(q.first);} p.u=k; for(int i=0;i<N;i++)p.id[i]=m[{X[i][p.a],X[i][p.b]}];
 p.ord0.resize(k); iota(p.ord0.begin(),p.ord0.end(),0); struct E{ll x,y;int i,j;}; vector<E> e; for(int i=0;i<k;i++)for(int j=i+1;j<k;j++){ll dx=p.pt[j].first-p.pt[i].first,dy=p.pt[j].second-p.pt[i].second; if(dx>0)e.push_back({-dy,dx,i,j});}
 sort(e.begin(),e.end(),[](const E&a,const E&b){return a.x*b.y-a.y*b.x>0;}); vector<int> o=p.ord0,pos(k); for(int i=0;i<k;i++)pos[o[i]]=i;
 for(size_t s=0;s<e.size();){ size_t t=s; while(t<e.size()&&e[s].x*e[t].y-e[s].y*e[t].x==0)t++; vector<int> q; for(size_t z=s;z<t;z++){q.push_back(pos[e[z].i]);q.push_back(pos[e[z].j]);} sort(q.begin(),q.end()); q.erase(unique(q.begin(),q.end()),q.end());
  auto pr=[&](int w){return e[s].x*p.pt[o[w]].first+e[s].y*p.pt[o[w]].second;}; for(size_t z=0;z<q.size();){ size_t w=z+1; while(w<q.size()&&q[w]==q[w-1]+1&&pr(q[w])==pr(q[z]))w++; int st=q[z],len=w-z; if(len<2){fprintf(stderr,"bad block\n");exit(3);} reverse(o.begin()+st,o.begin()+st+len); for(int h=st;h<st+len;h++)pos[o[h]]=h; p.ev.push_back({st,len}); z=w;} s=t; } }
struct Split{int p=0; vector<char> l;}; // l per unique point: goes left
// best split for gains g[i] (gain if sample i goes left rather than right). Random among ties; with prob. noise, per-pair handicap
int best(const vector<int>&g,Split&out,int hand,bool onlyabs){ ll bv=-1e9; int cnt=0; int bp=-1,bt=-1,bk=-1,bs=0; static vector<int> w,o; static vector<int> pre;
 for(int q=0;q<(int)P.size();q++){ Pair&p=P[q]; int h=hand?R()%(hand+1):0; w.assign(p.u,0); for(int i=0;i<N;i++)w[p.id[i]]+=g[i]; int tot=0; for(int x:w)tot+=x; o=p.ord0; pre.assign(p.u+1,0); auto chk=[&](int t,int k){int v=pre[k]; int a=v-h,b=tot-v-h; if(a>=bv){if(a>bv){bv=a;cnt=0;} if(R()%++cnt==0){bp=q;bt=t;bk=k;bs=0;}} if(b>=bv){if(b>bv){bv=b;cnt=0;} if(R()%++cnt==0){bp=q;bt=t;bk=k;bs=1;}}};
  for(int k=1;k<=p.u;k++){pre[k]=pre[k-1]+w[o[k-1]];chk(0,k);} for(size_t t=0;t<p.ev.size();t++){int s=p.ev[t][0],l=p.ev[t][1]; reverse(o.begin()+s,o.begin()+s+l); for(int k=s+1;k<s+l;k++){int v=pre[k-1]+w[o[k-1]]; if(v!=pre[k]){pre[k]=v; chk(t+1,k);} } } }
 Pair&p=P[bp]; o=p.ord0; for(int t=0;t<bt;t++)reverse(o.begin()+p.ev[t][0],o.begin()+p.ev[t][0]+p.ev[t][1]); out.p=bp; out.l.assign(p.u,bs); for(int k=0;k<bk;k++)out.l[o[k]]=!bs; return bv; }
struct Tree{Split s[7]; int lab[8]; int err;};
bool L(const Tree&t,int n,int i){return t.s[n].l[P[t.s[n].p].id[i]];}
void eval(Tree&t){ int c[8][2]={}; for(int i=0;i<N;i++){int n=0;while(n<7)n=2*n+(L(t,n,i)?1:2); c[n-7][Y[i]]++;} t.err=0; for(int f=0;f<8;f++){t.lab[f]=c[f][1]>c[f][0]; t.err+=min(c[f][0],c[f][1]);} }
int down(const Tree&t,int n,int i){while(n<7)n=2*n+(L(t,n,i)?1:2); return t.lab[n-7];}
void opt(Tree&t,int n,int hand){ vector<int> g(N,0); bool bottom=n>=3; int c0=0; for(int i=0;i<N;i++){int a=0; int m=n,path[4],k=0; while(m){path[k++]=m;m=(m-1)/2;} int cur=0; bool ok=true; while(k){int nx=path[--k]; if((L(t,cur,i)?2*cur+1:2*cur+2)!=nx){ok=false;break;}cur=nx;} if(!ok)continue; if(bottom)g[i]=Y[i]?1:-1; else g[i]=(down(t,2*n+2,i)!=Y[i])-(down(t,2*n+1,i)!=Y[i]); }
 best(g,t.s[n],hand,bottom); eval(t);}
int main(int c,char**v){ ifstream f(v[1]); string l; getline(f,l); while(getline(f,l)){ if(l.size()<5)continue; stringstream s(l); string x; array<ll,13> a; for(int k=0;k<13;k++){getline(s,x,',');a[k]=llround(stod(x)*(k==9?10:1));} getline(s,x,','); X.push_back(a);Y.push_back(stoi(x)); } N=X.size(); double T=atof(v[2]); R.seed(atoi(v[3])); for(int a=0;a<13;a++)for(int b=a+1;b<13;b++){Pair p;p.a=a;p.b=b;P.push_back(p);} ll te=0; for(auto&p:P){build(p);te+=p.ev.size();} fprintf(stderr,"N %d events %lld\n",N,te);
 auto t0=chrono::steady_clock::now(); auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();}; int gb=1e9; ll it=0; int runs=0;
 auto rnd=[&](Split&s){ vector<int> g(N); int q=R()%P.size(); s.p=q; Pair&p=P[q]; double th=(R()%1000)/1000.*M_PI,A=cos(th),B=sin(th); vector<double> z; double sx=0,sy=0,mx=0,my=0; for(auto&d:p.pt){mx+=d.first;my+=d.second;} mx/=p.u;my/=p.u; for(auto&d:p.pt){sx+=abs(d.first-mx);sy+=abs(d.second-my);} if(sx==0)sx=1;if(sy==0)sy=1; for(auto&d:p.pt)z.push_back(A*(d.first-mx)/sx+B*(d.second-my)/sy); auto y=z; sort(y.begin(),y.end()); double cut=y[R()%y.size()]; s.l.resize(p.u); for(int k=0;k<p.u;k++)s.l[k]=z[k]<=cut; };
 auto cd=[&](Tree&t){ int bad=0; while(bad<7){ int ns[7]={0,1,2,3,4,5,6}; shuffle(ns,ns+7,R); bool im=false; for(int n:ns){int e=t.err; opt(t,n,0); if(t.err<e){im=true;} if(el()>T)return;} if(!im)break; } };
 while(el()<T){ runs++; Tree t; for(int n=0;n<7;n++)rnd(t.s[n]); eval(t); for(int n=0;n<7;n++)opt(t,n,8); cd(t); Tree b=t; double tmp=2.5; int st=0; while(el()<T&&st<250){ it++; Tree n=t; int k=1+R()%3; for(int z=0;z<k;z++){int m=R()%7; if(R()%3==0)rnd(n.s[m]),eval(n); else opt(n,m,4+R()%25);} for(int m:{3,4,5,6})opt(n,m,0); cd(n); tmp=0.4+2.5*pow(0.985,st); if(n.err<=t.err||exp((t.err-n.err)/tmp)*1e9>R()%1000000000)t=n; if(t.err<b.err){b=t;st=0;}else st++;
   if(b.err<gb){gb=b.err; fprintf(stderr,"t=%.0f run %d it %lld best %d\n",el(),runs,it,gb); ofstream o(v[4]); o<<gb<<"\n"; for(int n=0;n<7;n++){o<<P[b.s[n].p].a<<" "<<P[b.s[n].p].b; for(int i=0;i<N;i++)o<<" "<<(int)L(b,n,i); o<<"\n";} for(int f=0;f<8;f++)o<<b.lab[f]<<" "; o<<"\n"; } }
  fprintf(stderr,"run %d ends at %d (t=%.0f it %lld)\n",runs,b.err,el(),it); }
 fprintf(stderr,"final %d runs %d it %lld\n",gb,runs,it); }
