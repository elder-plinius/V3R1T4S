// Deterministic chained ARW/(1,2)-swap searches: each round uses the previous round's best/equal
// rearrangement as its seed.  Writes checkpoint files after every round.  Budgets are iteration counts.
// usage: chainarw n w seedfile outprefix rounds batchiters seed [drop dropevery lossallow]
#include "cwlib.hpp"
#include <iostream>
static inline u64 gosper_next3(u64 x){u64 c=x&-x,r=x+c;return(((r^x)>>2)/c)|r;}
static inline string bitstr3(u64 x,int n){string s(n,'0');for(int i=0;i<n;i++)if((x>>i)&1)s[i]='1';return s;}
static vector<u64> readcode3(const string&fn,int n,int w){ifstream in(fn);string line;vector<u64>z;while(getline(in,line)){size_t h=line.find('#');if(h!=string::npos)line.resize(h);string s;for(char ch:line)if(ch!=' '&&ch!='\t'&&ch!='\r')s+=ch;if((int)s.size()!=n)continue;u64 x=0;bool ok=true;for(int i=0;i<n;i++){if(s[i]=='1')x|=1ULL<<i;else if(s[i]!='0')ok=false;}if(ok&&pc(x)==w)z.push_back(x);}sort(z.begin(),z.end());z.erase(unique(z.begin(),z.end()),z.end());return z;}
static void writeids(const string&fn,const vector<int>&ids,const vector<u64>&masks,int n,const string&hdr){
 vector<int>zz=ids;sort(zz.begin(),zz.end());string tmp=fn+".tmp";ofstream out(tmp);out<<"# "<<hdr<<" | size="<<zz.size()<<"\n";for(int v:zz)out<<bitstr3(masks[v],n)<<"\n";out.close();rename(tmp.c_str(),fn.c_str());
}
int main(int argc,char**argv){
 init_binom();
 if(argc<8){cerr<<"usage: chainarw n w seedfile outprefix rounds batchiters seed [drop dropevery lossallow]\n";return 2;}
 int n=atoi(argv[1]),w=atoi(argv[2]);string seedfn=argv[3],pre=argv[4];int rounds=atoi(argv[5]);long long batch=atoll(argv[6]);u64 seedval=strtoull(argv[7],0,10);int drop=argc>8?atoi(argv[8]):0,dropevery=argc>9?atoi(argv[9]):0,lossallow=argc>10?atoi(argv[10]):0;
 int V=(int)BIN[n][w],deg=w*(n-w);vector<u64>masks(V);u64 xx=(1ULL<<w)-1;for(int i=0;i<V;i++){u64 r=rank_word(xx);masks[r]=xx;if(i+1<V)xx=gosper_next3(xx);}
 string adjfile="/work/data/adj_"+to_string(n)+"_"+to_string(w)+".bin";vector<uint32_t>aa((size_t)V*deg);bool load=false;
 {ifstream in(adjfile,ios::binary);if(in){char magic[8]={0};in.read(magic,8);uint32_t vn,dg;if(in.read((char*)&vn,4)&&in.read((char*)&dg,4)&&vn==(uint32_t)V&&dg==(uint32_t)deg&&string(magic,8)=="CWD4ADJ1"){in.read((char*)aa.data(),(streamsize)aa.size()*4);load=(bool)in;}}}
 if(!load){int ones[64],zeros[64];for(int v=0;v<V;v++){u64 z=masks[v];int no=0,nz=0;for(int b=0;b<n;b++)if((z>>b)&1)ones[no++]=b;else zeros[nz++]=b;int q=0;for(int ai=0;ai<no;ai++){u64 base=z^(1ULL<<ones[ai]);for(int bi=0;bi<nz;bi++)aa[(size_t)v*deg+q++]=(uint32_t)rank_word(base|(1ULL<<zeros[bi]));}if(q!=deg)return 2;}ofstream out(adjfile,ios::binary);out.write("CWD4ADJ1",8);uint32_t vn=V,dg=deg;out.write((char*)&vn,4);out.write((char*)&dg,4);out.write((char*)aa.data(),(streamsize)aa.size()*4);}
 Graph g;g.V=V;g.off.resize(V+1);for(int i=0;i<=V;i++)g.off[i]=i*deg;g.adj.resize((size_t)V*deg);for(size_t i=0;i<aa.size();i++)g.adj[i]=(int)aa[i];
 unordered_map<u64,int>id;id.reserve(V*2);for(int i=0;i<V;i++)id[masks[i]]=i;vector<int>cur;for(u64 z:readcode3(seedfn,n,w))if(id.count(z))cur.push_back(id[z]);
 sort(cur.begin(),cur.end());
 cerr<<"n "<<n<<" w "<<w<<" V "<<V<<" deg "<<deg<<" seed "<<cur.size()<<" rounds "<<rounds<<" batch "<<batch<<"\n";
 mt19937_64 rng(seedval);
 size_t bestsize=cur.size();string bestfile="";
 for(int round=1;round<=rounds;round++){
  vector<int> start=cur;
  if(drop>0&&dropevery>0&&(round%dropevery)==0){
   for(int q=0;q<drop&&!start.empty();q++){int z=(int)(rng()%start.size());start[z]=start.back();start.pop_back();}
  }
  ILS s(g,rng);vector<int>sol=s.run(start,batch);
  sort(sol.begin(),sol.end());
  size_t overlap=0;for(int v:sol)if(binary_search(cur.begin(),cur.end(),v))overlap++;
  bool improved=sol.size()>cur.size();
  if(sol.size()+ (size_t)lossallow >=cur.size())cur=sol;
  string hdr=string("rebuild: src/chainarw ")+to_string(n)+" "+to_string(w)+" "+seedfn+" "+pre+" "+to_string(rounds)+" "+to_string(batch)+" "+to_string(seedval)+" lossallow="+to_string(lossallow)+(drop?" --drop-variants":"")+" | round="+to_string(round);
  writeids(pre+".cur",cur,masks,n,hdr);
  if(cur.size()>bestsize){
   bestsize=cur.size();bestfile=pre+".best";writeids(bestfile,cur,masks,n,hdr+" best");
   cerr<<"round "<<round<<" IMPROVE "<<cur.size()<<" overlap "<<overlap<<"\n";
  }else if(round%10==0||round==1){
   cerr<<"round "<<round<<" size "<<cur.size()<<" overlap "<<overlap<<" best "<<bestsize<<"\n";
  }
  fflush(stderr);
 }
 writeids(pre+".final",cur,masks,n,string("rebuild: src/chainarw ")+to_string(n)+" "+to_string(w)+" "+seedfn+" "+pre+" "+to_string(rounds)+" "+to_string(batch)+" "+to_string(seedval)+" final");
 cerr<<"RESULT best "<<bestsize<<" final "<<cur.size()<<" rounds "<<rounds<<"\n";
 return 0;
}
