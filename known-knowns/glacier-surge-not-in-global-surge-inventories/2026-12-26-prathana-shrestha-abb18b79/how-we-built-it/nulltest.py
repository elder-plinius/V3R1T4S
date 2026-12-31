"""Control test of PREREG.md: the screen's measure (highest half-year speed since 2024 over the own speed, at the second-best of three points) for 400 random glaciers the inventory does not list, against the claimed glacier."""
from common7 import *; import datetime as dt,sys
def halves(p):
    o={}
    for q,v,n in p['ser']: y=dt.date(2014,1,1)+dt.timedelta(30*q+15); o.setdefault(y.year+(.5 if y.month>6 else 0),[]).append((v,n))
    return {y:float(np.median([v for v,_ in z])) for y,z in o.items() if len(z)>=2 and sum(n for _,n in z)>=15}
def score(D):
    G={}
    for f in glob.glob(R+D+'*.json'):
        for p in json.load(open(f)): G.setdefault(p['id'],[]).append(p)
    o={}
    for k,g in G.items():
        s=sorted((max(v for y,v in h.items() if y>=2024)/max(p['own'],8) for p in g if p['own'] is not None for h in [halves(p)] if any(y>=2024 for y in h)),reverse=True)
        if s: o[k]=s[1] if len(s)>1 else s[0]
    return len(G),o
n,c=score('work/screen_control/'); m,r=score('work/screen/'); g='RGI2000-v7.0-G-13-53637'; b=max(c,key=c.get); print('controls drawn 400, in cubes',n,'with enough data',len(c),'| best control %.3f'%c[b],b,'| claimed glacier %.3f'%r[g]); print('known surge-type glaciers screened',m,'usable',len(r),'at three times their own speed',sum(v>=3 for v in r.values()))
open(R+'null_test.md','w').write(f"# Null test\nMeasure: highest half-year speed since 2024 over the glacier's own speed, at the second-best of three points (code/nulltest.py). 400 glaciers drawn at random (seed 26, regions 13 and 01, not in the inventory, 4 km or longer), {len(c)} with enough data.\ncontrols: 400\nbest_control: {c[b]:.3f}\nreal: {r[g]:.3f}\nreal_beats_all_controls: {'yes' if r[g]>c[b] else 'no'}\ncommand: python code/nulltest.py\n")
