import sys,csv,math,pickle
sys.path.insert(0,'/work/tools')
from partitions_lib import load_partition,partition_variants,aligned_product_size

def variants_or_default(n,w):
    vs=partition_variants(n,w)
    return vs if vs else (None,)

def size_variant(n,w,v):
    return load_partition(n,w,v if v else None)[1]

def best_term(n1,w1,n2,w2):
    best=None
    for v1 in variants_or_default(n1,w1):
      try:s1=size_variant(n1,w1,v1)
      except Exception:continue
      for v2 in variants_or_default(n2,w2):
        try:s2=size_variant(n2,w2,v2)
        except Exception:continue
        val,a,b=aligned_product_size(s1,s2)
        if best is None or val>best[0]:best=(val,v1,v2,a,b,s1,s2)
    return best

def product_bound_var(n,w):
    best=None;rows=[]
    for n1 in range(1,n):
        n2=n-n1
        if n1>15 or n2>15:continue
        for eps in (0,1):
            total=0;details=[];ok=True
            for w1 in range(eps,w+1,2):
                w2=w-w1
                if w1>n1 or w2>n2 or w1<0 or w2<0:continue
                bt=best_term(n1,w1,n2,w2)
                if bt is None:ok=False;break
                total+=bt[0];details.append((w1,w2)+bt[:3])
            if ok:
                row=(total,n1,n2,eps,details);rows.append(row)
                if best is None or total>best[0]:best=row
    return best,rows

if __name__=='__main__':
 for n,w,bar in [(18,7,2042),(20,7,4213),(21,7,6161),(22,7,8338),(23,8,23467)]:
  b,r=product_bound_var(n,w);print('EX',n,w,b[:4] if b else None,'bar',bar,'details',b[4] if b else '')
 T=list(csv.DictReader(open('/inputs/targets.tsv'),delimiter='\t'))
 print('target optimized fixed split')
 for t in T:
  n,d,w=map(int,(t['n'],t['d'],t['w']))
  if d==4 and n<=24:
   b,r=product_bound_var(n,w)
   print(n,w,'bar',t['bar'],'best',b[0] if b else 0,'diff',(b[0] if b else 0)-int(t['bar']),'split',b[1:4] if b else '')
