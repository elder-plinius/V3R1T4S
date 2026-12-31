"""ICESat-2 land ice heights (ATL06) from the public OpenAltimetry service. usage: is2.py <name> <minlon,minlat,maxlon,maxlat> <from> <to>   Lists passes, then fetches each once. Resumable."""
import requests,datetime as dt,json,os,sys,time
from concurrent.futures import ThreadPoolExecutor
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; U={'User-Agent':'V3R1T4S research agent'}; OA='https://openaltimetry.earthdatacloud.nasa.gov/data/api/icesat2/'; name,box,a,b=sys.argv[1:5]; bb=[float(v) for v in box.split(',')]; D=R+f'work/is2/{name}/'; os.makedirs(D,exist_ok=True); P=dict(minx=bb[0],miny=bb[1],maxx=bb[2],maxy=bb[3],client='portal',outputFormat='json'); stop=[]
def tr(d):
    for k in range(4):
        try: r=requests.get(OA+'getTracks',params=dict(date=d,**P),headers=U,timeout=40); 
        except Exception: time.sleep(2); continue
        if r.status_code==200: return d,r.json()['output']['track']
        if r.status_code in(401,403,429): stop.append(r.status_code); return d,[]
        time.sleep(2)
    return d,None
f=D+'tracks.json'
if not os.path.exists(f):
    a0,b0=dt.date.fromisoformat(a),dt.date.fromisoformat(b); days=[str(a0+dt.timedelta(i)) for i in range((b0-a0).days+1)]
    with ThreadPoolExecutor(12) as ex: T=list(ex.map(tr,days))
    json.dump(T,open(f,'w')); print('days asked',len(T),'unanswered',sum(t is None for _,t in T),'stopped',stop[:1])
T=json.load(open(f)); J=[(d,t) for d,q in T for t in (q or [])]; print('passes (day, track):',len(J),'first',J[:1],'last',J[-1:],flush=True)
def one(j):
    d,t=j; p=f'{D}{t}_{d}.json'
    if os.path.exists(p) or stop: return
    for k in range(3):
        try: r=requests.get(OA+'atl06',params=dict(date=d,trackId=t,beamNames='gt1l,gt1r,gt2l,gt2r,gt3l,gt3r',**P),headers=U,timeout=120)
        except Exception: time.sleep(5); continue
        if r.status_code==200: open(p+'.tmp','w').write(r.text); os.replace(p+'.tmp',p); return
        if r.status_code in(401,403,429): stop.append(r.status_code); return
        time.sleep(5*(k+1))
    print('no answer',j,flush=True)
t0=time.time()
with ThreadPoolExecutor(4) as ex: list(ex.map(one,sorted(J,reverse=True)))
n=[(j,sum(len(s.get('lat_lon_elev',[])) for s in json.load(open(f'{D}{j[1]}_{j[0]}.json')).get('series',[]))) for j in J if os.path.exists(f'{D}{j[1]}_{j[0]}.json')]; print('files',len(n),'with heights',sum(k>0 for _,k in n),'points',sum(k for _,k in n),round(time.time()-t0),'s stopped',stop[:1]); print([(j[0],j[1],k) for j,k in n if k][-25:])
