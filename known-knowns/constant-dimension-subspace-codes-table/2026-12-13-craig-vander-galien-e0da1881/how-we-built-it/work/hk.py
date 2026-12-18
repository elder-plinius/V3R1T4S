"""HK §5 at one point, then choose the simultaneous extensions of §6."""
from field import *
from collections import Counter,defaultdict
from pathlib import Path
import random,json,sys
here=Path(__file__).resolve().parent
class HK:
    def __init__(self,q):
        F=field(q,4);S=F.Q
        self.q,self.S,self.F=q,S,F
        self.add=add=F.add
        # Tables in polynomial coordinates (no assumption on the order of X).
        for g in range(q,S):
            a=[1]
            for i in range(S-1):
                a.append(F.mul(a[-1],g))
                if a[-1]==1:break
            if len(a)==S:break
        assert len(a)==S and a[-1]==1
        L=[0]*S
        for i,x in enumerate(a[:-1]):L[x]=i
        a=a[:-1]*2
        self.mul=mul=lambda x,y:a[L[x]+L[y]] if x and y else 0
        self.div=div=lambda x,y:a[L[x]-L[y]+S-1] if x else 0
        self.pow=pw=lambda x:a[L[x]*q%(S-1)] if x else 0
        self.alt=lambda x,y:add(mul(x,pw(y)),mul(F.neg[1],mul(y,pw(x))))
        tr=lambda x:add(add(x,pw(x)),pw(pw(add(x,pw(x)))))
        d=next(x for x in F.basis if tr(x))
        self.d=d
        w=[add(x,mul(F.neg[1],mul(d,div(tr(x),tr(d))))) for x in F.basis if x!=d]
        self.W=w
        emb=[0]
        for x in w:emb=[add(y,mul(c,x)) for c in range(q) for y in emb]
        assert len(set(emb))==q**3
        self.emb=emb
        def norm(x):
            if not x:return 0
            y=x
            while not y%q:y//=q
            return div(x,y%q)
        self.nr=[norm(x) for x in range(S)]
        self.pts=[x for x in range(1,S) if self.nr[x]==x]
    def on(self,x,y):
        return [x]+[self.nr[self.add(y,self.mul(i,x))] for i in range(self.q)]
    def candidates(self):
        q=self.q
        for i in range(gauss(q,3,2)):
            a,b=grass(q,3,2,i)
            c=next(x for x in [1,q,q*q] if x not in self.on(a,b))
            h=self.alt(self.emb[a],self.emb[b])
            for j in range(q):
                u=self.add(self.d,self.mul(j,self.emb[c]))
                x,y=(self.div(self.alt(u,self.emb[v]),h) for v in [a,b])
                yield [a,b,x,y,u]
    def keys(self,row):
        # Each group has q-1 scalar multiples. Index all projected points
        # and the projective directions modulo the right point 1.
        a,b,x,y,u=row
        for p in self.on(a,b):
            i=next(k for k in range(3) if a//self.q**k%self.q)
            j=next(k for k in range(3) if b//self.q**k%self.q)
            z=self.add(self.mul(x,p//self.q**i%self.q),self.mul(y,p//self.q**j%self.q))
            assert z//self.q
            yield p,self.nr[z//self.q]
    def secants(self,a,b):
        # Normalize each point P on this line to 1 by dividing the right
        # coordinates by P, then take the direction of the quotient by 1.
        for r in self.on(a,b):
            yield r,self.nr[self.div(b if r==a else a,r)//self.q]
    def choose(self,trials=12):
        q=self.q
        rows=list(self.candidates())
        count=Counter(t for row in rows for t in self.keys(row))
        core=[];wild=[]
        for row in rows:
            (wild if any(count[t]>1 for t in self.keys(row)) else core).append(row)
        assert len(core)==q**3+q and len(wild)==q**2
        bans=defaultdict(int)
        for row in core:
            for t in self.keys(row):bans[t]=-1
        for j,row in enumerate(wild):
            for t in self.keys(row):bans[t]|=1<<j
        pool=[]
        for i in range(gauss(q,4,2)):
            a,b=grass(q,4,2,i)
            rays=list(self.secants(a,b))
            valid=[(p,[(r,bans[p,v]) for r,v in rays]) for p in self.pts if p<q**3 and all(bans[p,v]>=0 for r,v in rays)]
            assert valid
            pool.append((a,b,valid))
        best=[];rng=random.Random(11905)
        for _ in range(trials):
            rng.shuffle(pool)
            taken=set();allowed={r:(1<<len(wild))-1 for r in self.pts}
            E=[]
            for a,b,valid in pool:
                choices=[]
                for p,obs in valid:
                    if any((p,r) in taken or not allowed[r]&~v for r,v in obs):continue
                    choices.append((min((allowed[r]&~v).bit_count() for r,v in obs),rng.random(),p,obs))
                if not choices:continue
                _,_,p,obs=max(choices)
                E.append([p,a,b])
                for r,v in obs:
                    taken.add((p,r));allowed[r]&=~v
            if len(E)>len(best):
                best=E;sel=[(allowed[r]&-allowed[r]).bit_length()-1 for r in self.pts]
        if q==3:
            # Refill after dropping a small random subset of the selected
            # lines. Keep a plateau walk and save every strict improvement.
            pool0={(a,b):dict(valid) for a,b,valid in pool}
            current=best
            for _ in range(3200):
                k=rng.randrange(3,23)
                keep=rng.sample(current,len(current)-k)
                occupied=set();taken=set();allowed={r:(1<<len(wild))-1 for r in self.pts}
                def include(p,a,b):
                    obs=pool0[a,b][p]
                    if any((p,r) in taken or not allowed[r]&~v for r,v in obs):return False
                    occupied.add((a,b))
                    for r,v in obs:
                        taken.add((p,r));allowed[r]&=~v
                    return True
                for p,a,b in keep:assert include(p,a,b)
                rng.shuffle(pool)
                for a,b,valid in pool:
                    if (a,b) in occupied:continue
                    rng.shuffle(valid)
                    for p,obs in valid:
                        if include(p,a,b):
                            keep.append([p,a,b]);break
                if len(keep)>=len(current) or (len(keep)==len(current)-1 and rng.random()<0.045):current=keep
                if len(keep)>len(best):
                    best=keep;sel=[(allowed[r]&-allowed[r]).bit_length()-1 for r in self.pts]
        return dict(f=self.F.f,W=self.W,core=core,options=wild,select=sel,E=best)
def path(q):return here.parent/'codes'/f'hk{q}.json'
def size(q,data):return q**8-q**7+q**3+(q**4-1)*(len(data['core'])+1)+len(data['E'])
if __name__=='__main__':
    for q in map(int,sys.argv[1:]):
        H=HK(q);data=H.choose({2:80,3:1800}.get(q,12))
        path(q).write_text(json.dumps(data,separators=(',',':'))+'\n')
        print(q,len(data['E']),size(q,data),size(q,data)-(q**8+q**5+q**4+q*q-q),flush=True)
