import os,json,sys,glob
sys.path.insert(0,'/work/research/bt011/repo')
import importlib.util
spec=importlib.util.spec_from_file_location('ver','/work/research/bt011/repo/verify_bt011_standalone.py')
ver=importlib.util.module_from_spec(spec);spec.loader.exec_module(ver)
ROOT='/work/research/bt011/repo'
ls_data=json.load(open(ROOT+'/corpora/ls13_ls15.json'))
cache={}
def classes_for(n,w,name):
 key=(n,w,name)
 if key in cache:return cache[key]
 need=False;ew=w
 if ew>n-ew:ew=n-ew;need=True
 try:
  if ew==0:classes=[[0]]
  elif ew==1:classes=[[1<<i] for i in range(n)]
  elif ew==2:classes=ver.build_1_factorization(n)
  elif name=='LS13':classes=[[(1<<a)|(1<<b)|(1<<c) for a,b,c in sts] for sts in ls_data['LS13']]
  elif name=='LS13m1':classes=[[(1<<a)|(1<<b)|(1<<c) for a,b,c in sts if 12 not in (a,b,c)] for sts in ls_data['LS13']]
  elif name=='LS15':classes=[[(1<<a)|(1<<b)|(1<<c) for a,b,c in sts] for sts in ls_data['LS15']]
  elif name=='LS15m1':classes=[[(1<<a)|(1<<b)|(1<<c) for a,b,c in sts if 14 not in (a,b,c)] for sts in ls_data['LS15']]
  elif name.startswith('PK_'):classes=ver.load_pk_classes(ROOT+f'/results_pk/part{n}.{ew}_{name[3:]}.pk',n,ew)
  elif name.startswith('NEW_'):
   aj=json.load(open(ROOT+'/results_asym/'+name[4:]+'.json'));classes=aj['classes']
  elif name.startswith('UP_'):
   classes=ver.load_pk_classes(f'/work/research/partitions/part{n}.{ew}/'+name[3:]+'.pk',n,ew)
  else:classes=ver.load_pk_classes(ROOT+f'/corpora/brouwer_2010_pk/part{n}.{ew}_{name}.pk',n,ew)
 except FileNotFoundError:raise
 if need:
  full=(1<<n)-1;classes=[[full^m for m in grp] for grp in classes]
 classes=[sorted(x) for x in classes if x];classes.sort(key=lambda g:(-len(g),g[0]))
 cache[key]=classes;return classes
def variants(n,w):
 ew=min(w,n-w);out=[]
 if ew==0:return ['zero']
 if ew==1:return ['one']
 if ew==2:return ['edge']
 if n==13 and ew==3:out+=['LS13']
 if n==12 and ew==3:out+=['LS13m1']
 if n==15 and ew==3:out+=['LS15']
 if n==14 and ew==3:out+=['LS15m1']
 for f in glob.glob(ROOT+f'/corpora/brouwer_2010_pk/part{n}.{ew}_*.pk'):out.append(os.path.basename(f)[len(f'part{n}.{ew}_'):-3])
 for f in glob.glob(f'/work/research/partitions/part{n}.{ew}/*.pk'):out.append('UP_'+os.path.basename(f)[:-3])
 for f in glob.glob(ROOT+f'/results_pk/part{n}.{ew}_*.pk'):out.append('PK_'+os.path.basename(f)[len(f'part{n}.{ew}_'):-3])
 # asym cert names embed n,w in filename asym_n_w...
 for f in glob.glob(ROOT+'/results_asym/asym_*.json'):
  bn=os.path.basename(f)[:-5]
  try:
   aa=bn.split('_');an=int(aa[1]);aw=int(aa[2])
  except:continue
  if an==n and aw==ew:out.append('NEW_'+bn)
 return out
def dot(c1,c2):return sum(len(a)*len(b) for a,b in zip(c1,c2))
def scan_target(n,w):
 best=(-1,None)
 for n1 in range(1,n):
  n2=n-n1
  if n1>16 or n2>16:continue
  for eps in (0,1):
   total=0;details=[];ok=True
   for w1 in range(eps,w+1,2):
    w2=w-w1
    if w1<0 or w2<0 or w1>n1 or w2>n2:continue
    bestterm=(-1,None)
    for v1 in variants(n1,w1):
     for v2 in variants(n2,w2):
      try:c1=classes_for(n1,w1,v1);c2=classes_for(n2,w2,v2)
      except Exception:continue
      val=dot(c1,c2)
      if val>bestterm[0]:bestterm=(val,(v1,v2,len(c1),len(c2),[len(x) for x in c1],[len(x) for x in c2]))
    if bestterm[0]<0:ok=False;break
    total+=bestterm[0];details.append((w1,w2)+bestterm)
   if ok and total>best[0]:best=(total,(n1,n2,eps,details))
 return best
# compare all d4 targets
rows=[]
for line in open('/inputs/targets.tsv'):
 if line.startswith('n'):continue
 p=line.split('\t');n,d,w,table,bar=map(int,p[:5])
 if d!=4:continue
 val,det=scan_target(n,w)
 rows.append((val-bar,n,w,val,bar,det))
 print(f'{n}-{w} best {val} bar {bar} diff {val-bar} split {det[:3] if det else None}',flush=True)
open('/work/shorten/scan_btlib.txt','w').write('\n'.join(f'{r[1]}-{r[2]} {r[3]} bar{r[4]} diff{r[0]} det{r[5]}' for r in rows))
print('positive',sum(1 for r in rows if r[0]>0),'closest')
for r in sorted(rows,reverse=True)[:15]:print(r[:5],r[5][:3])
