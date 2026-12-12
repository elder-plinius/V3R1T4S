#pragma once
#include <bits/stdc++.h>
using namespace std;

struct Rng{
    uint64_t s;
    explicit Rng(uint64_t x):s(x){}
    uint64_t next(){
        s+=0x9e3779b97f4a7c15ULL;
        uint64_t z=s;
        z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;
        z=(z^(z>>27))*0x94d049bb133111ebULL;
        return z^(z>>31);
    }
    uint32_t u32(){return (uint32_t)(next()>>32);}
    int mod(int m){return (int)(next()%(uint64_t)m);}
};

// Packed ternary representation: digit i (0,1,2) is in bits 2i+1:2i.
// E must have exactly the even bit of every used digit position set.
static inline uint64_t add3packed(uint64_t x,uint64_t y,uint64_t E){
    uint64_t x0=x&E, x1=(x>>1)&E;
    uint64_t y0=y&E, y1=(y>>1)&E;
    uint64_t ny0=~y0, ny1=~y1, nx0=~x0, nx1=~x1;
    uint64_t z0=(x1&y1)|(x0&ny0&ny1)|(y0&nx0&nx1);
    uint64_t z1=(x0&y0)|(x1&ny0&ny1)|(y1&nx0&nx1);
    return (z0&E)|((z1&E)<<1);
}
static inline uint64_t sub3packed(uint64_t x,uint64_t y,uint64_t E){
    uint64_t x0=x&E, x1=(x>>1)&E;
    uint64_t y0=y&E, y1=(y>>1)&E;
    uint64_t ny0=~y0, ny1=~y1, nx0=~x0, nx1=~x1;
    uint64_t z0=(x1&y0)|(x0&ny0&ny1)|(y1&nx0&nx1);
    uint64_t z1=(x0&y1)|(x1&ny0&ny1)|(y0&nx0&nx1);
    return (z0&E)|((z1&E)<<1);
}
static inline uint64_t packdigits(const vector<int>& digs){
    uint64_t x=0;
    for(size_t i=0;i<digs.size();i++) x |= (uint64_t)(digs[i]%3)<<(2*i);
    return x;
}
static inline vector<int> unpackdigits(uint64_t x,int m){
    vector<int> d(m);
    for(int i=0;i<m;i++) d[i]=(int)((x>>(2*i))&3ULL);
    return d;
}
static inline uint64_t evenmask(int m){
    uint64_t e=0;
    for(int i=0;i<m;i++) e |= 1ULL<<(2*i);
    return e;
}
static inline uint64_t pow3int(int m){
    uint64_t x=1; for(int i=0;i<m;i++) x*=3; return x;
}
