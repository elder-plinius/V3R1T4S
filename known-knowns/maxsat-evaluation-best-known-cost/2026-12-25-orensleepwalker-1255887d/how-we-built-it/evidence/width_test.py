"""Does the file enforce its treewidth limit K, and does our network keep it?  python width_test.py FILE.wcnf.xz K OBJECT.sol.xz SECONDS
Random networks are fixed in the original file; a SAT solver says whether the file accepts them; an exact test gives their treewidth."""
import sys,os,random,itertools,time,collections,lzma; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from bnlib import load; from pysat.solvers import Solver
def le_k(E,k):  # exact: treewidth of the graph with edge set E <= k ?
    A={}
    for a,b in E: A.setdefault(a,set()).add(b); A.setdefault(b,set()).add(a)
    memo=set()
    def elim(A,v):
        N=A[v]; B={u:set(x) for u,x in A.items() if u!=v}
        for u in N: B[u]|=N; B[u]-={u,v}
        return B
    def rec(A):
        while True:
            for v,N in A.items():
                d=len(N)
                if d<=k and (d<=2 and (d<2 or k>=2) or all(b in A[a] for a,b in itertools.combinations(N,2)) or any(all(b in A[a] for a,b in itertools.combinations(N-{w},2)) for w in N)): A=elim(A,v); break
            else: break
        if len(A)<=k+1: return True
        key=frozenset(A)
        if key in memo: return False
        for v in sorted(A,key=lambda v:len(A[v])):
            if len(A[v])<=k and rec(elim(A,v)): return True
        memo.add(key); return False
    return rec(A)
def moral(net): return {tuple(sorted(e)) for i,P in net.items() for e in itertools.combinations([i,*P],2)}
K=int(sys.argv[2]); d=load(sys.argv[1]); W=d['W'];par=d['par'];n=d['n']; s=Solver(name='cadical195',bootstrap_with=d['H']); R=random.Random(5); t0=time.time(); cnt=collections.Counter(); S=[sorted(g,key=lambda x:W[x]) for g in d['groups']]
A={int(x) for x in lzma.open(sys.argv[3],'rt').read().split() if x!='v'}; on=[x for x in W if x in A]; E=moral({par[x][0]:par[x][1] for x in on})
print(d['h'],'our network: cost',sum(W[x] for x in on),'sets',len(on),'keeps the limit',K,':',le_k(E,K),'; keeps limit',K-1,':',le_k(E,K-1))
empty=[next(x for x in g if not par[x][1]) for g in d['groups']]
while time.time()-t0<float(sys.argv[4]):
    o=list(range(n)); R.shuffle(o); pre=set(); ch=[]; dens=R.choice((.15,.25,.4,.7,1.0))
    for i in o: ch.append(next(x for x in S[i] if par[x][1]<=pre) if R.random()<dens else empty[i]); pre.add(i)
    w=not le_k(moral({par[x][0]:par[x][1] for x in ch}),K); cnt[w,bool(s.solve(assumptions=ch))]+=1
print('random networks wider than the limit: accepted',cnt[True,True],'rejected',cnt[True,False],'; within the limit: accepted',cnt[False,True],'rejected',cnt[False,False])
