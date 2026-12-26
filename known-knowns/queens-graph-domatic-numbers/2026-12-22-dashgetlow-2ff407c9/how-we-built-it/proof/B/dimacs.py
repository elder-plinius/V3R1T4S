"""Independent ray-based binary certificate. Run from the run root."""
from pathlib import Path
from itertools import product,combinations
import sys
k=int(sys.argv[1])
assert k in (19,20)
V=list(product(range(12),repeat=2))
def orbit(u):
    r,c=u
    return tuple(sorted((min(11-r,r),min(11-c,c))))
def heavy(u):return orbit(u) in [(1,1),(5,5)]
def edge(u):return orbit(u)==(0,1)
# Prioritize outer cells, sorting diagonal orbits later within each shell.
def priority(u):
    i,j=orbit(u)
    return (i,i==j,j)
R=sorted(set(map(orbit,V)),key=priority)
def rays(u):
    r,c=u
    for a,b in product([-1,0,1],repeat=2):
        if not a and not b:continue
        i,j=r+a,c+b
        while 0<=i<12 and 0<=j<12:
            yield i,j
            i+=a
            j+=b
N={u:set(rays(u)) for u in V}
B=312//k//2
prefix='proof/B/B'+str(k)
model=[]
def alloc(truth=False):
    j=len(model)+1
    model.append(j if truth else -j)
    return j
W={u:-1 for u in V}
if k==19:
    board=dict(zip(V,map(int,Path('attempts/structure/result/board.txt').read_text().split())))
    # Select a seven from the alternate construction. Map its least orbit to its rep.
    who=next(t for t in range(k) if list(board.values()).count(t)==7)
    a=min([u for u in V if board[u]==who],key=priority)
    def image(u):
        i,j=u
        if a[0]>5:i=11-i
        if a[1]>5:j=11-j
        return (j,i) if min(a[0],11-a[0])>min(a[1],11-a[1]) else (i,j)
    W={image(u):(0 if t==who else who if t==0 else t) for u,t in board.items()}
    assert image(a)==orbit(a)
f=open(prefix+'.cnf','w')
f.write(' '*40+'\n')
count=0
def cl(*xs):
    global count
    if k==19 and not any(model[abs(i)-1]==i for i in xs):raise ValueError(xs)
    f.write(' '.join(map(str,xs))+' 0\n')
    count+=1
large=alloc(False)
q={u:alloc(W[u]==0) for u in V}
bits={u:[alloc((W[u]>>j)&1) for j in range(5)] for u in V}
for t in range(k):
    y=q if t==0 else {u:alloc(W[u]==t) for u in V}
    for u in V:
        for j,b in enumerate(bits[u]):cl(-y[u],b if (t>>j)&1 else -b)
        cl(*(y[v] for v in sorted(N[u])))
# A representative selected in the lowest occupied orbit suffices.
cl(*(q[u] for u in R))
for u in V:
    if u!=orbit(u):cl(-q[u],*(q[v] for v in R if priority(v)<=priority(u)))
for u in V:
    if heavy(u):cl(-large,-q[u])
for u,v in combinations([u for u in V if edge(u)],2):cl(-large,-q[u],-q[v])
cache={}
def merge(seq):
    if len(seq)<=1:return seq
    if seq in cache:return cache[seq]
    mid=len(seq)//2
    x=merge(seq[:mid]);y=merge(seq[mid:])
    ntrue=sum(model[i-1]==i for i in seq)
    z=tuple(alloc(i<ntrue) for i in range(min(len(seq),B+1)))
    for a in range(len(x)+1):
        for b in range(len(y)+1):
            if 1<=a+b<=len(z):
                cl(*([-x[a-1]] if a else []),*([-y[b-1]] if b else []),z[a+b-1])
    cache[seq]=z
    return z
for u in [None]+V:
    s=tuple(q[v] for v in V if u is None or v not in N[u])
    p=merge(s)
    bound=B-int(u is not None)
    cl(-p[bound])
    cl(large,-p[bound-1])
f.seek(0);f.write('p cnf %s %s'%(len(model),count));f.close()
if k==19:Path(prefix+'.model').write_text(' '.join(map(str,model))+' 0\n')
print('binary words',k,'max',B,'vars',len(model),'clauses',count,'counters',len(cache))
print('representatives',*(12*i+j for i,j in R))
print('weight',sum(2+2*heavy(u)+edge(u) for u in V))
