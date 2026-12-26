#define LIB
#include "../../structure/code/probe.cpp"
#include <cassert>
#include <string>
int rot(int x){return x%12*12+11-x/12;}
int idx[144],rep[36];B A[144],part[20];
int price(B b){B u;while(b.first()>=0){int v=b.first();u=u|A[v];B t;t.add(v);b=b-t;}return 144-u.count();}
U orbit(B b){
 U t=0;for(int i=0;i<144;i++)if(b.has(i))t|=1ULL<<idx[i];
 return t;
}
B turn(B b){
 B t;for(int i=0;i<144;i++)if(b.has(i))t.add(rot(i));return t;
}
void put(int d,B t){for(int i=0;i<4;i++,t=turn(t))part[4*d+i]=t;}
struct Row{U mask;B team;int val;};
vector<Row> s,e;
map<U,B> fix1,fix2;
long long counts[20],leaves,covers;
int best=999;string root;int cap;
void record(int n,int p){
 if(n==20&&p>=best)return;
 B used;int k=0;
 for(int i=0;i<n;i++){assert(!(part[i]*used));used=used|part[i];k+=price(part[i]);}
 assert(k==p&&used.count()==144);
 if(n==20)best=k;
 string file=root+to_string(n);
 FILE*f=fopen((file+".tmp").c_str(),"w");
 for(int x=0;x<144;x++)for(int i=0;i<n;i++)if(part[i].has(x))fprintf(f,"%d%c",i,x%12==11?'\n':' ');
 fclose(f);rename((file+".tmp").c_str(),(file+".txt").c_str());
 printf("record k %d p %d leaves %lld\n",n,p,leaves);fflush(stdout);
}
B opts[8][4],optA[8][4];
void orient(int d,B u,B t,int cost){
 if(4*cost>=best)return;
 if(d==8){leaves++;int p=4*(cost+144-u.count());if(p<best){put(4,t);record(20,p);}return;}
 for(int i=0;i<(d?4:1);i++)orient(d+1,u|optA[d][i],t|opts[d][i],cost);
}
void walk20(int d,int j,U used,int p){
 counts[d]++;
 if(d==4){
   int q=0;
   for(int i=0;i<36;i++)if(!((used>>i)&1)){
     int v=rep[i];for(int a=0;a<4;a++,v=rot(v)){opts[q][a]={};opts[q][a].add(v);optA[q][a]=A[v];}
     q++;
   }
   assert(q==8);orient(0,{}, {},p);return;
 }
 for(int i=j;i<s.size();i++){
    auto &z=s[i];
    if(p+z.val*(4-d)>cap||4*(p+z.val*(4-d))>=best)break;
    if(!(z.mask&used)){put(d,z.team);walk20(d+1,i+1,used|z.mask,p+z.val);}
 }
}
void walk19(){
 U full=(1ULL<<36)-1;
 for(int i=0;i<s.size()&&!s[i].val;i++)for(int j=0;j<i;j++)if(!(s[i].mask&s[j].mask)){
   put(0,s[i].team);put(1,s[j].team);U used=s[i].mask|s[j].mask;
   vector<int> w;for(int x=0;x<e.size();x++)if(!(used&e[x].mask))w.push_back(x);
   for(int u:w)for(int v:w)if(u<v&&!(e[u].mask&e[v].mask)){
      counts[8]++;U left=full^(used|e[u].mask|e[v].mask);
      for(auto&[m,t]:fix1)if((m&left)==m&&fix2.count(left^m)){
         covers++;if(covers>1)continue;
         put(2,e[u].team);put(3,e[v].team);
         part[16]=t;part[17]=fix2[left^m];part[18]=turn(part[17]);record(19,0);
      }
   }
 }
 printf("19 pair supports %lld complete supports %lld\n",counts[8],covers);
}
int main(int argc,char**argv){
 root=argv[1];cap=atoi(argv[2]);int q=0;
 for(int x=0;x<144;x++){
    if(min({x,143-x,rot(x),143-rot(x)})==x){
      int v=x;rep[q]=x;
      for(int j=0;j<4;j++,v=rot(v))idx[v]=q;
      q++;
    }
    for(int y=0;y<144;y++)if(x!=y&&(x/12==y/12||x%12==y%12||abs(x/12-y/12)==abs(x%12-y%12)))A[x].add(y);
 }
 assert(q==36);
 map<U,Row> dict;
 for(auto b:read("attempts/local/wide",7)){
    int p=price(b);if(p>cap)continue;
    U m=orbit(b);if(__builtin_popcountll(m)!=7)continue;
    if(!dict.count(m)||dict[m].val>p)dict[m]={m,b,p};
 }
 for(auto &[m,z]:dict)s.push_back(z);
 sort(s.begin(),s.end(),[](Row a,Row b){return a.val!=b.val?a.val<b.val:a.mask<b.mask;});
 dict.clear();
 for(auto b:eight){
   U m=orbit(b);int t=__builtin_popcountll(m);
   if(t==8)dict[m]={m,b,0};
   if(t==2)fix1[m]=b;
   if(t==4&&!(turn(b)*b))fix2[m]=b;
 }
 for(auto &[m,z]:dict)e.push_back(z);
 printf("sevens %zu eights %zu invariant %zu pairs %zu\n",s.size(),e.size(),fix1.size(),fix2.size());fflush(stdout);
 walk19();fflush(stdout);walk20(0,0,0,0);
 printf("20 best %d nodes",best);for(int j=0;j<=4;j++)printf(" %lld",counts[j]);printf(" leaves %lld\n",leaves);
}
