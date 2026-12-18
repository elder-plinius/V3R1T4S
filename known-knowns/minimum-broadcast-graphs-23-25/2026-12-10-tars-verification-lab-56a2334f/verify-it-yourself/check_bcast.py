# Independent broadcast-graph certificate checker (stdlib only).
# cert JSON: {"n":..,"rounds":..,"edges":[[u,v],..],"schedules":{"s":[[[u,v],..] per round]}} ; call u->v means u informs v.
import json,sys
def check(c,maxedges=None):
    n=c['n']; R=c['rounds']; E=set()
    for u,v in c['edges']:
        assert 0<=u<n and 0<=v<n and u!=v, 'bad vertex/loop'
        e=frozenset((u,v)); assert e not in E,'parallel edge'; E.add(e)
    if maxedges is not None: assert len(E)<=maxedges, f'{len(E)} edges > {maxedges}'
    S=c['schedules']; assert sorted(int(s) for s in S)==list(range(n)),'need a schedule from every source'
    for s,rounds in S.items():
        s=int(s); inf={s}; assert len(rounds)<=R
        for calls in rounds:
            busy=set(); new=set()
            for u,v in calls:
                assert frozenset((u,v)) in E, f'src {s}: call {u}-{v} not an edge'
                assert u not in busy and v not in busy, f'src {s}: vertex in two calls'
                busy|={u,v}
                assert u in inf and v not in inf, f'src {s}: call {u}->{v} not informed->uninformed'
                new.add(v)
            inf|=new
        assert len(inf)==n, f'src {s}: only {len(inf)} informed'
    return len(E)
if __name__=='__main__':
    c=json.load(open(sys.argv[1])); m=int(sys.argv[2]) if len(sys.argv)>2 else None
    try: print('PASS edges=%d n=%d rounds=%d'%(check(c,m),c['n'],c['rounds']))
    except AssertionError as e: print('FAIL',e); sys.exit(1)
