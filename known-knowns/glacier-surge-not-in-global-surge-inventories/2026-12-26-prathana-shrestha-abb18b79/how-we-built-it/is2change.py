"""Height change along a flowline from ICESat-2 (rule 2b, PREREG.v3.md). usage: is2change.py <rgi id> <ref name> <before: is2 folder:from:to> <after: folder:from:to> [km width] [stretch km]"""
import sys; from refdem import *; from scipy.spatial import cKDTree; from scipy.ndimage import map_coordinates,binary_dilation
gid,ref,b,a=sys.argv[1:5]; W=float(sys.argv[5]) if len(sys.argv)>5 else 3.; ST=float(sys.argv[6]) if len(sys.argv)>6 else 2.; Z,bb=get(ref,None); xy,L=mainlines(gid[15:17],{gid},1000)[gid]; x,y=TR.transform(xy[:,0],xy[:,1]); s=np.r_[0,np.cumsum(np.hypot(np.diff(x),np.diff(y)))]; k=L/s[-1]; d=np.arange(0,s[-1]*k,60.); px,py=np.interp(d/k,s,x),np.interp(d/k,s,y); tree=cKDTree(np.c_[px,py]); r=gid[15:17]; S,off,bx,ids=region(r); inv=Transformer.from_crs(3413,4326,always_xy=True); c=np.array([inv.transform(u,v) for u in (bb[0],bb[2]) for v in (bb[1],bb[3])]); n=np.flatnonzero((bx[:,2]>c[:,0].min())&(bx[:,0]<c[:,0].max())&(bx[:,3]>c[:,1].min())&(bx[:,1]<c[:,1].max())); sh=Z.shape; T=rasterio.transform.from_origin(bb[0],bb[3],32,32); poly={ids[i]:dict(type='Polygon',coordinates=rings(r,i)) for i in n}; G=rasterize([(poly[gid],1)],sh,transform=T).astype(bool); ICE=binary_dilation(rasterize([(p,1) for p in poly.values()],sh,transform=T,all_touched=True).astype(bool),iterations=8); gy,gx=np.gradient(Z,32); SL=np.hypot(gx,gy)
def load(spec):
    name,t0,t1=spec.split(':'); P=[]
    for f in sorted(glob.glob(f'{R}work/is2/{name}/[0-9]*.json')):
        trk,day=os.path.basename(f)[:-5].split('_')
        if not t0<=day<=t1: continue
        for q in json.load(open(f)).get('series',[]):
            v=np.array(q.get('lat_lon_elev',[]),float)
            if len(v): P.append(np.c_[v,np.full(len(v),int(day.replace('-',''))),np.full(len(v),int(trk))])
    v=np.concatenate(P); X,Y=TR.transform(v[:,1],v[:,0]); i,j=(bb[3]-Y)/32-.5,(X-bb[0])/32-.5; ok=(i>1)&(j>1)&(i<sh[0]-2)&(j<sh[1]-2); v,X,Y,i,j=v[ok],X[ok],Y[ok],i[ok],j[ok]; z=map_coordinates(Z,[i,j],order=1); ii,jj=i.round().astype(int),j.round().astype(int); dh=v[:,2]-z; D,q=tree.query(np.c_[X,Y]); 
    # the same pass can be listed under two neighbouring days: a pass is a track and its first day
    key=v[:,4]*1e4+np.floor((v[:,3]%10000)/1); day=np.array([np.datetime64(f'{int(a)//10000}-{int(a)//100%100:02d}-{int(a)%100:02d}') for a in v[:,3]]); pas=np.array([f'{int(t)}' for t in v[:,4]]); return dict(dh=dh,km=d[q]/1000,off=D*k/1000,ice=ICE[ii,jj],g=G[ii,jj],sl=SL[ii,jj],day=day,trk=v[:,4].astype(int),X=X,Y=Y,h=v[:,2])
def passes(o,m):
    """median per pass (same track within 3 days is one pass)"""
    r={}
    for t in np.unique(o['trk'][m]):
        q=m&(o['trk']==t); u=np.unique(o['day'][q]); last=None
        for e in u:
            if last is not None and (e-last).astype(int)<=3: continue
            last=e; z=o['dh'][q&(abs((o['day']-e).astype(int))<=3)]; z=z[abs(z)<150]
            if len(z)>=8: r[(int(t),str(e))]=float(np.median(z))
    return r
B,A=load(b),load(a); print('points before',len(B['dh']),'after',len(A['dh']))
off=[]
for cx in np.arange(bb[0],bb[2],2000):
    for cy in np.arange(bb[1],bb[3],2000):
        v=[passes(o,~o['ice']&(o['sl']<.27)&(o['X']>=cx)&(o['X']<cx+2000)&(o['Y']>=cy)&(o['Y']<cy+2000)) for o in (B,A)]
        if min(len(z) for z in v)>=2: off.append(np.median(list(v[1].values()))-np.median(list(v[0].values())))
off=np.array(off); sp=1.48*np.median(abs(off-np.median(off))) if len(off)>4 else np.nan; print('ice-free ground: %d cells of 2 km, change %.2f m, spread %.2f m'%(len(off),np.median(off) if len(off) else np.nan,sp)); out=[]
for e in np.arange(0,L/1000,ST):
    v=[passes(o,o['g']&(o['off']<=W)&(o['km']>=e)&(o['km']<e+ST)) for o in (B,A)]
    if min(len(z) for z in v)>=1: x,y=[np.array(list(z.values())) for z in v]; out.append((e,len(x),len(y),np.median(y)-np.median(x),np.median(x),np.median(y),x.std(),y.std()))
print('km        passes before/after   change (m)   minus ice-free'); [print('%5.0f-%-4.0f %3d /%3d   %7.1f   %7.1f   (before %6.1f +- %.1f, after %6.1f +- %.1f)%s'%(e,e+ST,n1,n2,c,c-(np.median(off) if len(off) else 0),m1,s1,m2,s2,'' if min(n1,n2)>=3 else '  few passes')) for e,n1,n2,c,m1,m2,s1,s2 in out]
np.save(f'{R}work/is2change_{gid}_{ref}.npy',np.array(out))
