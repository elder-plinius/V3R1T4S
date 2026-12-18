"""Integer checker for the ternary certificate. Sum each row over ordered types."""
from spectral import exact
from collections import Counter,defaultdict
from model import Model, count, side, patterns
from centers import near

def check(t,c):
    assert t=='A3(13,6)'
    M=c['exclude']
    exact.ints([M,c['margin']])
    assert M>1
    m=Model(t,M)
    linear={str(tag):u for tag,u in m.linear()}
    orient={(r,k):(x,y) for r,x,y,i,j,k in m.items}
    total=[0]*len(m.T)
    G=defaultdict(Counter)
    for w,tag in c['terms']:
        op,*args=tag
        exact.ints([w,args])
        assert w>0 or op=='E'
        if op in ('S','W'):
            *idx,V=args
            if op=='S':
                l,s,h=idx
                assert l==0 and s>=0 and h>=0 and s+2*h<=13 and len(V)==len(m.D)
            else:
                assert idx in ([1],[2],[3],[100]) and len(V)==(13 if idx==[100] else 14)
            g=G[tuple(idx)]
            for i,v in enumerate(V):
                for j,u in enumerate(V):g[i,j]+=w*v*u
        elif op=='R':
            i,j,u,v,z,f,U=args
            k=m.ids[i,j]
            r=m.T[tuple(map(tuple,(u,v,z)))+(f,)]
            x,y=orient[r,k]
            assert exact.rec(exact.blocks(0,13,3,x,y),6)==U
            total[k]+=w*U
            total[r]-=w
        else:
            for i,x in linear[str(tag)].items():total[i]+=w*x
    for mode,g in G.items():
        if len(mode)==3:
            for r,i,j,x in m.block(*mode): total[r]+=g[i,j]*x
    # All centers before subtracting those covered by disjoint balls.
    for n,key in [(13,3),(12,100)]:
        for X in patterns(n,3):
            i,j,k=side(X)
            for original,mult in ([(k,1)] if n==13 else [(k,13-k),(k+1,k+1)]):
                if (0,original) in m.ids:
                    total[m.ids[0,original]]+=mult*count(n,3,X)*G[key,][i,j]
    # On puncturing, group the deleted coordinates by their column type.
    for r,_,X,*_ in m.items:
        counts=(13-sum(X),)+X
        for (h,i,j),mult in near(3,2,*counts).items():
            total[r]+=mult*((G[h,][i,j] if h else 0)-G[3,][i,j])
        for k,u in enumerate(counts):
            if not u:continue
            rep=list(counts)
            rep[k]-=1
            for (_,i,j),mult in near(3,2,*rep).items():
                total[r]-=u*mult*G[100,][i,j]
    assert -total[0]-(M*M-1)*max(0,*total[1:])==c['margin']>0
    return M-1
