"""Try smaller excluded sizes. A miss is only a heuristic stopping point."""
from ambient import Path,sys,find,json

def tighten(t,M):
    r=find(t,M)
    if not r:return
    lo=json.loads(Path('targets.json').read_text())[t][0]
    step=1
    while r['exclude']-1>lo:
        m=max(lo+1,r['exclude']-step)
        s=find(t,m)
        if s:
            r=s
            step*=2
        else:
            lo=m
            step=max(1,(r['exclude']-lo)//2)
    return r
