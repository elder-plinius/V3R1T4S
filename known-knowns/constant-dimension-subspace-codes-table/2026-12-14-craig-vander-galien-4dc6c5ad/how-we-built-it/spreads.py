"""Hall spreads by regulus reversal in Desarguesian spreads."""
from graph import field,vec
import sys
q=int(sys.argv[1])
add,mul=field(q)
def extension(k):
    size=q**k
    def plus(x,y):
        return sum(add(a,b)*q**i for i,(a,b) in enumerate(zip(vec(x,k,q),vec(y,k,q))))
    for f in range(1,size):
        if not f%q:continue
        seq=[];x=1;seen=set()
        while x not in seen:
            seq.append(x);seen.add(x)
            x=plus((x*q)%size,sum(mul(t,x*q//size)*q**j for j,t in enumerate(vec(f,k,q))))
        if x==1 and len(seq)==size-1:break
    else:raise ValueError()
    log={v:i for i,v in enumerate(seq)}
    def prod(x,y):
        return seq[(log[x]+log[y])%(size-1)] if x*y else 0
    return plus,prod,seq,f
plus,prod,seq,f=extension(2)
R=range(q);K=range(q*q);P=[1+q*t for t in R]+[q]
conj={x:x for x in K}
for x in K:
    for _ in range(q-1):conj[x]=prod(conj[x],x)
def graph(a,b,x):
    return plus(prod(a,x),prod(b,conj[x]))
g,d=next((b,y) for b in range(1,q*q) for y in K if all(graph(plus(y,t),b,x)!=0 for t in R for x in P))
def line(a,b):
    return [x+q*q*graph(a,b,x) for x in (1,q)]
for a in K:print(*line(a,0))
print(q*q,q**3)
for s in P:
    for z in [q*j if s!=q else j for j in R]:
        for t in range(1,q):
            b=prod(s,t)
            for h in R:print(*line(plus(plus(z,prod(d,b)),prod(s,h)),prod(g,b)))
        for p in P:print(p+q*q*prod(z,p),q*q*prod(s,p))
print(extension(3)[-1])
