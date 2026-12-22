// Rank scan rows by the optimistic one-hub unit-gadget potential used in gadgetscanx.
// This is only a heuristic ordering for hubcampaign, not a proof.  Output is deterministic.
// usage: hubrank n d w base low outfile hubmin maxlen maxcomb maxcycles topk
#include <bits/stdc++.h>
using namespace std;
using u64=unsigned long long;
static inline int pc(u64 x){return __builtin_popcountll(x);}
struct Row{u64 x;int c;vector<int>ow;};
struct Gadget{vector<int>vs,ids;int kind;};
static vector<u64> readbase(const char*path,int n,int w){
    ifstream in(path);if(!in){fprintf(stderr,"cannot open base\n");exit(2);}
    vector<u64>a;string l;
    while(getline(in,l)){
        if(l.empty()||l[0]=='#')continue;string z;for(char c:l)if(c=='0'||c=='1')z.push_back(c);
        if((int)z.size()!=n)continue;u64 x=0;for(int i=0;i<n;i++)if(z[i]=='1')x|=1ULL<<i;if(pc(x)==w)a.push_back(x);
    }
    sort(a.begin(),a.end());a.erase(unique(a.begin(),a.end()),a.end());return a;
}
int main(int argc,char**argv){
    if(argc<12){fprintf(stderr,"usage: hubrank n d w base low outfile hubmin maxlen maxcomb maxcycles topk\n");return 2;}
    int n=atoi(argv[1]),d=atoi(argv[2]),w=atoi(argv[3]),q=w-d/2,hubmin=atoi(argv[7]),maxlen=atoi(argv[8]);
    long long maxcomb=atoll(argv[9]),maxcycles=atoll(argv[10]);int topk=atoi(argv[11]);
    auto base=readbase(argv[4],n,w);int M=base.size();unordered_set<u64> inb(base.begin(),base.end());
    vector<Row>rows;ifstream in(argv[5]);if(!in){fprintf(stderr,"cannot open low\n");return 2;}string line;
    while(getline(in,line)){
        if(line.empty()||line[0]=='#')continue;istringstream ss(line);string z;int c;if(!(ss>>z>>c)||c<1||c>30)continue;
        vector<int>ow(c);bool ok=true;for(int i=0;i<c;i++)if(!(ss>>ow[i]))ok=false;
        if(!ok||(int)z.size()!=n)continue;u64 x=0;for(int i=0;i<n;i++)if(z[i]=='1')x|=1ULL<<i;if(pc(x)!=w||inb.count(x))continue;
        for(int o:ow)if(o<0||o>=M)ok=false;if(ok)rows.push_back({x,c,ow});
    }
    int P=rows.size();auto comp=[&](int a,int b){return pc(rows[a].x&rows[b].x)<=q;};
    unordered_map<long long,vector<int>>pairlabels;vector<set<int>>nbrset(M);
    for(int i=0;i<P;i++)if(rows[i].c==2){
        int a=rows[i].ow[0],b=rows[i].ow[1];if(a>b)swap(a,b);long long key=(long long)a*M+b;
        pairlabels[key].push_back(i);nbrset[a].insert(b);nbrset[b].insert(a);
    }
    vector<int>verts;vector<vector<int>>adj0(M);
    for(int v=0;v<M;v++)if(!nbrset[v].empty()){verts.push_back(v);adj0[v]=vector<int>(nbrset[v].begin(),nbrset[v].end());}
    vector<vector<int>>cycles;bool cyctrunc=false;long long dfsnodes=0;
    for(int s:verts){
        vector<int>path(1,s);vector<char>inp(M,0);inp[s]=1;
        function<void(int)>dfs=[&](int u){
            if(maxcycles&&(long long)cycles.size()>=maxcycles){cyctrunc=true;return;}dfsnodes++;
            for(int v:adj0[u]){
                if(v==s&&(int)path.size()>=3){if(path[1]<path.back())cycles.push_back(path);}
                else if(v>s&&!inp[v]&&(int)path.size()<maxlen){inp[v]=1;path.push_back(v);dfs(v);path.pop_back();inp[v]=0;if(cyctrunc)return;}
            }
        };
        dfs(s);if(cyctrunc)break;
    }
    vector<Gadget>gadgets;bool trunccomb=false;
    for(auto&cyc:cycles){
        int L=cyc.size();vector<vector<int>>lists(L);bool nonempty=true;
        for(int i=0;i<L;i++){
            int a=cyc[i],b=cyc[(i+1)%L];if(a>b)swap(a,b);auto it=pairlabels.find((long long)a*M+b);
            if(it==pairlabels.end()){nonempty=false;break;}lists[i]=it->second;sort(lists[i].begin(),lists[i].end());
        }
        if(!nonempty)continue;vector<int>chosen;
        function<void(int)>rec=[&](int k){
            if(maxcomb&&(long long)gadgets.size()>=maxcomb){trunccomb=true;return;}
            if(k==L){gadgets.push_back({cyc,chosen,2});return;}
            for(int cid:lists[k]){
                bool ok=true;for(int z:chosen)if(!comp(cid,z)){ok=false;break;}
                if(ok){chosen.push_back(cid);rec(k+1);chosen.pop_back();if(trunccomb)return;}
            }
        };
        rec(0);if(trunccomb)break;
    }
    for(int i=0;i<P;i++)if(rows[i].c==1)gadgets.push_back({rows[i].ow,{i},1});
    for(int i=0;i<P;i++)if(rows[i].c==2)gadgets.push_back({rows[i].ow,{i},3});
    vector<vector<int>>incg(M);
    for(int gi=0;gi<(int)gadgets.size();gi++){
        vector<int>vv=gadgets[gi].vs;sort(vv.begin(),vv.end());vv.erase(unique(vv.begin(),vv.end()),vv.end());
        for(int v:vv)incg[v].push_back(gi);
    }
    struct R{int pot,leafowners,ngad,hi,c;};vector<R>rank;long long evaluated=0;
    for(int hi=0;hi<P;hi++)if(rows[hi].c>=hubmin){
        vector<int>H=rows[hi].ow;vector<char>inH(M,0);for(int o:H)inH[o]=1;
        vector<int>gsetv;vector<char>ing(gadgets.size(),0);
        for(int o:H)for(int gi:incg[o]){
            if(ing[gi])continue;bool ok=true;for(int id:gadgets[gi].ids)if(!comp(hi,id)){ok=false;break;}
            if(ok){ing[gi]=1;gsetv.push_back(gi);}
        }
        int pot=1-(int)H.size(),leafowners=0,ng=0;
        for(int o:H){bool leaf=false;for(int gi:incg[o])if(ing[gi]&&gadgets[gi].kind==1)leaf=true;if(leaf)leafowners++;}
        for(int gi:gsetv){
            int newout=0;vector<int>vv=gadgets[gi].vs;sort(vv.begin(),vv.end());vv.erase(unique(vv.begin(),vv.end()),vv.end());
            for(int v:vv)if(!inH[v])newout++;int delta=(int)gadgets[gi].ids.size()-newout;
            if(delta>0){pot+=delta;ng++;}
        }
        rank.push_back({pot,leafowners,ng,hi,rows[hi].c});evaluated++;
    }
    sort(rank.begin(),rank.end(),[](const R&a,const R&b){
        if(a.pot!=b.pot)return a.pot>b.pot;if(a.leafowners!=b.leafowners)return a.leafowners>b.leafowners;
        if(a.ngad!=b.ngad)return a.ngad>b.ngad;return a.hi<b.hi;
    });
    ofstream out(argv[6]);out<<"# hubrank";for(int i=1;i<argc;i++)out<<' '<<argv[i];out<<"\n";
    int lim=topk?min<int>(topk,(int)rank.size()):(int)rank.size();
    for(int i=0;i<lim;i++){
        auto z=rank[i];out<<z.hi<<' '<<rows[z.hi].c<<' '<<z.pot<<' '<<z.leafowners<<' '<<z.ngad<<' ';
        for(int b=0;b<n;b++)out<<(((rows[z.hi].x>>b)&1)?'1':'0');out<<"\n";
    }
    int bestp=rank.empty()?-999:rank[0].pot;
    printf("HUBRANK rows %d hubs %lld cycles %zu gadgets %zu bestpot %d trunc %d cyctrunc %d\n",P,evaluated,cycles.size(),gadgets.size(),bestp,(int)trunccomb,(int)cyctrunc);
    return 0;
}
