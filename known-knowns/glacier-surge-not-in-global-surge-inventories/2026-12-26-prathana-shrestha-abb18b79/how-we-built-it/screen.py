"""Screen of PREREG.md. usage: screen.py <minutes> <regions,comma> [control]   Writes work/screen/<region>.npz-like json lines, resumable per cube."""
import sys; from common7 import *; import zarr
from concurrent.futures import ThreadPoolExecutor
T0=time.time(); LIM=float(sys.argv[1])*60; RG=sys.argv[2].split(','); CTRL='control' in sys.argv; OUT=R+os.environ.get('OUTDIR','work/screen_control/' if CTRL else 'work/screen/'); os.makedirs(OUT,exist_ok=True); D24=np.datetime64('2024-01-01')
lv=lovell(); P=[]
for r in RG:
    M=mainlines(r,None if CTRL else {k for k in lv if k[15:17]==r}); ids=sorted(M)
    if CTRL: ids=[k for k in ids if k not in lv]; ids=list(np.random.default_rng(26).permutation(ids)[:int(os.environ.get('NCTRL','60'))])
    for k in ids:
        xy,L=M[k]; s=np.r_[0,np.cumsum(np.hypot(np.diff(xy[:,0])*np.cos(np.radians(xy[:,1].mean())),np.diff(xy[:,1])))]; s/=s[-1]
        for q in (.3,.5,.7): P.append((k,q,L,float(np.interp(q,s,xy[:,0])),float(np.interp(q,s,xy[:,1]))))
print(len({p[0] for p in P}),'glaciers',len(P),'points',flush=True); J={}; no=0
for p in P:
    c=locate(p[3],p[4])
    if c is None: no+=1; continue
    J.setdefault(c[0],[]).append(p+(c[1],c[2]))
print(len(J),'cubes, points without a cube',no,flush=True)
def cube(u):
    f=OUT+u.split('/')[-1][:-5]+('' if not CTRL else '_c')+'_'+'-'.join(RG)+'.json'
    if os.path.exists(f) or time.time()-T0>LIM: return 0
    for t in range(4):
        try:
            Z=zarr.open_group(u,mode='r'); x,y=Z['x'][:],Z['y'][:]; d=Z['date_center'][:].astype('datetime64[ns]'); dt=Z['date_dt'][:]; ok=(dt>=5)&(dt<=100); V=Z['v']; ny,nx=V.shape[1:]; blk={}; out=[]
            for p in J[u]:
                i,j=int(abs(y-p[6]).argmin()),int(abs(x-p[5]).argmin()); b=(i//8*8,j//8*8)
                if b not in blk: blk[b]=V[:,b[0]:min(b[0]+8,ny),b[1]:min(b[1]+8,nx)]
                A=blk[b]; a,c=i-b[0],j-b[1]; w=A[:,max(a-1,0):a+2,max(c-1,0):c+2].reshape(len(d),-1).astype('f4'); w[w<-30000]=np.nan; n=np.isfinite(w).sum(1); v=np.full(len(d),np.nan,'f4'); g=n>=min(3,w.shape[1]); v[g]=np.nanmedian(w[g],1); k=ok&np.isfinite(v); v,dd=v[k],d[k]; e=dd<D24
                own=float(np.median(v[e])) if e.sum()>=30 else None; best=(0.,None,0); late=dd>=D24
                if own is not None and late.sum()>=10:
                    dv,vv=dd[late],v[late]
                    for s in np.arange(D24,np.datetime64('2026-10-01'),np.timedelta64(15,'D')):
                        z=vv[(dv>=s)&(dv<s+np.timedelta64(120,'D'))]
                        if len(z)>=10 and np.median(z)>best[0]: best=(float(np.median(z)),str(s)[:10],len(z))
                m=((dd-np.datetime64('2014-01-01'))/np.timedelta64(30,'D')).astype(int); ser=[[int(q),round(float(np.median(v[m==q])),1),int((m==q).sum())] for q in np.unique(m[m>=0])]; out.append(dict(id=p[0],pos=p[1],L=p[2],lon=p[3],lat=p[4],own=own,n=int(e.sum()),best=best,ser=ser))
            json.dump(out,open(f+'.tmp','w')); os.replace(f+'.tmp',f); return sum(a.nbytes for a in blk.values())
        except Exception as ex: err=ex; time.sleep(3*(t+1))
    print('FAIL',u[-60:],str(err)[:120],flush=True); return 0
S=sorted(J,key=lambda u:-len(J[u])); n=0
with ThreadPoolExecutor(int(os.environ.get('CUBES','12'))) as ex:
    for i,_ in enumerate(ex.map(cube,S)):
        if i%20==0: print(i,len(S),round(time.time()-T0),'s',flush=True)
print('done',len(S),'cubes',round(time.time()-T0),'s')
