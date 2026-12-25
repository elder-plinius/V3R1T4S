import sys,pickle,random,math,time,lzma; from pysat.solvers import Solver
h,sol,seed,TL,T0=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]); d=pickle.load(open(f'SCRATCH/bn_{h}.pkl','rb')); W=d['W']; par=d['par']; n=d['n']; R=random.Random(seed)
O=Solver(name='glucose4',bootstrap_with=d['H']); A=set(pickle.load(open(sol,'rb'))) if sol.endswith('pkl') else {int(x) for x in (lzma.open(sol,'rt') if sol.endswith('xz') else open(sol)).read().split() if x.lstrip('-').isdigit()}
cur=[next(x for x in g if x in A) for g in d['groups']]; c=sum(W[x] for x in cur); start=c; best=(c,cur[:]); assert O.solve(assumptions=cur); S=[sorted(g,key=lambda x:W[x]) for g in d['groups']]; t0=time.time(); q=0; seen={}
def acyc(s):
    P=[par[x][1] for x in s]; done=set()
    while len(done)<n:
        a=[i for i in range(n) if i not in done and P[i]<=done]
        if not a: return False
        done.update(a)
    return True
while (e:=time.time()-t0)<TL:
    f=(e%(TL/3))/(TL/3); T=T0*(1-f)**2+T0/300; s=cur[:]
    if f<.02 and e>1: s=best[1][:]; cur,c=s[:],best[0]
    for _ in range(R.choice((1,1,2,2,3))):
        i=R.randrange(n); r=R.random(); g=S[i]
        if r<.75: s[i]=g[min(len(g)-1,int(R.expovariate(1/6)))]
        else:
            Pp=list(par[s[i]][1])
            if Pp:
                j=R.choice(Pp); a=[x for x in g if j not in par[x][1]]; b=[x for x in S[j] if i in par[x][1]]
                s[i]=a[min(len(a)-1,int(R.expovariate(1/4)))]
                if b: s[j]=b[min(len(b)-1,int(R.expovariate(1/4)))]
    c2=sum(W[x] for x in s)
    if s==cur or c2>c and R.random()>math.exp((c-c2)/T) or not acyc(s): continue
    k=tuple(s)
    if k not in seen: seen[k]=O.solve(assumptions=s); q+=1
    if not seen[k]: continue
    cur,c=s,c2
    if c<best[0]: best=(c,s[:])
print(h,'seed',seed,'start',start,'best accepted by the file',best[0],'gain',start-best[0],'file queries',q); pickle.dump(best[1],open(f'scans/2026-12-21-andy-btbn-proof/nets/{h}_file_{best[0]}.pkl','wb'))
