import os,io,csv,json,glob,zipfile,shapefile,numpy as np,threading,time
from pyproj import Transformer
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; OLD=R+'../2026-12-24-1511/data/'; B='https://its-live-data.s3.amazonaws.com/'
REG={'01':'01_alaska','03':'03_arctic_canada_north','04':'04_arctic_canada_south','05':'05_greenland_periphery','06':'06_iceland','07':'07_svalbard_jan_mayen','09':'09_russian_arctic','11':'11_central_europe','12':'12_caucasus_middle_east','13':'13_central_asia','14':'14_south_asia_west','15':'15_south_asia_east','17':'17_southern_andes','02':'02_western_canada_usa','08':'08_scandinavia','10':'10_north_asia','16':'16_low_latitudes','18':'18_new_zealand','19':'19_subantarctic_antarctic_islands'}
def path(k,r):
    for p in (f'{R}data/rgi7/{k}-{REG[r]}.zip',f'{OLD}RGI2000-v7.0-{k}-{REG[r]}.zip',f'{R}../2026-12-22-2017/data/RGI2000-v7.0-{k}-{REG[r]}.zip'):
        if os.path.exists(p): return p
def reader(k,r,shp=True):
    Z=zipfile.ZipFile(path(k,r)); b=[x for x in Z.namelist() if x.endswith('.dbf')][0][:-4]; q=shapefile.Reader(**{e:io.BytesIO(Z.read(b+'.'+e)) for e in (('shp','shx','dbf') if shp else ('dbf',))},encoding='utf8',encodingErrors='replace'); return q,[x[0] for x in q.fields[1:]]
def lovell(): return {a['rgi_id']:int(a['surge_type']) for a in csv.DictReader(open(OLD+'lovell2026_rgi7.csv'))}
def mainlines(r,want=None,lmin=4000):
    """main flowline (lon, lat, distance) of every wanted glacier of a region"""
    q,f=reader('L',r); g,l,m=f.index('rgi_g_id'),f.index('length_m'),f.index('is_main'); best={}
    for i,a in enumerate(q.iterRecords()):
        if (want is None or a[g] in want) and a[l]>=lmin and (a[m] or a[g] not in best) and (a[g] not in best or a[m]>best[a[g]][2] or a[l]>best[a[g]][1]): best[a[g]]=(i,a[l],a[m])
    return {k:(np.array(q.shape(i).points),L) for k,(i,L,_) in best.items()}
_cat=None
def cubes():
    global _cat
    if _cat is None:
        f=json.load(open(R+'work/catalog22.json'))['features']; _cat={}
        for q in f:
            p=q['properties']; c=np.array(p['geometry_epsg']['coordinates'][0]); _cat.setdefault(int(p['epsg']),[]).append((c[:,0].min(),c[:,1].min(),c[:,0].max(),c[:,1].max(),p['zarr_url'].replace('http://','https://'),p.get('granule_count',0)))
        for e in _cat: _cat[e]=(np.array([x[:4] for x in _cat[e]]),[x[4] for x in _cat[e]],np.array([x[5] for x in _cat[e]]))
    return _cat
_tr={}
def locate(lon,lat):
    """cube url, x, y for a point (the cube with most image pairs, at least 1 km from its edge if possible)"""
    best=None
    for e,(bb,u,n) in cubes().items():
        if e!=3413 and lat>0 and not (32601<=e<=32660 and abs((e-32600)*6-183-lon)<=6.5): continue
        if e==3413 and lat<55: continue
        if e==3031 and lat>-55: continue
        if lat<0 and e!=3031 and not (32701<=e<=32760 and abs((e-32700)*6-183-lon)<=6.5): continue
        if e not in _tr: _tr[e]=Transformer.from_crs(4326,e,always_xy=True)
        x,y=_tr[e].transform(lon,lat); k=np.flatnonzero((bb[:,0]+130<x)&(x<bb[:,2]-130)&(bb[:,1]+130<y)&(y<bb[:,3]-130))
        for i in k:
            if best is None or n[i]>best[3]: best=(u[i],x,y,n[i],e)
    return best
