"""Clear Sentinel-2 images of a glacier front before and after. usage: front.py <name> <minlon,minlat,maxlon,maxlat> <from1:to1> <from2:to2>"""
import sys,requests,numpy as np,rasterio; from rasterio.warp import transform_bounds; from rasterio.windows import from_bounds; from PIL import Image,ImageDraw
name,b=sys.argv[1],[float(v) for v in sys.argv[2].split(',')]; U={'User-Agent':'V3R1T4S research agent'}; ENV=dict(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR',GDAL_HTTP_TIMEOUT='40',GDAL_HTTP_MAX_RETRY='3'); O=[]
for w in sys.argv[3:]:
    f,t=w.split(':'); r=requests.post('https://earth-search.aws.element84.com/v1/search',json={"collections":["sentinel-2-l2a"],"bbox":b,"datetime":f"{f}T00:00:00Z/{t}T23:59:59Z","query":{"eo:cloud_cover":{"lt":40}},"limit":100},headers=U,timeout=60); r.raise_for_status(); F=sorted(r.json()['features'],key=lambda q:q['properties']['eo:cloud_cover']); best=None
    for q in F[:14]:
        def rd(k,res=20):
            with rasterio.Env(**ENV),rasterio.open(q['assets'][k]['href']) as d: bb=transform_bounds(4326,d.crs,*b); bb=[round(v/20)*20 for v in bb]; h,ww=int((bb[3]-bb[1])/res),int((bb[2]-bb[0])/res); return d.read(1,window=from_bounds(*bb,d.transform),out_shape=(h,ww),boundless=True,fill_value=0).astype('f4')/1e4,bb,d.crs.to_epsg()
        s,bb,e=rd('swir16'); cl=((s>.35).mean()); em=(s==0).mean()
        if em>.02: continue
        sc=rd('scl')[0]*1e4; bad=np.isin(sc,(8,9,10,3)).mean(); 
        if best is None or bad<best[0]: best=(bad,q,bb,e)
        if bad<.03: break
    bad,q,bb,e=best; g,n,s=[None]*3; 
    def rd2(k):
        with rasterio.Env(**ENV),rasterio.open(q['assets'][k]['href']) as d: h,ww=int((bb[3]-bb[1])/20),int((bb[2]-bb[0])/20); return d.read(1,window=from_bounds(*bb,d.transform),out_shape=(h,ww),boundless=True,fill_value=0).astype('f4')/1e4
    g,n,s=rd2('green'),rd2('nir08'),rd2('swir16'); O.append((q['id'],q['properties']['datetime'][:10],g,n,s,bb,e)); print(q['id'],q['properties']['datetime'][:10],'cloud share here %.2f'%bad,'grid',g.shape,'epsg',e)
P=[]
for i,d,g,n,s,bb,e in O: im=Image.fromarray((np.dstack([s/.45,n/.75,g/.75]).clip(0,1)*255).astype('u1')); k=700/im.size[0]; im=im.resize((700,int(im.size[1]*k)),0); ImageDraw.Draw(im).text((6,6),f'{name}  {d}',fill=(255,0,0)); P.append(im)
C=Image.new('RGB',(700*len(P)+10*(len(P)-1),P[0].size[1]),(255,255,255)); [C.paste(p,(710*i,0)) for i,p in enumerate(P)]; C.save(f'work/front_{name}.png'); np.savez_compressed(f'work/front_{name}.npz',**{f'{k}{i}':v for i,o in enumerate(O) for k,v in zip(('g','n','s','bb'),(o[2],o[3],o[4],np.array(o[5])))},dates=np.array([o[1] for o in O]),ids=np.array([o[0] for o in O]),epsg=O[0][6]); print(C.size)
