"""python3 object_to_tree.py INSTANCE.wcnf.xz OBJECT.sol.xz tree.json heart.csv     (standard library only)
Ties the object to the readable tree: for each of the 7 splits, the feature pair chosen in the object and the side of each of the 1025 patients must be those of the line in tree.json."""
import csv,json,lzma,sys
from fractions import Fraction
v=[None]+[int(x)>0 for x in lzma.open(sys.argv[2],'rt').read().split()[1:]]; N=1025; S={}; d=json.load(open(sys.argv[3])); R=[r for r in csv.reader(open(sys.argv[4])) if r]; H=R[0]; R=R[1:]
LP=[(0,1,3),(0,1,3),(0,1,4),(0,1,4),(0,2,5),(0,2,5),(0,2,6),(0,2,6)]; lab={}
for l in lzma.open(sys.argv[1],'rt'): # 'leaf variable or not the three sides on its path' gives the side variables
    if l[:2]!='h ': continue
    t=[int(x) for x in l.split()[1:-1]]
    if len(t)==4 and 7722<=t[0]<=15921:
        s,f=divmod(t[0]-7722,8)
        for n,x in zip(LP[f],reversed(t[1:])): assert S.setdefault((s,n),abs(x))==abs(x)
assert len(S)==7*N and len(set(S.values()))==7*N
pairs=[(a,b) for a in range(13) for b in range(a+1,13)]
for n,s in enumerate(d['splits']):
    ch=[pairs[k] for k in range(78) if v[1+78*n+k]]; assert ch==[(H.index(s['x']),H.index(s['y']))],(n,ch)
    for i,r in enumerate(R): assert v[S[i,n]]==(s['A']*Fraction(r[H.index(s['x'])])+s['B']*Fraction(r[H.index(s['y'])])<=s['C']),(n,i)
print('the object is the tree of tree.json: 7 feature pairs and',7*N,'patient sides agree')
