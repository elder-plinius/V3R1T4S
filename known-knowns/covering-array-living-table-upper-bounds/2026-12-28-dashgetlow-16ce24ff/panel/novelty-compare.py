"""Run from adjudication directory. No network, witness generations or searches."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
from itertools import combinations,product
from math import comb,ceil
import csv,json,re
import numpy as np
src=Path('claim')
live=Path('panel/novelty-table.csv')
def digest(p): return sha256(p.read_bytes()).hexdigest()
assert live.read_bytes()==(src/'ca_table.csv').read_bytes()
print('table',digest(live),'manual',digest(src/'colbourn.png'))
rows=[]
with live.open() as stream:
    reader=csv.DictReader(stream)
    for r in reader:
        rows.append((int(r['N']),int(r['k']),int(r['v']),int(r['t']),r['tier'],r['snapshot_id'],reader.line_num,r['array_sha256']))
valid=[r for r in rows if r[4] in ('CITED','VERIFIED')]
local=[r for r in valid if r[2:4]==(5,3)]
hist=[r for r in local if r[5]=='colbourn-2024-11-ug']
for k in (31,32,33,34,35,36,37,38,39,44,45,52,54,55,56,61,62,63):
    print('width',k,'live / frozen',*(min(r for r in tab if r[1]>=k)[:7] for tab in (local,hist)))
print('exact width 38', [r[:7] for r in local if r[1]==38])
print('at least 38 by tier',Counter(r[4] for r in rows if r[2:4]==(5,3) and r[1]>=38))
print('all tiers <=343, width>=38', [r[:7] for r in rows if r[2:4]==(5,3) and r[1]>=38 and r[0]<=343])
for t in (3,4,5,6):
    for groups in ((5,),range(6,26)):
        a=[(n//(v**(t-3)),n,k,v,ln) for n,k,v,u,_,_,ln,_ in valid if v in groups and t==u and k>=38+t-3]
        print('residual',t,'v',groups,'minimum (N after, original N,k,v,line)',min(a,default=None))
print('doubling inputs', [min(r for r in valid if r[2:4]==(5,t) and r[1]>=19)[:7] for t in [2,3]])
for name,field in [('bergeron.csv','N_new'),('derived-v5.csv','N'),('numaro.json','N')]:
    f=src/name
    dat=list(csv.DictReader(f.open())) if name.endswith('csv') else json.loads(f.read_text())
    print(name,len(dat),'(t=3,v=5):',[(int(r['k']),int(r[field])) for r in dat if int(r['v'])==5 and int(r['t'])==3])
for name in ['known-paths.txt','TROPHY_CASE.md']:
    lines=(src/name).read_text().splitlines()
    print(name,len(lines),'matching lines',[i for i,l in enumerate(lines,1) if re.search(r'covering[-_ ]?array|ca-tools|CA[N]?\(\d+[,;]|_3_38_5|\bCPHF\b',l,re.I)])
def matrix(p):
    a=np.array([[int(x) for x in r.split()] for r in p.read_text().splitlines()],dtype=np.int32)
    assert a.min()==0 and a.max()==4
    return a
def pairs(a):
    return np.array([np.sort(np.bincount(5*x+y,minlength=25)) for x,y in combinations(a.T,2)])
def uniq(a,d):
    n,k=a.shape
    count=np.zeros(n,int)
    mask=[set() for i in range(n)]
    for triple in combinations(range(k),3):
        x,y,z=a[:,triple].T
        u=25*x+5*y+z
        f=np.bincount(u,minlength=125)
        assert f.min()>0
        unique=f[u]==1
        count+=unique
        if d:
            for i in np.where(unique)[0]:
                if len(mask[i])<3*d and mask[i].isdisjoint(triple): mask[i].update(triple)
    print('checked triples',comb(k,3),'min unique per row',count.min())
    if d: print('disjoint singleton triples per row (capped)',Counter(len(m)//3 for m in mask))
def stats(a):
    print('shape',a.shape,'max column count',max(max(Counter(x).values()) for x in a.T))
    p=pairs(a)
    print('top-5 mass >=143',int(np.sum(p[:,-5:].sum(1)>=143)),'max pair bin',p.max())
    return p
def compare(p,n,k):
    # Sort each pair's 25-bin histogram and compare order statistics. Also
    # consider all 25-bin entries flattened and the largest 5 bins' sum.
    # On deleting rows every order statistic can only decrease.
    # On replacing an entry each affected pair loses at most one total
    # positive unit and one negative unit. Free extra columns can be discarded.
    m=min(38,k)
    h=comb(m,2)
    lo=max(0,n-343)
    hi=max(0,343-n)
    def cost(x,y,mul=1):
        r=h*mul
        x,y=np.sort(x,axis=0),np.sort(y,axis=0)
        # Count excesses using the smallest r on the high side, largest r
        # on the low side. This relaxes the choice of matching columns.
        return (max(0,int(np.maximum(x[:r]-y[-r:],0).sum())-h*lo),
                max(0,int(np.maximum(y[:r]-x[-r:],0).sum())-h*hi))
    c1=cost(p,q)
    c2=cost(p.ravel(),q.ravel(),25)
    c3=cost(p[:,-5:].sum(1),q[:,-5:].sum(1))
    # Pairwise top-5 changes by <=1 per added or removed row.
    x,y=np.sort(p[:,-5:].sum(1)),np.sort(q[:,-5:].sum(1))
    c4=(int(np.maximum(x[:h]-y[-h:]-lo,0).sum()),int(np.maximum(y[:h]-x[-h:]-hi,0).sum()))
    print('excesses',c1,c2,c3,c4,'min cell edits',ceil(max(*c1,*c2,*c3,*c4)/(m-1)))
a=matrix(src/'array.txt')
assert a.shape==(343,38) and digest(src/'array.txt')==json.loads((src/'parameters.json').read_text())['sha256']
print('candidate',digest(src/'array.txt'))
q=stats(a)
uniq(a,0)
for p in sorted(src.glob('CA_*.txt'))+[src/'gcy343.txt',src/'laverdi344.txt']:
    b=matrix(p)
    print(p.name,digest(p),'live lines',[r[6] for r in local if r[-1]==digest(p)])
    compare(stats(b),*b.shape)
    if b.shape==(361,44):uniq(b,7)
# Evaluate only pair projections of the supplied 3-row Singer CPHF.
c=np.loadtxt(src/'CPHF_3_62_5_3.txt',dtype=int)
vectors=np.stack([c//25,c//5%5,c%5],axis=1)
x=np.array(list(product(range(5),repeat=3)))[1:]
assert c.shape==(3,62)
bins=[]
for i,j in combinations(range(62),2):
    points=(x@vectors[:,:,[i,j]])%5
    p=np.bincount((5*points[:,:,0]+points[:,:,1]).ravel(),minlength=25)
    p[0]+=1
    bins.append(np.sort(p))
print('CPHF_3_62_5_3',Counter(int(sum(x[-5:])) for x in bins))
compare(np.array(bins),373,62)
