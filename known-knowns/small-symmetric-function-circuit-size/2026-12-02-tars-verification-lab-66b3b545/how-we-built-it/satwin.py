import sys, random, itertools, time
sys.path.insert(0,'.')
import ckt, simp
from pysat.solvers import Glucose4
from pysat.card import CardEnc

def synth(nin, rows, outvals, r, budget=20000):
    """rows: list of tuples of input bits (len nin). outvals: list of list per output (bit per row).
    find r-gate circuit (normal gates) ; outputs may be any node with polarity. returns gates,outs or None/'unk'"""
    cnt=[0]
    def nv(): cnt[0]+=1; return cnt[0]
    cl=[]
    N=nin+r; T=len(rows)
    S={}; F={}; X={}
    for j in range(r):
        i=nin+j
        sel=[]
        for a in range(i):
            for b in range(a+1,i):
                S[j,a,b]=nv(); sel.append(S[j,a,b])
        cl.append(sel)
        cl+= [[-p,-q] for p,q in itertools.combinations(sel,2)]
        for pq in (1,2,3): F[j,pq]=nv()
        for t in range(T): X[i,t]=nv()
    def val(node,t):  # literal or bool
        if node<nin: return rows[t][node]
        return X[node,t]
    for j in range(r):
        i=nin+j
        for a in range(i):
            for b in range(a+1,i):
                s=S[j,a,b]
                for t in range(T):
                    va=val(a,t); vb=val(b,t)
                    for p in (0,1):
                        for q in (0,1):
                            # if s and a==p and b==q then x == f(p,q)
                            base=[-s]
                            ok=True
                            for v,want in ((va,p),(vb,q)):
                                if isinstance(v,int) and not isinstance(v,bool) and v>1 or (isinstance(v,int) and v not in (0,1)) :
                                    base.append(-v if want else v)
                                else:
                                    if v!=want: ok=False
                            if not ok: continue
                            x=X[i,t]
                            if p==0 and q==0:
                                cl.append(base+[-x])
                            else:
                                f=F[j,2*p+q]
                                cl.append(base+[-x,f]); cl.append(base+[x,-f])
        # nontrivial gate: f not const0 / projection (normal gate: f00=0); forbid f=a or f=b (01? encode)
        f1,f2,f3=F[j,1],F[j,2],F[j,3]
        cl.append([f1,f2,f3])
        # forbid projection on b: (f1,f2,f3)=(1,0,1); on a: (0,1,1)
        cl.append([-f1,f2,-f3]); cl.append([f1,-f2,-f3])
    # each gate used (except outputs) - skip, allow unused
    O={}
    for h,ov in enumerate(outvals):
        lits=[]
        for node in range(N):
            for pol in (0,1):
                o=nv(); O[h,node,pol]=o; lits.append(o)
                for t in range(T):
                    want=ov[t]^pol
                    v=val(node,t)
                    if node<nin:
                        if v!=want: cl.append([-o]); break
                    else:
                        cl.append([-o, v if want else -v])
        cl.append(lits)
    s=Glucose4(bootstrap_with=cl)
    s.conf_budget(budget)
    res=s.solve_limited()
    if res is None: s.delete(); return 'unk'
    if not res: s.delete(); return None
    m=set(l for l in s.get_model() if l>0); s.delete()
    gates=[]
    for j in range(r):
        i=nin+j
        ab=[(a,b) for a in range(i) for b in range(a+1,i) if S[j,a,b] in m][0]
        tt='0'+''.join('1' if F[j,pq] in m else '0' for pq in (1,2,3))
        gates.append((ab[0],ab[1],tt))
    outs=[]
    for h in range(len(outvals)):
        outs.append([(node,pol) for node in range(N) for pol in (0,1) if O[h,node,pol] in m][0])
    return gates,outs

def improve(inputs,gates,outs,n,tgtcheck,iters=1000,kmin=4,kmax=7,maxin=7,budget=20000,seed=0,log=print,plateau=0.0,deadline=None):
    rnd=random.Random(seed)
    tts,full=ckt.inp_tts(n)
    gates=dict(gates)
    uid=[0]
    for it in range(iters):
        if deadline and time.time()>deadline: break
        order=ckt.topo(inputs,gates)
        val=ckt.ev(inputs,gates,full,tts,order)
        users={}
        for w,(a,b,_) in gates.items():
            users.setdefault(a,set()).add(w); users.setdefault(b,set()).add(w)
        k=rnd.randint(kmin,kmax)
        start=rnd.choice(order); W={start}
        while len(W)<k:
            cand=set()
            for w in W:
                a,b,_=gates[w]
                for x in (a,b):
                    if x in gates: cand.add(x)
                cand|=users.get(w,set())
            cand-=W
            if not cand: break
            W.add(rnd.choice(sorted(cand)))
        # convexity: ensure no path out of W and back in -> check by requiring W closed: skip if violates
        Win=[]
        for w in W:
            for x in gates[w][:2]:
                if x not in W and x not in Win: Win.append(x)
        if len(Win)>maxin: continue
        # outputs of window
        Wout=[w for w in W if (users.get(w,set())-W) or w in outs]
        # convexity check: any gate outside W reachable from W that feeds W
        pos={w:i for i,w in enumerate(order)}
        bad=False
        reach=set(); st=[u for w in W for u in users.get(w,set()) if u not in W]
        while st:
            u=st.pop()
            if u in reach: continue
            reach.add(u); st+=list(users.get(u,set()))
        if reach & set(Win): continue
        # rows: distinct combos of window inputs
        nin=len(Win); combos={}
        N=1<<n
        vin=[val[x] for x in Win]; vout=[val[x] for x in Wout]
        # vectorize: iterate bits
        for xidx in range(N):
            key=tuple((v>>xidx)&1 for v in vin)
            if key not in combos: combos[key]=tuple((v>>xidx)&1 for v in vout)
        rows=list(combos.keys()); ov=[[combos[rw][h] for rw in rows] for h in range(len(Wout))]
        target_r=len(W)-1
        if plateau and rnd.random()<plateau: target_r=len(W)
        res=synth(nin,rows,ov,target_r,budget)
        if res in (None,'unk'): continue
        g2,o2=res
        # rebuild
        newg={w:v for w,v in gates.items() if w not in W}
        names=list(Win)
        for (a,b,tt) in g2:
            uid[0]+=1; nm=f"g{seed}_{it}_{uid[0]}"; newg[nm]=(names[a],names[b],tt); names.append(nm)
        # map window outputs -> literal; implement negation via NOT-free substitution: create rename map
        sub={}
        for w,(node,pol) in zip(Wout,o2):
            sub[w]=(names[node],pol)
        def lit(x):
            return sub.get(x,(x,0))
        fixed={}
        for w,(a,b,tt) in newg.items():
            la,lb=lit(a),lit(b)
            if la[1] or lb[1]:
                tt=''.join(tt[(((idx>>1)^la[1])<<1)|((idx&1)^lb[1])] for idx in range(4))
            fixed[w]=(la[0],lb[0],tt)
        newouts=[]; ok=True
        for o in outs:
            nm,pol=lit(o)
            if pol:
                if nm in fixed:
                    a,b,tt=fixed[nm]; nn=nm+'_neg'; fixed[nn]=(a,b,''.join('1' if c=='0' else '0' for c in tt)); nm=nn
                else: ok=False
            newouts.append(nm)
        if not ok: continue
        # handle degenerate gates (a==b) via simplify
        try:
            f2,g3,o3=simp.simplify(inputs,{w:v for w,v in fixed.items()},newouts,tts,full)
        except Exception as e:
            continue
        v3=ckt.ev(f2,g3,full,tts)
        if not tgtcheck([v3[o] for o in o3]): log('BUG: wrong'); continue
        if len(g3)<len(gates) or (len(g3)==len(gates) and target_r==len(W)):
            if len(g3)<len(gates): log(f"it {it}: {len(gates)} -> {len(g3)} (window {len(W)} in {nin})")
            gates,outs=g3,o3
    return inputs,gates,outs
