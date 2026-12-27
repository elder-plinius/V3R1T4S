"""Checks the object against rules (1), (2) and (3) of the target. Python standard library only."""
import csv,hashlib,os,statistics as st,datetime as dt
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','object'); SHA={
 "coast_heights_part1.csv": "a6623790a91801eab79c6af99956510c73a243fd284bf1f885d4e591ab93aa77",
 "coast_heights_part2.csv": "73f180a61f7cefe03fd93d5f19b9019a06bcece690df489276cf9a36ea089c0c",
 "coast_heights_part3.csv": "e7b3cc6a6ad2ae267228d25792dba0fa343a4b9892f20bf85eea1b6516fc6986",
 "mainstream_line1_year_pairs.csv": "8aeeacbadae6b9c73fc723ea4ca24c41e60f2d761fd84f65955565e080cf98bf",
 "mainstream_line2_year_pairs.csv": "d42c6d9e9820375823b448b3ca750d8d4acc70945cef6d16c56dbb3aa96f14cd",
 "mainstream_line3_year_pairs.csv": "9c875501eab6ecd14d4e8d9884b1cebeb78ee3b96e1db3fab5c5ee34ec55a7f1",
 "mainstream_line4_year_pairs.csv": "964decbb2c8a4e6ad2fd5077452ba98fa706262c2b021e2aefd4ad33df5bf1d8",
 "mainstream_line5_year_pairs.csv": "2f4044ce9810820fc0a97b9ef9ddaa2737aeca7938ad942856736281e16c434b",
 "speed_km38-40.csv": "665a8a822feca702ece8ddb2896d648ce45c7dd5c588e6a2c39b34a4fec90dd2",
 "speed_km40-42.csv": "91ac58000550ead7abeeae5edbed91f2e673176a1caf14c2fc635b730170c299",
 "speed_km42-44.csv": "b7846d2a968ed60f1d537977bd76463906bae2eda5ea6f0d9c3479da78700ef8",
 "speed_km44-46.csv": "4992bd47830e0bff14f5025bb5901bdacbc6108a9269069bff1514cfebd06032",
 "speed_km46-48.csv": "ce7895529c4aef6eaf7f9c5aa1a7971331d87ce2bb20e2ce739ef4220386fb8f",
 "speed_km48-50.csv": "3237691edb5db0318ecaf3e9bf27eb09a7ac7a0714a09b2f1969e178dc2187fa",
 "speed_km50-52.csv": "ea43c5bdb7aaf29536d5059d3f74243348050321aa1713f8ddea9f4de9637f98",
 "speed_km52-54.csv": "d62de1024dc2ec16eb061ede01654473908b6da6c9315517b29b44a24af94192",
 "speed_km54-56.csv": "4d8d5e3ed5cb65eaea70ed71174f9f255bde0552b315a32f5013b4a242d58ac5",
 "speed_km56-58.csv": "6dc26628b3000a3ab53a1815aa9ef051aa8b9bd00db1961439723e23b52f3481"
}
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
