"""Every 2 km segment that passes rule 1 since 2022, with its own speed, limit, onset. usage: segments.py <pairs stem>"""
import sys; from pairs7 import *
o=dict(np.load(f'{R}work/pairs/{sys.argv[1]}.npz',allow_pickle=True)); A=along(o); d=o['dist']/1000; L=[]
for s in range(0,len(d)-17,4):
    r=rule1(o,A,s)
    if r and r['ok']: b=r['best']; L.append((d[s],d[s+17],r['own'],r['thr'],b['start'],b['end'],b['days'],b['pairs'],b['fams'],b['med']))
print(len(L),'segments pass, from km %.1f to %.1f'%(L[0][0],L[-1][1]) if L else 'none'); print('onsets:',{k:sum(x[4][:7]==k for x in L) for k in sorted({x[4][:7] for x in L})})
for x in L[::4]: print('%.1f-%.1f own %.0f limit %.0f %s..%s %d days, %d pairs %s, median %.0f'%x)
