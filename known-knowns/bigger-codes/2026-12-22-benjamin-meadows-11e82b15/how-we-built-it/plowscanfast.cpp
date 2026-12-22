// Parallel exact scan of all weight-w words whose conflict sets against a code have size <= maxc.  Includes arity-zero words: neutral recombination can expose direct additions, so maximality must not be assumed.
// Deterministic: threads scan fixed contiguous rank intervals and output is concatenated in rank order,
// byte-identical to lowscan's Gosper-order output when using the same input.
// usage: plowscanfast n d w codefile outfile maxc threads
#include <bits/stdc++.h>
using namespace std;
using u64=unsigned long long; using u32=uint32_t;
static inline int pc(u64 x){return __builtin_popcountll(x);}
static inline u64 mix64p(u64 x){x+=0x9e3779b97f4a7c15ULL;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;return x^(x>>31);}
static vector<u64> readcodep(const char*path,int n,int w){
    ifstream in(path);if(!in){fprintf(stderr,"cannot open %s\n",path);exit(2);}vector<u64>a;string line;
    while(getline(in,line)){if(line.empty()||line[0]=='#')continue;string s;for(char c:line)if(c=='0'||c=='1')s.push_back(c);if((int)s.size()!=n)continue;u64 x=0;for(int i=0;i<n;i++)if(s[i]=='1')x|=1ULL<<i;if(pc(x)==w)a.push_back(x);}
    sort(a.begin(),a.end());a.erase(unique(a.begin(),a.end()),a.end());return a;
}
struct Rec{u64 x;unsigned char c;array<u32,16> ow;};
int main(int argc,char**argv){
    if(argc!=8){fprintf(stderr,"usage: plowscanfast n d w codefile outfile maxc threads\n");return 2;}
    int n=atoi(argv[1]),d=atoi(argv[2]),w=atoi(argv[3]),maxc=atoi(argv[6]),T=atoi(argv[7]);
    int r=w-d/2+1;
    if(w-r!=3){fprintf(stderr,"this scanner expects w-r=3 (even d=8)\n");return 2;}
    if(T<1||T>64){fprintf(stderr,"bad thread count\n");return 2;}
    vector<u64> code=readcodep(argv[4],n,w); int M=code.size();
    unordered_set<u64> inco(code.begin(),code.end());
    u64 choosew=1;for(int i=1;i<=r;i++)choosew=choosew*(w-i+1)/i;
    // Direct sparse-owner table indexed by the raw r-subset bitmask.  n<=28 in this lane,
    // so even n=28 costs only 512 MiB as uint16_t and replaces hundreds of millions of
    // hash probes per scan with single memory lookups.  Owner zero is stored as one.
    if(n>28){fprintf(stderr,"plowscanfast expects n<=28\n");return 2;}
    if(M>=65535){fprintf(stderr,"too many owners for uint16 table\n");return 2;}
    vector<uint16_t> ownertab;
    try{ownertab.assign(1ULL<<n,0);}catch(const bad_alloc&){fprintf(stderr,"owner table allocation failed\n");return 2;}
    for(int i=0;i<M;i++){
        u64 x=code[i];int pos[64],np=0;while(x){pos[np++]=__builtin_ctzll(x);x&=x-1;}
        if(np!=w){fprintf(stderr,"bad input weight\n");return 3;}
        for(int a=0;a<w;a++)for(int b=a+1;b<w;b++)for(int cc=b+1;cc<w;cc++){
            u64 s=code[i]^(1ULL<<pos[a])^(1ULL<<pos[b])^(1ULL<<pos[cc]);
            uint16_t &slot=ownertab[(size_t)s];
            if(slot){fprintf(stderr,"duplicate subset owner: input is not a valid code\n");exit(3);}
            slot=(uint16_t)(i+1);
        }
    }
    // total number of combinations and rank inverse for Gosper/colex order.
    u64 total=1;for(int i=1;i<=w;i++)total=total*(n-i+1)/i;
    vector<vector<Rec>> outrec(T);vector<vector<long long>> hists(T,vector<long long>(maxc+2,0));vector<long long> scanc(T,0);
    #pragma omp parallel for num_threads(T) schedule(static)
    for(int ti=0;ti<T;ti++){
        u64 start=total*ti/T,end=total*(ti+1)/T;
        // unrank in colex order, identical to increasing numeric order for fixed weight.
        u64 r=start,x=0;int p=n-1;
        for(int i=w;i>=1;i--){
            while(p>=0){
                u64 bc=1;for(int j=1;j<=i;j++)bc=bc*(p-j+2)/j; // C(p+1? adjusted below is not used; replaced next line)
                // cwlib unrank uses C(p,i); recompute exactly.
                bc=1;for(int j=1;j<=i;j++)bc=bc*(p-j+1)/j;
                if(bc<=r)break;
                p--;
            }
            u64 bc=1;for(int j=1;j<=i;j++)bc=bc*(p-j+1)/j;
            x|=1ULL<<p;r-=bc;p--;
        }
        // Validate by rank once in debug-independent cheap way: scan is contiguous and bounded by count even if this failed.
        vector<u32> mark(M,0);u32 stamp=0;
        for(u64 rank=start;rank<end;rank++){
            scanc[ti]++;stamp++;int c=0;u32 owv[16];
            int pos[64],np=0;u64 xx=x;while(xx){pos[np++]=__builtin_ctzll(xx);xx&=xx-1;}
            for(int a=0;a<w&&c<=maxc;a++)for(int b=a+1;b<w&&c<=maxc;b++)for(int cc=b+1;cc<w&&c<=maxc;cc++){
                u64 s=x^(1ULL<<pos[a])^(1ULL<<pos[b])^(1ULL<<pos[cc]);
                u32 z=ownertab[(size_t)s];
                if(z){z--;if(mark[z]!=stamp){mark[z]=stamp;if(c<16)owv[c]=z;c++;}}
            }
            if(c<=maxc){
                hists[ti][c]++;
                if(!inco.count(x)){
                    Rec rr{};rr.x=x;rr.c=(unsigned char)c;for(int i=0;i<c&&i<16;i++)rr.ow[i]=owv[i];outrec[ti].push_back(rr);
                }
            }else hists[ti][maxc+1]++;
            if(rank+1<end){
                u64 lo=x&-x,rr2=x+lo;if(rr2==0)break;u64 nx=(((rr2^x)>>2)/lo)|rr2;
                if((n<64&&(nx>>n))||nx<=x)break;x=nx;
            }
        }
    }
    size_t kept=0;for(int i=0;i<T;i++)kept+=outrec[i].size();
    string tmp=string(argv[5])+".tmp";ofstream out(tmp);
    out<<"# lowscan: src/plowscanfast "<<argv[1]<<" "<<argv[2]<<" "<<argv[3]<<" "<<argv[4]<<" "<<argv[5]<<" "<<argv[6]<<" "<<argv[7]<<" | exact scanned="<<total<<" codeM="<<M<<"\n";
    for(int ti=0;ti<T;ti++)for(const Rec&z:outrec[ti]){
        for(int b=0;b<n;b++)out<<(((z.x>>b)&1)?'1':'0');
        out<<' '<<(int)z.c;for(int j=0;j<(int)z.c;j++)out<<' '<<z.ow[j];out<<'\n';
    }
    out.close();if(rename(tmp.c_str(),argv[5])){perror("rename");return 1;}
    long long scanned=0;for(long long z:scanc)scanned+=z;
    printf("scanned %lld codeM %d kept %zu hist",scanned,M,kept);
    for(int c=0;c<=maxc+1;c++){long long z=0;for(int ti=0;ti<T;ti++)z+=hists[ti][c];printf(" %lld",z);}
    printf("\n");return 0;
}
