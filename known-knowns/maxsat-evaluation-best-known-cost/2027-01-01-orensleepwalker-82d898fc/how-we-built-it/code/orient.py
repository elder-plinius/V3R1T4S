"""orient.py TREE LINES.json OUT : mirror every split whose left side is above its line (coefficient of the second feature negative), swapping the branches below it. Same tree, same errors;
the MaxSAT file only accepts splits whose left side is the lower one."""
import sys,json
T=[list(map(int,l.split())) for l in open(sys.argv[1])]; D=json.load(open(sys.argv[2]))['splits']; s=[dict(r=T[1+n],B=D[n]['B']) for n in range(7)]; lab=T[8]
def sub(n): # tree as nested lists
    return lab[n-7] if n>=7 else [s[n],sub(2*n+1),sub(2*n+2)]
def fix(t):
    if not isinstance(t,list): return t
    q,l,r=t[0],fix(t[1]),fix(t[2])
    if q['B']<0: q=dict(r=q['r'][:2]+[1-x for x in q['r'][2:]],B=-q['B']); l,r=r,l
    assert q['B']!=0; return [q,l,r]
t=fix(sub(0)); lv=[t]; rows=[]
for _ in range(3): rows+=[x[0]['r'] for x in lv]; lv=[y for x in lv for y in x[1:]]
open(sys.argv[3],'w').write('\n'.join([str(T[0][0])]+[' '.join(map(str,r)) for r in rows]+[' '.join(map(str,lv))])+'\n')
