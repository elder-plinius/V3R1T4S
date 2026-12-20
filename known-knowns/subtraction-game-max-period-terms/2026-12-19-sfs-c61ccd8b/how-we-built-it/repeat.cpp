// Calls on the same replay object need a fresh bucket generation every time.
#define main embedded_replay_main
#include "replay.cpp"
#undef main
#include <iostream>
int main() {
    Replay tiny(3);
    const unsigned expected[]={6,2,5,4};
    for (unsigned k: {0u,0u,3u,3u,1u,0u,2u,2u,1u,3u}) {
        if (tiny.period(k)!=expected[k]) return 1;
    }
    Replay endpoint(27);
    constexpr auto last=(1u<<26)-1;
    for (unsigned k: {last,last,0u,0u,last,0u}) {
        if (endpoint.period(k)!=(k ? 28u : 54u)) return 1;
    }
    std::cout<<"repeated and out-of-order calls PASS\n";
}
