"""Build and verify an (80,24,7) covering from field reduction. Python 3.10+."""
from collections import Counter
from itertools import product, combinations
from pathlib import Path
import sys
sys.setrecursionlimit(20000)
def mul(a,b):
    # GF(16) modulo X^4+X+1.
    c = 0
    while b:
        if b&1: c ^= a
        b >>= 1
        a <<= 1
        if a&16: a ^= 19
    return c
F=range(16)
M=[[mul(a,b) for b in F] for a in F]
sq=[mul(a,a) for a in F]
four=[sq[sq[a]] for a in F]
subfield=[a for a in F if a == four[a]]
# Representatives of the five cosets of GF(4)* in GF(16)*.
cosets=sorted({min(mul(a,b) for b in subfield if b) for a in F if a})
assert len(subfield)==4 and len(cosets)==5
# GF(16)/GF(4) trace is z+z^4. Kernel GF(4).
zeros=[[i for i,s in enumerate(cosets) if M[a][s] in subfield] for a in F]
def sections():
    for a,b,c,d in product(F,repeat=4):
        if next((x for x in (a,b,c,d) if x),0) not in cosets: continue
        yield tuple(5*x+i+1 for x in F for i in zeros[a ^ M[b][x] ^ M[c][sq[x]] ^ M[d][four[x]]])
def split(s):
    assert len(s)==32
    for first,second in ((s[:16],s[16:]),(s[16:],s[:16])):
        for mask in range(1,8):
            for parity in range(2):
                yield tuple(sorted(first+tuple(second[i] for i in range(16) if (i&mask).bit_count()%2==parity)))
def merge(small):
    # Pair two sections when one block suffices to hold their union.
    masks=[sum(1<<(i-1) for i in s) for s in small]
    N=len(small)
    graph=[[] for _ in range(N)]
    for i,x in enumerate(masks):
        for j in range(i):
            if (x|masks[j]).bit_count()<=24:
                graph[i].append(j)
                graph[j].append(i)
    mate=[-1]*N
    for i in sorted(range(N),key=lambda i:len(graph[i])):
        if mate[i]>=0:continue
        choices=[j for j in graph[i] if mate[j]==-1]
        if choices:
            j=min(choices,key=lambda j:len(graph[j]))
            mate[i]=j; mate[j]=i
    def augment(i,seen):
        if len(seen)>3000:return False
        for j in graph[i]:
            if j not in seen and mate[j]==-1:
                mate[i]=j;mate[j]=i
                return True
        for j in graph[i]:
            if j not in seen and mate[j] not in seen:
                seen.update((j,mate[j]))
                if augment(mate[j],seen):
                    mate[i]=j; mate[j]=i
                    return True
        return False
    for i in range(N):
        if mate[i]==-1:augment(i,{i})
    print('Unpaired',mate.count(-1))
    for i,j in enumerate(mate):
        if j==-1:yield small[i]
        else:
            assert mate[j]==i
            if i<j:yield tuple(sorted(set(small[i])|set(small[j])))

def build():
    out=[]; small=[]; counts=Counter()
    for s in sections():
        counts[len(s)]+=1
        if len(s)==16:
            # Constant polynomials give five redundant sections.
            if len(set(x%5 for x in s))>1:small.append(s)
        elif len(s)<=24:
            out.append(tuple(sorted(s+tuple(i for i in range(1,81) if i not in s)[:24-len(s)])))
        else:
            out.extend(split(s))
    print('Hyperplane sections',counts)
    assert sum(counts.values())==21845 and counts[32]==700
    for s in merge(small):
        assert len(s)<=24
        out.append(tuple(sorted(s+tuple(i for i in range(1,81) if i not in s)[:24-len(s)])))
    assert all(len(set(b))==len(b)==24 and 1<=min(b) and max(b)<=80 for b in out)
    print('Distinct blocks',len(set(out)))
    return sorted(set(out))
if __name__=='__main__':
    Path('blocks.txt').write_text(''.join(' '.join(map(str,b))+'\n' for b in build()))
