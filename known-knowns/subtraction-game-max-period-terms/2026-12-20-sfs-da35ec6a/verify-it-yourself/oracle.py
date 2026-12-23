"""Definition oracle using literal subtraction lengths on heaps. No integer-masked game representation."""
from itertools import combinations
def require(ok, reason):
    if not ok: raise ValueError(reason)
def sequence(S,binary=False):
    m=tuple(sorted(S))
    require(m and len(m)==len(set(m)) and all(type(a)==int and a>0 for a in m),'moves')
    width=max(m)
    g=[]
    first={}
    while True:
        reachable=set()
        for s in m:
            if s>len(g):break
            reachable.add(g[len(g)-s])
        missing=0
        while missing in reachable:missing+=1
        g.append(int(missing>0) if binary else missing)
        if len(g)<width:continue
        state=tuple(g[-width:])
        here=len(g)-width
        if state in first: return first[state],here-first[state],g
        first[state]=here
def audit(S,t,p,binary=False):
    u,q,g=sequence(S,binary)
    require((t,p)==(u,q),'wrong onset or least period')
    require(g[t:t+max(S)]==g[t+p:t+p+max(S)],'unequal windows')
    require(t==0 or g[t-1]!=g[t+p-1],'early agreement')
    for j in range(1,p):
        if p%j==0:require(any(g[t+k]!=g[t+(k+j)%p] for k in range(p)),'shorter period')
    return True
def witnesses(width):
    for size in range(width):
        for lower in combinations(range(1,width),size): yield (*lower,width)
if __name__=='__main__':
    for s,t,p,kind in [((1,),0,2,False),((2,4,7),8,3,False),((2,4,7),4,3,True),((2,3),0,5,True)]:
        require(audit(s,t,p,kind),'positive failed')
        print('accepted',s,'binary' if kind else 'nimber',t,p)
        for tu,pu in [(t,2*p),(t+1,p)]:
            try:audit(s,tu,pu,kind)
            except ValueError as ex:print('rejected',tu,pu,str(ex))
            else:raise RuntimeError('bad claim accepted')
    for s in ((),(0,2),(2,2)):
        try:sequence(s)
        except ValueError:pass
        else:raise RuntimeError('bad set')
    print('PASS')
