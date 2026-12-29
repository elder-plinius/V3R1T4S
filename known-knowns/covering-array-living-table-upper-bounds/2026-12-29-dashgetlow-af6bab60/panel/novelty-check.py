"""Run with python3 -B panel/novelty-check.py from review root."""
import csv,hashlib,json,subprocess
from collections import Counter
from itertools import combinations, product
from pathlib import Path
def read(name):
 return list(csv.DictReader(Path(name).open()))
def same(r,t,v,k):return int(r['t'])==t and int(r['v'])==v and int(r['k'])>=k
def best(table,t,v,k):
 return min((int(r['N'])for r in table if same(r,t,v,k)),default=10**10)
def records(name):
 rows=read(name)
 return [r for r in rows if r['tier'] in ('CITED','VERIFIED')]
D=records('panel/novelty-live.csv')
for name in ['panel/novelty-live.csv','claim/ca_table.csv']:
 rows=records(name)
 assert best(rows,3,11,146)==3971
 print(name,hashlib.sha256(Path(name).read_bytes()).hexdigest(),len(rows))
 print('staircase',[(k,best(rows,3,11,k)) for k in [133,134,135,144,145,146,181,182,192,193]])
 print('attainers',[(r['tier'],r['k'],r['snapshot_id'])for r in rows if same(r,3,11,146)and int(r['N'])==3971])
H=[(int(k),int(n),a)for k,n,a in (s.split() for s in Path('supplement/colbourn.txt').read_text().splitlines() if s)]
assert sorted((k,n)for k,n,a in H if a=='C')==sorted((int(r['k']),int(r['N']))for r in D if same(r,3,11,0)and r['snapshot_id']=='colbourn-2024-11-ug')
assert len(H)==58 and min(n for k,n,a in H if k>=146)==min(n for k,n,a in H if k>=146 and a=='C')==3971
print('historical',Counter(a for k,n,a in H))
B=read('claim/bergeron.csv');N=json.load(open('claim/numaro.json'));Z=read('claim/derived.csv')
print('Bergeron, Numaro, derived',len(B),len(N),len(Z),max(int(r['k'])for r in B if same(r,3,11,0)),best(Z,3,11,146))
assert not any(same(r,3,11,146)for r in B+N)
for src in ['current','pinned']:
 data=json.load(open('panel/novelty-'+src+'.json'))
 assert data['truncated'] is False
 names={x['path']for x in data['tree']if x['path'].startswith('known-knowns/') and x['type']=='blob'}
 assert not any('covering-array' in x for x in names)
 if src=='pinned':assert names==set(Path('claim/known-paths.txt').read_text().splitlines())
 b=Path('claim/TROPHY_CASE.md').read_bytes()
 assert [x['sha']for x in data['tree']if x['path']=='TROPHY_CASE.md']==[hashlib.sha1(b'blob %d\0'%len(b)+b).hexdigest()]
 print(src,data['sha'],len(names))
for name in ['array','yuan']:
 file='claim/'+name+'.txt'
 a=[list(map(int,x.split()))for x in open(file)]
 assert set(v for r in a for v in r)==set(range(11))
 assert len(set(tuple(x)for x in a))==len(a)==(3970 if name=='array'else 3971)
 assert {len(x)for x in a}=={146 if name=='array' else 192}
 print(name,hashlib.sha256(Path(file).read_bytes()).hexdigest(),Counter(tuple(sorted(Counter(col).values()))for col in zip(*a)))
# Recursive derivation (fixing a column to a least frequent symbol) and
# alphabet merging with standard one-row credit per merged symbol.
Q=[dict(t=x['t'],v=x['q'],k=x['k'],N=x['N'])for x in read('panel/novelty-families.csv')]
def derive(r):
 t,v,k,n=map(int,[r['t'],r['v'],r['k'],r['N']])
 return (n//v**(t-3)-(v-11),t,v,k,n)
for src in [D,Q]:
 for t0,v0 in [(3,11),(4,11),(3,12)]:
  print('derive/fuse',min(derive(r) for r in src if int(r['t'])>=t0 and int(r['v'])>=v0 and int(r['k'])>=146+int(r['t'])-3))
 print('doubling base',min(derive(r)for r in src if int(r['t'])>=3 and int(r['v'])>=11 and int(r['k'])>=73+int(r['t'])-3))
print('CK, CMTW34, add1',best(D,3,11,73)+10*best(D,2,11,73),best(D,3,11,14)+10*best(D,2,11,14)+1210,best(D,3,11,145)+1210)
for v in [9,11,13,17,19,23,25]:
 k=v*v+2*v+3
 print('related, no extra claim',v,k,best(D,3,v,k),3*v**3-2*v-1)
# Reconstruct Walker's Sherwood family, removing repeated constants.
head,*lines=Path('panel/novelty-walker.cphf').read_text().splitlines()
assert list(map(int,head.split()))==[3,146,11,3]
S=[[(int(c,11),int(d,11)) for c,d in r.split()]for r in lines]
assert len(S)==3 and all(len(row)==146 for row in S)
def sep(A,i,j,k):
 a,b=A[i];c,d=A[j];e,f=A[k]
 return ((c-a)*(f-b)-(e-a)*(d-b))%11
assert all(any(sep(A,i,j,k)for A in S)for i,j,k in combinations(range(146),3))
walker=[[z]*146 for z in range(11)]
for A in S:
 for x,y,z in product(range(11),repeat=3):
  if x or y:walker.append([(x*c+y*d+z)%11 for c,d in A])
Path('panel/novelty-walker.txt').write_text(''.join(' '.join(map(str,x))+'\n' for x in walker))
subprocess.run(['cc','-O3','-std=c11','panel/novelty-drop.c','-o','panel/novelty-drop'],check=True)
for file,n,k in [('panel/novelty-walker.txt',3971,146),('claim/yuan.txt',3971,192),('claim/array.txt',3970,146)]:
 out=subprocess.check_output(['panel/novelty-drop',file,str(n),str(k)],text=True)
 print(out.strip());assert 'Rows short 0\n' in out
