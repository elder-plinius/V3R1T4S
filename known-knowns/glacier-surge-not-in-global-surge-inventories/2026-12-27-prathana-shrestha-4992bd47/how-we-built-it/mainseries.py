"""Speeds along the five main-stream lines: spring medians per kilometre above the front of 2021. usage: mainseries.py <pairs stem> <utm epsg> <seafront npz names, comma> <image of the 2021 front, part of its id>   needs work/mainstream_<stem>.npz"""
import sys; from pairs7 import *; from scipy.ndimage import map_coordinates; import datetime as D
st,eu=sys.argv[1],int(sys.argv[2]); M=np.load(f'{R}work/mainstream_{st}.npz'); e=int(M['epsg']); I=Transformer.from_crs(e,eu,always_xy=True); lo=Transformer.from_crs(e,4326,always_xy=True); f=f'{R}work/mainseries_{st}.npz'; n=5; L=[M[f'line{i}'] for i in range(n)]
# distance along each line in true metres (UTM), points every 120 m
P=[]; 
for l in L: U=np.array(I.transform(*l.T)).T; s=np.r_[0,np.cumsum(np.hypot(*np.diff(U,axis=0).T))]; d=np.arange(0,s[-1],120.); P.append(dict(d=d,x=np.interp(d,s,l[:,0]),y=np.interp(d,s,l[:,1]),E=np.interp(d,s,U[:,0]),N=np.interp(d,s,U[:,1])))
if not os.path.exists(f):
    Z=again(lambda:zarr.open_group(str(M['url']),mode='r')); X,Y=Z['x'][:],Z['y'][:]; ny,nx=Z['vx'].shape[1:]; ij=[(abs(Y[:,None]-p['y']).argmin(0),abs(X[:,None]-p['x']).argmin(0)) for p in P]; blk=sorted({(a//8*8,b//8*8) for i,j in ij for a,b in zip(i,j)}); get=lambda a:again(lambda:Z[a[0]][:,a[1]:min(a[1]+8,ny),a[2]:min(a[2]+8,nx)]); J=[(v,)+b for v in ('vx','vy') for b in blk]
    with ThreadPoolExecutor(10) as ex: B=dict(zip(J,ex.map(get,J)))
    O={}; g=lambda k:again(lambda:Z[k][:])
    for q,(i,j) in enumerate(ij):
        for v in ('vx','vy'): O[f'{v}{q}']=np.stack([B[v,a//8*8,b//8*8][:,a%8,b%8] for a,b in zip(i,j)],1)
    np.savez_compressed(f,**O,t=((g('date_center').astype('datetime64[ns]')-E0)/DAY).astype('f8'),dt=g('date_dt').astype('f8'),t1=((g('acquisition_date_img1').astype('datetime64[ns]')-E0)/DAY).astype('f8'),t2=((g('acquisition_date_img2').astype('datetime64[ns]')-E0)/DAY).astype('f8'),sat=np.array([str(s)[:2] for s in g('satellite_img1')])); print('blocks read',len(blk))
S=np.load(f,allow_pickle=True); t,dt,t1,t2=S['t'],S['dt'],S['t1'],S['t2']; day=np.array([D.date(2000,1,1)+D.timedelta(int(q)) for q in t]); yr=np.array([q.year for q in day]); md=np.array([q.month*100+q.day for q in day]); y1=np.array([(D.date(2000,1,1)+D.timedelta(int(q))).year for q in t1])
# front of every image along every line
FR={}
for nm in sys.argv[3].split(','):
    Q=np.load(f'{R}work/seafront_{nm}.npz'); b=Q['bb']; res=float(Q['res'])
    for k,i in enumerate(Q['ids']):
        W=((Q[f'nir{k}']<.12)&(Q[f'swir16{k}']<.05)&(Q[f'green{k}']<.22)&(Q[f'green{k}']>0)).astype('f4'); inl=W[int((b[3]-8932000)/res):int((b[3]-8924000)/res),int((497000-b[0])/res):int((505000-b[0])/res)].mean()
        if inl>.05: print(str(i),'fails its check, inland counted as water %.2f'%inl); continue
        r=[]
        for p in P:
            u=np.array([p['E'][-1]-p['E'][-9],p['N'][-1]-p['N'][-9]]); u/=np.hypot(*u); a=np.arange(0,p['d'][-1]+1500,40.); Ee=np.where(a<=p['d'][-1],np.interp(a,p['d'],p['E']),p['E'][-1]+(a-p['d'][-1])*u[0]); Nn=np.where(a<=p['d'][-1],np.interp(a,p['d'],p['N']),p['N'][-1]+(a-p['d'][-1])*u[1]); w=map_coordinates(W,[(b[3]-Nn)/res-.5,(Ee-b[0])/res-.5],order=0,cval=1); k_=[m for m in range(len(a)-10) if a[m]>4000 and w[m]==1 and w[m:m+10].mean()>=.8]; r.append(a[k_[0]] if k_ else np.nan)
        FR[str(i)]=np.array(r)
print('front along the lines, km from their upper end:'); [print('  ',k,np.round(v/1000,2)) for k,v in sorted(FR.items(),key=lambda z:z[0][8:18])]
ref=next(v for k,v in FR.items() if sys.argv[4] in k); spring=(md>=315)&(md<=531)&(dt>=5)&(dt<=100); year=(dt>=330)&(dt<=400); key=np.round(t1).astype('i8')*100000+np.round(t2).astype('i8'); res_=[]
for q,p in enumerate(P):
    vx,vy=[S[f'{v}{q}'].astype('f4') for v in ('vx','vy')]; vx[vx<-30000]=np.nan; vy[vy<-30000]=np.nan; tx,ty=np.gradient(p['x']),np.gradient(p['y']); h=np.hypot(tx,ty); A=vx*(tx/h).astype('f4')+vy*(ty/h).astype('f4'); up=(ref[q]-p['d'])/1000; print('LINE %d, front of 2021 at %.2f km; spring component along the stream, m/yr (pairs)'%(q+1,ref[q]/1000)); print('  km above front   '+' '.join('%5d'%y for y in range(2016,2027))+' | start, bare 3x | one-year pairs from '+' '.join(str(y) for y in range(2017,2024))); start=[]
    def med(sel,k):
        s=np.flatnonzero(sel); B=A[np.ix_(s,np.flatnonzero(k))]; ok=np.isfinite(B).mean(1)>=.5
        if ok.sum()<1: return np.nan,0
        m=np.nanmedian(B[ok],1); kk=key[s[ok]]; u=np.unique(kk); m=np.array([np.median(m[kk==a]) for a in u]); return (float(np.median(m)),len(u)) if len(u)>=5 else (np.nan,len(u))
    for a in range(int(np.floor(up.max())),-1,-1):
        k=(up>=a)&(up<a+1)
        if k.sum()<4: continue
        V={y:med(spring&(yr==y),k)[0] for y in range(2016,2027)}; base=np.nanmedian([V[y] for y in range(2016,2020)]); go=[y for y in range(2020,2027) if np.isfinite(V[y])]; ok=lambda y:V[y]>=2*base and V[y]>=base+20; s0=next((y for y in go if all(ok(z) for z in go if z>=y)),None); s3=next((y for y in go if all(V[z]>=3*max(base,1) for z in go if z>=y)),None); start.append((a,s0,s3,base)); O=[med(year&(y1==y),k)[0] for y in range(2017,2024)]
        print('  %2d-%-2d (base %3.0f)   '%(a,a+1,base)+' '.join('%5.0f'%V[y] if np.isfinite(V[y]) else '    .' for y in range(2016,2027))+' | %s, %s | '%(s0,s3)+' '.join('%4.0f'%v if np.isfinite(v) else '   .' for v in O))
    co=[s for a,s,_,_ in start if a<=1]; inl=[(a,s) for a,s,_,_ in start if a>=5 and s]; first=min(co) if co and all(co) else None; early=[a for a,s in inl if first and s<=first-1]; res_.append(len(early)>=3); print('  -> coast (last two km) starts',co,', inland km with a start at least one year earlier:',sorted(early),'MET' if res_[-1] else 'NOT MET')
print('RULE 3, first half: middle line',res_[2],', others',[r for i,r in enumerate(res_) if i!=2],'->','MET' if res_[2] and sum(r for i,r in enumerate(res_) if i!=2)>=3 else 'NOT MET')
