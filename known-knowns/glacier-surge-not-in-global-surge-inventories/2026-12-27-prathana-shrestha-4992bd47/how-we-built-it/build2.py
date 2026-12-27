"""Collects the data of the corrected claim (v2). usage: build2.py <run 1703> <run 0344> <claim folder>"""
import sys,os,json,glob,shutil,io,re,zipfile,datetime as dt,numpy as np; S,P,C=[a.rstrip('/')+'/' for a in sys.argv[1:4]]; import shapefile; import xml.etree.ElementTree as ET
D=C+'data/'; os.makedirs(D,exist_ok=True); G='RGI2000-v7.0-G-09-00977'; day0=dt.date(2000,1,1)
for f in ('velocity_pairs.npz','reference_surface_arcticdem.npz','rgi7_shapes.geojson','lovell2026_rgi7.csv'): shutil.copy(P+'claim/data/'+f,D)
shutil.copy('data/guillet_surge_events_now.csv',D+'guillet2025_public_events.csv')
# main stream: speeds along five lines
z=np.load(S+f'work/mainseries_{G}.npz',allow_pickle=True); M=np.load(S+f'work/mainstream_{G}.npz'); from pyproj import Transformer; I=Transformer.from_crs(int(M['epsg']),32646,always_xy=True); O={}; fin=np.zeros(len(z['t']))
for q in range(5):
    l=M[f'line{q}']; U=np.array(I.transform(*l.T)).T; s=np.r_[0,np.cumsum(np.hypot(*np.diff(U,axis=0).T))]; d=np.arange(0,s[-1],120.); O[f'd{q}'],O[f'x{q}'],O[f'y{q}'],O[f'E{q}'],O[f'N{q}']=d,np.interp(d,s,l[:,0]),np.interp(d,s,l[:,1]),np.interp(d,s,U[:,0]),np.interp(d,s,U[:,1]); fin=np.maximum(fin,(z[f'vx{q}']>-30000).mean(1))
k=fin>=.1; np.savez_compressed(D+'mainstream_speeds.npz',**O,**{f'{v}{q}':z[f'{v}{q}'][k].astype('i2') for q in range(5) for v in ('vx','vy')},t=z['t'][k],dt=z['dt'][k].astype('f4'),t1=z['t1'][k],t2=z['t2'][k],sat=z['sat'][k].astype('U2'),url=str(M['url'])); print('main stream pairs',k.sum(),'of',len(k))
# ICESat-2, copies of passes removed
A=[]; files=0
for y in ('19','20','21','22a','22','23a','23','24a','26a','26'):
    for f in sorted(glob.glob(S+f'work/is2/aos{y}/[0-9]*_*.json')):
        trk,day=os.path.basename(f)[:-5].split('_'); files+=1
        for b in json.load(open(f)).get('series',[]):
            v=np.array(b.get('lat_lon_elev',[]),float); n=str(b.get('beam','gt0x'))
            if len(v): A.append(np.c_[v,np.full(len(v),int(trk)),np.full(len(v),(dt.date.fromisoformat(day)-day0).days),np.full(len(v),int(n[2])*2+(n[3]=='r'))])
A=np.concatenate(A); A=A[np.lexsort((A[:,4],A[:,2],A[:,1],A[:,0],A[:,3]))]; same=(np.diff(A[:,0])==0)&(np.diff(A[:,1])==0)&(np.diff(A[:,2])==0)&(np.diff(A[:,3])==0)&(np.diff(A[:,4])<=1); keep=np.r_[True,~same]; B=A[keep]; print('files',files,'points',len(A),'copies removed',(~keep).sum(),'left',len(B),'passes (track, day)',len({(a,b) for a,b in B[:,3:5]}))
B=B[np.lexsort((B[:,0],B[:,5],B[:,3],B[:,4]))]; np.savez_compressed(D+'is2_points.npz',lat=B[:,0],lon=B[:,1],h=B[:,2].astype('f4'),trk=B[:,3].astype('i2'),day=B[:,4].astype('i2'),beam=B[:,5].astype('i1'))
# front images: 2020, 2021, 22 Sept 2024, 2025, 2026
a,b=np.load(S+'work/seafront_aosall.npz'),np.load(S+'work/seafront_aos24.npz'); L=[(str(s),a,i) for i,s in enumerate(a['ids']) if '2018' not in str(s)]+[(str(s),b,i) for i,s in enumerate(b['ids'])]; L.sort(key=lambda v:v[0].split('_')[2]); assert (a['bb']==b['bb']).all(); np.savez_compressed(D+'front_images.npz',bb=a['bb'],res=a['res'],epsg=a['epsg'],ids=np.array([v[0] for v in L]),**{f'{c}{j}':(w[f'{c}{i}'].clip(0,6)*1e4).round().astype('u2') for j,(_,w,i) in enumerate(L) for c in ('nir','red','green','swir16')}); print('images',[v[0] for v in L])
# every point of the newest inventory
Z=zipfile.ZipFile(S+'../2026-12-24-1511/data/lovell_v4.zip'); q=shapefile.Reader(**{e:io.BytesIO(Z.read('Global_surge_inventory_2026v4.'+e)) for e in ('shp','shx','dbf')},encoding='utf8',encodingErrors='replace'); f=[x[0] for x in q.fields[1:]]; print('inventory fields',f[:14]); w=open(D+'lovell2026_points.csv','w',encoding='utf8',newline='\n'); w.write('lon,lat,'+','.join(f[:6]).replace(' ','_')+'\n'); n=0
for r in q.iterShapeRecords(): p=r.shape.points[0]; w.write(f'{p[0]:.5f},{p[1]:.5f},'+','.join('"'+str(v).replace('"',"'")[:60]+'"' for v in list(r.record)[:6])+'\n'); n+=1
w.close(); print('inventory points',n)
# regional inventory, rows of this ice cap from its own data sheet
X=zipfile.ZipFile(P+'panel_work/novelty/work/dl/wyt/Supplementary_Data_SZ.xlsx'); ns={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}; T=[''.join(t.text or '' for t in s.iter('{%s}t'%ns['m'])) for s in ET.fromstring(X.read('xl/sharedStrings.xml')).findall('m:si',ns)]
for sh in sorted(x for x in X.namelist() if x.startswith('xl/worksheets/sheet')):
    R=[]
    for row in ET.fromstring(X.read(sh)).iter('{%s}row'%ns['m']):
        c=[]
        for e in row.findall('m:c',ns): v=e.find('m:v',ns); c.append('' if v is None else (T[int(v.text)] if e.get('t')=='s' else v.text))
        R.append(c)
    print(sh,'rows',len(R),'| head',[str(x)[:22] for x in R[0]][:16]); [print('   ',[str(x)[:20] for x in r][:18]) for r in R if any('93532' in str(x) or str(x) in ('129','129.0') for x in r[:4])][:3]
json.dump(None,open('work/_x.json','w'))
