"""python3 check_bound.py INSTANCE.wcnf.xz weights.csv     (standard library only, whole numbers)
Every hard clause of the file has only positive literals and every soft clause is a single negated variable of weight 1, so the cost of an assignment is the number of
true variables. weights.csv gives whole-number weights to hard clauses (numbered 1, 2, ... in file order). If no variable collects more than M from the clauses it is in, then each true
variable pays for at most M of the total weight S, and every clause must be paid for, so at least S/M variables are true."""
import csv,lzma,sys
w={int(r['clause']):int(r['weight']) for r in csv.DictReader(open(sys.argv[2]))}; assert all(x>0 for x in w.values()); load={}; i=s=0; top=None; used=0; soft=set()
for l in lzma.open(sys.argv[1],'rt'):
    t=l.split()
    if not t or t[0][0]=='c': continue
    if t[0]=='p': top=t[4]; continue
    x=[int(z) for z in t[1:-1]]
    if t[0]==top or t[0]=='h':
        i+=1; assert min(x)>0
        if i in w:
            used+=1
            for v in set(x): load[v]=load.get(v,0)+w[i]
    else: assert t[0]=='1' and len(x)==1 and x[0]<0 and x[0] not in soft; soft.add(x[0])
assert used==len(w) and all(-v in soft for v in load); S=sum(w.values()); M=max(load.values()); print('hard clauses',i,'weighted',used,'total weight',S,'largest load',M); print('EVERY ASSIGNMENT COSTS AT LEAST',-(-S//M))
