// Check every inner RREF and every one of its 15 three-spaces, without hashing.
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
struct Pattern { unsigned offset, mask[3], shift[3]; };
int main(int argc, char **argv) {
    if (argc != 2) return 1;
    int m = stoi(argv[1]);
    if (m < 4 || m > 11) return 1;
    unsigned limit = 1u << m, slots = 0;
    vector<Pattern> pat(limit);
    // Rank all three-row RREF matrices by pivot mask, then nonpivot bits.
    // Each mask used below is a subset of the m coordinates.
    vector<vector<unsigned>> extract(limit);
    for (unsigned p = 1; p < limit; ++p) if (__builtin_popcount(p)==3) {
        Pattern &t = pat[p];
        t.offset = slots;
        unsigned shift=0, row=0;
        for (unsigned bit=1; bit<limit; bit*=2) if (p & bit) {
            unsigned mask = ((limit-1)^p) & -bit;
            t.mask[row] = mask;
            t.shift[row++] = shift;
            shift += __builtin_popcount(mask);
            if (extract[mask].empty()) {
                extract[mask].resize(limit);
                for (unsigned x=0; x<limit; ++x) {
                    unsigned j=0;
                    for (unsigned b=1; b<limit; b*=2) if (mask & b)
                        extract[mask][x] |= unsigned(bool(x & b)) << j++;
                }
            }
        }
        slots += 1u << shift;
    }
    vector<bool> used(slots);
    unsigned char buf[8];
    unsigned v[4]={}, count=0;
    while (cin.read(reinterpret_cast<char*>(buf), 8)) {
        unsigned piv[4], mask=0;
        for (int i=0;i<4;++i) {
            v[i] ^= buf[2*i] | (unsigned(buf[2*i+1]) << 8);
            piv[i] = v[i] & -v[i];
            if (!v[i] || v[i]>=limit || (i && piv[i-1]>=piv[i])) return 2;
            mask |= piv[i];
        }
        for (int i=0;i<4;++i) if ((mask & v[i])!=piv[i]) return 2;
        // Kernel of each nonzero form with last active coefficient h.
        for (int h=0;h<4;++h) {
            const Pattern &t = pat[mask ^ piv[h]];
            for (int bits=0;bits<(1<<h);++bits) {
                unsigned k=t.offset, r=0;
                for (int i=0;i<4;++i) if (i!=h) {
                    unsigned row = v[i] ^ ((bits>>i & 1) ? v[h] : 0);
                    k += extract[t.mask[r]][row] << t.shift[r];
                    ++r;
                }
                if (used[k]) return 3;
                used[k]=true;
            }
        }
        ++count;
    }
    if (!cin.eof() || cin.gcount() || !count) return 4;
    cout << count << '\n';
}
