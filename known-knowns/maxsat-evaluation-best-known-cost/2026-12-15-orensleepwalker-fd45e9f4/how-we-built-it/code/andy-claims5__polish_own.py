"""Local clean-up of our own DNA answers: move single cells and single mutations to the best place already present in the same tree, until nothing improves.
Starts from our own answers only. Exact integer arithmetic. Writes the full assignment; costs are then checked against the WCNF separately."""
import csv,glob,json,lzma,os,sys,numpy as np
W='WORKSPACE/'; OUT=W+'scans/2026-12-14-andy-claims5/dna-polish/'; C=W+'runs/2026-12-14-2000-maxsat-dna/claim/'
for r in csv.DictReader(open(C+'rows.csv')):
    h=r['hash'];k=h[:10]; t=glob.glob(W+f'scans/*/tools/dna_{k}.txt')[0]; meta=json.load(open(t[:-4]+'_meta.json')); L=open(t).read().splitlines(); N,M=map(int,L[0].split())
    C0=np.zeros((N,M),np.int64);C1=C0.copy()
    for l in L[2:]:
        c,m,a,b=map(int,l.split()); C0[c,m]+=a; C1[c,m]+=b
    lit=lzma.open(C+r['object'],'rb').read().split()[1:]; nv=len(lit); assert nv==meta['nv']
    y=np.array([int(x)>0 for x in lit[:N*M]],np.int64).reshape(N,M); cost=lambda y:int((C0*(1-y)+C1*y).sum())
    def lam(y):
        a=y.T@y;c=y.sum(0);p=c[:,None]-a; return not((a>0)&(p>0)&(p.T>0)).any()
    s0=cost(y); assert s0==int(r['ours']) and lam(y),(k,s0,r['ours'])
    def rows(y):
        sz=y.sum(0);a=y.T@y; P=np.unique(np.array([np.zeros(M,np.int64)]+[(a[j]==sz[j]).astype(np.int64) for j in range(M) if sz[j]]+list(y)),axis=0)
        D=C1@P.T+C0@(1-P).T;cur=(C1*y+C0*(1-y)).sum(1);b=D.min(1);q=D.argmin(1);z=y.copy();mv=b<cur;z[mv]=P[q[mv]];return z,int(mv.sum())
    def cols(y):
        Q=np.unique(np.vstack([np.zeros((1,N),np.int64),y.T]),axis=0);D=Q@C1+(1-Q)@C0;cur=(C1*y+C0*(1-y)).sum(0);b=D.min(0);q=D.argmin(0);z=y.copy();mv=b<cur;z[:,mv]=Q[q[mv]].T;return z,int(mv.sum())
    best=None
    for order in ((rows,cols),(cols,rows)):
        z=y;mc=mm=0
        for _ in range(60):
            ch=0
            for f in order:
                z2,n=f(z); 
                if n: assert lam(z2) and cost(z2)<cost(z),k
                z=z2;ch+=n
                if f is rows: mc+=n
                else: mm+=n
            if not ch: break
        if best is None or cost(z)<best[0]: best=(cost(z),z,mc,mm)
    c1,z,mc,mm=best
    print(k,'ours',s0,'after',c1,'lower by',s0-c1,'moves cells',mc,'mutations',mm,flush=True)
    if c1<s0:
        A=np.zeros(nv+1,bool); A[1:N*M+1]=z.reshape(-1)>0; B=z>0; i=meta['TRI_START']
        for a in range(M):
            for b in range(a+1,M):
                A[i]=(~B[:,a]&B[:,b]).any();A[i+1]=(B[:,a]&~B[:,b]).any();A[i+2]=(B[:,a]&B[:,b]).any(); i+=3
        for a,b in meta['neg_pairs']: A[b]=not A[a]
        with lzma.open(f'{OUT}sol/{h}_{c1}.sol.xz','wt',preset=9) as f: f.write('v '+' '.join(str(v if A[v] else -v) for v in range(1,nv+1))+'\n')
