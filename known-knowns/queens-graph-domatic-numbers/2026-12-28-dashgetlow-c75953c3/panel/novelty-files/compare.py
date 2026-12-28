"""Run with python3 in novelty-files. Use extract.py once if starting from raw PDFs."""
from pathlib import Path
import json,re,itertools,collections
claim=Path('../../claim')
def matrix(s):
    a=[l.split() for l in s.strip().splitlines()]
    assert all(len(row)==len(a) for row in a)
    return a
a=matrix((claim/'candidates/quarter.txt').read_text())
def groups(board):
    t=collections.defaultdict(list)
    for i,row in enumerate(board):
        for j,v in enumerate(row): t[v].append((i,j))
    return list(t.values())
T=groups(a)
def touch(q,p):
    r,c=q
    i,j=p
    return r==i or c==j or abs(r-i)==abs(c-j)
def independent(t):
    return all(not touch(i,j) for i,j in itertools.combinations(t,2))
def dominates(t,n):
    return all(any(touch(q,p) for q in t) for p in itertools.product(range(n),repeat=2))
def spin(t,n=13):
    return sorted((j,n-1-i) for i,j in t)
def orbit(t):
    rows=set()
    for b in [t,[(j,i) for i,j in t]]:
        for i in range(4):
            b=spin(b)
            rows.add(tuple(b))
    return rows
assert len(a)==13 and len(T)==21 and all(independent(t) and dominates(t,13) and spin(t) in T for t in T)
print('witness sizes',collections.Counter(map(len,T)))
small=(claim/'data/n13-k7.bin').read_bytes()
S=[tuple(divmod(x,13) for x in small[i:i+7]) for i in range(0,len(small),7)]
assert len(S)==len(set(S))==24
assert all(independent(t) and dominates(t,13) and orbit(t)<=set(S) for t in S)
print('seven-sets (representative, orbit size, distinct rows from bottom, parity imbalance, corner/center hits)')
for t in sorted({min(orbit(t)) for t in S}):
    print(t,len(orbit(t)),[13-r for r,c in t],abs(sum((-1)**(r+c) for r,c in t)), sorted({(0,0),(0,12),(12,0),(12,12),(6,6)}&set(t)))
print('Seven-team seed overlap, maximum squares',max(len(set(t)&set(u)) for t in T for u in S))
def boards():
    for n in (11,13):
        for slope in range(2,n-1):
            yield 'affine%d_%d'%(n,slope),[[(j-slope*i)%n for j in range(n)] for i in range(n)]
    cells=re.findall(r'text-anchor="middle">(\d+)</text>',Path('stack.svg').read_text())
    assert len(cells)==121+144
    for n,grid in [(11,cells[:121]),(12,cells[121:])]:
        yield 'stack'+str(n),[grid[i:i+n] for i in range(0,n*n,n)]
    for source in ['lauri','corr']:
        text=Path(source+'.txt').read_text()
        for hit in re.finditer(r'\([abc]\)([it]?dom)\(Q (\d+)\)',text):
            n=int(hit[2])
            yield source+'-'+hit[1]+hit[2],matrix('\n'.join(text[:hit.start()].strip().splitlines()[-n:]))
    yield 'known-1063',matrix(Path('prior.txt').read_text())
    for num in [954,1062,1358,1609,1615]:
        diff,=[x['patch'] for x in json.load(open(str(num)+'.json')) if '/object/' in x['filename'] and x['filename'].endswith('.txt')]
        yield 'pr-'+str(num),matrix('\n'.join(l[1:] for l in diff.splitlines() if l.startswith('+')))
print('source, n, classes, independent classes, embeddings, maximum agreement upper bound, minimum changes, maximum intact classes')
for name,b in boards():
    n=len(b)
    G=groups(b)
    assert all(dominates(t,n) for t in G)
    # Candidate has a quarter-turn automorphism, so a single mirror covers
    # all remaining elements of D4 after choosing ranks/files in every position.
    ranks=list(itertools.combinations(range(13),n)) if n>=11 else [list(range(i,i+n)) for i in range(14-n)]
    bound=whole=count=0
    for rows,cols in itertools.product(ranks,repeat=2):
        for C in [cols,cols[::-1]]:
            same=intact=0
            for t in G:
                # Allow repeated images of different labels. This relaxation is
                # an upper bound on the agreement under an arbitrary bijection.
                h={}
                for i,j in t:
                    v=a[rows[i]][C[j]]
                    h[v]=h.get(v,0)+1
                same+=max(h.values())
                intact+=len(h)==1
            count+=1
            bound=max(bound,same)
            whole=max(whole,intact)
    print(name,n,len(G),sum(map(independent,G)),count,bound,n*n-bound,whole,flush=True)
