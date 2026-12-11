import os,math
from functools import lru_cache
ROOT=os.environ.get('PARTITIONS_DIR','partitions')

def mask_order(n,w):
    return [x for x in range(1<<n) if x.bit_count()==w]

def edge_coloring_pairs(n):
    # returns color array indexed by bitmask for weight-2 subsets; proper edge-coloring of K_n
    arr=[-1]*(1<<n)
    if n%2==0:
        m=n-1
        for r in range(m):
            # edge from r to fixed vertex n-1
            arr[(1<<r)|(1<<(n-1))]=r
            for d in range(1,(m+1)//2):
                a=(r+d)%m; b=(r-d)%m
                if a!=b: arr[(1<<a)|(1<<b)]=r
    else:
        inv2=(n+1)//2  # inverse of 2 mod n
        for i in range(n):
            for j in range(i+1,n):
                c=((i+j)*inv2)%n
                arr[(1<<i)|(1<<j)]=c
    # validate all set
    assert all(arr[(1<<i)|(1<<j)]>=0 for i in range(n) for j in range(i+1,n))
    return arr

@lru_cache(None)
def load_partition(n,w,variant=None,complement_expanded=True):
    """Return (colors_by_mask, size_list). Uses mask-numeric ordering. Color labels normalized 0..m-1.
       If variant None, choose first/best alphabetically. Complements are derived when needed.
    """
    if w<0 or w>n: return ([],[])
    if w==0:
        arr=[-1]*(1<<n);arr[0]=0;return tuple(arr),(1,)
    if w==1:
        arr=[-1]*(1<<n)
        for i in range(n):arr[1<<i]=i
        return tuple(arr),tuple([1]*n)
    if w==2:
        arr=edge_coloring_pairs(n)
        sizes=[]
        for x in arr:
            if x>=0:
                while len(sizes)<=x:sizes.append(0)
                sizes[x]+=1
        return tuple(arr),tuple(sizes)
    # use complement if it is available / smaller documented side
    if complement_expanded and w>n-w:
        arr0,sizes=load_partition(n,n-w,variant,complement_expanded=False)
        full=(1<<n)-1
        arr=[-1]*(1<<n)
        # derive: color of B is color of complement(B)
        for x in range(1<<n):
            if x.bit_count()==w: arr[x]=arr0[full^x]
        return tuple(arr),sizes
    if w==n:
        arr=[-1]*(1<<n);arr[(1<<n)-1]=0;return tuple(arr),(1,)
    dirname=f'part{n}.{w}'
    p=os.path.join(ROOT,dirname)
    if not os.path.isdir(p):
        raise FileNotFoundError(f'no partition directory {dirname}')
    idx=os.path.join(p,'part_a')
    names=[];meta={}
    if os.path.exists(idx):
        for line in open(idx):
            line=line.strip()
            if not line:continue
            parts=line.split()
            nm=parts[0].strip(':')
            names.append(nm);meta[nm]=line
    else:
        names=[x[:-3] for x in os.listdir(p) if x.endswith('.pk')]
    if variant is None:
        # choose variant whose printed size vector lexicographically has largest initial sizes; fallback first
        best=None
        for nm in names:
            fn=os.path.join(p,nm+'.pk')
            if not os.path.exists(fn):continue
            s=open(fn).read().replace('\n','')
            from collections import Counter
            vec=sorted(Counter(s).values(),reverse=True)
            key=vec+[0]*(100-len(vec))
            if best is None or key>best[0]:best=(key,nm)
        if best is None:raise FileNotFoundError(f'no pk in {dirname}')
        variant=best[1]
    fn=os.path.join(p,variant+'.pk')
    s=open(fn).read().replace('\n','')
    order=mask_order(n,w)
    if len(s)!=len(order):
        raise ValueError(f'{fn}: len {len(s)} expected {len(order)}')
    syms=[];mp={}
    arr=[-1]*(1<<n)
    for mask,ch in zip(order,s):
        if ch not in mp:mp[ch]=len(mp)
        arr[mask]=mp[ch]
    sizes=[0]*len(mp)
    for mask in order:sizes[arr[mask]]+=1
    return tuple(arr),tuple(sizes)

@lru_cache(None)
def partition_variants(n,w):
    if w>n-w and w not in (n,):
        return partition_variants(n,n-w)
    p=os.path.join(ROOT,f'part{n}.{w}')
    if not os.path.isdir(p):return tuple()
    return tuple(sorted(x[:-3] for x in os.listdir(p) if x.endswith('.pk')))

def aligned_product_size(sizes1,sizes2):
    a=sorted(sizes1,reverse=True);b=sorted(sizes2,reverse=True)
    return sum(x*y for x,y in zip(a,b)),a,b

def product_bound(n,w,variant_choice=False):
    best=None;rows=[]
    for n1 in range(1,n):
        n2=n-n1
        if n1>15 or n2>15:continue
        for eps in (0,1):
            total=0;details=[];ok=True
            for w1 in range(eps,w+1,2):
                w2=w-w1
                if w1>n1 or w2>n2 or w1<0 or w2<0:continue
                try:
                    _,s1=load_partition(n1,w1)
                    _,s2=load_partition(n2,w2)
                except Exception as e:
                    ok=False;break
                val,a,b=aligned_product_size(s1,s2)
                total+=val;details.append((w1,w2,val,a[:5],b[:5],len(a),len(b)))
            if ok:
                rows.append((total,n1,n2,eps,details))
                if best is None or total>best[0]:best=rows[-1]
    return best,rows
