"""Checks the object against rules (1) and (2) of the target. Python standard library only."""
import csv,hashlib,os,statistics as st,datetime as dt
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','object'); SHA={
 "front.csv": "b0678edded49bf25a8cfc74dbd5af092e23ebd04bfd2b5337f995a14c3582af1",
 "heights.csv": "9937485df4e63c6f27914a8b9efee03c44cf4453faca5b6bcdb47e39ac30ffbe",
 "icefree.csv": "92a082325230a2a9b67811eec13dfc26012c4840171f35b30d694b7004da8b36",
 "speed_km5.3-7.4.csv": "abb18b79c2bf7aff7cb09fc01a6fd3dc8b415bc5cc7183e8cb3f1ae9ebf90cf9",
 "speed_km6.3-8.3.csv": "0ef579b47769ccbabdae5ebaf777ae2e6b92e696d9f4ff971fd748b603be0987",
 "speed_km8.7-10.7.csv": "dda6c4f191e67c4ffa4eb6a4d9a8bf2b5eb022800cef4d0f593df860853e778a"
}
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
