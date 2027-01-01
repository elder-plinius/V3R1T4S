"""exact3.py IN SECS OUT : exact optimum with one road tree per truck. z[i,k]=1: package i is served inside the tree of truck k; y[k,a]: arc a in the tree of truck k.
Directed cuts: every set of places with a terminal of package i and without the start of truck k is entered by at least z[i,k] arcs of tree k.
Every solution of the Steiner-type problem of exact.py (one truck per connected component) is a solution here at the same cost, and the other way round."""
import sys,time,numpy as np,highspy
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_flow,breadth_first_order
L=open(sys.argv[1]).read().split('\n'); LIM=float(sys.argv[2]); n,m,T,P=map(int,L[0].split()); E=[tuple(map(int,z.split())) for z in L[1:m+1]]; rt=list(map(int,L[m+1].split())); OD=[tuple(map(int,z.split())) for z in L[m+2:m+2+P]]
A=[(a,b,c) for a,b,c in E]+[(b,a,c) for a,b,c in E]; nA=len(A); U=np.array([a for a,_,_ in A]); W=np.array([b for _,b,_ in A]); cst=np.array([float(c) for *_,c in A]); T0=time.time(); nV=T*nA+P*T; Z=lambda i,k:T*nA+i*T+k
h=highspy.Highs(); h.setOptionValue('output_flag',False); h.setOptionValue('threads',1); INF=highspy.kHighsInf; h.addVars(nV,np.zeros(nV),np.ones(nV)); h.changeColsCost(nV,np.arange(nV,dtype=np.int32),np.r_[np.tile(cst,T),np.zeros(P*T)])
for k in range(T):
    for a in range(nA):
        if W[a]==rt[k]: h.changeColBounds(k*nA+a,0,0)
def row(lo,hi,I,V): h.addRow(float(lo),float(hi),len(I),np.array(I,dtype=np.int32),np.array(V,dtype=float))
for i in range(P): row(1,1,[Z(i,k) for k in range(T)],[1]*T)
inn=[np.where(W==v)[0] for v in range(n)]; out=[np.where(U==v)[0] for v in range(n)]; terms=sorted({x for z in OD for x in z}); own={t:[i for i in range(P) if t in OD[i]] for t in terms}; seen=set(); nc=0
def cut(k,S,i): # S: bool set of places holding a terminal of i, not rt[k]
    global nc
    I=np.where(S[W]&~S[U])[0]; key=(k,i,I.tobytes())
    if key in seen: return 0
    seen.add(key); row(0,INF,list(k*nA+I)+[Z(i,k)],[1]*len(I)+[-1]); nc+=1; return 1
for k in range(T):
    for v in range(n):
        if v==rt[k]: continue
        if v in own:
            S=np.zeros(n,bool); S[v]=True
            for i in own[v]: cut(k,S,i)
        else: # flow balance: a non-terminal is not entered more than it is left; at most one entering arc
            row(-INF,0,list(k*nA+inn[v])+list(k*nA+out[v]),[1]*len(inn[v])+[-1]*len(out[v]))
        row(-INF,1,list(k*nA+inn[v]),[1]*len(inn[v]))
        for a in out[v]: row(-INF,0,[k*nA+a]+[k*nA+b for b in inn[v] if U[b]!=W[a]],[1]+[-1]*sum(U[b]!=W[a] for b in inn[v]))
SC=10**6
def sep(x,tol):
    new=0
    for k in range(T):
        y=np.maximum(x[k*nA:(k+1)*nA],0); cap=(y*SC).astype(np.int32)+1; M=csr_matrix((cap,(U,W)),shape=(n,n))
        for t in terms:
            if t==rt[k]: continue
            z=max((x[Z(i,k)],i) for i in own[t])
            if z[0]<tol: continue
            f=maximum_flow(M,rt[k],t)
            if f.flow_value<SC*(z[0]-tol):
                R=M-f.flow; R.data[R.data<0]=0; R.eliminate_zeros(); S=np.ones(n,bool); S[breadth_first_order(R,rt[k],return_predecessors=False)]=False; new+=cut(k,S,z[1])
                Rt=R.T.tocsr(); S2=np.zeros(n,bool); S2[breadth_first_order(Rt,t,return_predecessors=False)]=True
                if not S2[rt[k]]: new+=cut(k,S2,z[1])
    return new
it=0; lp=0
while time.time()-T0<LIM:
    h.run(); x=np.array(h.getSolution().col_value); lp=h.getInfo().objective_function_value; it+=1; k=sep(x,0.02 if it<40 else 1e-3)
    if it%5==0 or not k: print('LP round %d bound %.3f cuts %d new %d t=%.0f'%(it,lp,nc,k,time.time()-T0),flush=True)
    if not k and it>=40: break
    if not k: it=40
zf=x[T*nA:]; print('LP bound %.3f, fractional z %d'%(lp,sum(1e-4<v<1-1e-4 for v in zf)),flush=True)
h.changeColsIntegrality(nV,np.arange(nV,dtype=np.int32),np.array([highspy.HighsVarType.kInteger]*nV))
while time.time()-T0<LIM:
    h.setOptionValue('time_limit',float(h.getRunTime()+LIM-(time.time()-T0))); h.run(); inf=h.getInfo(); x=np.round(np.array(h.getSolution().col_value)); k=sep(x,1e-3) if len(x) else -1
    print('MIP',h.modelStatusToString(h.getModelStatus()),'value %.3f bound %.3f new cuts %d t=%.0f'%(inf.objective_function_value,inf.mip_dual_bound,k,time.time()-T0),flush=True)
    if k<=0: break
open(sys.argv[3],'w').write(' '.join(str(j) for j in range(len(x)) if x[j]>.5)+'\n')
