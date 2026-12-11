import os,subprocess,time,shutil,sys,json

def count_words(fn):
 c=0
 try:
  for l in open(fn):
   s=l.strip()
   if s and not s.startswith('#'):c+=1
 except:return -1
 return c

def bar_for(n,w):
 for line in open('/inputs/targets.tsv'):
  p=line.split('\t')
  if len(p)>4 and p[0].isdigit() and int(p[0])==n and int(p[2])==w and int(p[1])==4:return int(p[4])
 raise KeyError((n,w))

# label,n,w,seed; target is bar+1.  Only non-scoring cells belong here.
cells=[
 ('21_7',21,7,'/work/cells/cw-21-4-7.txt'),
 ('22_7',22,7,'/work/cells/cw-22-4-7.txt'),
 ('21_9',21,9,'/work/cells/cw-21-4-9.txt'),
 ('19_8',19,8,'/work/seeds/h19_8.txt'),
 ('19_9',19,9,'/work/seeds/h19_9.txt'),
 ('20_8',20,8,'/work/tmpseq/r3s2/group20/m_aug.txt'),
 ('20_9',20,9,'/work/seeds/exactprod/p20_9_exact.txt'),
 ('22_8',22,8,'/work/seeds/exactprod/p22_8_exact.txt'),
 ('22_9',22,9,'/work/seeds/exactprod/p22_9_exact.txt'),
 ('29_6',29,6,'/work/seeds/exactprod/p29_6_exact.txt'),
 ('30_6',30,6,'/work/seeds/exactprod/p30_6_exact.txt'),
 ('26_7',26,7,'/work/seeds/exactprod/p26_7_exact.txt'),
 ('27_7',27,7,'/work/seeds/exactprod/p27_7_exact.txt'),
 ('28_7',28,7,'/work/seeds/exactprod/p28_7_exact.txt'),
 ('29_7',29,7,'/work/seeds/exactprod/p29_7_exact.txt'),
 ('30_7',30,7,'/work/seeds/exactprod/p30_7_exact.txt'),
 ('21_8',21,8,'/work/tmpseq/aug_lowdeg21_8.txt'),
 ('20_10',20,10,'/work/seeds/d4_i20.10.txt'),
 ('23_8',23,8,'/work/seeds/vary23_8.txt'),
 ('21_10',21,10,'/work/seeds/exactprod/p21_10_exact.txt'),
 ('24_7',24,7,'/work/seeds/exactprod/p24_7_exact.txt'),
 ('22_10',22,10,'/work/seeds/exactprod/p22_10_exact.txt'),
 ('22_11',22,11,'/work/seeds/exactprod/p22_11_exact.txt'),
 ('23_10',23,10,'/work/seeds/exactprod/p23_10_exact.txt'),
 ('24_8',24,8,'/work/seeds/d4_i24.8.txt'),
 ('23_7',23,7,'/work/seeds/scanprod/p23_7.txt'),
 ('23_11',23,11,'/work/seeds/scanprod/p23_11.txt'),
 ('24_9',24,9,'/work/seeds/exactprod/p24_9_exact.txt'),
 ('24_10',24,10,'/work/seeds/exactprod/p24_10_exact.txt'),
 ('24_11',24,11,'/work/seeds/exactprod/p24_11_exact.txt'),
 ('25_9',25,9,'/work/seeds/exactprod/p25_9_exact.txt'),
 ('25_10',25,10,'/work/seeds/exactprod/p25_10_exact.txt'),
 ('25_11',25,11,'/work/seeds/exactprod/p25_11_exact.txt'),
 ('25_12',25,12,'/work/seeds/exactprod/p25_12_exact.txt'),
 ('26_8',26,8,'/work/seeds/exactprod/p26_8_exact.txt'),
 ('26_9',26,9,'/work/seeds/exactprod/p26_9_exact.txt'),
 ('26_10',26,10,'/work/seeds/exactprod/p26_10_exact.txt'),
 ('24_12',24,12,'/work/seeds/exactprod/p24_12_exact.txt'),
 ('25_7',25,7,'/work/seeds/exactprod/p25_7_exact.txt'),
 ('25_8',25,8,'/work/seeds/exactprod/p25_8_exact.txt'),
 ('26_6',26,6,'/work/seeds/exactprod/p26_6_exact.txt'),
 ('27_6',27,6,'/work/seeds/h27_6.txt'),
 ('28_6',28,6,'/work/seeds/h28_6.txt'),
 ('29_5',29,5,'/work/seeds/h29_5_4539.txt'),
 ('30_5',30,5,'/work/seeds/short30_5_correct.txt'),
]
# Allow CLI selection: labels or all first N. Default first three high-value round-one cells.
sel=sys.argv[1:] if len(sys.argv)>1 else ['21_7','22_7','21_9']
mp={c[0]:c for c in cells}
def dyn(x):
 if x in mp:return mp[x]
 try:
  ns,ws=x.split('_');n=int(ns);w=int(ws)
  fn=f'/work/seeds/exactprod/p{n}_{w}_exact.txt'
  if os.path.exists(fn):return (x,n,w,fn)
 except Exception:pass
 return None
cells=[z for z in (dyn(x) for x in sel) if z]
try:
 scored=set(json.load(open('/work/RESULT.json'))['cells'])
 cells=[c for c in cells if f'cw-{c[1]}-4-{c[2]}.txt' not in scored]
except Exception:pass
timeout=int(os.environ.get('FS_TIMEOUT','420'))
workers=int(os.environ.get('FS_WORKERS','3'))
binary=os.environ.get('FS_BIN','/work/tools/fixedsize_d4b')
initloss=os.environ.get('FS_INITLOSS','0')
patience=os.environ.get('FS_PATIENCE','100000')
outdir=os.environ.get('FS_OUTDIR','/work/tmpseq/fs');logdir=os.environ.get('FS_LOGDIR','/work/logs/session004new/fs')
os.makedirs(outdir,exist_ok=True);os.makedirs(logdir,exist_ok=True)

def verify_copy(n,w,out):
 vr=subprocess.run(['/work/tools/verify_cw_fast',out,str(n),'4',str(w)],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=180)
 txt=vr.stdout or ''
 open(os.path.join(logdir,f'verify_{n}_{w}.txt'),'w').write(txt)
 if 'valid=True' not in txt:return False,'invalid'
 cnt=count_words(out);bar=bar_for(n,w)
 if cnt<=bar:return False,f'not_above_bar {cnt}<={bar}'
 # known hash exact comparison
 hs=subprocess.run(['sha256sum',out],capture_output=True,text=True).stdout.split()[0]
 gre=subprocess.run(['grep','-F',hs,'/inputs/known_hashes.tsv'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
 if gre.returncode==0:return False,'hash_collision'
 dest=f'/work/cells/cw-{n}-4-{w}.txt'
 if count_words(dest)<cnt:
  shutil.copyfile(out,dest)
 return True,f'copied {cnt}'

running=[];idx=0;results=[]
def start(cell):
 label,n,w,seed=cell;bar=bar_for(n,w);target=bar+1
 out=os.path.join(outdir,f'{label}_target{target}.txt')
 try:os.unlink(out)
 except FileNotFoundError:pass
 lf=open(os.path.join(logdir,f'{label}.log'),'w')
 seedbase=str(1000+int(time.time())%100000+idx*17)
 cmd=[binary,str(n),str(w),seed,out,str(target),str(timeout),'1',seedbase,initloss,patience,'3']
 p=subprocess.Popen(cmd,stdout=lf,stderr=subprocess.STDOUT)
 print('START',label,'target',target,'pid',p.pid,'time',round(time.time()-t0,1),flush=True)
 return [p,cell,out,lf,time.time()]

t0=time.time()
while idx<len(cells) and len(running)<workers:
 running.append(start(cells[idx]));idx+=1
while running:
 time.sleep(1)
 for ent in running[:]:
  p,cell,out,lf,ts=ent
  rc=p.poll()
  if rc is None:continue
  lf.close();running.remove(ent)
  label,n,w,seed=cell
  msg='nohit'
  if os.path.exists(out):
   ok,msg=verify_copy(n,w,out)
   if ok:msg='HIT '+msg
   else:msg='OUTBUT '+msg
  print('END',label,'rc',rc,msg,'elapsed',round(time.time()-ts,1),'total',round(time.time()-t0,1),flush=True)
  results.append((label,rc,msg))
  if idx<len(cells):
   running.append(start(cells[idx]));idx+=1
print('BATCHDONE',results,flush=True)
