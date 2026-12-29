"""From the adjudication directory: python3 -B panel/reproduce.py"""
from pathlib import Path
from itertools import product, combinations
import csv, hashlib, json, re, subprocess
assert __debug__
home=Path("claim")
out=Path("panel")
def get(name):
    return (home/name).read_bytes()
def pairs(n): return combinations(range(n),2)
def schedule(rows,m):
    assert len(rows)==2*m+1 and rows[-1]=="0"*(2*m-3)
    for i,row in enumerate(rows):
        assert len(row)==2*m-3 and set(row)<=set("01-")
        assert all((s=="-")==bool(i<2*m and i//2==p%m) for p,s in enumerate(row))
        assert set('01')<=set(int_sb for b in row if b!='-' for int_sb in (b,str(int(b)^1)))
    for i,j in pairs(len(rows)):
        both=[(int(a),int(b)) for a,b in zip(rows[i],rows[j]) if '-' not in (a,b)]
        assert {a^b for a,b in both}=={0,1}
        assert {(a^c,b^c) for a,b in both for c in range(2)}==set(product(range(2),repeat=2))
        if i//2==j//2:
            assert set(both)==set(product(range(2),repeat=2))
            assert {(a^c,b^c,c) for a,b in both for c in range(2)}==set(product(range(2),repeat=3))
def cert():
    doc=get("THEOREM.md").decode()
    bits,proof=re.findall(r'~~~text\n(.*?)\n~~~',doc,re.S)
    head,*body=bits.splitlines()
    assert head.split()==['row','origin','A0','A1','A2','A3','A4','B0','B1']
    rows=[]
    for i,line in enumerate(body):
        idx,label,*s=line.split()
        assert int(idx)==i and label==('z' if i==10 else 'uv'[i%2]+str(i//2))
        rows.append(''.join(s))
    schedule(rows,5)
    line=doc.rsplit('are respectively\n')[-1].splitlines()[0]
    quad=re.findall(r'\d{4}',line)
    assert len(quad)==5
    for i,locs in enumerate(quad):
        assert [rows[2*i][k]+rows[2*i+1][k] for k in map(int,locs)]==['00','01','10','11']
    assert len(proof.splitlines())==10
    for i,ln in enumerate(proof.splitlines()):
        idx,*w=ln.split()
        assert int(idx)==i and len(w)==10-i
        for j,p in enumerate(w,i+1):
            a,b=map(int,p)
            assert rows[i][a]==rows[j][a]!='-'
            assert {rows[i][b],rows[j][b]}==set('01')
    print("m=5 printed certificate correct: 77 positions, 20 pattern and 110 parity witnesses")
    # Additive model of F9 = F3[i], i^2=-1; double by field addition.
    def sub(a,b):return (a%3-b%3)%3+3*((a//3-b//3)%3)
    def add(a,b):return sub(a,sub(0,b))
    for a,b in product(range(3),repeat=2):
        if a==b:continue
        assert {((x,add(x,t),sub(x,t))[a],(x,add(x,t),sub(x,t))[b]) for x in range(9) for t in range(1,9)}=={(x,y) for x in range(9) for y in range(9) if x!=y}
    print("F9 grid coverage for all ordered distinct coefficients verified")
Q=11
F=range(Q)
O=(1,0,0)
def mul(a,b):
    # In F11[h]/(h^3-h-3).
    c=[0]*5
    for i,j in product(range(3),repeat=2):c[i+j]+=a[i]*b[j]
    for i in (4,3):
        c[i-2]+=c[i]; c[i-3]+=3*c[i]
    return tuple(x%11 for x in c[:3])
def normal(v):
    scale=pow(next(x for x in v if x),-1,11)
    return tuple(scale*x%11 for x in v)
def dep(a,b,c):
    return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3]) for i in range(3))%11==0
def linear(v,r):return (v[0]*r[0]+v[1]*r[1]+v[2]*r[2])%11
def rebuild():
    assert all((x**3-x-3)%11 for x in F)
    vec=list(product(F,repeat=3))
    P=[(1,t,0) for t in F]+[(0,1,0)]+[(x,y,1) for x,y in product(F,repeat=2)]
    assert len(P)==133 and len(set(map(normal,P)))==133
    I=[]
    for a in P:
        b,=[v for v in vec if mul(a,v)==O]
        I.append(b)
    assert len(set(map(normal,I)))==133
    forced=[]
    depP=depI=triples=0
    for a,b,c in combinations(range(133),3):
        d=dep(P[a],P[b],P[c]); e=dep(I[a],I[b],I[c])
        triples+=1; depP+=d; depI+=e
        assert not (d and e)
        if e and c<13:
            assert c==12
            forced.append((a,b))
    assert depP==depI==133*220
    print("origin triples, dependent original/inverse, forced pairs",triples,depP,depI,forced)
    left=sorted(set(range(12))-{v for pair in forced for v in pair})
    M=forced+list(zip(left[::2],left[1::2]))
    assert sorted(v for pair in M for v in pair)==list(range(12))
    print("complete matching",M)
    rows=[]
    for base,shift in ((P,0),(I,1)):
        for r in vec[1-shift:]:
            row=[linear(v,r) for v in base]
            rows.append(row+[(t+shift)%11 for t in row[:13]])
    sched=['']*13
    for p in range(9):
        d=p+2
        slopes=[v for v in range(13) if v not in M[p%6]]
        assert len(slopes)==11
        perms={}
        for j,(u,v) in enumerate(M+[(12,None)]):
            for w,step in ((u,2),(v,3)):
                if w is None:continue
                if w not in slopes:
                    sched[w]+='-';continue
                b=int(w!=12 and p<6 and (p-j)%6 in (1,step))
                sched[w]+=str(b)
                perm=[0,11-d][::1-2*b]+[x for x in range(1,11) if x!=11-d]
                assert sorted(perm)==list(F) and perm[b]==0 and perm[1-b]==11-d
                perms[w]=perm
        for x,y in product(F,repeat=2):
            row=[x]*133
            for s,j in enumerate(slopes):row[j]=perms[j][(y+s*x)%11]
            rows.append(row+[(t+d)%11 for t in row[:13]])
    schedule([sched[i] for pair in M for i in pair]+[sched[-1]],6)
    for start,end in ((0,6),(6,9)):
        for x,t in product(F,range(1,11)):
            r=[0]*13+[x]*120+[0]*13
            for p in range(start,end):
                for coef,j in enumerate(M[p%6],1):
                    r[j]=(x+coef*t)%11
                    r[j+133]=(r[j]+p+2)%11
            rows.append(r)
    assert len(rows)==3970 and all(len(r)==146 for r in rows)
    data=''.join(' '.join(map(str,row))+'\n' for row in rows).encode()
    assert data==get('array.txt')
    print('Full reconstruction matches',len(data),hashlib.sha256(data).hexdigest())
def saved():
    raw=get('ca_table.csv')
    assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='13d890b496854c95022bb426d0dae26897676097'
    def relevant(rows):return [r for r in rows if int(r['v'])==11 and int(r['t'])==3 and int(r['k'])>=146]
    def loadcsv(n):
        with (home/n).open(newline='') as f:return relevant(csv.DictReader(f))
    def compare(label,rows,key="N"):
        best=min([int(r[key]) for r in rows],default=None)
        print(label,len(rows),best,[(r['k'],r.get('tier')) for r in rows if int(r[key])==best])
        assert best is None or best>3970
        return best
    table=loadcsv('ca_table.csv')
    ok=[r for r in table if r['tier'] in ('CITED','VERIFIED')]
    assert compare('snapshot',ok)==3971
    assert compare('imported Colbourn', [r for r in ok if r['snapshot_id']=='colbourn-2024-11-ug'])==3971
    assert any(int(r['k'])==192 and int(r['N'])==3971 and r['tier']=='VERIFIED' and r['array_sha256']==hashlib.sha256(get('yuan.txt')).hexdigest() for r in ok)
    compare('Bergeron',loadcsv('bergeron.csv'),'N_new')
    compare('derived',loadcsv('derived.csv'))
    compare('Numaro',relevant(json.loads(get('numaro.json'))))
def controls():
    raw=get('array.txt')
    f=out/'reproduce-mutation.txt'
    try:
        for name,data,code in [('placeholder',b'?'+raw[1:],4),('range',b'11'+raw[1:],5),('bad space',raw.replace(b' ',b'  ',1),4),('short',raw[:-1],5),('trailing',raw+b'\n',6),('duplicate last column',b''.join(r.rsplit(b' ',1)[0]+b' '+r.split()[-2]+b'\n' for r in raw.splitlines()),8)]:
            f.write_bytes(data)
            proc=subprocess.run([out/'reproduce-check','claim',f],capture_output=True)
            print(name,proc.returncode,proc.stdout.decode().strip())
            assert proc.returncode==code
    finally:f.unlink(missing_ok=True)
cert()
rebuild()
saved()
controls()
