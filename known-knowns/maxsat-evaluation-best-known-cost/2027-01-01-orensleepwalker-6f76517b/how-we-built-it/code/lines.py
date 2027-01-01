"""lines.py TREE heart.csv OUT.json : write each split of the tree as an integer line A*x+B*y<=C (left side), found by LP with the largest margin and rounded; checked exactly."""
import sys,json,csv
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
T=[list(map(int,l.split())) for l in open(sys.argv[1])]; R=list(csv.reader(open(sys.argv[2]))); H=R[0]; X=[[Fraction(x) for x in r[:13]] for r in R[1:] if r]; Y=[int(r[13]) for r in R[1:] if r]; out=[]
for n in range(7):
    a,b,*L=T[1+n]; P=np.array([[float(x[a]),float(x[b])] for x in X]); m,s=P.mean(0),P.std(0)+1e-9; Q=(P-m)/s; sg=np.where(np.array(L)==1,1.,-1.)
    r=linprog([0,0,0,-1],A_ub=np.c_[sg[:,None]*Q,-sg,np.ones(len(sg))],b_ub=np.zeros(len(sg)),bounds=[(-1,1),(-1,1),(-9,9),(0,None)],method='highs'); w=r.x[:2]/s; c=r.x[2]+w @ m
    for k in range(1,14):
        z=10**k/max(abs(w)); A,B,C=(round(v*z) for v in (*w,c)); 
        if all((A*x[a]+B*x[b]<=C)==bool(l) for x,l in zip(X,L)): break
    else: raise SystemExit('no exact line for split %d margin %g'%(n,r.x[3]))
    out.append(dict(split=n,x=H[a],y=H[b],A=A,B=B,C=C))
d=dict(rule='at split n go to split 2n+1 when A*x+B*y<=C, otherwise to 2n+2; splits 7..14 are the leaves',splits=out,leaf_labels=T[8]); json.dump(d,open(sys.argv[3],'w'),indent=1)
