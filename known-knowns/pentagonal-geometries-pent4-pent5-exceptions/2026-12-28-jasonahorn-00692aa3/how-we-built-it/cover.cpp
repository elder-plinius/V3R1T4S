// Orbit exact cover of the residual graph, then a lift to parallel classes.
#include <bits/stdc++.h>
using namespace std;
using U=uint64_t;using M=__uint128_t;using A=array<int,3>;
int rot(int i,int j=1){return i/3*3+(i+j)%3;}
A turn(A a,int d){for(auto &x:a)x=rot(x,d);sort(a.begin(),a.end());return a;}
int pc(U x){return __builtin_popcountll(x);}int lo(U x){return __builtin_ctzll(x);}U bit(int x){return U(1)<<x;}
int low(M x){return U(x)?lo(U(x)):64+lo(U(x>>64));}M one(int x){return M(1)<<x;}
const int n=33, ALL=(1<<11)-1;
struct R{A a;int len,group,sum;M cols;U m[3];};
struct Lift{
 U G[n]={},F[n]={};int E[n][n],ec=0;vector<R> R0;vector<int> adj[88];int live[88]={},disabled[512]={};
 vector<int> chosen; vector<R> q; vector<vector<A>> answer;U singles,by[11];vector<U> fc,fixeds;long long nodes=0,raw=0,tests=0,splits=0,phase=0,branches=0; long long hist[12]={}; int idx; long long maxNodes;bool interrupted=false;
 long long maxRaw;string prefix;bool verbose=false;
 void edge(int x,int y){G[x]|=bit(y);G[y]|=bit(x);}
 bool safe(int x,int y){if((G[x]&bit(y)) || G[x]&G[y])return false;for(U a=G[x];a;a&=a-1)if(G[lo(a)]&G[y])return false;return true;}
 bool gen(int seed,int doubles){
  mt19937 rng(seed);vector<pair<int,int>> p;for(int x=0;x<11;x++)for(int y=0;y<x;y++)p.emplace_back(x,y);
  for(int trial=0;trial<10000;trial++){
   fill(G,G+n,0);shuffle(p.begin(),p.end(),rng);
   auto link=[&](int x,int y,int d){for(int j=0;j<3;j++)edge(3*x+j,3*y+(j+d)%3);};
   for(int d=0;d<doubles;d++){link(2*d,2*d+1,0);link(2*d,2*d+1,1);}
   for(auto [x,y]:p){if(pc(G[3*x])==4||pc(G[3*y])==4||(x<2*doubles && y==x-1 && x%2)) continue;
    A a={0,1,2};shuffle(a.begin(),a.end(),rng);for(int d:a)if(safe(3*x,3*y+d)){link(x,y,d);break;}}
   if(all_of(G,G+n,[](U x){return pc(x)==4;}))return true;
  }return false;
 }
 void load(string path){ifstream f(path);for(int i=0;i<n;i++)for(int j=0;j<4;j++){int a;f>>a;assert(f);edge(i,a);}}
 void setup(){
  memset(E,-1,sizeof E);for(int i=0;i<n;i++){
   assert(pc(G[i])==4);U seen=G[i]|bit(i);for(U a=G[i];a;a&=a-1){int j=lo(a);assert(G[rot(i)]&bit(rot(j)));seen|=G[j];}assert(pc(seen)==17);F[i]=(bit(n)-1)^seen;
  }
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if((F[i]&bit(j))&&E[i][j]<0){for(int d=0;d<3;d++){int x=rot(i,d),y=rot(j,d);E[x][y]=E[y][x]=ec;}ec++;}assert(ec==88);
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(E[i][j]>=0)for(int k=j+1;k<n;k++)if(E[i][k]>=0&&E[j][k]>=0){
    A a{i,j,k};if(turn(a,1)<a||turn(a,2)<a)continue;
    R r{};r.a=a;r.len=(turn(a,1)==a?1:3);r.cols=one(E[i][j])|one(E[i][k])|one(E[j][k]);r.sum=(i+j+k)%3;r.group=(1<<(i/3))|(1<<(j/3))|(1<<(k/3));
    if(pc(r.cols)+pc(r.cols>>64)!=r.len)continue;
    for(int d=0;d<3;d++)for(int t:a)r.m[d]|=bit(rot(t,d));
    for(M h=r.cols;h;h&=h-1){int c=low(h);adj[c].push_back(R0.size());live[c]++;}R0.push_back(r);
  }assert(R0.size()<512);
 }
 void addFixed(U z){vector<A> ts;for(;z;z&=z-1){auto&r=q[lo(z)];for(int d=0;d<r.len;d++)ts.push_back(turn(r.a,d));}assert(ts.size()==11);answer.push_back(ts);}
 int paint[45];
 bool colour(U left,U used0,U used1,bool two){
  branches++;
  if(!left){assert(pc(used0)==33&&(!two||pc(used1)==33));return true;}
  int ix=-1,least=9,opts=0;U can0=used0,can1=used1;
  for(U z=left;z;z&=z-1){int i=lo(z);R &r=q[i];int o=0;
    for(int d=0;d<3;d++){
     U t=r.m[d];if(!(used0&t)){o|=1<<d;can0|=t;}
     if(two&&!(used1&t)){o|=8<<d;can1|=t;}
    }
    if(!o)return false;
    if(pc(o)<least){ix=i;opts=o;least=pc(o);}
  }
  if(pc(can0)!=33 || (two&&pc(can1)!=33))return false;
  if(!used0)opts&=1;else if(!used1)opts&=15;
  for(;opts;opts&=opts-1){int t=lo(opts);paint[ix]=t;U m=q[ix].m[t%3];if(colour(left^bit(ix),used0|(t<3?m:0),used1|(t>=3?m:0),two))return true;}
  return false;
 }
 bool move(U left){
  assert(pc(left)==22||pc(left)==11);splits++;int sum=0;for(U z=left;z;z&=z-1)sum+=q[lo(z)].sum;if(sum%3)return false;
  phase++;bool two=pc(left)==22;if(!colour(left,0,0,two))return false;
  for(U z:fixeds)addFixed(z);
  for(int c=0;c<(two?2:1);c++)for(int d=0;d<3;d++){
   vector<A>ts;for(U z=left;z;z&=z-1){int i=lo(z);if(paint[i]/3==c)ts.push_back(turn(q[i].a,paint[i]%3+d));}assert(ts.size()==11);answer.push_back(ts);
  }
  return true;
 }
 void generateFixed(int remaining,U used){
  if(!remaining){fc.push_back(used);return;}
  int i=lo(remaining);for(U z=by[i];z;z&=z-1){int j=lo(z);int h=q[j].group;if((h&remaining)==h)generateFixed(remaining^h,used|bit(j));}
 }
 bool chooseFixed(U left,int need,int ii){
  if(need==0)return move(left);
  if(pc(left&singles)<2*need)return false;
  for(int j=ii;j<(int)fc.size();j++){U h=fc[j];if(h&~left)continue;
    int sv=pc((left^h)&singles);if(sv<2*(need-1)||(!sv&&need>1)||(need==1&&sv))continue;
    fixeds.push_back(h);if(chooseFixed(left^h,need-1,j+1))return true;fixeds.pop_back();
  }
  return false;
 }
 bool resolve(){raw++;q.clear();singles=0;fc.clear();fixeds.clear();fill(by,by+11,0);
  for(int r:chosen){auto &t=R0[r];int i=q.size();if(t.len==1)singles|=bit(i);if(pc(t.group)==t.len)for(U z=t.group;z;z&=z-1)by[lo(z)]|=bit(i);q.push_back(t);}
  hist[pc(singles)]++;if(pc(singles)<4)return false;
  tests++;generateFixed(ALL,0);if(fc.size()<2)return false;
  if(chooseFixed(bit(q.size())-1,2,0))return true;
  return pc(singles)==10&&chooseFixed(bit(q.size())-1,5,0);
 }
 bool cover(M left,int v){
  if(++nodes>maxNodes||raw>=maxRaw){interrupted=true;return false;}
  if(!left)return resolve();
  int best=999,c=-1;
  for(M z=left;z;z&=z-1){int j=low(z);if(live[j]<best){best=live[j];c=j;if(!best)return false;}}
  for(int i:adj[c])if(!disabled[i]){
   auto &r=R0[i];chosen.push_back(i);
   for(M z=r.cols;z;z&=z-1)for(int t:adj[low(z)])if(++disabled[t]==1)for(M a=R0[t].cols;a;a&=a-1)--live[low(a)];
   if(cover(left^r.cols,v+(r.len==1)))return true;
   for(M z=r.cols;z;z&=z-1)for(int t:adj[low(z)])if(--disabled[t]==0)for(M a=R0[t].cols;a;a&=a-1)++live[low(a)];
   chosen.pop_back();if(interrupted)return false;
  }return false;
 }
 void save(){
  assert(answer.size()==8);ofstream ff(prefix+".lines"),gg(prefix+".graph"),mm(prefix+".lift");
  for(int i=0;i<41;i++){
   U b=i<33?G[i]:i<37?U(15)<<37:U(15)<<33;
   for(U z=b;z;z&=z-1)gg<<lo(z)<<((z&(z-1))?' ':'\n');
   if(i<33||i==33||i==37)for(U z=b;z;z&=z-1)ff<<lo(z)<<((z&(z-1))?' ':'\n');
  }
  for(int i=0;i<8;i++)for(auto t:answer[i]){for(int x:t)ff<<x<<' ';ff<<33+i<<'\n';}
  for(U z:fixeds)mm<<"fixed-mask "<<z<<'\n';
  for(int i=0;i<(int)q.size();i++){auto a=q[i].a;mm<<i<<' '<<a[0]<<' '<<a[1]<<' '<<a[2]<<' '<<q[i].len<<' ';bool f=false;for(U z:fixeds)if(z&bit(i))f=true;if(f)mm<<"fixed\n";else mm<<paint[i]<<'\n';}
  ff.close();gg.close();mm.close();assert(ff&&gg&&mm);
 }
};
int main(int argc,char**argv){assert(argc>=7);int begin=stoi(argv[1]),end=stoi(argv[2]),dbl=stoi(argv[3]);auto t=chrono::steady_clock::now();long long sn=0,sr=0;int capped=0;
 for(int seed=begin;seed<end;seed++){
  Lift x;x.idx=seed;x.prefix=argv[6];x.maxNodes=stoll(argv[4]);x.maxRaw=stoll(argv[5]);if(argc==8)x.load(argv[7]);else assert(x.gen(seed,dbl));x.setup();bool win=x.cover(one(88)-1,0);sn+=x.nodes;sr+=x.raw;capped+=int(x.interrupted);
  if(win)x.save();
  if(win||seed-begin<10||seed%100==0||x.interrupted){cout<<"seed "<<seed<<" rows "<<x.R0.size()<<" nodes "<<x.nodes<<" decompositions "<<x.raw<<" hist1,4,7,10 "<<x.hist[1]<<','<<x.hist[4]<<','<<x.hist[7]<<','<<x.hist[10]<<" tests "<<x.tests<<" splits "<<x.splits<<" phase "<<x.phase<<" branches "<<x.branches<<" capped "<<x.interrupted<<" win "<<win<<" elapsed "<<chrono::duration<double>(chrono::steady_clock::now()-t).count()<<endl;}
  if(win){cout<<"CANDIDATE "<<x.prefix<<" seed="<<seed<<" (stop, not checked)"<<endl;return 0;}
 }
 cout<<"end "<<end<<" nodes "<<sn<<" raw "<<sr<<" capped "<<capped<<endl;
}
