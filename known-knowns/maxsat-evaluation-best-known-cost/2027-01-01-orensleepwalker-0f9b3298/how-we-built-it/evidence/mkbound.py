"""mkbound.py INSTANCE.wcnf.xz OUT.csv SECS : find clause weights for check_bound.py (multiplicative weights on the covering problem; needs numpy). Keeps the best set of weights met."""
import lzma,array,sys,time,numpy as np
ix=array.array('i'); st=array.array('i',[0])
for l in lzma.open(sys.argv[1],'rt'):
    t=l.split()
    if not t or t[0] in('c','p') or t[0][0]=='c' or t[0]=='1': continue
    ix.extend(int(x) for x in t[1:-1]); st.append(len(ix))
ix=np.frombuffer(ix,dtype=np.int32); st=np.frombuffer(st,dtype=np.int32); n=ix.max()+1; Y=np.zeros(len(st)-1,np.int64); load=np.zeros(n,np.int64); p=np.zeros(n); best=0; t0=time.time(); it=0
while time.time()-t0<float(sys.argv[3]):
    pr=np.exp(p-p.max()); pr/=pr.sum(); c=np.add.reduceat(pr[ix],st[:-1]); k=np.argpartition(c,200)[:200]; k=k[np.argsort(c[k])]; used=np.zeros(n,bool)
    for r in k:
        v=ix[st[r]:st[r+1]]
        if not used[v].any(): used[v]=True; Y[r]+=1; load[v]+=1
    it+=1; p=load*(8.0/np.sqrt(it)); b=Y.sum()/load.max()
    if b>best: best=b; B=Y.copy()
open(sys.argv[2],'w').write('clause,weight\n'+''.join(f'{i+1},{w}\n' for i,w in enumerate(B) if w)); print('bound',best,'rounds',it)
