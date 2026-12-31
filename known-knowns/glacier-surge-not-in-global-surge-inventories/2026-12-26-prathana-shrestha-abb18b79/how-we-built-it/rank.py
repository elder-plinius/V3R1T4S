"""Ranks screened glaciers by a robust measure (helps to choose, proves nothing): highest half-year median since 2024 over the own speed, at the second-best of the three points; and how quiet 2021-2023 were.
usage: rank.py <regions|all> [control] [top]"""
import sys; from common7 import *; import datetime as dt
C='control' in sys.argv; D=R+os.environ.get('OUTDIR','work/screen_control/' if C else 'work/screen/'); want=None if sys.argv[1]=='all' else sys.argv[1].split(','); top=int(sys.argv[-1]) if sys.argv[-1].isdigit() else 40; lv=lovell(); G={}; A={}
for f in glob.glob(D+'*.json'):
    for p in json.load(open(f)):
        if want is None or p['id'][15:17] in want: G.setdefault(p['id'],{})[p['pos']]=p
for r in {k[15:17] for k in G}:
    q,h=reader('G',r,False); i=h.index('rgi_id'); ix={k:h.index(k) for k in ('glac_name','area_km2','term_type','cenlon','cenlat')}
    for a in q.iterRecords():
        if a[i] in G: A[a[i]]={k:a[v] for k,v in ix.items()}
def halves(p):
    """median of 30-day medians per half year (weighted by nothing), needs 2 bins and 15 pairs"""
    o={}
    for q,v,n in p['ser']: y=dt.date(2014,1,1)+dt.timedelta(30*q+15); o.setdefault(y.year+(.5 if y.month>6 else 0),[]).append((v,n))
    return {y:float(np.median([v for v,_ in z])) for y,z in o.items() if len(z)>=2 and sum(n for _,n in z)>=15}
L=[]
for k,g in G.items():
    S=[]
    for p in g.values():
        if p['own'] is None: continue
        h=halves(p); new={y:v for y,v in h.items() if y>=2024}; old=[v for y,v in h.items() if 2021<=y<2024]
        if not new: continue
        y=max(new,key=new.get); S.append((new[y]/max(p['own'],8),new[y]-p['own'],max(old)/max(p['own'],8) if old else np.nan,p['pos'],p['own'],y,h))
    if S: S.sort(key=lambda t:-t[0]); s=S[1] if len(S)>1 else S[0]; L.append((s[0],k,S[0],s,g[S[0][3]]['L']))
L.sort(key=lambda t:-t[0]); print(len(G),'glaciers,',len(L),'usable; second-best point at least twice its own speed:',sum(x[0]>=2 for x in L),', three times:',sum(x[0]>=3 for x in L))
for r2,k,a,b,ln in L[:top]:
    m=A.get(k,{}); h=a[6]; print(f"{k[15:]} c{lv.get(k,0)} {str(m.get('glac_name') or '-')[:20]:20s} {m.get('area_km2',0):5.0f}km2 {ln/1000:3.0f}km {'W' if str(m.get('term_type')) in '12' else 'L'} x{a[0]:4.1f}/x{r2:4.1f} own {a[4]:3.0f} old x{a[2]:3.1f} p{a[3]} | "+' '.join(f"{('%g'%q)[2:4]}{'b' if q%1 else 'a'}:{h[q]:.0f}" for q in sorted(h) if q>=2021))
