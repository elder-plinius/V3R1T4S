# SPDX-License-Identifier: AGPL-3.0-or-later
# Generated contribution code; credit KSchonberg.
import argparse,collections,hashlib,itertools,json,random,time
from pathlib import Path
def decode(line):
 vals=[ord(c)-63 for c in line];n=vals[0];assert 0<=n<63 and len(vals)==1+(n*(n-1)//2+5)//6
 bs=[(v>>k)&1 for v in vals[1:] for k in range(5,-1,-1)];edges=[];k=0
 for v in range(1,n):
  for u in range(v):
   if bs[k]:edges.append((u,v))
   k+=1
 assert not any(bs[k:]);return n,edges
def encode(n,edges):
 edges=set(map(tuple,edges));bs=[int((u,v) in edges) for v in range(1,n) for u in range(v)];bs += [0]*((-len(bs))%6)
 return chr(n+63)+''.join(chr(63+sum(bs[i+j]<<(5-j) for j in range(6))) for i in range(0,len(bs),6))
def adjacency(n,edges):
 a=[set() for _ in range(n)]
 for u,v in edges:a[u].add(v);a[v].add(u)
 return a
def connected(a):
 seen={0};todo=[0]
 while todo:
  v=todo.pop()
  for u in a[v]-seen:seen.add(u);todo.append(u)
 return len(seen)==len(a)
def invariant(a,v):
 seen={v};front={v};layers=[]
 while front:
  layers.append(len(front));front=set().union(*(a[x] for x in front))-seen;seen|=front
 return (sum(y in a[x] for x,y in itertools.combinations(a[v],2)),tuple(layers))
def iso(a,b):
 ia=[invariant(a,v) for v in range(len(a))];ib=[invariant(b,v) for v in range(len(b))]
 if collections.Counter(ia)!=collections.Counter(ib):return False
 mapping={};used=set()
 def rec():
  if len(mapping)==len(a):return True
  v=max((x for x in range(len(a)) if x not in mapping),key=lambda x:(len(a[x]&mapping.keys()),-ia.count(ia[x])))
  for w in range(len(b)):
   if w in used or ia[v]!=ib[w] or any((u in a[v])!=(z in b[w]) for u,z in mapping.items()):continue
   mapping[v]=w;used.add(w)
   if rec():return True
   used.remove(w);del mapping[v]
  return False
 return rec()
def small(n):
 a=[set() for _ in range(n)]
 for v in [1,2,3]:a[0].add(v);a[v].add(0)
 reps=[];raw=0
 def rec(v):
  nonlocal raw
  while v<n and len(a[v])==3:v+=1
  if v==n:
   raw+=1
   if connected(a) and not any(iso(a,b) for b in reps):reps.append([set(x) for x in a])
   return
  need=3-len(a[v]);choices=[w for w in range(v+1,n) if len(a[w])<3]
  for neighbours in itertools.combinations(choices,need):
   for w in neighbours:a[v].add(w);a[w].add(v)
   if all(3-len(a[x])<=sum(y!=x and y not in a[x] and len(a[y])<3 for y in range(v+1,n)) for x in range(v+1,n)):rec(v+1)
   for w in neighbours:a[v].remove(w);a[w].remove(v)
 rec(1)
 return [[(u,v) for u in range(n) for v in sorted(a[u]) if u<v] for a in reps],raw

"""n10 construction through cubic block-disjointness graphs and exact covers."""
import argparse,collections,datetime,hashlib,itertools,json,random,time
from pathlib import Path
HOST=list(itertools.combinations(range(16),2));EID={e:i for i,e in enumerate(HOST)}
E=[(0,1),(0,2),(0,3),(0,5),(1,2),(1,3),(1,4),(2,3),(2,4),(3,4)]
def nested(x):return tuple(nested(y) for y in x) if isinstance(x,list) else x
def bits(n):
 while n:
  b=n&-n;n-=b;yield b.bit_length()-1
def build_columns(masks,n):
 cols=[0]*n
 for i,m in enumerate(masks):
  for c in bits(m):cols[c]|=1<<i
 return cols
def remove(active,m,cols):
 bad=0
 for c in bits(m):bad|=cols[c]
 return active&~bad
def frame(active,covered,cols,univ):
 options=[(active&cols[c]) for c in bits(univ^covered)]
 if not options:return None
 best=min(options,key=int.bit_count)
 return None if not best else {'active':active,'covered':covered,'remaining':best}
def packed(s):
 if isinstance(s,dict):return {k:(format(v,'x') if k in ['active','covered','remaining'] else packed(v)) for k,v in s.items()}
 if isinstance(s,list):return [packed(v) for v in s]
 return s
def unpack(s):
 if isinstance(s,dict):return {k:(int(v,16) if k in ['active','covered','remaining'] else unpack(v)) for k,v in s.items()}
 if isinstance(s,list):return [unpack(v) for v in s]
 return s
def make_residual(core):
 counts=collections.Counter(e for q in core for e in itertools.combinations(q,2))
 assert len(core)==12 and len(counts)==72 and set(counts.values())=={1}
 assert collections.Counter(v for q in core for v in q)==collections.Counter({v:3 for v in range(16)})
 residual=set(HOST)-set(counts);rows=[];masks=[]
 for j,q in enumerate(core):
  for head in q:
   tri=tuple(v for v in q if v!=head)
   for roof in range(16):
    if roof in q:continue
    roofedges={tuple(sorted((roof,v))) for v in tri}
    if not roofedges<=residual:continue
    for leaf in range(16):
     if leaf in q or leaf==roof:continue
     edge=tuple(sorted((head,leaf)))
     if edge not in residual:continue
     r=(head,)+tri+(roof,leaf);m=sum(1<<EID[e] for e in roofedges|{edge})|(1<<(120+j))
     rows.append(r);masks.append(m)
 target=sum(1<<EID[e] for e in residual)|sum(1<<(120+j) for j in range(12))
 cols=build_columns(masks,132);root=frame((1<<len(rows))-1,0,cols,target)
 return {'core':core,'rows':rows,'masks':masks,'target':target,'frames':[root] if root else [],'chosen':[],'nodes':0,'has_root':root is not None},cols


SOURCE_URL='https://houseofgraphs.org/data/cubics/cub12.g6'
SOURCE_HASH='21bab16fbf7db826928315b9ca1d64684c0b1f7014b02fab0c6f2fb2f247104b'

def fetch_source():
 import urllib.request
 request=urllib.request.Request(SOURCE_URL,headers={'User-Agent':'V3R1T4S-proof-reproduction/1.0'})
 with urllib.request.urlopen(request,timeout=30) as response:
  if response.status!=200:raise ValueError('Source unavailable; do not retry a blocked source')
  body=response.read(100000)
 if hashlib.sha256(body).hexdigest()!=SOURCE_HASH:raise ValueError('Source hash changed')
 return body

def rebuild_models(body):
 if hashlib.sha256(body).hexdigest()!=SOURCE_HASH:raise ValueError('Source hash mismatch')
 models=[]
 for i,line in enumerate(body.decode('ascii').splitlines()):
  n,es=decode(line)
  if n!=12:raise ValueError('Wrong census order')
  models.append({'source':'House of Graphs connected 12','source_index':i,'edges':es})
 smalls={n:small(n)[0] for n in [4,6,8]}
 def union(parts):
  es=[];off=0
  for n,edge in parts:es += [(u+off,v+off) for u,v in edge];off+=n
  return es
 for edge in smalls[8]:models.append({'source':'independent disconnected 4+8','edges':union([(4,smalls[4][0]),(8,edge)])})
 for i,edge in enumerate(smalls[6]):
  for other in smalls[6][i:]:models.append({'source':'independent disconnected 6+6','edges':union([(6,edge),(6,other)])})
 models.append({'source':'independent disconnected 4+4+4','edges':union([(4,smalls[4][0])]*3)})
 return models

def rebuild_all(destination,body):
 out=Path(destination);out.mkdir(parents=True,exist_ok=True);models=rebuild_models(body);rng=random.Random(12345);cases=[]
 for mi,model in enumerate(models):
  D=set(map(tuple,model['edges']));host=[p for p in itertools.combinations(range(12),2) if p not in D];ids={p:i for i,p in enumerate(host)}
  rows=[t for t in itertools.combinations(range(12),3) if all(p in ids for p in itertools.combinations(t,2))];rng.shuffle(rows)
  masks=[sum(1<<ids[p] for p in itertools.combinations(t,2)) for t in rows];cols=build_columns(masks,48)
  def enumerate_core(covered,active,chosen):
   if covered==(1<<48)-1:
    ts=[rows[i] for i in chosen];core=[tuple(v for v,t in enumerate(ts) if b in t) for b in range(12)]
    cases.append({'id':len(cases)+1,'model_index':mi,'triangles':ts,'core':core});return
   domain=min((active&cols[c] for c in bits(((1<<48)-1)^covered)),key=int.bit_count)
   for i in bits(domain):enumerate_core(covered|masks[i],remove(active,masks[i],cols),chosen+[i])
  enumerate_core(0,(1<<len(rows))-1,[])
 N=len(cases);nextid=N;nodes=[]
 for case in cases:
  residual,_=make_residual(case['core']);ordered=sorted(zip(residual['rows'],residual['masks']));masks=[m for r,m in ordered];cols=build_columns(masks,132)
  def visit(v,covered,active):
   nonlocal nextid
   if covered==residual['target']:raise ValueError('A decomposition exists; UNSAT reconstruction stopped')
   domain,col=min(((active&cols[c],c) for c in bits(residual['target']^covered)),key=lambda p:p[0].bit_count());children=[]
   for i in bits(domain):
    nextid+=1;child=nextid;children.append([i,child]);visit(child,covered|masks[i],remove(active,masks[i],cols))
   nodes.append({'id':v,'case':case['id'],'column':col,'children':children})
  visit(case['id'],0,(1<<len(masks))-1)
 (out/'cases.jsonl').write_text(''.join(json.dumps(c,separators=(',',':'))+'\n' for c in cases),encoding='utf-8',newline='\n')
 (out/'tree.jsonl').write_text(''.join(json.dumps(n,separators=(',',':'))+'\n' for n in nodes),encoding='utf-8',newline='\n')
 nc=len(nodes)+1;newid=nc;negative={}
 with (out/'n10-tree.cnf').open('w',encoding='utf-8',newline='\n') as f:
  f.write(f'p cnf {nextid} {nc}\n'+' '.join(map(str,range(1,N+1)))+' 0\n')
  for n in nodes:f.write(' '.join(map(str,[-n['id']]+[v for i,v in n['children']]))+' 0\n')
 with (out/'n10-tree.lrat').open('w',encoding='utf-8',newline='\n') as f:
  for index,n in enumerate(nodes,2):
   if not n['children']:negative[n['id']]=index;continue
   hints=[negative[v] for i,v in n['children']]+[index];newid+=1;f.write(f'{newid} -{n["id"]} 0 '+' '.join(map(str,hints))+' 0\n');negative[n['id']]=newid
  newid+=1;f.write(str(newid)+' 0 '+' '.join(str(negative[i]) for i in range(1,N+1))+' 1 0\n')
 result={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in out.iterdir() if p.is_file()};print(json.dumps(result,sort_keys=True));return result

if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--out',required=True);parser.add_argument('--source-cache');args=parser.parse_args()
 source=Path(args.source_cache).read_bytes() if args.source_cache else fetch_source()
 rebuild_all(args.out,source)
