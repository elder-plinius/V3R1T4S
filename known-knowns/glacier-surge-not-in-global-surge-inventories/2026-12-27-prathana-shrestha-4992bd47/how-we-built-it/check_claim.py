"""Standalone check of the claim (version 2). Needs numpy, scipy, pyproj. Run from the claim folder: python code/check.py"""
import json,csv,numpy as np,datetime as dt
from collections import Counter
from pyproj import Transformer
from scipy.spatial import cKDTree
from scipy.ndimage import map_coordinates,binary_dilation,distance_transform_edt,label
D='data/'; G='RGI2000-v7.0-G-09-00977'; day0=dt.date(2000,1,1); date=lambda v:str(day0+dt.timedelta(int(v))); num=lambda s:(dt.date.fromisoformat(s)-day0).days; nan=np.nan
famof=lambda sat:np.array(['Sentinel-1' if a[0]=='1' else 'Sentinel-2' if a[0]=='2' else 'Landsat' for a in sat.astype(str)]); clean=lambda a:np.where(a<-30000,nan,a.astype('f4'))
# ---------- rule 1: component of the velocity along the RGI 7.0 flowline, one row per ITS_LIVE image pair, one column every 120 m
z=np.load(D+'velocity_pairs.npz',allow_pickle=True); x,y,s=z['x'],z['y'],z['dist']/1000; tx,ty=np.gradient(x),np.gradient(y); n=np.hypot(tx,ty); V=clean(z['vx'])*(tx/n)+clean(z['vy'])*(ty/n); t,dd,fam=z['t'],z['dt'],famof(z['sat']); key=np.round(t*10).astype('i8')*1000+np.round(dd).astype('i8'); res=[]
print('RULE 1  segments of 2.04 km (they overlap by three quarters); own median = all pairs of 10-400 days; fast = 30-day medians of pairs of 10-60 days at 3 times the own median AND 100 m/yr above it')
for i in range(0,len(s)-17,4):
    B=V[:,i:i+18]; ok=np.isfinite(B).mean(1)>=.6; P=np.full(len(B),nan); P[ok]=np.nanmedian(B[ok],1); q=ok&(dd>=10)&(dd<=400)
    if q.sum()<30: continue
    own=np.median(P[q]); lim=max(3*own,own+100); u=ok&(dd>=10)&(dd<=60); b=np.floor(t/30).astype(int); bins=np.unique(b[u]); M=np.array([np.median(P[u&(b==k)]) for k in bins]); best=None; k=0; first=next((date(t[u&(b==w)].min()) for w,m in zip(bins,M) if m>=lim and date(w*30)>='2022-01-01'),'-')
    while k<len(bins):
        m=k
        if M[k]>=lim:
            while m+1<len(bins) and M[m+1]>=lim and bins[m+1]-bins[m]<=2: m+=1
            c=u&(b>=bins[k])&(b<=bins[m])&(P>=lim); a,e=t[c].min(),t[c].max()
            if date(a)>='2022-01-01' and (best is None or e-a>best[0]): best=(e-a,c,a,e)
        k=m+1
    if best and best[0]>=120:
        c=best[1]; dp=len(np.unique(key[c])); ns={str(f_):len(np.unique(key[c&(fam==f_)])) for f_ in np.unique(fam[c])}
        if dp>=10 and len(ns)>=2: res.append((s[i],s[i+17],own,lim,best,dp,ns,first,float(np.median(P[c]))))
for r in res[::6]+[res[-1]]: print('  km %4.1f-%4.1f own %3.0f limit %3.0f | longest run: pairs centred %s to %s (%d days), %d different date pairs %s, median %.0f m/yr | first above the limit %s'%(r[0],r[1],r[2],r[3],date(r[4][2]),date(r[4][3]),r[4][0],r[5],r[6],r[8],r[7]))
print('  segments that pass: %d of %d, km %.1f to %.1f in one stretch; shortest run %d days; fewest date pairs %d; first above the limit: %s'%(len(res),len(range(0,len(s)-17,4)),res[0][0],res[-1][1],min(r[4][0] for r in res),min(r[5] for r in res),dict(sorted(Counter(r[7][:7] for r in res).items()))))
yr=np.array([(day0+dt.timedelta(int(a))).year for a in t]); w=(dd>=5)&(dd<=60)
for a,b in ((44,48),(54,59.6)): c=(s>=a)&(s<b); T=np.where(np.isfinite(V[:,c]).mean(1)>=.5,np.nanmedian(V[:,c],1),nan); print('  km %g-%g, median component by year (m/yr):'%(a,b),{int(v):round(float(np.nanmedian(T[w&(yr==v)]))) for v in range(2016,2027) if np.isfinite(T[w&(yr==v)]).sum()>=10})
# ---------- rule 2: ICESat-2 heights (copies of passes already removed) against one fixed surface, which only takes out the slope
YR=365.25; doy=lambda v:(day0+dt.timedelta(int(v))).timetuple().tm_yday
def same(a,b,tol=25): q=abs(doy(a)-doy(b)); return min(q,365-q)<=tol
P=np.load(D+'is2_points.npz'); trk,day,la,lo,h=P['trk'].astype(int),P['day'].astype(int),P['lat'],P['lon'],P['h'].astype(float); R=np.load(D+'reference_surface_arcticdem.npz'); Z,bb=R['z'],R['bb']; to=Transformer.from_crs(4326,3413,always_xy=True); X,Y=to.transform(lo,la); r,c=(bb[3]-Y)/32-.5,(X-bb[0])/32-.5; dh=h-map_coordinates(Z,[r,c],order=1,cval=np.nan,mode='constant')
F=json.load(open(D+'rgi7_shapes.geojson'))['features']; line=np.array(next(q for q in F if q['properties']['kind']=='flowline')['geometry']['coordinates']); L=next(q for q in F if q['properties']['kind']=='flowline')['properties']['length_m']; lx,ly=to.transform(line[:,0],line[:,1]); g=np.r_[0,np.cumsum(np.hypot(np.diff(lx),np.diff(ly)))]; k=L/g[-1]; a=np.arange(0,g[-1],60/k); tree=cKDTree(np.c_[np.interp(a,g,lx),np.interp(a,g,ly)]); off,i=tree.query(np.c_[X,Y]); off*=k; km=a[i]*k/1000
rows,cols=np.mgrid[0:Z.shape[0],0:Z.shape[1]]; gx,gy=bb[0]+(cols+.5)*32,bb[3]-(rows+.5)*32
def fill(ring):
    """pixels inside a ring (even-odd rule, scanline)"""
    m=np.zeros(Z.shape,bool); u,v=to.transform(*np.array(ring).T); q=(u-bb[0])/32-.5; w=(bb[3]-v)/32-.5
    for j in range(max(0,int(w.min())),min(Z.shape[0]-1,int(w.max())+1)+1):
        e=(w[:-1]>j)!=(w[1:]>j); xs=np.sort(q[:-1][e]+(j-w[:-1][e])/(w[1:][e]-w[:-1][e])*(q[1:][e]-q[:-1][e]))
        for p1,p2 in zip(xs[::2],xs[1::2]): m[j,max(0,int(np.ceil(p1))):max(0,int(np.floor(p2))+1)]=True
    return m
def poly(q):
    m=fill(q['geometry']['coordinates'][0])
    for hole in q['geometry']['coordinates'][1:]: m&=~fill(hole)
    return m
own_=poly(next(q for q in F if q['properties']['rgi_id']==G and q['properties']['kind']=='outline')); ice=np.zeros(Z.shape,bool)
for q in F:
    if q['properties']['kind']=='outline': ice|=fill(q['geometry']['coordinates'][0])
ice=binary_dilation(ice,iterations=9); gr,gc=np.gradient(Z,32); slope=np.hypot(gr,gc); ri,ci=np.clip(r.round().astype(int),0,Z.shape[0]-1),np.clip(c.round().astype(int),0,Z.shape[1]-1)
def cells(cell,spans,cap=120.,span=60.):
    """{cell: {(track, day): median height difference}}; points within 120 m of the surface, 8 points or more, middle 80 % within 60 m (cloud rule); a pass listed under two neighbouring days counts once"""
    m=np.isfinite(dh)&(abs(dh)<=cap)&(cell>=0); w=np.zeros(len(dh),bool)
    for a,b_ in spans: w|=(day>=num(a))&(day<=num(b_))
    m&=w; o={}
    for a in np.unique(trk[m]):
        last=None; ma=m&(trk==a)
        for u in np.unique(day[ma]):
            if last is not None and u-last<=3: continue
            last=u; q=ma&(day>=u)&(day<=u+3); cc,hh=cell[q],dh[q]
            for v in np.unique(cc):
                h_=hh[cc==v]
                if len(h_)>=8 and np.subtract(*np.percentile(h_,[90,10]))<=span: o.setdefault(int(v),{})[int(a),int(u)]=float(np.median(h_))
    return o
def test(cell,before,after,trend):
    B,A,T=cells(cell,before),cells(cell,after),cells(cell,trend) if trend else {}; rate={c:[(y-x)/((q[1]-p[1])/YR) for p,x in v.items() for q,y in v.items() if p[0]==q[0] and q[1]-p[1]>=2*YR-26 and same(p[1],q[1])] for c,v in T.items()}; out={}
    for c in sorted(set(A)&set(B)):
        a_,b_=A[c],B[c]; near_=[float(np.median(rate[n])) for n in (c-1,c+1) if rate.get(n)]; rr=float(np.median(rate[c])) if rate.get(c) else (float(np.median(near_)) if near_ else np.nan); v=float(np.median(list(a_.values()))-np.median(list(b_.values()))); g_=float(np.mean([k_[1] for k_ in a_])-np.mean([k_[1] for k_ in b_]))/YR; tr_=[np.mean([x for q,x in a_.items() if q[0]==k_])-np.mean([x for q,x in b_.items() if q[0]==k_]) for k_ in {q[0] for q in a_}&{q[0] for q in b_}]; out[c]=(v,v-rr*g_,len(a_),len(b_),rr,len(tr_),float(np.median(tr_)) if tr_ else np.nan)
    return out
ST=2; inG=own_[ri,ci]&(off<=3000); stretch=np.where(inG,(km//ST).astype(int),-1); grid=((X-bb[0])//2000).astype(int)*1000+((Y-bb[1])//2000).astype(int); free=np.where(~ice[ri,ci]&(slope[ri,ci]<.27)&(Z[ri,ci]>8),grid,-1)
half=lambda y:(f'{y}-01-01',f'{y}-06-30'); summer=lambda y:(f'{y}-07-01',f'{y}-09-30'); trend=[summer(y) for y in range(2019,2024)]+[half(y) for y in (2022,2023,2024)]; BEF=[half(y) for y in (2022,2023,2024)]+[summer(y) for y in (2021,2022,2023)]
fr=np.array([v[0] for v in test(free,BEF,[half(2026)],None).values() if min(v[2],v[3])>=2]); sp=float(1.48*np.median(abs(fr-np.median(fr)))); T=test(stretch,BEF,[half(2026)],trend); print('RULE 2, support  along the RGI flowline, January to June 2026 against 2021 to June 2024; ice-free ground %.2f +- %.2f m (%d cells)'%(np.median(fr),sp,len(fr)))
for c,v in T.items():
    if c*ST>=28: print('  km %2d-%2d  %+6.1f m (trend removed %+6.1f); %d passes after, %d before; same tracks only: %d tracks, %+.1f m'%(c*ST,(c+1)*ST,v[0],v[1],v[2],v[3],v[5],v[6]))
st_=[v[0] for c,v in T.items() if (c+1)*ST<=30 and min(v[2],v[3])>=3]; T0=test(stretch,[summer(2019),summer(2020)],[half(2023)],trend); print('  still ice upstream of km 30: %.1f to %.1f m; false onset (January to June 2023 against 2019-2020): largest changes %.1f and %+.1f m'%(min(st_),max(st_),min(v[0] for v in T0.values() if min(v[2],v[3])>=3),max(v[0] for v in T0.values() if min(v[2],v[3])>=3)))
# ---------- rule 2, deciding: front advance with thickening behind it, at the coast of the main stream
Q=np.load(D+'front_images.npz'); qb=Q['bb']; qr=float(Q['res']); ids=[str(v) for v in Q['ids']]; dayof=lambda i:ids[i].split('_')[2]; water=[(Q[f'nir{j}']/1e4<.12)&(Q[f'swir16{j}']/1e4<.05)&(Q[f'green{j}']/1e4<.22)&(Q[f'green{j}']>0) for j in range(len(ids))]; j21=next(j for j in range(len(ids)) if dayof(j)[:4]=='2021')
def big(m): l,k=label(m); return l==1+np.argmax(np.bincount(l.ravel())[1:])
sea=big(water[j21]); body=big(~sea); sea=~body; SD=np.where(sea,distance_transform_edt(sea),-distance_transform_edt(body))*qr; toU=Transformer.from_crs(4326,32646,always_xy=True); EE,NN=toU.transform(lo,la); a_,b_=(qb[3]-NN)/qr-.5,(EE-qb[0])/qr-.5; inb=(a_>0)&(b_>0)&(a_<SD.shape[0]-1)&(b_<SD.shape[1]-1); sd=np.full(len(lo),nan); sd[inb]=map_coordinates(SD,[a_[inb],b_[inb]],order=1)
S=np.load(D+'mainstream_speeds.npz',allow_pickle=True); LE,LNo=[],[]
for q in range(5):
    e_,n_=S[f'E{q}'],S[f'N{q}']; u=np.array([e_[-1]-e_[-9],n_[-1]-n_[-9]]); u/=np.hypot(*u); k=np.arange(0,1501,100.); LE.append(np.r_[e_,e_[-1]+k*u[0]]); LNo.append(np.r_[n_,n_[-1]+k*u[1]])
strip=cKDTree(np.c_[np.concatenate(LE),np.concatenate(LNo)]).query(np.c_[EE,NN])[0]<=1000; beam=P['beam'].astype(int); near=strip&np.isfinite(sd)&(abs(sd)<=3000)&np.isfinite(dh)&(abs(dh)<=120); bef=near&(day<=num('2024-06-30')); aft=near&(day>=num('2026-01-01'))&(day<=num('2026-06-30'))
SL=float(np.median(h[bef&(sd>500)&(sd<1500)])); 
def edge(k):
    st=[(c,float(np.median(h[k&(sd>=c)&(sd<c+100)]))) for c in range(-3000,3000,100) if (k&(sd>=c)&(sd<c+100)).sum()>=3]; ic=[c for c,v in st if v>=SL+15]
    return max(ic)+100 if ic and any(c>max(ic) and v<SL+5 for c,v in st) else None
print('RULE 2, deciding  coast of the main stream (strip of 1 km around its five lines): outermost ice, 15 m or more above the sea with water beyond it, on the same track and beam; km from the ice edge of 6 September 2021, + = further out. Sea level %.1f m above the ellipsoid'%SL); mv=[]
for a,b in sorted({(int(a),int(b)) for a,b in zip(trk[aft],beam[aft])}):
    m=(trk==a)&(beam==b); eb=[(int(u),edge(bef&m&(day==u))) for u in np.unique(day[bef&m])]; ea=[(int(u),edge(aft&m&(day==u))) for u in np.unique(day[aft&m])]; eb=[v for _,v in eb if v is not None]; ea=[(u,v) for u,v in ea if v is not None]
    if eb and ea: d_=np.median([v for _,v in ea])-np.median(eb); mv.append((a,b,d_)); print('  track %4d beam %d: before %+.2f km (%d passes, %+.1f to %+.1f), 2026 %s -> %+.2f km'%(a,b,np.median(eb)/1000,len(eb),min(eb)/1000,max(eb)/1000,', '.join('%s %+.1f'%(date(u),v/1000) for u,v in ea),d_/1000))
def passes(m,val):
    o={}
    for a in np.unique(trk[m]):
        for u in np.unique(day[m&(trk==a)]):
            v=val[m&(trk==a)&(day==u)]
            if len(v)>=8 and np.subtract(*np.percentile(v,[90,10]))<=60: o[int(a),int(u)]=float(np.median(v))
    return o
th=[]
for a,b in ((-3000,-2000),(-2000,-1000),(-1000,-500),(-500,0),(0,500),(500,1000),(1000,1500)):
    m=(sd>=a)&(sd<b); p,q=passes(bef&m,h),passes(aft&m,h); pc,qc=passes(bef&m,dh),passes(aft&m,dh); ch=np.median(list(qc.values()))-np.median(list(pc.values())) if pc and qc else nan; print('  %s %.1f-%.1f km: height before %6.1f m (%d passes), January to June 2026 %6.1f m (%d passes), change against the fixed surface %+.1f m'%('behind the old edge ' if a<0 else 'outside the old edge',min(abs(a),abs(b))/1000,max(abs(a),abs(b))/1000,np.median(list(p.values())) if p else nan,len(p),np.median(list(q.values())) if q else nan,len(q),ch)); (a in (-1000,-500)) and th.append(ch>=5 and min(len(p),len(q))>=3)
tr_=sorted({a for a,_,d_ in mv if d_>=200}); ok2=len(tr_)>=3 and np.median([d_ for *_,d_ in mv])>=200 and min(d_ for *_,d_ in mv)>-200 and all(th); print('  edge moved out by 0.2 km or more on tracks %s; median of %d beams %+.2f km, smallest %+.2f, largest %+.2f -> %s'%(tr_,len(mv),np.median([d_ for *_,d_ in mv])/1000,min(d_ for *_,d_ in mv)/1000,max(d_ for *_,d_ in mv)/1000,'MET' if ok2 else 'NOT MET'))
# ---------- rule 3: where the speed-up starts, along five lines of the main stream (streamlines of the velocity field of June to September 2026)
mt,mdt,t1,t2=S['t'],S['dt'],S['t1'],S['t2']; dts=[day0+dt.timedelta(int(q)) for q in mt]; my=np.array([q.year for q in dts]); md=np.array([q.month*100+q.day for q in dts]); y1=np.array([(day0+dt.timedelta(int(q))).year for q in t1]); mk=np.round(t1).astype('i8')*100000+np.round(t2).astype('i8'); spring=(md>=315)&(md<=531)&(mdt>=5)&(mdt<=100); one=(mdt>=330)&(mdt<=400); out0=next(q for q in F if q['properties']['rgi_id']==G and q['properties']['kind']=='outline')['geometry']['coordinates'][0]; ox,oy=toU.transform(*np.array(out0).T)
def inside(px,py):
    """even-odd rule: number of outline edges crossed to the right of the point"""
    r=[]
    for a,b in zip(px,py): c=(oy[:-1]>b)!=(oy[1:]>b); r.append(np.count_nonzero(a<(ox[1:]-ox[:-1])[c]*(b-oy[:-1][c])/(oy[1:]-oy[:-1])[c]+ox[:-1][c])%2==1)
    return np.array(r)
print('RULE 3  five lines of the main stream; spring (15 March to 31 May) median of the component along the line, m/yr; start = first spring from 2020 on with 2 times the 2016-2019 median and 20 m/yr above it, not undercut later'); good=strict=0; FRO=[]; LN=[]
for q in range(5):
    d,X_,Y_,Ee,Nn=[S[f'{c}{q}'] for c in 'dxyEN']; gx_,gy_=np.gradient(X_),np.gradient(Y_); hh=np.hypot(gx_,gy_); A=clean(S[f'vx{q}'])*(gx_/hh).astype('f4')+clean(S[f'vy{q}'])*(gy_/hh).astype('f4'); u=np.array([Ee[-1]-Ee[-9],Nn[-1]-Nn[-9]]); u/=np.hypot(*u); al=np.arange(0,d[-1]+1500,40.); px=np.where(al<=d[-1],np.interp(al,d,Ee),Ee[-1]+(al-d[-1])*u[0]); py=np.where(al<=d[-1],np.interp(al,d,Nn),Nn[-1]+(al-d[-1])*u[1]); fro={}
    for j,i_ in enumerate(ids): v=map_coordinates(water[j].astype('f4'),[(qb[3]-py)/qr-.5,(px-qb[0])/qr-.5],order=0,cval=1); k_=[m for m in range(len(al)-10) if al[m]>4000 and v[m]==1 and v[m:m+10].mean()>=.8]; fro[dayof(j)]=al[k_[0]] if k_ else nan
    r06=al[np.flatnonzero(inside(px,py))[-1]]; f21=fro[dayof(j21)]; up=(f21-d)/1000; FRO.append([r06-f21]+[fro[k]-f21 for k in sorted(fro)]); LN.append((Ee,Nn,up))
    def med(sel,k):
        i_=np.flatnonzero(sel); B=A[np.ix_(i_,np.flatnonzero(k))]; g_=np.isfinite(B).mean(1)>=.5
        if g_.sum()<1: return nan
        m=np.nanmedian(B[g_],1); kk=mk[i_[g_]]; u_=np.unique(kk); return float(np.median([np.median(m[kk==a]) for a in u_])) if len(u_)>=5 else nan
    print('  LINE %d  km above the coast of 2021 |'%(q+1)+' '.join('%5d'%v for v in range(2017,2027))+' | start | one-year pairs begun in 2018 ... 2023'); st=[]
    for a in range(int(np.floor(up.max())),-1,-1):
        k=(up>=a)&(up<a+1)
        if k.sum()<4: continue
        W_={v:med(spring&(my==v),k) for v in range(2016,2027)}; base=np.nanmedian([W_[v] for v in range(2016,2020)]); go=[v for v in range(2020,2027) if np.isfinite(W_[v])]; s0=next((v for v in go if all(W_[g_]>=2*base and W_[g_]>=base+20 for g_ in go if g_>=v)),None); st.append((a,s0)); print('     %2d-%-2d                      |'%(a,a+1)+' '.join('%5.0f'%W_[v] if np.isfinite(W_[v]) else '    .' for v in range(2017,2027))+' | %s  | '%s0+' '.join('%4.0f'%v if np.isfinite(v) else '   .' for v in [med(one&(y1==v),k) for v in range(2018,2024)]))
    e0=min(v for _,v in st if v); where=[a for a,v in st if v==e0]; co=[v for a,v in st if a<=1]; g_=min(where)>=2 and all(v and v>e0 for v in co); good+=g_; r_=[a for a,v in st if a>=5 and v and v<=min(co)-1]; strict+=len(r_)>=3; print('     first start %d at km %s above the coast; last two km before the coast: %s -> %s; my stricter rule (three km or more at 5 km+ a year ahead): %s'%(e0,'%d-%d'%(min(where),max(where)+1),co,'inland first' if g_ else 'NOT inland first','met' if len(r_)>=3 else 'not met'))
FRO=np.array(FRO); print('  start inland on %d of 5 lines (stricter rule met on %d of 5, four were asked: %s)'%(good,strict,'met' if strict>=4 else 'NOT MET')); print('  front along the five lines against 6 September 2021, m:',{n_:[None if np.isnan(v) else int(round(v,-1)) for v in FRO[:,i_]] for i_,n_ in enumerate(['2006 (RGI outline)']+sorted(dayof(j) for j in range(len(ids))))}); print('  medians:',{n_:int(round(np.nanmedian(FRO[:,i_]),-1)) for i_,n_ in enumerate(['2006']+sorted(dayof(j) for j in range(len(ids))))})
# ---------- support for rule 3: height along lines 3 and 4 (within 1 km) by period, against the summers 2019 and 2020
pe,pn,pu=[np.concatenate([LN[q][j] for q in (2,3)]) for j in range(3)]; dist,ix=cKDTree(np.c_[pe,pn]).query(np.c_[EE,NN]); kk=np.where((dist<=1000)&np.isfinite(dh),np.floor(pu[ix]).astype(int)+5,-1); kk=np.where(kk<0,-1,kk); b0=cells(kk,[summer(2019),summer(2020)]); per=[('summer 2021',summer(2021)),('spring 2022',half(2022)),('summer 2022',summer(2022)),('spring 2023',half(2023)),('summer 2023',summer(2023)),('spring 2024',half(2024)),('spring 2026',half(2026)),('summer 2026',summer(2026))]; H_={n_:cells(kk,[w_]) for n_,w_ in per}
print('  support: height change along lines 3 and 4 against the summers 2019-2020, m (spring = January to June; two passes or more on both sides)'); print('     km above the coast '+' '.join('%11s'%n_ for n_,_ in per))
for c in range(17,2,-1):
    if len(b0.get(c,{}))>=2: print('     %3d to %-3d          '%(c-5,c-4)+' '.join('%+11.1f'%(np.median(list(H_[n_][c].values()))-np.median(list(b0[c].values()))) if len(H_[n_].get(c,{}))>=2 else '          .' for n_,_ in per))
# ---------- rule 4: lists
lv={q['rgi_id']:q['surge_type'] for q in csv.DictReader(open(D+'lovell2026_rgi7.csv'))}; pt=np.array([(float(q['lon']),float(q['lat'])) for q in csv.DictReader(open(D+'lovell2026_points.csv',encoding='utf8'))]); nr=(pt[:,1]>78)&(pt[:,0]>80)&(pt[:,0]<110); ue,un=toU.transform(pt[nr,0],pt[nr,1]); ins=inside(ue,un); dn=[np.hypot(ox-a,oy-b).min()/1000 for a,b in zip(ue,un)]; gu=open(D+'guillet2025_public_events.csv',encoding='utf8').read(); sz=list(csv.DictReader(open(D+'severnaya_zemlya_2023.csv')))
print('RULE 4  Lovell et al. v4: %d RGI 7.0 ids, this one %s; all %d points tested: %d near the archipelago, inside this outline %d, nearest %.1f km from it | Guillet et al. 2025, public list: %s | regional inventory 2023: this basin is its no. %s, class "%s", score %s'%(len(lv),'LISTED' if G in lv else 'not listed',len(pt),nr.sum(),ins.sum(),min(dn),'row found' if G in gu else 'no row',sz[0]['inventory_no'],sz[0]['class'],sz[0]['score']))
# ---------- control test
C_={}
for q in csv.DictReader(open(D+'control_speeds.csv')): k=(q['set'],q['rgi7_id']); C_[k]=max(C_.get(k,0),min(float(q['median_jan_jun_2026']),float(q['median_jul_dec_2026']))/max(float(q['own_median_before_2024']),8))
c_=sorted((v,k[1]) for k,v in C_.items() if k[0]=='control'); u_=sorted((v,k[1]) for k,v in C_.items() if k[0]=='unlisted' and k[1]!=G); print('CONTROL  lower half-year speed of 2026 over the own speed before 2024, best of three points: this glacier %.1f; best of %d random unlisted glaciers %.1f; best of %d other unlisted glaciers %.1f (%s), %.1f (%s), %.1f'%(C_['unlisted',G],len(c_),c_[-1][0],len(u_),u_[-1][0],u_[-1][1],u_[-2][0],u_[-2][1],u_[-3][0]))
