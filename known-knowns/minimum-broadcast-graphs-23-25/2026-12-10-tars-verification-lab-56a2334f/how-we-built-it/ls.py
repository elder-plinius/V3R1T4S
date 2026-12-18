# Simulated annealing over graphs with a fixed degree sequence; exact per-source 5-round SAT oracle.
# Usage: ls.py n "d:count,d:count" seed wall_seconds  -> appends JSON lines to ls_out.jsonl, writes cert on success
import sys,json,random,time,math
from pysat.solvers import Solver
from pysat.card import CardEnc,EncType
from pysat.formula import IDPool
R=5
def sched(n,adj,s):
    pool=IDPool(); cl=[]; I=lambda t,v:pool.id(('I',t,v)); C={}
    for v in range(n): cl.append([I(0,v)] if v==s else [-I(0,v)])
    for t in range(1,R+1):
        inc={v:[] for v in range(n)}; into={v:[] for v in range(n)}
        for u in range(n):
            for v in adj[u]:
                c=pool.id(('c',t,u,v)); C[(t,u,v)]=c
                cl+=[[-c,I(t-1,u)],[-c,-I(t-1,v)],[-c,I(t,v)]]; inc[u].append(c); inc[v].append(c); into[v].append(c)
        for v in range(n):
            if len(inc[v])>1: cl+=CardEnc.atmost(inc[v],1,vpool=pool,encoding=EncType.pairwise if len(inc[v])<9 else EncType.seqcounter).clauses
            cl.append([-I(t,v),I(t-1,v)]+into[v]); cl.append([-I(t-1,v),I(t,v)])
    for v in range(n): cl.append([I(R,v)])
    with Solver(name='minisat22',bootstrap_with=cl) as sv:
        if not sv.solve(): return None
        M=set(l for l in sv.get_model() if l>0)
        return [[[u,v] for (t,u,v),c in C.items() if t==tt and c in M] for tt in range(1,R+1)]
def score(n,adj,stop_at=None):
    bad=0; sch={}
    for s in range(n):
        r=sched(n,adj,s)
        if r is None:
            bad+=1
            if stop_at is not None and bad>stop_at: return bad,None
        else: sch[str(s)]=r
    return bad,sch
def randgraph(n,degs,rng):
    while True:
        stubs=[v for v in range(n) for _ in range(degs[v])]; rng.shuffle(stubs); E=set(); ok=True
        for i in range(0,len(stubs),2):
            u,v=stubs[i],stubs[i+1]
            if u==v or (min(u,v),max(u,v)) in E: ok=False; break
            E.add((min(u,v),max(u,v)))
        if ok: return E
def toadj(n,E):
    adj=[set() for _ in range(n)]
    for u,v in E: adj[u].add(v); adj[v].add(u)
    return adj
if __name__=='__main__':
    n=int(sys.argv[1]); spec=sys.argv[2]; seed=int(sys.argv[3]); wall=float(sys.argv[4]); rng=random.Random(seed)
    degs=[]
    for p in spec.split(','):
        d,c=map(int,p.split(':')); degs+=[d]*c
    assert len(degs)==n and sum(degs)%2==0
    E=randgraph(n,degs,rng); cur,_=score(n,toadj(n,E)); best=cur; T=1.0; t0=time.time(); it=0
    while time.time()-t0<wall:
        it+=1; L=list(E); (a,b),(c,d)=rng.sample(L,2)
        if rng.random()<0.5: c,d=d,c
        if len({a,b,c,d})<4 or (min(a,c),max(a,c)) in E or (min(b,d),max(b,d)) in E: continue
        E2=set(E); E2-= {(a,b),(c,d)} if (a,b) in E else set(); E2.discard((min(a,b),max(a,b))); E2.discard((min(c,d),max(c,d)))
        E2|={(min(a,c),max(a,c)),(min(b,d),max(b,d))}
        new,sch=score(n,toadj(n,E2),stop_at=cur+3)
        if new<=cur or rng.random()<math.exp((cur-new)/T):
            E,cur=E2,new
            if new<best: best=new
            if new==0:
                cert={'n':n,'rounds':R,'edges':[list(e) for e in sorted(E)],'schedules':sch}
                json.dump(cert,open(f'cert_ls_{n}_{len(E)}_{seed}.json','w')); print(json.dumps({'n':n,'spec':spec,'seed':seed,'res':True,'it':it,'sec':round(time.time()-t0)}),flush=True); sys.exit(0)
        T=max(0.05,T*0.9995)
        if it%200==0: print(json.dumps({'n':n,'spec':spec,'seed':seed,'it':it,'cur':cur,'best':best,'sec':round(time.time()-t0)}),flush=True)
    print(json.dumps({'n':n,'spec':spec,'seed':seed,'res':False,'best':best,'it':it,'sec':round(time.time()-t0)}),flush=True)
