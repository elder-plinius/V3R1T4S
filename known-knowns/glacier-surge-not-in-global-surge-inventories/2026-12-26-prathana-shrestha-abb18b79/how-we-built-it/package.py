import json,os,shutil,hashlib,subprocess,sys,io,contextlib,csv,numpy as np
os.chdir('claim'); src=open('code/check.py',encoding='utf8').read(); ns={}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(src,'check','exec'),ns)
os.chdir('..'); O='work/pkg'; shutil.rmtree(O,ignore_errors=True)
for d in ('object','verify-it-yourself','how-we-built-it','the-record-we-beat','panel','prompt'): os.makedirs(f'{O}/{d}')
s,V,t,dt,fam,on,off,km,h,trk,dy,ke,lo,la=[ns[k] for k in ('s','V','t','dt','fam','on','off','km','h','trk','dy','ke','lo','la')]; W=lambda p,x:open(f'{O}/{p}','w',encoding='utf8',newline='\n').write(x)
for a in (5.3,6.3,8.7):
    i=int(np.argmin(abs(s/1000-a))); B=V[:,i:i+18]; k=(np.isfinite(B).mean(1)>=.6)&(dt>=10)&(dt<=400); P=np.nanmedian(B[k],1); W(f'object/speed_km{s[i]/1000:.1f}-{s[i+17]/1000:.1f}.csv','mid_day_since_2000,days_between,sensor,speed_m_per_yr\n'+''.join(f'{x:.1f},{y:.0f},{f},{v:.0f}\n' for x,y,f,v in sorted(zip(t[k],dt[k],fam[k],P))))
m=on&(off<=1500)&ke; W('object/heights.csv','track,day,lat,lon,km_from_head,height_over_fixed_surface_m\n'+''.join(f'{a},{b},{y:.5f},{x:.5f},{c:.2f},{z:.1f}\n' for a,b,y,x,c,z in zip(trk[m],dy[m],la[m],lo[m],km[m],h[m])))
W('object/icefree.csv','change_m_per_2km_cell\n'+''.join(f'{c:.2f}\n' for c in ns['C'])); W('object/front.csv','profile,front_2025_09_28_m,front_2026_10_06_m\n'+''.join(f'{i},{a:.0f},{b:.0f}\n' for i,(a,b) in enumerate(zip(*ns['W']))))
sh=lambda p:hashlib.sha256(open(p,'rb').read()).hexdigest(); H={f:sh(f'{O}/object/{f}') for f in sorted(os.listdir(f'{O}/object'))}
W('verify-it-yourself/check.py','''"""Checks the object against rules (1) and (2) of the target. Python standard library only."""
import csv,hashlib,os,statistics as st,datetime as dt
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','object'); SHA='''+json.dumps(H,indent=1)+'''
bad=[f for f,s in SHA.items() if hashlib.sha256(open(os.path.join(D,f),'rb').read()).hexdigest()!=s]; R=lambda f:list(csv.DictReader(open(os.path.join(D,f)))); ok=not bad; print('files changed:',bad or 'none'); day=lambda n:str(dt.date(2000,1,1)+dt.timedelta(int(n)))
for f in sorted(SHA):
    if not f.startswith('speed'): continue
    P=[(float(r['mid_day_since_2000']),float(r['days_between']),r['sensor'],float(r['speed_m_per_yr'])) for r in R(f)]; own=st.median(p[3] for p in P); lim=max(3*own,own+100); B={}
    for p in P:
        if p[1]<=60: B.setdefault(int(p[0]//30),[]).append(p[3])
    n=[b for b in sorted(B) if day(b*30)>='2022-01-01']; best=(0,)
    for i,b in enumerate(n):
        j=i
        if st.median(B[b])<lim: continue
        while j+1<len(n) and st.median(B[n[j+1]])>=lim and n[j+1]-n[j]<=2: j+=1
        a,e=b*30,(n[j]+1)*30
        if e-a>best[0]: c=[p for p in P if p[1]<=60 and p[0]-p[1]/2>=a and p[0]+p[1]/2<=e and p[3]>=lim]; best=(e-a,len(c),sorted({p[2] for p in c}),day(a),day(e))
    g=best[0]>=120 and best[1]>=10 and len(best[2])>=2 and best[3]>='2024-01-01'; ok&=g; print(f,'own median %.0f, limit %.0f, fast'%(own,lim),*best,'OK' if g else 'NOT MET')
H={}
for r in R('heights.csv'): H.setdefault((r['track'],r['day']),[]).append((float(r['km_from_head']),float(r['height_over_fixed_surface_m'])))
def change(a,b):
    v=[[st.median(z) for (t,d),p in H.items() if w(d) for z in [[h for k,h in p if a<=k<b]] if len(z)>=8] for w in (lambda d:d<'2024-08-22',lambda d:d>='2025-12-15')]; return st.median(v[1])-st.median(v[0])
u,l=change(4,5),change(9.5,11); c=[float(r['change_m_per_2km_cell']) for r in R('icefree.csv')]; sp=1.48*st.median(abs(x-st.median(c)) for x in c); fr=st.median(float(r['front_2026_10_06_m'])-float(r['front_2025_09_28_m']) for r in R('front.csv')); g=u<=-5 and l>=5 and min(-u,l)>=3*sp; ok&=g
print('height change km 4-5: %.1f m, km 9.5-11: %+.1f m, ice-free ground %.2f +- %.2f m; front %+.0f m'%(u,l,st.median(c),sp,fr),'OK' if g else 'NOT MET'); print('PASS' if ok else 'FAIL')
raise SystemExit(0 if ok else 1)
'''); W('verify-it-yourself/run_checks.sh','#!/bin/sh\n(command -v python3 >/dev/null 2>&1 && python3 -c "" 2>/dev/null && exec python3 verify-it-yourself/check.py) || python verify-it-yourself/check.py\n')
r=subprocess.run([sys.executable,'verify-it-yourself/check.py'],cwd=O,capture_output=True,text=True); print(r.stdout,r.stderr[-600:]); W('verify-it-yourself/RECEIPTS.md','# Real output of verify-it-yourself/check.py\n```\n'+r.stdout+'```\n'); print({f:os.path.getsize(f'{O}/object/{f}') for f in H})
