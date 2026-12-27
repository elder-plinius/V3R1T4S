"""Lists and draws clear Sentinel-2 images of a sea front, one per period. usage: seafront.py <name> <epsg> <x0,y0,x1,y1> <res m> <from:to> [<from:to> ...] -> work/seafront_<name>.npz/.png"""
import sys,requests,numpy as np,rasterio; from concurrent.futures import ThreadPoolExecutor; from pyproj import Transformer; from rasterio.windows import from_bounds; from rasterio.warp import transform_bounds; from rasterio.vrt import WarpedVRT; from rasterio.transform import from_origin; from PIL import Image,ImageDraw
name,e=sys.argv[1],int(sys.argv[2]); x0,y0,x1,y1=[float(v) for v in sys.argv[3].split(',')]; res=float(sys.argv[4]); lo0,la0,lo1,la1=transform_bounds(e,4326,x0,y0,x1,y1); sh=(int((y1-y0)/res),int((x1-x0)/res)); ENV=dict(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR',GDAL_HTTP_TIMEOUT='60',GDAL_HTTP_MAX_RETRY='4'); O=[]
def rd(q,k):
    with rasterio.Env(**ENV),rasterio.open(q['assets'][k]['href']) as d,WarpedVRT(d,crs=f'EPSG:{e}',transform=from_origin(x0,y1,res,res),width=sh[1],height=sh[0],resampling=rasterio.enums.Resampling.average if k!='scl' else rasterio.enums.Resampling.nearest) as v: return v.read(1).astype('f4')
for w in sys.argv[5:]:
    f,t=w.split(':'); r=requests.post('https://earth-search.aws.element84.com/v1/search',json={"collections":["sentinel-2-l2a"],"bbox":[lo0,la0,lo1,la1],"datetime":f"{f}T00:00:00Z/{t}T23:59:59Z","query":{"eo:cloud_cover":{"lt":60}},"limit":200},headers={'User-Agent':'V3R1T4S research agent'},timeout=60); r.raise_for_status(); F=sorted(r.json()['features'],key=lambda q:q['properties']['eo:cloud_cover'])[:24]
    def look(q):
        try: s=rd(q,'scl'); return q,float(np.isin(s,(3,8,9,10)).mean()),float((s==0).mean())
        except Exception: return q,1.,1.
    with ThreadPoolExecutor(8) as ex: L=[v for v in ex.map(look,F) if v[2]<.03]
    import os; ow=[float(v) for v in os.environ['OPEN'].split(',')]
    def wat(v):
        try: q,c,m=v; a,g,s=[rd(q,k)[int((y1-ow[3])/res):int((y1-ow[1])/res),int((ow[0]-x0)/res):int((ow[2]-x0)/res)]/1e4 for k in ('nir','green','swir16')]; return q,c,-float(((a<.12)&(s<.05)&(g<.22)).mean())
        except Exception: return v[0],1.,0.
    with ThreadPoolExecutor(6) as ex: L=list(ex.map(wat,[v for v in L if v[1]<.35]))
    L.sort(key=lambda v:v[2]); print(w,'scenes',len(F),'full cover',len(L),[(q['properties']['datetime'][:10],round(c,2),round(-m,2)) for q,c,m in L[:4]],flush=True)
    if not L: continue
    q=L[0][0]; B=[rd(q,k)/1e4 for k in ('nir','red','green','swir16')]; O.append((q['id'],B))
np.savez_compressed(f'work/seafront_{name}.npz',bb=np.array([x0,y0,x1,y1]),res=res,epsg=e,ids=np.array([o[0] for o in O]),**{f'{k}{i}':o[1][n] for i,o in enumerate(O) for n,k in enumerate(('nir','red','green','swir16'))})
P=[]
for i,B in O: im=Image.fromarray((np.dstack([B[3]/.5,B[0]/1.0,B[2]/1.0]).clip(0,1)*255).astype('u1')); z=700/im.size[0]; im=im.resize((700,int(im.size[1]*z)),Image.LANCZOS); ImageDraw.Draw(im).text((6,6),i,fill=(255,0,0)); P.append(im)
if P: C=Image.new('RGB',(1406,((len(P)+1)//2)*(P[0].size[1]+6))); [C.paste(p,((k%2)*706,(k//2)*(P[0].size[1]+6))) for k,p in enumerate(P)]; C.save(f'work/seafront_{name}.png'); print(C.size,[o[0] for o in O])
