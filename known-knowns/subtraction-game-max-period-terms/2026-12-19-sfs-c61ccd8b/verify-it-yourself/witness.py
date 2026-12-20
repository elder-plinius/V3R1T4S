"""Check a claimed least SG period by an independent second route.

Compute an onset from exact complete windows. Verify a second full period
and a history length, then test all proper divisor shifts of the cycle.
"""
from pathlib import Path
import sys
def verify(steps,p):
    n=max(steps)
    if any(type(x) is not int or x<1 for x in steps) or len(set(steps))!=len(steps) or p<1:
        raise ValueError("domain")
    word=[]
    def extend():
        allowed=[True]*(len(steps)+1)
        k=len(word)
        for d in steps:
            if d<=k:
                allowed[word[k-d]]=False
        word.append(allowed.index(True))
    for _ in range(n):
        extend()
    history={}
    while True:
        token=bytes(word[-n:])
        if token in history:
            first=history[token]
            break
        history[token]=len(word)-n
        extend()
    if len(word)-n-first!=p:
        raise ValueError("first repeat")
    for _ in range(p):
        extend()
    if word[first:first+p+n]!=word[first+p:first+2*p+n]:
        raise ValueError("duplicate cycle")
    if first and word[first-1]==word[first+p-1]:
        raise ValueError("onset not minimal")
    block=word[first:first+p]
    rejected=[]
    for d in range(1,p):
        if p%d: continue
        if block[d:]+block[:d]==block:
            raise ValueError("proper divisor")
        rejected.append(d)
    return first,rejected

if __name__=='__main__':
    f=Path(sys.argv[1]) if len(sys.argv)>1 else Path('object/A389690_27.txt')
    rows=f.read_text().splitlines()
    steps=list(map(int,rows[4].split()[1:]))
    p=int(rows[2].split()[1])
    mu,ds=verify(steps,p)
    print('moves',*steps,'least period',p,'least onset',mu,'proper divisor shifts rejected',len(ds))
    print('PASS')
