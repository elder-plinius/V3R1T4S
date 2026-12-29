"""From panel run python3 -B criterion.py, without optimization."""
from pathlib import Path
from itertools import combinations, product
import csv, json, hashlib, re

claim=Path('../claim')
live=Path('../supplement/novelty-live.csv')
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def take(p):
    with p.open(newline='') as f:
        return list(csv.DictReader(f))
def mainseries(T):
    return [r for r in T if int(r['t'])==3 and int(r['v'])==11]
def best(T,key='N'):
    t=mainseries(T)
    s=[r for r in t if int(r['k'])>=146]
    b=min((int(r[key]) for r in s),default=None)
    print(len(T),len(t),len(s),b,[(r['k'],r.get('tier')) for r in s if int(r[key])==b])
    return b
T=take(live)
print('sha256 live',sha(live),'array',sha(claim/'array.txt'))
assert mainseries(T)==mainseries(take(claim/'ca_table.csv'))
eligible=[r for r in T if r['tier'] in {'CITED','VERIFIED'}]
print('all/eligible/frozen/derived/Bergeron/Numaro: total | t3v11 | wide enough | best | ties')
assert best(T)==best(eligible)==best([r for r in T if r['snapshot_id']=='colbourn-2024-11-ug'])==3971
assert best(take(claim/'derived.csv'))>3970
assert best(take(claim/'bergeron.csv'),'N_new') is None
assert best(json.loads((claim/'numaro.json').read_text())) is None
assert not [r for r in mainseries(T) if int(r['N'])==3970]
assert any(r['k']=='192' and r['N']=='3971' and r['array_sha256']==sha(claim/'yuan.txt') for r in mainseries(eligible))
# Extra check for direct projection from bigger alphabets and conditioning strength > 3.
consequences=[]
for r in eligible:
    t,v,k,n=map(int,(r[c] for c in ('t','v','k','N')))
    if t>=3 and v>=11 and k-(t-3)>=146 and (t,v)!=(3,11):
        consequences.append((n//v**(t-3),t,v,k,n))
print('least by conditioning + alphabet collapse, different t or v:',min(consequences))
print('expected missing under iid uniform:',508080*1331*(1-1/1331)**3970)

def schedule(m,rows):
    assert len(rows)==2*m+1 and set(rows[-1])=={'0'}
    for r,b in enumerate(rows):
        assert len(b)==2*m-3 and set(b)<=set('01-') and set(b)&set('01')
        assert [j for j,x in enumerate(b) if x=='-']==[j for j in range(2*m-3) if r//2==j%m]
    for a,b in combinations(rows,2):
        assert {x==y for x,y in zip(a,b) if '-' not in (x,y)}=={True,False}
    for i in range(m):
        assert set(zip(*rows[2*i:2*i+2]))==set(product('01',repeat=2))|{('-','-')}
md=(claim/'THEOREM.md').read_text()
z=md.split('~~~text\n')
rows=[''.join(r.split()[2:]) for r in z[1].split('~~~')[0].splitlines()[1:]]
schedule(5,rows)
assert len(re.findall(r'\b[0-6]{4}\b',md))==5
for i,word in enumerate(re.findall(r'\b[0-6]{4}\b',md)):
    assert [(rows[2*i][int(j)],rows[2*i+1][int(j)]) for j in word]==list(product('01',repeat=2))
cert=[r.split()[1:] for r in z[2].split('~~~')[0].splitlines()]
assert list(map(len,cert))==list(range(10,0,-1))
for i,line in enumerate(cert):
    for j,pair in enumerate(line,i+1):
        for unequal,h in enumerate(map(int,pair)):
            a,b=rows[i][h],rows[j][h]
            assert '-' not in (a,b) and (a!=b)==unequal
print('m=5 schedule, 20 pair witnesses and 110 parity witnesses OK')
def cyclic(m):
    return [''.join('-' if j%m==i else '1' if j<m and (j-i)%m in (1,2+l) else '0' for j in range(2*m-3)) for i in range(m) for l in range(2)]+['0'*(2*m-3)]
for m in range(6,41):
    schedule(m,cyclic(m))
print('cyclic schedules m=6..40 OK')
F=range(11)
U=list(product(F,repeat=3))
P=[(1,x,0) for x in F]+[(0,1,0)]+[r for r in U if r[-1]==1]
assert len(P)==133 and all((t**3-t-3)%11 for t in F)
def mul(p,v):
    c=[0]*5
    for i,j in product(range(3),repeat=2): c[i+j]+=p[i]*v[j]
    for h in (4,3):
        c[h-3]+=3*c[h]
        c[h-2]+=c[h]
    return tuple(x%11 for x in c[:3])
Q=[next(v for v in U if mul(p,v)==(1,0,0)) for p in P]
secants=[]
for i,j in combinations(range(12),2):
    if any(all((a*x+b*y-z)%11==0 for x,y,z in zip(Q[i],Q[j],Q[12])) for a,b in product(F,repeat=2)):
        secants.append((i,j))
rest=sorted(set(range(12)).difference(*secants))
matching=secants+list(zip(*[iter(rest)]*2))
assert sorted(v for pair in matching for v in pair)==list(range(12))
print('secants, matching',secants,matching)
A=[list(map(int,x.split())) for x in (claim/'array.txt').read_text().splitlines()]
for h,(x,y,z) in enumerate(U[1:]+U):
    d=int(h>=1330)
    for j,t in enumerate(A[h]):
        a,b,c=(Q if d else P)[j%133]
        assert t==(x*a+y*b+z*c+d*(j>=133))%11
bits=dict(zip([v for e in matching for v in e]+[12],cyclic(6)))
for h in range(9):
    e=matching[h%6]
    for off in range(121):
        x,y=divmod(off,11)
        r=A[2661+h*121+off]
        assert r[13:133]==[x]*120 and all((r[j+133]-r[j])%11==h+2 for j in range(13))
        assert all(r[j]==x for j in e)
        for s,j in enumerate(sorted(set(range(13))-set(e))):
            perm=list(F)
            perm.remove(9-h)
            perm.insert(1-int(bits[j][h]),9-h)
            assert r[j]==perm[(y+s*x)%11]
for g in (0,1):
    for off in range(110):
        x,t=divmod(off,10)
        r=A[3750+110*g+off]
        assert r[13:133]==[x]*120
        for i,e in enumerate(matching):
            for c,j in enumerate(e,1):
                a=(x+c*(t+1))%11
                assert [r[j],r[j+133]]==([a,(a+i+2+6*g)%11] if not g or i<3 else [0,0])
        assert r[12]==r[145]==0
print('all construction entries agree')
frozen=Path('../supplement/colbourn.txt')
series=[(int(k),int(n),kind) for k,n,kind in (r.split() for r in frozen.read_text().splitlines())]
source=[(k,n) for k,n,kind in series if kind=='C']
original=sorted((int(r['k']),int(r['N'])) for r in mainseries(T) if r['snapshot_id']=='colbourn-2024-11-ug')
print('transcript',sha(frozen),len(series),'C',len(source),'only transcript',set(source)-set(original),'only import',set(original)-set(source))
assert len(series)==58 and len(source)==48 and sorted(source)==original
assert (146,3971,'e') in series and min(n for k,n in source if k>=146)==3971
assert all(n==min(y for x,y in source if x>=k) for k,n,kind in series if kind=='e')
print('historical C and extra rows match')
