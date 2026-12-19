#include <bits/stdc++.h>
using namespace std;
using U=__uint128_t;
const int N=121;
const U ALL=(U(1)<<N)-1;
U A[N];vector<U> C;
int pc(U t){return __builtin_popcountll((uint64_t)t)+__builtin_popcountll((uint64_t)(t>>64));}
int bit(U t){auto lo=(uint64_t)t;return lo?__builtin_ctzll(lo):64+__builtin_ctzll((uint64_t)(t>>64));}
struct H{size_t operator()(U x)const{return uint64_t(x)^(uint64_t(x>>64)*0xa24baed4963ee407ull);}};
using S=array<int,15>;
mt19937_64 rnd;
vector<S> pool; vector<int> defects;
unordered_set<U,H> seen;
uint64_t leaves=0,passed=0,odd=0,checks=0,wins=0;
int low=121; S pack; U cover,answer;
string out;
U split(U R){
 int pos[121],q[16],n=0;
 for(U t=R;t;t&=t-1){int i=bit(t);q[n]=i;pos[i]=n++;}
 int g[16]={}, edges[N]={}, cnt=0;
 auto mask=[&](U t){int z=0;for(;t;t&=t-1)z|=1<<pos[bit(t)];return z;};
 for(U a:A){
  U t=a&R;int p=pc(t);
  if(p<2)return 0;
  if(p==2){int x=pos[bit(t)];int y=pos[bit(t&(t-1))];g[x]|=1<<y;g[y]|=1<<x;}
  else edges[cnt++]=mask(t);
 }
 vector<array<int,2>> comps;
 int remaining=65535;
 while(remaining){
  int x=__builtin_ctz(remaining), qv[16]={x}, l=1;
  int color[2]={1<<x,0};remaining^=1<<x;
  for(int i=0;i<l;i++){
   int u=qv[i], c=bool(color[1]&(1<<u));
   if(g[u]&color[c]){odd++;return 0;}
   int m=g[u]&remaining;remaining^=m;color[1-c]|=m;
   while(m){qv[l++]=__builtin_ctz(m);m&=m-1;}
  }
  comps.push_back({color[0],color[1]});
 }
 auto rec=[&](auto&&self,int i,int m)->int{
  if(i==(int)comps.size()){
   int s=__builtin_popcount(m);
   if(s<7||s>9)return 0;checks++;
   for(int j=0;j<cnt;j++)if(!(edges[j]&m)||!(edges[j]&(~m)))return 0;
   return m;
  }
  int a=self(self,i+1,m|comps[i][0]);
  return a?a:self(self,i+1,m|comps[i][1]);
 };
 int m=rec(rec,1,comps[0][0]);
 U X=0;for(int i=0;i<16;i++)if(m&(1<<i))X|=U(1)<<q[i];
 return X;
}
void print(ostream& o,U t){for(;t;t&=t-1)o<<bit(t)<<" ";o<<"\n";}
void leaf(U R,int def){
 ++leaves;
 if(def>4)return;
 if(seen.size()>=2000000)seen.clear();
 if(!seen.insert(R).second)return;
 ++passed;
 if(!def){
  answer=split(R);
  if(answer){
   ofstream f(out);for(int j:pack)print(f,C[j]);print(f,answer);print(f,R^answer);
   f.close(); cout<<"SOLVED leaves="<<leaves<<" unique="<<passed<<endl;
   exit(0);
  }
 }
 if(def<low){low=def;cout<<"deficiency="<<def<<" leaves="<<leaves<<endl;}
 if(pool.size()<1800){pool.push_back(pack);defects.push_back(def);return;}
 int j=rnd()%pool.size();
 if(def<=defects[j]||rnd()%21==0){pool[j]=pack;defects[j]=def;}
}
void dfs(const vector<int>& ids, int start, int depth,U R){
 int def=0;for(U a:A)if(pc(a&R)<2){if(++def>4)return;}
 if(depth==15){leaf(R,def);return;}
 for(int j=start;j+(15-depth)<=(int)ids.size();j++){
  int z=ids[j];
  if((C[z]&R)==C[z]){pack[depth]=z;dfs(ids,j+1,depth+1,R^C[z]);}
 }
}
int main(int argc,char**argv){
 uint64_t seed=stoull(argv[1]);rnd.seed(seed);int tries=stoi(argv[2]);out="witness-local-"+to_string(seed)+".txt";
 for(int i=0;i<N;i++)for(int j=0;j<N;j++)if(i!=j&&(i/11==j/11||i%11==j%11||abs(i/11-j/11)==abs(i%11-j%11)))A[i]|=U(1)<<j;
 ifstream in("q11-m1-k7.txt");int x;while(in>>x){U t=U(1)<<x;for(int i=0;i<6;i++){in>>x;t|=U(1)<<x;}C.push_back(t);}
 ifstream p("q11-m1-k7.txt.packing");S s;
 for(int&j:s){U t=0;for(int i=0;i<7;i++){p>>x;t|=U(1)<<x;}j=find(C.begin(),C.end(),t)-C.begin();assert(j<(int)C.size());}pool.push_back(s);defects.push_back(1);
 for(int k=0;k<tries;k++){
  S w=(k%15==0)?s:pool[rnd()%pool.size()];shuffle(w.begin(),w.end(),rnd);
  int d=9+rnd()%5;U R=ALL;
  for(int i=0;i<d;i++){pack[i]=w[i];R^=C[w[i]];}
  vector<int>cand;for(int j=0;j<(int)C.size();j++)if((C[j]&R)==C[j])cand.push_back(j);
  dfs(cand,0,d,R);
  if(k%1000==0)cout<<"window "<<k<<" leaves "<<leaves<<" unique "<<passed<<" odd "<<odd<<" checks "<<checks<<" pool "<<pool.size()<<endl;
 }
 cout<<"END leaves "<<leaves<<" unique "<<passed<<" odd "<<odd<<" checks "<<checks<<endl;
}
