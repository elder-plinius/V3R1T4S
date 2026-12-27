"""Rule 2 of PREREG.md: height change between ArcticDEM strips before and after a date, shifted onto each other on ice-free ground.
usage: dh.py <rgi id> <onset yyyy-mm-dd> [list | pair <before id part> <after id part>]"""
import sys; from common7 import *; import rasterio,requests,hashlib
from rasterio.features import rasterize; from rasterio.windows import from_bounds; from rasterio.enums import Resampling; from shapely.geometry import shape,Polygon,box,mapping,LineString; from shapely.ops import transform as stf,unary_union
ENV=dict(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR',GDAL_HTTP_USERAGENT='V3R1T4S-research-agent',GDAL_HTTP_TIMEOUT='60',GDAL_HTTP_MAX_RETRY='3',GDAL_CACHEMAX=400*2**20); PX=32; TR=Transformer.from_crs(4326,3413,always_xy=True); RES=dict(near=Resampling.nearest,avg=Resampling.average)
import struct
_reg={}
def region(r):
    """raw shapes of a region with their lon/lat boxes, read without building geometry objects"""
    if r not in _reg:
        Z=zipfile.ZipFile(path('G',r)); b=[x for x in Z.namelist() if x.endswith('.shp')][0]; s=Z.read(b); x=Z.read(b[:-3]+'shx'); off=np.frombuffer(x[100:],'>i4').reshape(-1,2)[:,0].astype('i8')*2; bb=np.array([struct.unpack('<4d',s[o+12:o+44]) for o in off]); q,f=reader('G',r,False); k=f.index('rgi_id'); _reg[r]=(s,off,bb,[a[k] for a in q.iterRecords()])
    return _reg[r]
def rings(r,i):
    s,off,_,_=region(r); p=off[i]+8; a,n=struct.unpack('<2i',s[p+36:p+44]); t,=struct.unpack('<i',s[p:p+4]); parts=list(struct.unpack(f'<{a}i',s[p+44:p+44+4*a]))+[n]; q=p+44+4*a; xy=np.frombuffer(s[q:q+16*n],'<f8').reshape(-1,2); X=np.c_[TR.transform(xy[:,0],xy[:,1])]; return [X[u:v].tolist() for u,v in zip(parts[:-1],parts[1:])]
def glacier(gid,margin=3000):
    """box (EPSG 3413) around a glacier, and all RGI 7.0 polygons in it as GeoJSON"""
    r=gid[15:17]; s,off,bb,ids=region(r); i=ids.index(gid); g=np.concatenate([np.array(a) for a in rings(r,i)]); b=[g[:,0].min()-margin,g[:,1].min()-margin,g[:,0].max()+margin,g[:,1].max()+margin]; b=tuple(float(np.floor(v/PX)*PX) for v in b); w=bb[i]; dl=.25/np.cos(np.radians(w[1])); n=np.flatnonzero((bb[:,2]>w[0]-dl)&(bb[:,0]<w[2]+dl)&(bb[:,3]>w[1]-.2)&(bb[:,1]<w[3]+.2)); return b,{ids[k]:dict(type='Polygon',coordinates=rings(r,k)) for k in n}
def grid(bb): h,w=int(round((bb[3]-bb[1])/PX)),int(round((bb[2]-bb[0])/PX)); return (h,w),rasterio.transform.from_origin(bb[0],bb[3],PX,PX)
def burn(geoms,bb,touch=False): sh,T=grid(bb); return rasterize([(g,1) for g in geoms],sh,transform=T,all_touched=touch).astype(bool)
def strips(bb,t0='2016-01-01',t1='2026-12-31'):
    inv=Transformer.from_crs(3413,4326,always_xy=True); xs,ys=np.meshgrid(np.linspace(bb[0],bb[2],5),np.linspace(bb[1],bb[3],5)); lo,la=inv.transform(xs,ys); out=[]
    for col in ('arcticdem-strips-s2s042-2m','arcticdem-strips-s2s041-2m'):
        body={"collections":[col],"bbox":[float(lo.min()),float(la.min()),float(lo.max()),float(la.max())],"datetime":f"{t0}T00:00:00Z/{t1}T00:00:00Z","limit":250}; url='https://stac.pgc.umn.edu/api/v1/search'
        while url:
            r=requests.post(url,json=body,headers={'User-Agent':'V3R1T4S research agent'},timeout=60); r.raise_for_status(); j=r.json(); out+=j['features']; n=[l for l in j.get('links',[]) if l['rel']=='next']; url=n[0]['href'] if n and j['features'] else None; body=n[0].get('body',body) if n else None
    return out
def rd(item,asset,bb,rs):
    p=f"{R}work/dem/{hashlib.md5((item['id']+asset+str(bb)+str(PX)).encode()).hexdigest()[:20]}.npy"; os.makedirs(R+'work/dem',exist_ok=True)
    if os.path.exists(p): return np.load(p)
    h,w=int(round((bb[3]-bb[1])/PX)),int(round((bb[2]-bb[0])/PX))
    with rasterio.Env(**ENV),rasterio.open(item['assets'][asset]['href'].replace('s3://pgc-opendata-dems/','https://pgc-opendata-dems.s3.us-west-2.amazonaws.com/')) as d:
        a=d.read(1,window=from_bounds(*bb,d.transform),out_shape=(h,w),resampling=RES[rs],boundless=True,fill_value=d.nodata if asset=='dem' else 1).astype('f4')
        if asset=='dem': a[(a==d.nodata)|(a<-100)|(a>9000)]=np.nan
    np.save(p,a); return a
def dem(item,bb):
    z=rd(item,'dem',bb,'avg'); m=rd(item,'mask',bb,'near'); z=z.copy(); z[m>0]=np.nan; return z
def align(ref,sec,stable,it=6):
    """shift sec onto ref (dx, dy, dz) by least squares on stable ground; returns shifted sec, shift, spread, count"""
    from scipy.ndimage import shift as sh
    gy,gx=np.gradient(ref,PX); sl=np.hypot(gx,gy); t=np.zeros(3); cur=sec
    for _ in range(it):
        d=cur-ref; ok=stable&np.isfinite(d)&np.isfinite(gx+gy)&(sl>.05)&(sl<.7); 
        if ok.sum()<200: return None
        md=np.median(d[ok]); s=1.48*np.median(abs(d[ok]-md)); ok&=abs(d-md)<max(4*s,3); A=np.c_[gx[ok],gy[ok],np.ones(ok.sum())]; c=np.linalg.lstsq(A,d[ok],rcond=None)[0]; t+=c; f=np.where(np.isfinite(sec),sec,0); w=np.isfinite(sec).astype('f4'); mv=(t[1]/PX,t[0]/PX); cur=sh(f,mv,order=1,cval=0)/np.maximum(sh(w,mv,order=1,cval=0),1e-6); cur[sh(w,mv,order=1,cval=0)<.99]=np.nan; cur-=t[2]
        if np.hypot(c[0],c[1])<.1: break
    d=(cur-ref)[stable&np.isfinite(cur-ref)&(sl<.7)]; return cur,t,1.48*np.median(abs(d-np.median(d))),len(d),float(np.median(d))
