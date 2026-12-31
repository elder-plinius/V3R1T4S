"""Reference surface for places without ArcticDEM: Copernicus GLO-30 (heights 2011-2015) on the same EPSG 3413 grid. Only takes out the slope; its own date and datum cancel. usage: refcop.py <name> minlon,minlat,maxlon,maxlat"""
import sys; a=sys.argv; sys.argv=['x','1']; sys.path.insert(0,a[0].replace('refcop.py','')+'../../2026-12-26-1442/code'); import scenes as s; sys.argv=a; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))) if 'os' in globals() else None
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from dh import *; from rasterio.warp import reproject
name,b=sys.argv[1],[float(v) for v in sys.argv[2].split(',')]; c=np.array([TR.transform(x,y) for x in np.linspace(b[0],b[2],5) for y in np.linspace(b[1],b[3],5)]); bb=(c[:,0].min(),c[:,1].min(),c[:,0].max(),c[:,1].max()); bb=tuple(float(np.floor(v/32)*32) for v in bb); h,w=int((bb[3]-bb[1])/32),int((bb[2]-bb[0])/32); T=rasterio.transform.from_origin(bb[0],bb[3],32,32); Z=np.full((h,w),np.nan,'f4'); used=[]
for it in s.stac({"collections":["cop-dem-glo-30"],"bbox":b,"limit":20}):
    with rasterio.Env(**ENV),rasterio.open(it['assets']['data']['href']+'?'+s.tok('cop-dem-glo-30')) as d:
        t=np.full((h,w),np.nan,'f4'); reproject(rasterio.band(d,1),t,dst_transform=T,dst_crs='EPSG:3413',resampling=Resampling.bilinear,dst_nodata=np.nan); Z=np.where(np.isfinite(t),t,Z); used.append(it['id'])
np.savez_compressed(f'{R}work/ref_{name}.npz',z=Z,bb=np.array(bb),ids=np.array(used)); print(name,Z.shape,'valid %.2f'%np.isfinite(Z).mean(),used,'heights',np.nanmin(Z),np.nanmax(Z))
