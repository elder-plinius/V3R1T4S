"""Exact h+ of transport p09 as a MIP: per truck an arborescence from its start (directed cuts, added as violated), per package a unit flow through pick/drop arcs (transfers allowed). python hp.py SECS"""
import re,sys,time,numpy as np,highspy,json
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_flow,breadth_first_order
T0=time.time(); LIM=float(sys.argv[1]); s=open('p09.pddl').read()
A=[(a,b,int(c)) for a,b,c in re.findall(r'\(= \(road-length (\S+) (\S+)\) (\d+)\)',s)]; init=s[s.index('(:init'):s.index('(:goal')]; goal=s[s.index('(:goal'):]
at=dict(re.findall(r'\(at (\S+) (\S+?)\)',init)); gl=dict(re.findall(r'\(at (\S+) (\S+?)\)',goal)); Lc=sorted({a for a,_,_ in A}|set(at.values())); ix={l:i for i,l in enumerate(Lc)}
tr=sorted(k for k in at if k.startswith('truck')); pk=sorted(gl); n=len(Lc); nT=len(tr); nP=len(pk); arcs=[(ix[a],ix[b],c) for a,b,c in A]; root=[ix[at[t]] for t in tr]
print(n,'places',len(arcs),'arcs',nT,'trucks',nP,'packages; asymmetric',sum(1 for a,b,c in arcs if (b,a,c) not in set(arcs)),flush=True)
nA=len(arcs); Y=lambda t,a:t*nA+a; Z0=nT*nA; Z=lambda t,l:Z0+t*n+l; G0=Z0+nT*n; PK=lambda p,t,l:G0+2*(p*nT*n+t*n+l); DR=lambda p,t,l:PK(p,t,l)+1; nV=G0+2*nP*nT*n
c=np.zeros(nV); 
for t in range(nT):
    for a in range(nA): c[Y(t,a)]=arcs[a][2]
c[G0:]=1; lb=np.zeros(nV); ub=np.ones(nV)
for t in range(nT): lb[Z(t,root[t])]=1
rows=[]; 
def add(co,lo,hi): rows.append((co,lo,hi))
INF=highspy.kHighsInf; inn=[[] for _ in range(n)]
for a,(u,v,w) in enumerate(arcs): inn[v].append(a)
for t in range(nT):
    for l in range(n):
        if l==root[t]:
            for a in inn[l]: ub[Y(t,a)]=0
        else: add([(Y(t,a),1) for a in inn[l]]+[(Z(t,l),-1)],0,0)
    for a,(u,v,w) in enumerate(arcs): add([(Z(t,u),1),(Y(t,a),-1)],0,INF)
for p in range(nP):
    o,d=ix[at[pk[p]]],ix[gl[pk[p]]]
    for l in range(n):
        add([(PK(p,t,l),1) for t in range(nT)]+[(DR(p,t,l),-1) for t in range(nT)],int(l==o)-int(l==d),int(l==o)-int(l==d))
        for t in range(nT):
            add([(Z(t,l),1),(PK(p,t,l),-1),(DR(p,t,l),-1)],0,INF)
    for t in range(nT): add([(PK(p,t,l),1) for l in range(n)]+[(DR(p,t,l),-1) for l in range(n)],0,0)
h=highspy.Highs(); h.setOptionValue('output_flag',False); h.setOptionValue('threads',1); e=np.array([]); h.addVars(nV,lb,ub); h.changeColsCost(nV,np.arange(nV,dtype=np.int32),c)
def push(R):
    st=[];I=[];V=[]
    for co,_,_ in R: st.append(len(I)); I+=[x for x,_ in co]; V+=[float(y) for _,y in co]
    h.addRows(len(R),np.array([float(r[1]) for r in R]),np.array([float(r[2]) for r in R]),len(I),np.array(st,dtype=np.int32),np.array(I,dtype=np.int32),np.array(V))
push(rows); U=np.array([a for a,_,_ in arcs]); W=np.array([b for _,b,_ in arcs]); SC=10**6
def sep(x,tol):
    R=[]
    for t in range(nT):
        y=x[t*nA:(t+1)*nA]; z=x[Z(t,0):Z(t,0)+n]; done=set()
        for l in np.argsort(-z):
            if z[l]<tol or l==root[t]: continue
            cap=csr_matrix(((y*SC).astype(np.int32)+1*(y<0),(U,W)),shape=(n,n)); f=maximum_flow(cap,root[t],int(l))
            if f.flow_value/SC<z[l]-tol:
                res=cap-f.flow; res.data[res.data<0]=0; res.eliminate_zeros(); S=set(breadth_first_order(res,root[t],return_predecessors=False).tolist()); k=frozenset(S)
                R.append(([(Y(t,a),1) for a in range(nA) if U[a] in S and W[a] not in S]+[(Z(t,l),-1)],0,INF))
                # same cut from the sink side
                rr=res.T.tocsr(); B=set(breadth_first_order(rr,int(l),return_predecessors=False).tolist()); 
                if set(range(n))-B!=S: R.append(([(Y(t,a),1) for a in range(nA) if U[a] not in B and W[a] in B]+[(Z(t,l),-1)],0,INF))
    return R
it=0; last=-1
while time.time()-T0<LIM:
    h.run(); x=np.array(h.getSolution().col_value); ob=h.getInfo().objective_function_value; R=sep(x,0.02); it+=1
    if it%5==1 or not R: print(f'LP round {it}: bound {ob:.3f}, cuts +{len(R)}, t={time.time()-T0:.0f}',flush=True)
    if not R: break
    push(R)
frac=sum(1 for v in x[:G0] if 1e-6<v<1-1e-6); print('LP bound',ob,'fractional y/z',frac,flush=True)
h.changeColsIntegrality(nV,np.arange(nV,dtype=np.int32),np.array([highspy.HighsVarType.kInteger]*nV))
while time.time()-T0<LIM:
    h.setOptionValue('time_limit',max(10.,h.getRunTime()+LIM-(time.time()-T0))); h.setOptionValue('mip_rel_gap',0.); h.setOptionValue('mip_abs_gap',.99); h.run(); inf=h.getInfo(); x=np.array(h.getSolution().col_value); R=sep(x,0.5) if inf.primal_solution_status==2 else []
    print(f'MIP: {h.modelStatusToString(h.getModelStatus())} value {inf.objective_function_value:.1f} bound {inf.mip_dual_bound:.1f} missing cuts {len(R)} t={time.time()-T0:.0f}',flush=True)
    if not R: break
    push(R)
json.dump(dict(value=inf.objective_function_value,bound=inf.mip_dual_bound,arcs=[[tr[t],Lc[arcs[a][0]],Lc[arcs[a][1]]] for t in range(nT) for a in range(nA) if x[Y(t,a)]>.5],pick=[[pk[p],tr[t],Lc[l]] for p in range(nP) for t in range(nT) for l in range(n) if x[PK(p,t,l)]>.5],drop=[[pk[p],tr[t],Lc[l]] for p in range(nP) for t in range(nT) for l in range(n) if x[DR(p,t,l)]>.5]),open('hp_sol.json','w'))
