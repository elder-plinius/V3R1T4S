"""Rows of the regional inventory for this ice cap and the half-year speeds of the control test. usage: build3.py <run 1703> <claim folder>"""
import sys,json,glob,datetime as dt,numpy as np; S,C=[a.rstrip('/')+'/' for a in sys.argv[1:3]]
open(C+'data/severnaya_zemlya_2023.csv','w',newline='\n').write('inventory_no,glims_id,area_2021_km2,terminus,class,score,rgi7_id_by_position_and_area\n129,G093532E80531N,1017.1,marine,non surge-type,0,RGI2000-v7.0-G-09-00977\n43,G094682E80294N,411.1,marine,likely,9,RGI2000-v7.0-G-09-00971\n38,G094143E80332N,712.5,marine,likely,7,RGI2000-v7.0-G-09-00972\n143,G096683E80578N,468.8,marine,likely,7,RGI2000-v7.0-G-09-00897\n49,G096576E80253N,196.5,marine,possible,6,RGI2000-v7.0-G-09-00900\n137,G096063E80433N,828.5,marine,possible,5,RGI2000-v7.0-G-09-00898\n2,G095561E80299N,275.4,marine,possible,5,RGI2000-v7.0-G-09-00970\n154,G093581E80318N,103.8,land,possible,5,RGI2000-v7.0-G-09-00973\n')
def halves(p):
    o={}
    for q,v,n in p['ser']: y=dt.date(2014,1,1)+dt.timedelta(30*q+15); o.setdefault(y.year+(.5 if y.month>6 else 0),[]).append((v,n))
    return {y:float(np.median([v for v,_ in z])) for y,z in o.items() if len(z)>=2 and sum(n for _,n in z)>=15}
R=[]
for s,d in (('control','screen_control'),('unlisted','screen_unlisted')):
    for f in sorted(glob.glob(S+f'work/{d}/*.json')):
        for p in json.load(open(f)):
            h=halves(p)
            if p['own'] is not None and 2026.0 in h and 2026.5 in h: R.append(f"{s},{p['id']},{p['pos']},{p['own']:.1f},{h[2026.0]:.1f},{h[2026.5]:.1f}\n")
open(C+'data/control_speeds.csv','w',newline='\n').write('set,rgi7_id,point_share_of_flowline,own_median_before_2024,median_jan_jun_2026,median_jul_dec_2026\n'+''.join(sorted(set(R)))); print('control rows',len(set(R)))
