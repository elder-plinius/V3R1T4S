"""python3 eval_tree.py tree.json heart.csv : classify the 1025 patients with the seven lines and count the errors, in exact arithmetic (standard library only)."""
import csv,json,sys
from fractions import Fraction
d=json.load(open(sys.argv[1])); R=[r for r in csv.reader(open(sys.argv[2])) if r]; H=R[0]; e=0; used={}
for r in R[1:]:
    n=0
    while n<7:
        s=d['splits'][n]; n=2*n+(1 if s['A']*Fraction(r[H.index(s['x'])])+s['B']*Fraction(r[H.index(s['y'])])<=s['C'] else 2)
    k=used.setdefault(n-7,[0,0]); k[int(r[13])]+=1; e+=d['leaf_labels'][n-7]!=int(r[13])
for s in d['splits']: print('split %d: %d*%s + %d*%s <= %d'%(s['split'],s['A'],s['x'],s['B'],s['y'],s['C']))
print('leaves (class 0, class 1):',dict(sorted(used.items()))); print('patients',len(R)-1,'errors',e,'accuracy %.2f%%'%(100-100*e/(len(R)-1)))
