from pathlib import Path
import csv,json,hashlib,collections,itertools,math
p=Path(__file__).parent
c=p.parent/'claim'
def into(rows):
    return [r for r in rows if r['t']=='3' and r['v']=='9']
def read(path):
    with path.open() as f:return list(csv.DictReader(f))
R=read(p/'novelty-live.csv')
best=[r for r in R if r['tier'] in ('CITED','VERIFIED')]
r9=into(best)
print(len(R),len(into(R)),len(r9),'all, t3v9 all, t3v9 eligible')
for key,rows in [('all',r9),('colbourn tag',[r for r in r9 if r['snapshot_id']=='colbourn-2024-11-ug'])]:
    print(key)
    for k in (91,92,93,94,100,101,102,103,134,135,140,141):
        valid=[r for r in rows if int(r['k'])>=k]
        n=min(int(r['N']) for r in valid)
        print(k,n,[(r['k'],r['tier'],r['snapshot_id']) for r in valid if int(r['N'])==n])
print('Bergeron',[(i['k'],i['N_new']) for i in into(read(c/'bergeron.csv'))])
J=json.loads((c/'numaro.json').read_text())
print('Numaro',len(J),[(i['k'],i['N']) for i in J if (i['t'],i['v'])==(3,9)])
for t in (3,4,5,6):
    print('residual or direct',t,min((int(r['N'])//int(r['v'])**(t-3),r['k'],r['v'],r['N']) for r in best if int(r['t'])==t and int(r['v'])>=9 and int(r['k'])>=102+(t-3)))
def array(path):
    b=path.read_bytes()
    h=hashlib.sha256(b).hexdigest()
    rows=[list(map(int,line.split())) for line in b.splitlines()]
    assert len(set(map(len,rows)))==1
    a=list(zip(*rows))
    n,k=len(a[0]),len(a)
    if path.name!='array.txt':assert any(r['array_sha256']==h and int(r['k'])==k and int(r['N'])==n for r in r9)
    print(path.name,n,k,h)
    return a
def pairs(a):
    freq=collections.Counter()
    for x,y in itertools.combinations(a,2):
        f=[0]*81
        for i,j in zip(x,y):f[9*i+j]+=1
        freq[tuple(sorted(f))]+=1
    print('pair profiles',len(freq),'maxima histogram',sorted(sumlist(freq).items()))
    return freq
def sumlist(f):
    h=collections.Counter()
    for x,n in f.items():h[x[-1]]+=n
    return h
target=pairs(array(c/'array.txt'))
yuan=pairs(array(c/'CA_2169_3_140_9.txt'))
# An inherited pair profile a must be coordinatewise <= its final b after row appending.
# If a is instead the larger source after an arbitrary row deletion, count target deficits.
def cost(a,b):
    return sum(max(0,y-x) for x,y in zip(a,b))
D=sum(n*min(cost(a,b) for a in yuan) for b,n in target.items())
print('Yuan target pair deficits, lower bound on edited cells',D,math.ceil(D/101))
for k in [100,101]:
    prev=pairs(array(p/f'novelty-bergeron-{k}.txt'))
    D=sum(n*min(cost(b,a) for b in target) for a,n in prev.items())
    print('Bergeron old pair excess, lower bound on edited cells',D,math.ceil(D/(k-1)))
def mass(f,m):
    return sorted([sum(max(0,x-m) for x in a) for a,n in f.items() for _ in range(n)],reverse=True)
def deficit(f,g,m):
    return sum(max(0,x-y) for x,y in zip(mass(f,m),mass(g,m)))
print("Yuan excess over 27",deficit(target,yuan,27),math.ceil(deficit(target,yuan,27)/101))
for k in [100,101]:
    prev=pairs(array(p/f'novelty-bergeron-{k}.txt'))
    D=deficit(prev,target,50)
    print('Bergeron excess over 50',D,math.ceil(D/(k-1)))
