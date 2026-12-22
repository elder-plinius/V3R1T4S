"""atco_run.py HASH LO HI NPROC END(HH:MM) : narrow the optimum of an order-chain file between LO (proved) and HI (known) with parallel CaDiCaL runs."""
import sys,subprocess,time,os,datetime,glob
h,lo,hi,np,end=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
C='HOME/projects/coding_home/cairn/tools/cadical/build/cadical'; I=glob.glob(f'../2026-12-03-maxsat-charlie/inst/{h}*.xz')[0]
t=datetime.datetime.now(); e=t.replace(hour=int(end[:2]),minute=int(end[3:])); T=lambda:(e-datetime.datetime.now()).total_seconds()
soft=[];hard=[];nv=0
for l in subprocess.Popen(['xzcat',I],stdout=subprocess.PIPE).stdout:
    if l[:1]==b'c': continue
    q=l.split()
    if q[0]==b'h': hard.append(b' '.join(q[1:])); nv=max(nv,max(abs(int(x)) for x in q[1:-1]))
    else: soft.append(int(q[1]))
s=sorted(soft); body=b'\n'.join(hard); nh=len(hard); del hard
run={}; t0=time.time(); log=lambda *a:print(f'{h} {time.time()-t0:7.0f}s',*a,flush=True); cfg=['--sat','','--unsat']
def start(b):
    f=f'work/r_{h}_{b}.cnf'; open(f,'wb').write(b'p cnf %d %d\n'%(nv,nh+1)+body+b'\n%d 0\n'%s[b]); o=open(f'work/r_{h}_{b}.out','w')
    c='--sat' if b>(lo+hi)//2 else '--default'
    run[b]=subprocess.Popen(['nice','-n','5',C,'-q',c,f],stdout=o)
def stop(b): run[b].kill(); run[b].wait(); del run[b]; [os.path.exists(x) and os.remove(x) for x in (f'work/r_{h}_{b}.cnf',f'work/r_{h}_{b}.out')]
def want():
    m=hi-lo # values lo..hi-1 are open questions
    if m<=np: return list(range(lo,hi))
    return [hi-1]+([lo+m//2] if np>1 else [])+([lo] if np>2 else [])
while lo<hi and T()>0:
    for b in want():
        if len(run)<np and b not in run: start(b); log('try cost <=',b)
    time.sleep(2)
    for b in list(run):
        if b not in run or run[b].poll() is None: continue
        rc=run[b].returncode
        if rc==10:
            m=[int(x) for l in open(f'work/r_{h}_{b}.out') if l[0]=='v' for x in l.split()[1:] if x!='0']; tr=set(x for x in m if x>0)
            v=next(i for i,x in enumerate(s) if x in tr); hi=v; open(f'work/{h}_{v}.sol','w').write(' '.join(map(str,m))+'\n'); log('FOUND cost',v,'range',lo,hi)
        elif rc==20: lo=b+1; log('proved cost >=',lo,'range',lo,hi)
        else: log('odd exit',rc,b)
        stop(b)
    for b in list(run):
        if b>=hi or b<lo: stop(b)
for b in list(run): stop(b)
log('END best',hi,'lower bound',lo,'OPTIMAL' if lo>=hi else 'open')
