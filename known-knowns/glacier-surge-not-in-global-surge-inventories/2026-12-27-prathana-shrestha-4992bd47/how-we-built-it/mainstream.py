"""Streamlines of the main stream from whole ITS_LIVE image pairs, then the cube read along them. usage: mainstream.py <pairs stem> <utm epsg> <x0,y0,x1,y1 (utm box)> <from:to> <seed x,y utm> <flow azimuth deg> <half width m>  -> work/mainstream_<stem>.npz"""
import sys; from pairs7 import *; import requests,io,rasterio; from scipy.ndimage import median_filter; from scipy.interpolate import RegularGridInterpolator as RGIp
st=sys.argv[1]; eu=int(sys.argv[2]); X0,Y0,X1,Y1=map(float,sys.argv[3].split(',')); a,b=sys.argv[4].split(':'); sx,sy=map(float,sys.argv[5].split(',')); az=np.radians(float(sys.argv[6])); hw=float(sys.argv[7]); o=np.load(f'{R}work/pairs/{st}.npz',allow_pickle=True); u=str(o['url']); e=int(o['epsg']); T=Transformer.from_crs(eu,e,always_xy=True); I=Transformer.from_crs(e,eu,always_xy=True); num=lambda s:float((np.datetime64(s)-E0)/DAY)
Z=again(lambda:zarr.open_group(u,mode='r')); t,dt=o['t'],o['dt']; ok=np.isfinite(o['vx']).mean(1); G=again(lambda:Z['granule_url'][:]); k=np.flatnonzero((t>=num(a))&(t<=num(b))&(dt>=5)&(dt<=48)); k=k[np.argsort(-ok[k])]; seen=set(); K=[]
for i in k:
    s=str(G[i]); key=s.split('/')[-1][:60]
    if key not in seen: seen.add(key); K.append(i)
    if len(K)>=10: break
xs,ys=np.meshgrid([X0,(X0+X1)/2,X1],[Y0,(Y0+Y1)/2,Y1]); px,py=T.transform(xs.ravel(),ys.ravel()); bb=(px.min(),py.min(),px.max(),py.max()); gx=np.arange(np.floor(bb[0]/120)*120+60,bb[2],120.); gy=np.arange(np.ceil(bb[3]/120)*120-60,bb[1],-120.)
def fetch(i): url=str(G[i]).replace('s3://its-live-data/','https://its-live-data.s3.amazonaws.com/').replace('http://','https://'); return again(lambda:requests.get(url,headers={'User-Agent':'V3R1T4S research agent'},timeout=90)).content
def grid(i,raw):
    f=f'{R}work/_g{i}.nc'; open(f,'wb').write(raw); out=[]      # read one after the other: the NetCDF reader is not safe in threads
    for v in ('vx','vy'):
        with rasterio.open(f'NETCDF:"{f}":{v}') as h:
            c0=int(np.floor((gx[0]-h.transform.c)/h.transform.a)); r0=int(np.floor((gy[0]-h.transform.f)/h.transform.e)); A=np.full((len(gy),len(gx)),np.nan,'f4'); y0,y1,x0,x1=max(r0,0),min(r0+len(gy),h.height),max(c0,0),min(c0+len(gx),h.width)
            if y1>y0 and x1>x0: B=h.read(1,window=((y0,y1),(x0,x1))).astype('f4'); B[(B==h.nodata)|(B<-30000)]=np.nan; A[y0-r0:y1-r0,x0-c0:x1-c0]=B
        out.append(A)
    os.remove(f); return out
with ThreadPoolExecutor(4) as ex: RAW=list(ex.map(fetch,K))
S=[grid(i,r) for i,r in zip(K,RAW)]
VX=np.nanmedian([s[0] for s in S],0); VY=np.nanmedian([s[1] for s in S],0); print('image pairs',len(K),[str(np.datetime64('2000-01-01')+int(t[i])) for i in K],'covered %.2f'%np.isfinite(VX).mean(),'shape',VX.shape); fill=lambda A:np.where(np.isfinite(A),A,0); VXs,VYs=median_filter(fill(VX),5),median_filter(fill(VY),5); fx=RGIp((-gy,gx),VXs,bounds_error=False,fill_value=0); fy=RGIp((-gy,gx),VYs,bounds_error=False,fill_value=0); fin=RGIp((-gy,gx),np.isfinite(VX).astype(float),bounds_error=False,fill_value=0)
ns=np.array([-np.cos(az),np.sin(az)]); LN=[]
for off in np.linspace(-hw,hw,5):
    p=np.array([sx,sy])+ns*off; p=np.array(T.transform(*p)); L=[p.copy()]
    for _ in range(1200):
        f=lambda q:np.array([fx([[-q[1],q[0]]])[0],fy([[-q[1],q[0]]])[0]]); v=f(p); s=np.hypot(*v)
        if s<30 or fin([[-p[1],p[0]]])[0]<.5: break
        m=p+v/s*30; w=f(m); z=np.hypot(*w)
        if z<30: break
        p=p+w/z*60; L.append(p.copy())
    LN.append(np.array(L)); U=np.array(I.transform(*LN[-1].T)).T; print('line from offset %+.0f m: %.1f km long, ends at UTM %.0f %.0f'%(off,len(L)*.06,*U[-1]))
np.savez_compressed(f'{R}work/mainstream_{st}.npz',**{f'line{i}':l for i,l in enumerate(LN)},vx=VX,vy=VY,gx=gx,gy=gy,epsg=e,url=u)
