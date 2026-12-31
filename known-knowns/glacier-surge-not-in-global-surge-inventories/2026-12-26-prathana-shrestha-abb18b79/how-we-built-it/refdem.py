"""Fixed reference surface for ICESat-2 heights: ArcticDEM mosaic v4.1 (32 m) merged over a box in EPSG 3413. usage: refdem.py <name> x0,y0,x1,y1"""
import sys; from dh import *
def get(name,bb):
    f=f'{R}work/ref_{name}.npz'
    if os.path.exists(f): z=np.load(f); return z['z'],tuple(z['bb'])
    inv=Transformer.from_crs(3413,4326,always_xy=True); xs,ys=np.meshgrid(np.linspace(bb[0],bb[2],7),np.linspace(bb[1],bb[3],7)); lo,la=inv.transform(xs,ys); r=requests.post('https://stac.pgc.umn.edu/api/v1/search',json={"collections":["arcticdem-mosaics-v4.1-32m"],"bbox":[float(lo.min()),float(la.min()),float(lo.max()),float(la.max())],"limit":100},headers={'User-Agent':'V3R1T4S research agent'},timeout=60); r.raise_for_status(); F=r.json()['features']; h,w=int((bb[3]-bb[1])/32),int((bb[2]-bb[0])/32); Z=np.full((h,w),np.nan,'f4'); used=[]
    for q in F:
        with rasterio.Env(**ENV),rasterio.open(q['assets']['dem']['href'].replace('s3://pgc-opendata-dems/','https://pgc-opendata-dems.s3.us-west-2.amazonaws.com/')) as d:
            if d.bounds.right<=bb[0] or d.bounds.left>=bb[2] or d.bounds.top<=bb[1] or d.bounds.bottom>=bb[3]: continue
            a=d.read(1,window=from_bounds(*bb,d.transform),out_shape=(h,w),resampling=Resampling.bilinear,boundless=True,fill_value=d.nodata).astype('f4'); a[(a==d.nodata)|(a<-200)]=np.nan; Z=np.where(np.isfinite(Z),Z,a); used.append(q['id'])
    np.savez_compressed(f,z=Z,bb=np.array(bb),ids=np.array(used)); print(name,Z.shape,'valid %.2f'%np.isfinite(Z).mean(),used); return Z,bb
if __name__=='__main__': get(sys.argv[1],tuple(float(v) for v in sys.argv[2].split(',')))
