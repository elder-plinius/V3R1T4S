// Independent bounded weight test. Number squares in row-major order from 0.
#include <array>
#include <iostream>
#include <cstdint>
#include <algorithm>
struct Mask {
    uint64_t bits[3]={};
    void add(int x){bits[x/64]|=1ULL<<(x%64);}
    void erase(int x){bits[x/64]&=~(1ULL<<(x%64));}
    bool any() const {return bits[0]|bits[1]|bits[2];}
    int first() const {for(int i=0;i<3;i++)if(bits[i])return 64*i+__builtin_ctzll(bits[i]);return -1;}
    Mask except(Mask m)const{return {{bits[0]&~m.bits[0],bits[1]&~m.bits[1],bits[2]&~m.bits[2]}};}
    Mask both(Mask m)const{return {{bits[0]&m.bits[0],bits[1]&m.bits[1],bits[2]&m.bits[2]}};}
};
Mask ray[144],cheap;
std::array<int,144> cost;
unsigned long long calls[8]={};
// Every completion must include an attacker of the first uncovered square.
// Partition completions by their first such attacker, excluding earlier choices.
bool cover(Mask need,Mask avail,int budget){
    ++calls[budget];
    if(!need.any())return true;
    if(!budget)return false;
    if(budget==1){
        avail=avail.both(cheap);
        while(avail.any() && need.any()){
            int v=need.first(); need.erase(v); avail=avail.both(ray[v]);
        }
        return avail.any();
    }
    Mask choices=ray[need.first()].both(avail);
    while(choices.any()){
        int x=choices.first(); choices.erase(x); avail.erase(x);
        if(cover(need.except(ray[x]),avail,budget-cost[x]))return true;
    }
    return false;
}
int main(){
    cost.fill(1);
    for(int i=0,previous=-1;i<12;i++){
        int x;
        if(!(std::cin>>x) || x<=previous || x>=144)return 2;
        cost[x]=2;
        previous=x;
    }
    std::cin>>std::ws;
    if(!std::cin.eof())return 2;
    Mask all; int total=0;
    for(int x=0;x<144;x++){
        all.add(x); total+=cost[x]; if(cost[x]==1)cheap.add(x);
        for(int dr=-1;dr<=1;dr++)for(int dc=-1;dc<=1;dc++)if(dr||dc)
            for(int r=x/12+dr,c=x%12+dc;r>=0&&c>=0&&r<12&&c<12;r+=dr,c+=dc)
                ray[x].add(12*r+c);
    }
    if(total!=156 || cover(all,all,7))return 1;
    std::cout<<"calls by remaining budget 0..7";
    for(auto n:calls)std::cout<<" "<<n;
    std::cout<<"\nNo total dominating team of weight <= 7. Total weight "<<total
             <<". Upper bound "<<total/8<<".\n";
}
