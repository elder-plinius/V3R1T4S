"""Rule 1 of PREREG.md for one glacier. usage: pairs7.py <rgi id> [quiet]   Saves work/pairs/<id>.npz (speed along the flow direction per image pair and flowline point) and prints the test."""
import sys; from common7 import *; import zarr; from concurrent.futures import ThreadPoolExecutor
from collections import Counter
DAY=np.timedelta64(1,'D'); E0=np.datetime64('2000-01-01'); day=lambda v:str(E0+np.timedelta64(int(v),'D'))[:10]
def again(f,*a):
    for k in range(6):
        try: return f(*a)
        except Exception as e:
            if k==5: raise
            time.sleep(2*(k+1))
def pull(gid,at=None):
    f=f'{R}work/pairs/{gid}'+(f'_{at}' if at else '')+'.npz'; os.makedirs(R+'work/pairs',exist_ok=True)
    if os.path.exists(f): return dict(np.load(f,allow_pickle=True))
    xy,L=mainlines(gid[15:17],{gid},1000)[gid]; c=Counter(); 
    for lo,la in xy[::max(1,len(xy)//25)]: q=locate(lo,la); c.update([(q[0],q[4])] if q else [])
    (u,e),_=c.most_common(1)[0]
    if at: s0=np.r_[0,np.cumsum(np.hypot(np.diff(xy[:,0])*np.cos(np.radians(xy[:,1].mean())),np.diff(xy[:,1])))]; s0/=s0[-1]; q=locate(float(np.interp(at,s0,xy[:,0])),float(np.interp(at,s0,xy[:,1]))); u,e=q[0],q[4]
    x,y=Transformer.from_crs(4326,e,always_xy=True).transform(xy[:,0],xy[:,1]); s=np.r_[0,np.cumsum(np.hypot(np.diff(x),np.diff(y)))]; k=1.
    if e==3413: k=L/s[-1]      # polar map scale: true length over map length
    d=np.arange(60,s[-1]*k,120.); px,py=np.interp(d/k,s,x),np.interp(d/k,s,y); Z=again(lambda:zarr.open_group(u,mode='r')); X,Y=Z['x'][:],Z['y'][:]; ins=(px>X.min()-60)&(px<X.max()+60)&(py>Y.min()-60)&(py<Y.max()+60); d,px,py=d[ins],px[ins],py[ins]; j=abs(X[:,None]-px).argmin(0); i=abs(Y[:,None]-py).argmin(0); n=Z['v'].shape[0]; ny,nx=Z['v'].shape[1:]
    blk=sorted({(a//8*8,b//8*8) for a,b in zip(i,j)}); get=lambda a:again(lambda:Z[a[0]][:,a[1]:min(a[1]+8,ny),a[2]:min(a[2]+8,nx)]); J=[(v,)+b for v in ('vx','vy') for b in blk]
    with ThreadPoolExecutor(10) as ex: B_=dict(zip(J,ex.map(get,J)))
    vx,vy=[np.full((n,len(d)),np.nan,'f4') for _ in 'xy']
    for q,(a,b) in enumerate(zip(i,j)):
        for v,A in (('vx',vx),('vy',vy)): w=B_[v,a//8*8,b//8*8][:,a%8,b%8].astype('f4'); w[w<-30000]=np.nan; A[:,q]=w
    g=lambda k:again(lambda:Z[k][:]); o=dict(gid=gid,url=u,epsg=e,L=L,dist=d,x=px,y=py,vx=vx,vy=vy,t=((g('date_center').astype('datetime64[ns]')-E0)/DAY).astype('f8'),dt=g('date_dt').astype('f8'),t1=((g('acquisition_date_img1').astype('datetime64[ns]')-E0)/DAY).astype('f8'),t2=((g('acquisition_date_img2').astype('datetime64[ns]')-E0)/DAY).astype('f8'),sat=g('satellite_img1').astype(str)); np.savez_compressed(f+'.tmp.npz',**o); os.replace(f+'.tmp.npz',f); return o
def along(o):
    gx,gy=np.gradient(o['x']),np.gradient(o['y']); h=np.hypot(gx,gy); A=o['vx']*(gx/h).astype('f4')+o['vy']*(gy/h).astype('f4'); v=np.hypot(o['vx'],o['vy']); fast=v>np.nanpercentile(v,90); return A*(1 if np.nanmedian(A[fast])>=0 else -1)
fam=lambda s:np.array(['S1' if q[:1]=='1' else 'S2' if q[:1]=='2' else 'L' for q in s])
def rule1(o,A,s,w=18,end=None,new=None):
    t,dt,F=o['t'],o['dt'],fam(o['sat']); B=A[:,s:s+w]; ok=np.isfinite(B).mean(1)>=.6
    if end is not None: ok&=t<end
    P=np.full(len(B),np.nan); P[ok]=np.nanmedian(B[ok],1); q=ok&(dt>=10)&(dt<=400)
    if q.sum()<30: return None
    own=float(np.median(P[q])); thr=max(3*own,own+100); u=np.flatnonzero(ok&(dt>=10)&(dt<=60)); b=np.floor(t[u]/30).astype(int); N=np.unique(b); M=np.array([np.median(P[u][b==c]) for c in N]); best=None; k=0
    while k<len(N):
        m=k
        if M[k]>=thr:
            while m+1<len(N) and M[m+1]>=thr and N[m+1]-N[m]<=2: m+=1
            a,e=N[k]*30,(N[m]+1)*30; c=u[(t[u]-dt[u]/2>=a)&(t[u]+dt[u]/2<=e)&(P[u]>=thr)]; r=dict(days=int(e-a),pairs=len(c),fams=dict(Counter(F[c].tolist())),start=day(a),end=day(e),med=float(np.median(P[c])) if len(c) else 0.,a=float(a))
            if N[k]*30>=(np.datetime64('2022-01-01')-E0)/DAY and (best is None or r['days']>best['days']): best=r   # PREREG.v2.md: only runs that start from 2022
        k=m+1
    y0,y1=[(np.datetime64(z)-E0)/DAY for z in ('2022-01-01','2024-01-01')]; z=(N*30>=y0)&((N+1)*30<=y1); mx=float(M[z].max()) if z.any() else np.nan
    return dict(own=own,thr=thr,n=int(q.sum()),best=best,ok=bool(best and best['days']>=120 and best['pairs']>=10 and len(best['fams'])>=2),max2223=mx,quiet=bool(z.any() and mx<max(2*own,own+50)),bins=(N*30+15,M))
if __name__=='__main__':
    AT=next((float(a[3:]) for a in sys.argv if a.startswith('at=')),None)
    for gid in [a for a in sys.argv[1:] if a.startswith('RGI')]:
        T=time.time(); o=pull(gid,AT); A=along(o); d=o['dist']; res=[(s,rule1(o,A,s)) for s in range(0,len(d)-17,4)]; res=[(s,r) for s,r in res if r]; good=[(s,r) for s,r in res if r['ok'] and r['best']['start']>='2024-01-01']; print(f"{gid} length {float(o['L'])/1000:.1f} km, points {len(d)}, pairs {len(o['t'])}, {time.time()-T:.0f}s | segments {len(res)}, passing rule 1 {sum(r['ok'] for _,r in res)}, with onset from 2024 {len(good)}, of these quiet in 2022-23 {sum(r['quiet'] for _,r in good)}")
        L=good or [(s,r) for s,r in res if r['best']]
        for s,r in sorted(L,key=lambda z:(-z[1]['quiet'],-z[1]['best']['med']/max(z[1]['own'],5)))[:3]: b=r['best']; print(f"   {d[s]/1000:.1f}-{d[s+17]/1000:.1f} km: own {r['own']:.0f}, limit {r['thr']:.0f}, fast {b['days']} days {b['start']}..{b['end']}, {b['pairs']} pairs {b['fams']}, median {b['med']:.0f} m/yr, max 2022-23 {r['max2223']:.0f} {'quiet' if r['quiet'] else 'NOT quiet'} {'PASS' if r['ok'] else 'fail'}")
