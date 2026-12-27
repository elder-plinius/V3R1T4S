"""Offline comparison using Python 3, NumPy 2.3.5 and pypdf 6.21.4. Run in this directory."""
from pathlib import Path
from itertools import combinations
import hashlib, json, re
from pypdf import PdfReader
import numpy as np
claim=Path('../../claim')
obj=claim/'candidates/half19.txt'
print("sha256",hashlib.sha256(obj.read_bytes()).hexdigest())
B=np.loadtxt(obj,dtype=int)
assert B.shape==(12,12) and set(B.flat)==set(range(19))
def stats(A):
    n=len(A)
    X,Y=np.indices(A.shape).reshape(2,-1)
    R,C=np.abs(X-X[:,None]),np.abs(Y-Y[:,None])
    hit=(R==0)|(C==0)|(R==C)
    eq=A.ravel()[:,None]==A.ravel()
    attacks=int(np.triu(eq&hit,k=1).sum())
    missed=sum(int((~hit[:,A.ravel()==v].any(axis=1)).sum()) for v in set(A.flat))
    return attacks,missed
assert stats(B)==(0,0)
print('sizes',sorted(np.unique(B,return_counts=True)[1].tolist()),'attacks,missed',stats(B))
def d4(A):
    for i in range(4):
        R=np.rot90(A,i)
        yield R
        yield R.T
def classes(A):
    return {tuple(np.where(A.ravel()==v)[0]) for v in set(A.flat)}
print("symmetries, indexed rot(i), transpose(rot(i)) for i=0..3", [classes(B)==classes(A) for A in d4(B)])
prior={}
for pdf,labels in (('original','3.1a 3.1b 3.1c 3.2a 3.2b 3.2c 3.3a 3.3b 3.3c 3.4a 3.4b 3.4c'),('status','1a 1b 2a 2b 2c')):
    figures=iter(labels.split())
    rows=[]
    for page in PdfReader(pdf+'.pdf').pages:
        for line in page.extract_text().splitlines():
            if re.match(r'^\d+ \d+ \d+ ',line):
                rows.append(list(map(int,line.split('(')[0].split())))
                if len(rows)==len(rows[0]):
                    prior[pdf+' '+next(figures)]=np.array(rows)
                    rows=[]
    assert not rows and next(figures,None)==None
values=list(map(int,re.findall(r'<text[^>]+>(\d+)</text>',Path('stack.svg').read_text())))
for n in (11,12):
    prior['Stackruns '+str(n)]=np.array(values[:n*n]).reshape(n,n)
    values=values[n*n:]
assert not values
for name,A in json.loads((claim/'sources/comparison.json').read_text()).items():
    if name.startswith('V3R1T4S'):
        num=int(name.split()[-1])
        body=next(r['body'] for r in json.loads(Path('pulls.json').read_text())['items'] if r['number']==num)
        fmt=(lambda x:chr(65+x)) if num==1358 else str
        sep='\n' if num==1358 else '\r\n'
        raw=''.join(' '.join(map(fmt,row))+sep for row in A).encode()
        assert hashlib.sha256(raw).hexdigest() in body
        prior[name]=np.array(A)
    else: assert np.array_equal(A,prior['original '+name.split()[-1]])
prior['V3R1T4S PR 1609']=np.loadtxt('total19.txt',dtype=int)
# Relaxed assignment: each old label picks its best new label even if this merges labels.
# Reverse direction allows the converse relaxation. Each gives a lower bound on
# disagreement after one-to-one renaming with dummy labels.
def cost(A,U):
    n=len(A)
    k=int(A.max())+1
    base=np.arange(len(U))[:,None]*19*k
    keys=base+19*A.reshape(1,-1)+U
    overlaps=np.bincount(keys.ravel(),minlength=len(U)*k*19).reshape(len(U),k,19)
    return n*n-np.array([overlaps.max(axis=d).sum(axis=1).max() for d in [2,1]])
print("prior | n k attacks misses | min edits forward reverse | max identical teams at n=12")
for n in [12,11,10,9]:
    group={name:A for name,A in prior.items() if len(A)==n}
    indices=np.array(list(combinations(range(12),n)))
    idx=(12*indices[:,None,:,None]+indices[None,:,None,:]).reshape(-1,n*n)
    best={name:[n*n,n*n] for name in group}
    for V in d4(B):
        for start in range(0,len(idx),800):
            U=V.ravel()[idx[start:start+800]]
            for name,A in group.items():
                best[name]=np.minimum(best[name],cost(A,U))
    for name,A in group.items():
        a,b=stats(A)
        assert b==0,(name,b)
        print(name,'|',n,len(set(A.flat)),a,b,'|',*best[name],'|',max(len(classes(A)&classes(V)) for V in d4(B)) if n==12 else '-')
