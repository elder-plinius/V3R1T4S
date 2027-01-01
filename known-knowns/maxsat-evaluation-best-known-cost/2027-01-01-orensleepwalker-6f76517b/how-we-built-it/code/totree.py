"""Turn a tree file of odt.cpp into a full assignment of the MaxSAT file: python3 totree.py TREE INST.wcnf OUT.v"""
import sys
T=[list(map(int,l.split())) for l in open(sys.argv[1])]; N=1025; cl=[]
S={}   # (sample,node) -> var, read from the path clauses (+leaf -a -b -c)
LP=[[(0,1),(1,1),(3,1)],[(0,1),(1,1),(3,0)],[(0,1),(1,0),(4,1)],[(0,1),(1,0),(4,0)],[(0,0),(2,1),(5,1)],[(0,0),(2,1),(5,0)],[(0,0),(2,0),(6,1)],[(0,0),(2,0),(6,0)]]
for l in open(sys.argv[2]):
    if l[:3]=='h 7' or l[:3]=='h 8' or l[:3]=='h 9' or l[:3]=='h 1':
        t=[int(x) for x in l.split()[1:-1]]
        if len(t)==4 and 7722<=t[0]<=15921:
            s,f=divmod(t[0]-7722,8); 
            for (n,_),x in zip(LP[f],reversed(t[1:])): assert S.setdefault((s,n),abs(x))==abs(x)
assert len(S)==7175 and len(set(S.values()))==7175 and min(S.values())==547
v=[0]*15938; prs=[(a,b) for a in range(13) for b in range(a+1,13)]
for n in range(7):
    a,b,*L=T[1+n]; v[1+78*n+prs.index((a,b))]=1
    for s in range(N): v[S[s,n]]=L[s]
for s in range(N):
    for f in range(8): v[7722+8*s+f]=int(all(v[S[s,n]]==w for n,w in LP[f]))
for f in range(8): v[15922+2*f+T[8][f]]=1
open(sys.argv[3],'w').write('v '+' '.join(str(i if v[i] else -i) for i in range(1,15938))+'\n'); print('tree',T[0][0],[prs[[v[1+78*n+k] for k in range(78)].index(1)] for n in range(7)])
