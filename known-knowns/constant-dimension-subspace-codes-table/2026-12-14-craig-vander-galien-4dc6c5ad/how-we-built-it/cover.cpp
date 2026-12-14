// As in the ternary construction each spread has a private coordinate chart.
// Keep one line at each vertex, using a bitset of forbidden shifts per direction.
#include "field.hpp"
using Bits=uint64_t;
Bits ban[730][730][12];
struct Entry{int c,z,w,s;};
int main(int argc,char**argv){
    assert(argc==2);q=atoi(argv[1]);m=5;assert(cin>>f);init();
    int poly;assert(cin>>poly);
    int C=1+q+q*q,R=q*q,words=(U+63)/64;
    for(int l:points(U)){
        int v=plusv(l*q%U,times(poly,l/R));
        for(int s=0;s<U;s++)for(int h=0;h<q;h++)for(int t=0;t<q;t++){
            int x=plusv(s,plusv(times(h,l),times(t,v)));ban[l][s][x/64]|=1ULL<<(x%64);
        }
        assert(nr[v]!=l);
    }
    mt19937 rng(11904);
    vector<vector<int>> coord(C,vector<int>(S,-1));
    for(int c=0;c<C;c++){
        auto& w=coord[c];w[0]=0;vector<int> el{0};
        for(int j=1;j<S;j*=q){
            int v=rng()%S;while(w[v]>=0)v=rng()%S;
            cout<<v<<(j*q==S?'\n':' ');
            for(int h=1;h<q;h++)for(int x=0;x<j;x++){
                int y=plusv(el[x],times(h,v));
                w[y]=j*h+x;el.push_back(y);
            }
        }
    }
    auto pts=points(S);auto B=lines(pts);int N=B.size(),P=pts.size();
    vector<int> pid(S);for(int j=0;j<P;j++)pid[pts[j]]=j;
    vector<array<int,10>> onB(N);
    for(int j=0;j<N;j++){auto v=on(B[j]);for(int i=0;i<=q;i++)onB[j][i]=pid[v[i]];}
    vector<vector<int>> buckets(C*P);vector<Entry> e(N,{-1,0,0,0});
    auto toggle=[&](int i,bool insert){
        for(int j=0;j<=q;j++){
            auto& list=buckets[e[i].c*P+onB[i][j]];
            if(insert)list.push_back(i);
            else {auto it=find(list.begin(),list.end(),i);assert(it!=list.end());*it=list.back();list.pop_back();}
        }
    };
    auto rep=[&](int i,int c,int& z,int& w){
        int a=coord[c][B[i].a],b=coord[c][B[i].b];
        int a0=a%q,a1=a/q%q,b0=b%q,b1=b/q%q;
        int det=sub(times(a0,b1),times(a1,b0));if(!det)return false;
        z=divi(sub(times(b1,a/R),times(a1,b/R)),det);
        w=divi(sub(times(a0,b/R),times(b0,a/R)),det);
        return true;
    };
    vector<int> todo(N);iota(todo.begin(),todo.end(),0);
    long long tries=0,moves=0;
    while(!todo.empty()&&moves<12LL*N){
        int j=rng()%todo.size(),i=todo[j];todo[j]=todo.back();todo.pop_back();
        Entry choice{-1,0,0,0};int best=100000;
        int start=rng()%C;
        vector<int> kick;
        for(int t=0;t<C && best;t++){
            int c=(start+t)%C,z,w;
            if(!rep(i,c,z,w))continue;
            tries++;Bits good[12];fill(good,good+words,~0ULL);
            if(U%64)good[words-1]=(1ULL<<(U%64))-1;
            vector<pair<int,int>> neighbors;
            for(int j=0;j<=q;j++)for(int h:buckets[c*P+onB[i][j]]){
                int l=nr[z==e[h].z?sub(w,e[h].w):sub(z,e[h].z)];assert(l);
                neighbors.emplace_back(l,h);
                auto mask=ban[l][e[h].s];
                for(int u=0;u<words;u++)good[u]&=~mask[u];
            }
            int begin=rng()%words;
            for(int h=0;h<words;h++){
                int a=(begin+h)%words;
                if(good[a]){
                    choice={c,z,w,64*a+__builtin_ctzll(good[a])};best=0;kick.clear();break;
                }
            }
            if(!best)break;
            if(best==1)continue;
            for(int h=0;h<30;h++){
                int s=rng()%U;vector<int> evict;
                for(auto [l,u]:neighbors)if((ban[l][e[u].s][s/64]>>(s%64))&1){
                    evict.push_back(u);if((int)evict.size()>=best)break;
                }
                if((int)evict.size()<best){best=evict.size();choice={c,z,w,s};kick=evict;}
                if(best==1)break;
            }
        }
        assert(choice.c!=-1);
        for(int u:kick){toggle(u,false);e[u].c=-1;todo.push_back(u);}
        moves+=kick.size();e[i]=choice;toggle(i,true);
        if(todo.size()%50000==0)cerr<<"q="<<q<<" todo="<<todo.size()<<" tests="<<tries<<" moves="<<moves<<endl;
    }
    assert(todo.empty());
    for(auto x:e)cout<<x.c<<" "<<x.z<<" "<<x.w<<" "<<x.s<<"\n";
    cerr<<"q="<<q<<" lines="<<N<<" charts="<<C<<" tests="<<tries<<" evictions="<<moves<<endl;
}
