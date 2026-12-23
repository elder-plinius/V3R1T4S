// Independent mathematical control for binary games at 1 <= n <= 25.
// Usage: outcome <past|events> n start stop. Emit little-endian 32-bit periods
// in increasing lower-mask order. Limit each invocation to at most 2^19 sets.
#include <algorithm>
#include <charconv>
#include <climits>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <stdexcept>
#include <vector>
using U=std::uint32_t;
using L=std::uint64_t;
static_assert(CHAR_BIT==8 && sizeof(U)==4,"byte size");
static U parse(const char *s) {
    U v=0;
    auto end=s+std::strlen(s);
    auto result=std::from_chars(s,end,v);
    if (result.ec!=std::errc() || result.ptr!=end)
        throw std::invalid_argument("unsigned decimal integer required");
    return v;
}

static U past(U n,U index) {
    const U options=index | (U(1)<<(n-1));
    const U keep=(U(1)<<n)-1;
    U history=0;
    const auto step=[&]{
        const U loss=!(history & options);
        history=((history<<1)|loss)&keep;
    };
    for(U i=0;i<n;++i) step();
    U checkpoint=history;
    for(U power=1;;power*=2) {
        for (U distance=1;distance<=power;++distance) {
            step();
            if(history==checkpoint) return distance;
        }
        // A finite n-bit state has at most 2^n distinct values.
        if(power>keep) throw std::logic_error("period search exceeded state space");
        checkpoint=history;
    }
}

// Second method. Only stop on a losing heap. A set bit i means that a move
// from heap h+1+i can return to a loss already seen. Consequently the first
// uncovered offset is exactly the next loss. Regenerate the affected offsets.
// After a meeting, count the distance to the first full return in heap units.
static U events(U n,U index) {
    U schedule=0;
    // Decode low-to-high by division, and add the compulsory move separately.
    for(U d=1;d<n;++d,index/=2) if(index%2) schedule|=U(1)<<(d-1);
    schedule+=U(1)<<(n-1);
    const auto jump=[&](U &s)->U{
        const U distance=1+__builtin_ctz(~s); // n <= 25 leaves an unset bit
        s=(s>>distance)|schedule;
        return distance;
    };
    U slow=schedule,fast=schedule;
    do {
        jump(slow);jump(fast);jump(fast);
    } while(slow!=fast);
    L heaps=0;
    do {heaps+=jump(slow);} while(slow!=fast);
    if(heaps>UINT32_MAX) throw std::overflow_error("period encoding");
    return U(heaps);
}

static int work(int argc,char **argv) {
    if(argc!=5) throw std::invalid_argument("need method n start stop");
    const U n=parse(argv[2]), lo=parse(argv[3]), hi=parse(argv[4]);
    if(!n || n>25 || lo>=hi || hi>(U(1)<<(n-1)) || hi-lo>(U(1)<<19))
        throw std::invalid_argument("bad interval");
    std::vector<U> periods(hi-lo,0);
    if(std::strcmp(argv[1],"past")==0) {
        for(U i=lo;i<hi;++i) periods[i-lo]=past(n,i);
    } else if(std::strcmp(argv[1],"events")==0) {
        for(U i=hi;i>lo;) {
            --i;
            periods.at(i-lo)=events(n,i);
        }
    } else throw std::invalid_argument("unknown method");
    std::vector<unsigned char> out(4*periods.size());
    for(std::size_t i=0;i<periods.size();++i) {
        const U p=periods[i];
        if(!p) throw std::logic_error("invalid period");
        for(unsigned b=0;b<4;++b) out[4*i+b]=static_cast<unsigned char>(p>>(8*b));
    }
    if(std::fwrite(out.data(),1,out.size(),stdout)!=out.size() || std::fflush(stdout))
        throw std::runtime_error("write");
    return 0;
}
int main(int argc,char **argv) {
    try {return work(argc,argv);}
    catch(const std::exception &e) {std::fprintf(stderr,"%s\n",e.what());return 1;}
}
