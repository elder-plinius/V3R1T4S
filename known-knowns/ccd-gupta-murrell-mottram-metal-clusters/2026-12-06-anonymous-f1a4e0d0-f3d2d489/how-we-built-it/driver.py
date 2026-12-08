"""Per-N job: trivial-edit bar (N+1 minus one surface atom; N-1 plus one atom at sampled surface sites),
then basin hopping warm-started from the best of (posted, edits). Writes results/N.json and best/N.xyz."""
import sys, os, json, time, numpy as np
sys.path.insert(0,os.path.join(os.path.dirname(__file__),'..','..','common'))
from cg import *
m=sys.argv[1]; N=int(sys.argv[2]); tcap=float(sys.argv[3]); seed=int(sys.argv[4]) if len(sys.argv)>4 else N
prm=PARAMS[m]; T=table(m); rng=np.random.default_rng(seed)
out=os.path.join(os.path.dirname(__file__),'..'); t0=time.time()
def coord(X,rc=1.3):
    D=np.linalg.norm(X[:,None]-X[None],axis=-1); return (D<rc).sum(1)-1
def surface_site(X):
    c=X.mean(0); u=rng.standard_normal(3); u/=np.linalg.norm(u)
    k=np.argmax((X-c)@u); v=rng.standard_normal(3)*0.35
    return X[k]+0.95*u+v-((v@u)*u)
X0=posted(m,N); E0,X0=relax(X0,prm,gtol=1e-9)
res={'metal':m,'N':N,'table':T[N],'posted_polished':E0}
edits=[]
if N+1 in T:
    Y=posted(m,N+1); cn=coord(Y)
    for i in np.argsort(cn)[:max(40,int(0.5*len(cn)))]:
        e,Z=relax(np.delete(Y,i,0),prm); edits.append((e,'del%d'%i,Z))
if N-1 in T:
    Y=posted(m,N-1)
    for k in range(150):
        e,Z=relax(np.vstack([Y,surface_site(Y)]),prm); edits.append((e,'add%d'%k,Z))
edits.sort(key=lambda t:t[0])
res['edit_bar']=edits[0][0] if edits else None; res['edit_bar_move']=edits[0][1] if edits else None
res['t_edits']=time.time()-t0
# basin hopping
cur_E,cur=(E0,X0)
if edits and edits[0][0]<E0: cur_E,cur=edits[0][0],edits[0][2]
best_E,best=cur_E,cur.copy(); kT=0.01; steps=0; acc=0
while time.time()-t0<tcap:
    Y=cur.copy(); r=rng.random()
    if r<0.6:
        cn=coord(Y); low=np.argsort(cn+rng.random(len(cn)))[:int(rng.integers(1,4))]
        for i in low:
            Z=np.delete(Y,i,0); Y[i]=surface_site(Z)
    elif r<0.9:
        Y+=0.12*rng.standard_normal(Y.shape)
    else:
        i=rng.integers(len(Y)); d=np.linalg.norm(Y-Y[i],axis=1); sel=d<1.8
        Y[sel]+=0.25*rng.standard_normal((sel.sum(),3))
    e,Z=relax(Y,prm,gtol=1e-7); steps+=1
    if np.isfinite(e) and (e<cur_E or rng.random()<np.exp(-(e-cur_E)/kT)):
        cur_E,cur=e,Z; acc+=1
        if e<best_E-1e-7: best_E,best=e,Z.copy()
    if steps%200==0 and cur_E>best_E+0.3: cur_E,cur=best_E,best.copy()  # reset if drifting
best_E,best=relax(best,prm,gtol=1e-10)
res.update({'bh_best':best_E,'bh_steps':steps,'bh_acc':acc,'t_total':time.time()-t0,
            'best_minus_table':best_E-T[N],'edit_minus_table':(res['edit_bar']-T[N]) if edits else None})
np.savetxt(os.path.join(out,'best','%s%d.xyz'%(m,N)),best,fmt='%.12f')
json.dump(res,open(os.path.join(out,'results','%s%d.json'%(m,N)),'w'),indent=1)
print(json.dumps(res))
