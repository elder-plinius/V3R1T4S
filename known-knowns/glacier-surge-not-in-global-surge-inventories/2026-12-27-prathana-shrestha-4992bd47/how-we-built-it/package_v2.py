"""Builds object/ and verify-it-yourself/ of the package from the claim folder (version 2). usage: package_v2.py <claim folder> <out folder>"""
import sys,os,io,json,shutil,hashlib,subprocess,contextlib,numpy as np
C,O=[os.path.abspath(a) for a in sys.argv[1:3]]; here=os.getcwd(); os.chdir(C); ns={}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(open('code/check.py',encoding='utf8').read(),'check','exec'),ns)
os.chdir(here); shutil.rmtree(O,ignore_errors=True)
for d in ('object','verify-it-yourself','how-we-built-it','the-record-we-beat','panel','prompt'): os.makedirs(f'{O}/{d}')
g=ns; W=lambda p,x:open(f'{O}/{p}','w',encoding='utf8',newline='\n').write(x); date=g['date']; s,V,t,dd,fam=[g[k] for k in ('s','V','t','dd','fam')]
for a in range(38,58,2):
    i=int(np.argmin(abs(s-a))); B=V[:,i:i+18]; k=(np.isfinite(B).mean(1)>=.6)&(dd>=10)&(dd<=400); P=np.nanmedian(B[k],1); W(f'object/speed_km{a}-{a+2}.csv','mid_day_since_2000,days_between,sensor,speed_m_per_yr\n'+''.join(f'{x:.1f},{y:.0f},{f},{v:.0f}\n' for x,y,f,v in sorted(set(zip(t[k].round(1),dd[k].round(),fam[k],P.round())))))
S,LN,clean=g['S'],g['LN'],g['clean']; mk=g['mk']; one=g['one']; from scipy.ndimage import map_coordinates
sea=lambda e,n:-map_coordinates(g['SD'],[(g['qb'][3]-n)/g['qr']-.5,(e-g['qb'][0])/g['qr']-.5],order=1)/1000
for q in range(5):      # pairs about one year apart: small errors, no season
    X,Y=S[f'x{q}'],S[f'y{q}']; gx,gy=np.gradient(X),np.gradient(Y); hh=np.hypot(gx,gy); A=clean(S[f'vx{q}'])*(gx/hh).astype('f4')+clean(S[f'vy{q}'])*(gy/hh).astype('f4'); up=LN[q][2]; ds=sea(LN[q][0],LN[q][1]); R=[]
    for a in range(int(np.floor(up.max())),-1,-1):
        k=(up>=a)&(up<a+1)
        if k.sum()<4: continue
        i_=np.flatnonzero(one); B=A[np.ix_(i_,np.flatnonzero(k))]; ok=np.isfinite(B).mean(1)>=.5; m=np.nanmedian(B[ok],1); kk=mk[i_[ok]]
        for u in np.unique(kk): R.append(f'{a},{np.median(ds[k]):.1f},{date(u//100000)},{date(u%100000)},{np.median(m[kk==u]):.1f}\n')
    W(f'object/mainstream_line{q+1}_year_pairs.csv','km_along_line_above_coast_of_2021,shortest_km_to_the_sea_of_2021,first_image,second_image,speed_m_per_yr\n'+''.join(R))
m=(g['bef']|g['aft'])&(abs(g['sd'])<=3000); o=np.lexsort((g['sd'][m],g['beam'][m],g['trk'][m],g['day'][m])); c=[g[k][m][o] for k in ('trk','beam','day','sd','h','dh')]; rows=[f'{a},{b},{date(u)},{x:.0f},{z:.1f},{d:.1f}\n' for a,b,u,x,z,d in zip(*c)]; H='track,beam,day,distance_from_ice_edge_of_2021_m,height_above_ellipsoid_m,height_over_fixed_surface_m\n'; n=22000
for j in range(0,len(rows),n): W(f'object/coast_heights_part{j//n+1}.csv',H+''.join(rows[j:j+n]))
F={f:hashlib.sha256(open(f'{O}/object/{f}','rb').read()).hexdigest() for f in sorted(os.listdir(f'{O}/object'))}
W('verify-it-yourself/check.py','''"""Checks the object against rules (1), (2) and (3) of the target. Python standard library only."""
import csv,hashlib,os,statistics as st,datetime as dt
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','object'); SHA='''+json.dumps(F,indent=1)+'''
bad=[f for f,s in SHA.items() if not os.path.exists(os.path.join(D,f)) or hashlib.sha256(open(os.path.join(D,f),'rb').read()).hexdigest()!=s]; ok=not bad; print('files changed:',bad or 'none'); R=lambda f:list(csv.DictReader(open(os.path.join(D,f)))); day=lambda n:str(dt.date(2000,1,1)+dt.timedelta(int(n)))
for f in sorted(SHA):
    if not f.startswith('speed'): continue
    P=[(float(r['mid_day_since_2000']),float(r['days_between']),r['sensor'],float(r['speed_m_per_yr'])) for r in R(f)]; own=st.median(p[3] for p in P); lim=3*own; B={}
    for p in P:
        if p[1]<=60: B.setdefault(int(p[0]//30),[]).append(p)
    n=[b for b in sorted(B) if day(b*30)>='2022-01-01']; hi=lambda b:st.median(p[3] for p in B[b])>=lim; best=(0,)
    for i,b in enumerate(n):
        j=i
        if not hi(b): continue
        while j+1<len(n) and hi(n[j+1]) and n[j+1]-n[j]<=2: j+=1
        c=[p for q in n[i:j+1] for p in B[q] if p[3]>=lim]; a,e=min(p[0] for p in c),max(p[0] for p in c)
        if e-a>best[0] and day(a)>='2025': best=(e-a,len({p[:2] for p in c}),sorted({p[2] for p in c}),day(a),day(e),st.median(p[3] for p in c))
    g=best[0]>=160 and best[1]>=10 and len(best[2])>=2; ok&=g; print('RULE 1',f,'own median %.0f, 3 times that %.0f m/yr; longest run %.0f days, %d date pairs, %s, %s to %s, median %.0f m/yr'%(own,lim,*best),'OK' if g else 'NOT MET')
H={}
for f in sorted(SHA):
    if f.startswith('coast'):
        for r in R(f): H.setdefault((int(r['track']),int(r['beam']),r['day']),[]).append((float(r['distance_from_ice_edge_of_2021_m']),float(r['height_above_ellipsoid_m']),float(r['height_over_fixed_surface_m'])))
sea=st.median(z for (a,b,u),v in H.items() if u<'2025' for x,z,d in v if 500<x<1500)
def edge(v):
    s={}
    for x,z,d in v: s.setdefault(int(x//100),[]).append(z)
    s={c:st.median(z) for c,z in s.items() if len(z)>=3}; ice=[c for c,z in s.items() if z>=sea+15]
    return max(ice)*100+100 if ice and any(c>max(ice) and z<sea+5 for c,z in s.items()) else None
E={}
for (a,b,u),v in H.items():
    e=edge(v)
    if e is not None: E.setdefault((a,b),{}).setdefault('after' if u>='2026' else 'before',[]).append(e)
M={k:st.median(v['after'])-st.median(v['before']) for k,v in E.items() if len(v)==2}; print('RULE 2 sea level %.1f m; ice edge moved out, m, by (track, beam):'%sea,{k:round(v) for k,v in sorted(M.items())})
def level(lo,hi,late):
    o={}
    for (a,b,u),v in H.items():
        if (u>='2026')==late: o.setdefault((a,u),[]).extend(d for x,z,d in v if lo<=x<hi)
    def q(v,p): i=p*(len(v)-1); k=int(i); return v[k]+(v[min(k+1,len(v)-1)]-v[k])*(i-k)
    o=[sorted(v) for v in o.values() if len(v)>=8]; o=[v for v in o if q(v,.9)-q(v,.1)<=60]; return st.median(st.median(v) for v in o),len(o)
th=[]
for lo,hi in ((-1000,-500),(-500,0)): (a,n1),(b,n0)=level(lo,hi,True),level(lo,hi,False); th.append(a-b>=5 and min(n1,n0)>=3); print('RULE 2 ice %d to %d m behind the old edge: %+.1f m (%d passes after, %d before)'%(-hi,-lo,a-b,n1,n0))
g=len({k[0] for k,v in M.items() if v>=200})>=3 and st.median(M.values())>=200 and min(M.values())>-200 and all(th); ok&=g; print('RULE 2 median of %d beams %+.0f m, smallest %+.0f, largest %+.0f'%(len(M),st.median(M.values()),min(M.values()),max(M.values())),'OK' if g else 'NOT MET')
B0={}
for (a,b,u),v in H.items():
    e=edge(v) if u<'2025' else None
    if e is not None: B0.setdefault((a,b),{}).setdefault('early' if u<'2022' else 'late',[]).append(e)
back={k:st.median(v['late'])-st.median(v['early']) for k,v in B0.items() if len(v)==2 and k in M}; g=min(back.values())>=-200; ok&=g; print('RULE 3 no retreat before: edge 2022 to June 2024 against 2019 to 2021, m, by (track, beam):',{k:round(x) for k,x in sorted(back.items())},'OK' if g else 'NOT MET')
RI=[]
for q in range(1,6):
    Y={}
    for r in R('mainstream_line%d_year_pairs.csv'%q): Y.setdefault(float(r['shortest_km_to_the_sea_of_2021']),{}).setdefault(int(r['first_image'][:4]),[]).append(float(r['speed_m_per_yr']))
    RI+=[(k,q,st.median(v[2021])-st.median(v[2019])) for k,v in Y.items() if all(len(v.get(y,[]))>=5 for y in (2019,2021))]
print('RULE 3 rise of the yearly speed (image pairs one year apart, begun in 2021 minus begun in 2019), m/yr, by shortest distance to the sea of 2021:'); T={}
for a,b in ((0,1),(1,2),(2,3),(3,4),(4,6),(6,20)):
    v=[(q,x) for k,q,x in RI if a<=k<b]
    if v: T[a]=(st.median(x for _,x in v),max(x for _,x in v)); print('   %d-%d km: median %+.0f, largest %+.0f (%d kilometres on lines %s)'%(a,b,T[a][0],T[a][1],len(v),sorted({q for q,_ in v})))
inl=max(T[a][0] for a in T if a>=2); co=T[0][0]; g=inl>=2*max(co,1) and max(T,key=lambda a:T[a][0])>=2; ok&=g; print('RULE 3 the rise was larger inland (%+.0f) than in the last km before the sea (%+.0f)'%(inl,co),'OK' if g else 'NOT MET'); print('PASS' if ok else 'FAIL'); raise SystemExit(0 if ok else 1)
'''); W('verify-it-yourself/run_checks.sh','#!/bin/sh\n(command -v python3 >/dev/null 2>&1 && python3 -c "" 2>/dev/null && exec python3 verify-it-yourself/check.py) || python verify-it-yourself/check.py\n')
r=subprocess.run([sys.executable,'verify-it-yourself/check.py'],cwd=O,capture_output=True,text=True); print(r.stdout,r.stderr[-900:]); W('verify-it-yourself/RECEIPTS.md','# Real output of verify-it-yourself/check.py\n```\n'+r.stdout+'```\n'); print({f:os.path.getsize(f'{O}/object/{f}')//1000 for f in F},'kB, sum',sum(os.path.getsize(f'{O}/object/{f}') for f in F)//1000)
