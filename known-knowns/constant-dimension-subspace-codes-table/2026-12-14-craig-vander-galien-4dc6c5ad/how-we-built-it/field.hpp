// Values are polynomial-basis digits, first coordinate least significant.
#include <bits/stdc++.h>
using namespace std;
int q,m,S,U,f,addf[10][10],mul[10][10],negf[10],A[730][730],L[60000],E[120000],nr[60000],neg[60000],fr[60000];
int plusv(int a,int b){return A[a%U][b%U]+U*A[a/U][b/U];}
int sub(int a,int b){return plusv(a,neg[b]);}
inline int times(int a,int b){return a&&b?E[L[a]+L[b]]:0;}
int divi(int a,int b){assert(b);return a?E[L[a]+S-1-L[b]]:0;}
int alt(int a,int x){return sub(times(a,E[L[x]*q%(S-1)]),times(x,E[L[a]*q%(S-1)]));}
void init(){
    U=q*q*q;S=m==3?U:U*q*q;
    for(int a=0;a<q;a++)for(int b=0;b<q;b++){
        int s=(a+b)%q,t=a*b%q;
        if(q==4){s=a^b;t=a&&b?1+(a+b-2)%3:0;}else if(q==8){
            s=a^b;t=0;
            for(int i=b,j=a;i;i>>=1,j=(j*2)^((j&4)?11:0))if(i&1)t^=j;
        }else if(q==9){
            s=(a%3+b%3)%3+3*((a/3+b/3)%3);
            t=(a%3*(b%3)+2*(a/3)*(b/3))%3+3*((a%3*(b/3)+b%3*(a/3))%3);
        }
        addf[a][b]=s;mul[a][b]=t;if(!s)negf[a]=b;
    }
    for(int a=0;a<U;a++)for(int b=0;b<U;b++)for(int h=1;h<U;h*=q)
        A[a][b]+=h*addf[a/h%q][b/h%q];
    int x=1;
    for(int j=0;j<S-1;j++){
        E[j]=E[j+S-1]=x;L[x]=j;int y=0;
        for(int h=1;h<S;h*=q)y+=h*mul[x/(S/q)][f/h%q];
        x=plusv(x*q%S,y);
    }
    assert(x==1);
    for(int i=1;i<S;i++){
        int h=1;while(i/h%q==0)h*=q;
        fr[i]=h;nr[i]=divi(i,i/h%q);neg[i]=times(i,negf[1]);
    }
}
struct Line{int a,b;};
vector<int> points(int v){
    vector<int> p;for(int a=1;a<v;a++)if(a==nr[a])p.push_back(a);return p;
}
vector<Line> lines(vector<int> pts){
    vector<Line> out;
    for(int a:pts)for(int b:pts)if(fr[a]<fr[b] && !(a/fr[b]%q))out.push_back({a,b});
    return out;
}
vector<int> on(Line b){
    vector<int> v{b.b};for(int t=0;t<q;t++)v.push_back(plusv(b.a,times(t,b.b)));return v;
}
