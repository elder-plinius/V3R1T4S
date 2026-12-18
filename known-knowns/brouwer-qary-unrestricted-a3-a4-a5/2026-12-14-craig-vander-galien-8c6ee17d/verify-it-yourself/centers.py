"""Count centers by a generating function for the five coordinate types."""
from collections import Counter
from functools import cache

@cache
def near(q,r,e,p,u,v,f):
    if e+p+u+v+f==0:return {(0,0,0):1}
    a=[e,p,u,v,f]
    k=next(h for h,x in enumerate(a) if x)
    a[k]-=1
    s,t=[(0,0),(1,1),(1,0),(0,1),(1,2)][k]
    ans=Counter()
    for (d,i,j),w in near(q,r,*a).items():
        for z in range(q if d<r else 1):
            ans[d+(z!=0),i+(z!=s),j+(z!=t)]+=w
    return ans
