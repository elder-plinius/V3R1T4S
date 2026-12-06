import os, subprocess, time, shutil, csv, sys, signal

def words(fn):
    c=0
    try:
        for l in open(fn):
            s=l.strip()
            if s and not s.startswith('#'): c+=1
    except Exception: return -1
    return c

targets={}
with open('/inputs/targets_pct.tsv') as f:
    for line in f:
        if line.startswith('#') or not line.strip(): continue
        p=line.rstrip('\n').split('\t')
        if len(p)>=8 and p[0].isdigit():
            targets[(int(p[0]),int(p[1]),int(p[2]))]=int(p[6])

# Priority: smallest number of random fillers first, then manageable universe/search size.
cells=[
 (20,4,7),(21,4,7),(22,4,7),(24,6,10),
 (22,4,8),(28,4,6),(21,4,9),(23,4,8),(22,4,9),
 (26,4,7),(23,4,9),(25,4,8),(24,4,9),(26,4,8),
 (24,4,10),(25,4,9),(24,4,11),(26,4,9),(25,4,10),
 (27,4,8),(25,4,11),(26,4,10),(25,4,12),
]
# allow command-line reorder/filter
if len(sys.argv)>1:
    want=[]
    for x in sys.argv[1:]:
        n,d,w=map(int,x.split('-'));want.append((n,d,w))
    cells=want

outdir='/work/tmpseq/r4/fsbatch';logdir='/work/logs/r4/fsbatch'
os.makedirs(outdir,exist_ok=True);os.makedirs(logdir,exist_ok=True)
timeout=int(os.environ.get('R4_TIMEOUT','900'))
workers=int(os.environ.get('R4_WORKERS','3'))
patience=os.environ.get('R4_PATIENCE','100000')
uphill=os.environ.get('R4_UPHILL','3')
initloss=os.environ.get('R4_INITLOSS','0')

def verify_copy(n,d,w,out):
    vr=subprocess.run(['/work/tools_r3/verify_cw_fast',out,str(n),str(d),str(w)],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=600)
    txt=(vr.stdout or '').strip()
    open(os.path.join(logdir,f'verify_{n}_{d}_{w}.txt'),'w').write(txt+'\n')
    cnt=words(out); need=targets[(n,d,w)]
    if 'valid=True' not in txt: return False,'invalid'
    if cnt<need: return False,f'below_need {cnt}<{need}'
    dest=f'/work/cells/cw-{n}-{d}-{w}.txt'
    old=words(dest)
    if old<cnt:
        shutil.copyfile(out,dest)
    return True,f'copied {cnt} need {need}'

running=[];idx=0;results=[];t0=time.time()

def start(cell):
    n,d,w=cell;need=targets[cell]
    seed=f'/work/r3cells/cw-{n}-{d}-{w}.txt'
    if not os.path.exists(seed): return None
    out=os.path.join(outdir,f'{n}_{d}_{w}_target{need}.txt')
    try: os.unlink(out)
    except FileNotFoundError: pass
    lf=open(os.path.join(logdir,f'{n}_{d}_{w}.log'),'w')
    if d==4: binary='/work/tools_r3/fixedsize_d4otf'
    elif d==6: binary='/work/tools_r3/fixedsize_d6'
    else: raise ValueError('no binary')
    seedbase=str(730000+idx*911+int(time.time())%1000)
    cmd=[binary,str(n),str(w),seed,out,str(need),str(timeout),'1',seedbase,initloss,patience,uphill]
    p=subprocess.Popen(cmd,stdout=lf,stderr=subprocess.STDOUT)
    print('START',cell,'need',need,'seedwords',words(seed),'extra',need-words(seed),'pid',p.pid,'t',round(time.time()-t0,1),flush=True)
    return [p,cell,out,lf,time.time()]

while idx<len(cells) and len(running)<workers:
    ent=start(cells[idx]);idx+=1
    if ent: running.append(ent)
while running:
    time.sleep(2)
    for ent in running[:]:
        p,cell,out,lf,ts=ent; rc=p.poll()
        if rc is None: continue
        lf.close();running.remove(ent)
        n,d,w=cell;msg='nohit'
        if os.path.exists(out):
            ok,msg=verify_copy(n,d,w,out)
            msg=('HIT ' if ok else 'OUTBUT ')+msg
        print('END',cell,'rc',rc,msg,'elapsed',round(time.time()-ts,1),'total',round(time.time()-t0,1),flush=True)
        results.append((cell,rc,msg))
        while idx<len(cells) and len(running)<workers:
            ent=start(cells[idx]);idx+=1
            if ent: running.append(ent);break
print('BATCHDONE',results,flush=True)
