#!/usr/bin/env python3
# Rank-filter a plowscan pool: all rows of arity<=basecap plus the first topk
# rankfile rows whose arity is in (basecap,rankmaxc].  This avoids wasting rank
# slots on rows already included or rows above the hyperbatch arity cap.
# usage: filterrankpool2.py n d w base lowin rankfile lowout seed basecap topk rankmaxc [tailk]
import sys,random,os
n,d,w=map(int,sys.argv[1:4])
basefile,lowin,rankfile,lowout=sys.argv[4:8];seed=int(sys.argv[8]);basecap=int(sys.argv[9]);topk=int(sys.argv[10]);rankmaxc=int(sys.argv[11]);tailk=int(sys.argv[12]) if len(sys.argv)>12 else 0
def bv(z):return sum(1<<i for i,c in enumerate(z) if c=='1')
base=set()
for l in open(basefile):
 if l.startswith('#'):continue
 z=''.join(c for c in l if c in '01')
 if len(z)==n and z.count('1')==w:base.add(bv(z))
rank=[];ranc={}
for l in open(rankfile):
 if l.startswith('#') or not l.strip():continue
 a=l.split()
 try:
  ix=int(a[0]);cc=int(a[1])
  if basecap<cc<=rankmaxc:rank.append(ix);ranc[ix]=cc
 except:pass
chosen=set(rank[:topk])
rows=[];scanix=-1
with open(lowin) as f:
 for l in f:
  if l.startswith('#') or not l.strip():continue
  scanix+=1;a=l.split()
  if len(a)<3:continue
  c=int(a[1]);x=bv(a[0])
  if x in base:continue
  rows.append((scanix,c,l[l.find(a[0]):].rstrip('\n')))
if tailk>0:
 rest=[ix for ix,c,z in rows if basecap<c<=rankmaxc and ix not in chosen]
 rng=random.Random(seed)
 if rest:chosen.update(rng.sample(rest,min(tailk,len(rest))))
out=[z for ix,c,z in rows if c<=basecap or ix in chosen]
with open(lowout+'.tmp','w') as f:
 f.write('# rebuild: python3 src/filterrankpool2.py '+' '.join(sys.argv[1:])+'\n')
 try:f.write('# source-header: '+open(lowin).readline().strip()+'\n')
 except:f.write('# source-header: missing\n')
 for z in out:f.write(z+'\n')
os.replace(lowout+'.tmp',lowout)
print('FILTERRANK2 basecap',basecap,'topk',topk,'rankmaxc',rankmaxc,'tailk',tailk,'rowsin',len(rows),'kept',len(out),'eligiblehigh',len(rank),'highchosen',sum(1 for ix,c,z in rows if ix in chosen),'rank2247pos',next((i+1 for i,x in enumerate(rank) if x==2247),None),flush=True)
