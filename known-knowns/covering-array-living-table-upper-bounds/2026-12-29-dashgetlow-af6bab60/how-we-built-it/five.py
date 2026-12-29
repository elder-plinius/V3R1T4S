"""Require all five chords, including the dummy in the earlier schedule."""
from itertools import combinations
from pathlib import Path
planes=range(7)
absent=[0,1,2,3,4,0,1]
active=[sum(1<<h for h in planes if absent[h]!=p) for p in range(5)]
def fails(words):
    for i,w in enumerate(words):
        a=active[i//2]
        if w&~a or w==0 or w==a:yield ('individual',i)
        for j,u in enumerate(words[:i]):
            b=a&active[j//2]
            if (w^u)&b in (0,b):yield ('parity',j,i)
            if i//2==j//2 and not all([b&w&u,b&w&~u,b&~w&u,b&~w&~u]):
                yield ('four',j,i)
old=[12,20,28,36,10,18,34,48,8,46]
print('prior words in matching order',old,'failed universal conditions',list(fails(old)))
def extend(words):
    if len(words)==10:return words
    a=active[len(words)//2]
    for w in range(1,128):
        if w&~a or w&(a&-a):continue
        cand=words+[w]
        if not any(fails(cand)):
            res=extend(cand)
            if res:return res
words=extend([])
assert words and not list(fails(words))
print('first universal words',words)
for i,w in enumerate(words):
    print(i//2,i%2,''.join('-' if p==i//2 else str((w>>h)&1) for h,p in enumerate(absent)))
