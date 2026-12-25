"""Read a BTWBNSL file (original clauses): score table per node with parents, every fact checked by unit propagation (see dp_bound.py)."""
import lzma,math,gbdc
from pysat.solvers import Solver
def load(p,check=True):
    h=p.split('/')[-1].split('.')[0]; assert gbdc.wcnfhash(p)==h; H=[];W={}
    for l in lzma.open(p,'rt'):
        if l[0]=='c': continue
        t=l.split(); L=[int(x) for x in t[1:-1]]
        if t[0]=='h': H.append(L)
        else: assert len(L)==1 and L[0]<0 and -L[0] not in W; W[-L[0]]=int(t[0])
    unit=[L[0] for L in H if len(L)==1 and L[0] in W]
    G=[L for L in H if all(x in W for x in L) and max(L)-min(L)==len(L)-1]; groups=[]
    for L in sorted(G,key=min):
        groups.append(L)
    assert sorted(x for g in groups for x in g)==sorted(W),'groups'; n=len(groups); kb=math.ceil(math.log2(n)); bit=lambda i,k:B0+kb*i+k
    grp={x:i for i,g in enumerate(groups) for x in g}
    g=Solver(name='glucose4',bootstrap_with=H); base=set(g.propagate([])[1]); HP={}
    for L in H:
        neg=[-x for x in L if -x in W]
        if len(neg)==1 and len(L)==kb+1: HP.setdefault(neg[0],[]).append([x for x in L if -x not in W])
    # position bits: every literal that an order slot forces false by a binary clause is a parent's bit; the block has n*kb variables
    sl={a for x in HP for L in HP[x] for a in L}; N={-y for L in H if len(L)==2 for a,y in (L,L[::-1]) if -a in sl and y<0}; assert N and max(N)-min(N)<n*kb,(len(N),n,kb)
    cand=[]
    for B0 in range(max(N)-n*kb+1,min(N)+1):
        neg={}; 
        for L in H:
            if len(L)==2:
                for a,y in (L,L[::-1]):
                    if -a in sl and B0<=abs(y)<B0+n*kb: neg.setdefault(-a,[]).append(y)
        ok=all(len(v)==2 and v[0]*v[1]<0 and (abs(v[0])-B0)%kb==(abs(v[1])-B0)%kb for v in neg.values())
        own=ok and all(any({(y-B0)//kb for a in L for y in neg.get(a,[]) if y>0}=={grp[x]} for L in HP[x]) for x in HP)
        if own: cand.append(B0)
    assert len(cand)==1,('position block',cand); B0=cand[0]
    memo={}
    def slot(sl):  # list of (parent j, child i): sl true forces position(j)<position(i); None if the literal is impossible
        if sl not in memo:
            ok,P=g.propagate([sl])
            if not ok: memo[sl]=None; return None
            P=set(P)-base; r=set()
            pos=[divmod(x-B0,kb) for x in P if B0<=x<B0+kb*n]; ne=[divmod(-x-B0,kb) for x in P if B0<=-x<B0+kb*n]
            for i,k in pos:
                for j,k2 in ne:
                    if k==k2 and i!=j and all(not (o:=g.propagate([sl,sg*bit(i,m)]))[0] or sg*bit(j,m) in o[1] for m in range(k+1,kb) for sg in(1,-1)): r.add((j,i))
            memo[sl]=r
        return memo[sl]
    par={}
    for x,i in grp.items():
        P=set()
        for L in HP.get(x,[]):
            c=None
            for a in L:
                r=slot(a)
                if r is None: continue
                c=set(r) if c is None else c&r
            if c:
                for j,i2 in c:
                    if i2==i: P.add(j)
        assert len(P)==len(HP.get(x,[])),(x,i,P,len(HP.get(x,[])))
        par[x]=(i,frozenset(P))
    return dict(h=h,n=n,H=H,W=W,groups=groups,par=par,unit=unit)
def table(d): return [sorted((d['W'][x],tuple(sorted(d['par'][x][1]))) for x in g) for g in d['groups']]
