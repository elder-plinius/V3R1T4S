"""Standalone check of the claim. Needs numpy, scipy, pyproj. Run from the claim folder: python code/check.py"""
import json,glob,os,numpy as np
from collections import Counter
from pyproj import Transformer
from scipy.spatial import cKDTree
from scipy.ndimage import map_coordinates
D='data/'; G='RGI2000-v7.0-G-13-53637'; day0=np.datetime64('2000-01-01'); date=lambda v:str(day0+np.timedelta64(int(v),'D'))
# ---------- rule 1: speed
z=np.load(D+'velocity_pairs.npz',allow_pickle=True); x,y,s=z['x'],z['y'],z['dist']; tx,ty=np.gradient(x),np.gradient(y); n=np.hypot(tx,ty); V=z['vx']*(tx/n)+z['vy']*(ty/n)        # m/yr along the RGI flowline, one row per image pair, one column every 120 m
t,dt,sat=z['t'],z['dt'],z['sat'].astype(str); fam=np.array(['Sentinel-1' if a[0]=='1' else 'Sentinel-2' if a[0]=='2' else 'Landsat' for a in sat]); print('RULE 1  (segments of 2.04 km; own median over all pairs of 10-400 days; 30-day medians of pairs of 10-60 days)'); passed=[]
for i in range(0,len(s)-17,4):
    B=V[:,i:i+18]; ok=np.isfinite(B).mean(1)>=.6; P=np.full(len(B),np.nan); P[ok]=np.nanmedian(B[ok],1); own=np.median(P[ok&(dt>=10)&(dt<=400)]); lim=max(3*own,own+100); u=ok&(dt>=10)&(dt<=60); b=np.floor(t/30).astype(int); bins=np.unique(b[u]); M=np.array([np.median(P[u&(b==k)]) for k in bins]); best=None; k=0
    while k<len(bins):
        m=k
        if M[k]>=lim:
            while m+1<len(bins) and M[m+1]>=lim and bins[m+1]-bins[m]<=2: m+=1
            a,e=bins[k]*30,(bins[m]+1)*30; c=u&(t-dt/2>=a)&(t+dt/2<=e)&(P>=lim)
            if date(a)>='2022-01-01' and (best is None or e-a>best[0]): best=(e-a,int(c.sum()),Counter(fam[c].tolist()),date(a),date(e),float(np.median(P[c])) if c.any() else 0)
        k=m+1
    if best and best[0]>=120 and best[1]>=10 and len(best[2])>=2: passed.append((s[i]/1000,best[3])); print('  km %4.1f-%4.1f own %3.0f limit %3.0f | fast %s to %s, %d days, %d pairs %s, median %.0f m/yr'%(s[i]/1000,s[i+17]/1000,own,lim,best[3],best[4],best[0],best[1],dict(best[2]),best[5]))
print('  segments that pass:',len(passed),'| earliest onset',min(p[1] for p in passed))
yr=(day0+(t*86400).astype('timedelta64[s]')).astype('datetime64[Y]').astype(int)+1970; tongue=(s>=9600); T=np.nanmedian(np.where(np.isfinite(V[:,tongue]).mean(1)[:,None]>=.5,V[:,tongue],np.nan),1); w=(dt>=10)&(dt<=60)&np.isfinite(T); print('  tongue (last 2.4 km), median by year:',{int(a):round(float(np.median(T[w&(yr==a)]))) for a in range(2018,2027)})
# ---------- rule 2: ICESat-2 heights against one fixed surface (only takes out the slope)
F=json.load(open(D+'rgi7_shapes.geojson'))['features']; line=np.array(next(f for f in F if f['properties']['kind']=='flowline')['geometry']['coordinates']); L=next(f for f in F if f['properties']['kind']=='flowline')['properties']['length_m']; lat0=36.43; k=np.array([111320*np.cos(np.radians(lat0)),110950.]); loc=lambda q:(np.asarray(q)-[87.43,lat0])*k; q=loc(line); d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; d*=L/d[-1]; g=np.arange(0,d[-1],30.); tree=cKDTree(np.c_[np.interp(g,d,q[:,0]),np.interp(g,d,q[:,1])])
def inside(p,rings):
    r=np.zeros(len(p),bool)
    for a in rings:
        a=loc(a); x1,y1,x2,y2=a[:-1,0],a[:-1,1],a[1:,0],a[1:,1]
        for u,v,w_,h in zip(x1,y1,x2,y2):
            c=(v>p[:,1])!=(h>p[:,1]); r[c]^=p[c,0]<(w_-u)*(p[c,1]-v)/(h-v)+u
    return r
R=np.load(D+'reference_surface_glo30.npz'); Z,bb=R['z'],R['bb']; to=Transformer.from_crs(4326,3413,always_xy=True); H=[]
for f in sorted(glob.glob(D+'is2/*.json')):
    trk,dy=os.path.basename(f)[:-5].split('_')
    for b in json.load(open(f)).get('series',[]):
        a=np.array(b.get('lat_lon_elev',[]),float)
        if len(a): X,Y=to.transform(a[:,1],a[:,0]); r=map_coordinates(Z,[(bb[3]-Y)/32-.5,(X-bb[0])/32-.5],order=1,cval=np.nan,mode='constant'); H.append((np.full(len(a),int(trk)),np.full(len(a),dy),a[:,1],a[:,0],a[:,2]-r))
trk,dy,lo,la,h=[np.concatenate([a[i] for a in H]) for i in range(5)]; ok=np.isfinite(h)&(abs(h)<200); trk,dy,lo,la,h=trk[ok],dy[ok],lo[ok],la[ok],h[ok]; p=loc(np.c_[lo,la]); on=inside(p,next(f for f in F if f['properties']['rgi_id']==G and f['properties']['kind']=='outline')['geometry']['coordinates']); off,i=tree.query(p); km=g[i]/1000
first={}                                                             # the service lists a pass under two neighbouring days: keep the first
for a in sorted(set(zip(trk.tolist(),dy.tolist()))): first.setdefault(a[0],[]).append(a[1])
drop={(a,e) for a,v in first.items() for c,e in zip(v[:-1],v[1:]) if (np.datetime64(e)-np.datetime64(c)).astype(int)<=1}; ke=np.array([(a,b) not in drop for a,b in zip(trk.tolist(),dy.tolist())]); before=ke&(dy<'2024-08-22'); after=ke&(dy>='2025-12-15')
def med(m,minimum=8): return [(int(a),b,int((m&(trk==a)&(dy==b)).sum()),round(float(np.median(h[m&(trk==a)&(dy==b)])),1)) for a,b in sorted(set(zip(trk[m].tolist(),dy[m].tolist()))) if (m&(trk==a)&(dy==b)).sum()>=minimum]
allice=np.zeros(len(h),bool)
for f in F:
    if f['properties']['kind']=='outline': r=loc(f['geometry']['coordinates'][0]); bx=(p[:,0]>r[:,0].min())&(p[:,0]<r[:,0].max())&(p[:,1]>r[:,1].min())&(p[:,1]<r[:,1].max()); allice[bx]|=inside(p[bx],f['geometry']['coordinates'][:1])
cell=np.floor(p/2000).astype(int); C=[]
for c in np.unique(cell[~allice&ke],axis=0):
    m=(cell==c).all(1)&~allice; a,b=med(m&before),med(m&after)
    if len(a)>=2 and len(b)>=1: C.append(np.median([v[3] for v in b])-np.median([v[3] for v in a]))
C=np.array(C); print('RULE 2  ice-free ground: %d cells of 2 km, change %.2f m, spread %.2f m'%(len(C),np.median(C),1.48*np.median(abs(C-np.median(C))))); print('  height over the fixed surface, m (its datum offset is about -36 m); change = after - before'); 
for e in np.arange(0,12.5,1.):
    m=on&(off<=1500)&(km>=e)&(km<e+1); a,b=med(m&before),med(m&after)
    if a and b: print('  km %4.1f-%4.1f  before %7.1f (%d passes)  after %7.1f (%d passes)  change %6.1f'%(e,e+1,np.median([v[3] for v in a]),len(a),np.median([v[3] for v in b]),len(b),np.median([v[3] for v in b])-np.median([v[3] for v in a])))
m=on&(off<=1500)&(km>=9); print('  last 3 km, every pass (track, day, points, median): before',med(m&before),'after',med(m&after))
# ---------- rule 2: front position
z=np.load(D+'front_images.npz'); e=int(z['epsg']); X,Y=Transformer.from_crs(4326,e,always_xy=True).transform(line[:,0],line[:,1]); u=np.array([X[-1]-X[-12],Y[-1]-Y[-12]]); u/=np.hypot(*u); bb=z['bb0']; W=[]
for i in (0,1):
    ice=(z[f'g{i}']-z[f's{i}'])/(z[f'g{i}']+z[f's{i}']+1e-6)>.4; r=[]
    for o in np.arange(-300,301,50):
        a=np.arange(-1500,2500,20.); c=((X[-1]+a*u[0]-o*u[1]-bb[0])/20).astype(int); q=((bb[3]-Y[-1]-a*u[1]-o*u[0])/20).astype(int); v=ice[np.clip(q,0,ice.shape[0]-1),np.clip(c,0,ice.shape[1]-1)]&(c>=0)&(q>=0)&(c<ice.shape[1])&(q<ice.shape[0]); last,gap=np.nan,0
        for j in range(len(a)):
            if v[j]: last,gap=a[j],0
            else:
                gap+=1
                if gap>4: break
        r.append(last)
    W.append(r); print('FRONT  ',z['dates'][i],z['ids'][i],'median of 13 profiles %.0f m from the end of the RGI line'%np.nanmedian(r))
print('  advance, median of the 13 differences: %.0f m (smallest %.0f, largest %.0f)'%(np.nanmedian(np.subtract(W[1],W[0])),np.nanmin(np.subtract(W[1],W[0])),np.nanmax(np.subtract(W[1],W[0]))))
L_=[l for l in open(D+'guillet2025_public_events.csv')]; print('NOVELTY  rows for this glacier in the public Guillet et al. 2025 list:',[l.strip() for l in L_ if '13-53637' in l],'of',len(L_)-1); print('KNOWN AS SURGE-TYPE  Lovell et al. v4 (class 3 is the highest):',[l.strip() for l in open(D+'lovell2026_rgi7.csv') if '13-53637' in l])
