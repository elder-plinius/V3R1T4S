import sys,os
sys.path.insert(0,'/work/tools')
from partitions_lib import load_partition,partition_variants,aligned_product_size
from analyze_products import product_bound_var

def groups_from_partition(arr,sizes,n,w):
    m=len(sizes)
    g=[[] for _ in range(m)]
    fullpop=w
    for x,c in enumerate(arr):
        if c>=0 and x.bit_count()==w:g[c].append(x)
    return g

def aligned_groups(n1,w1,v1,n2,w2,v2):
    arr1,s1=load_partition(n1,w1,v1)
    arr2,s2=load_partition(n2,w2,v2)
    g1=groups_from_partition(arr1,s1,n1,w1);g2=groups_from_partition(arr2,s2,n2,w2)
    o1=sorted(range(len(g1)),key=lambda i:len(g1[i]),reverse=True)
    o2=sorted(range(len(g2)),key=lambda i:len(g2[i]),reverse=True)
    pairs=[]
    for a,b in zip(o1,o2):pairs.append((g1[a],g2[b]))
    return pairs,s1,s2

def construct(n,w,n1,eps,outfile,term_variant_map=None,verbose=True):
    n2=n-n1
    allwords=[];terms=[]
    for w1 in range(eps,w+1,2):
        w2=w-w1
        if w1>n1 or w2>n2 or w1<0 or w2<0:continue
        key=(w1,w2)
        v1=v2=None
        if term_variant_map and key in term_variant_map:
            v1,v2=term_variant_map[key]
        elif term_variant_map:
            raise KeyError(f'missing {key}')
        pairs,s1,s2=aligned_groups(n1,w1,v1,n2,w2,v2)
        cnt=sum(len(a)*len(b) for a,b in pairs)
        terms.append((w1,w2,v1,v2,cnt,len(pairs)))
        for lefts,rights in pairs:
            # moderate output; simple nested loops
            for x in lefts:
                base=x
                for y in rights:
                    allwords.append(base|(y<<n1))
    assert len(set(allwords))==len(allwords)
    with open(outfile,'w') as f:
        f.write(f'# product partition construction n={n} w={w} n1={n1} eps={eps} size={len(allwords)}\n')
        for t in terms:f.write(f'# term w1={t[0]} w2={t[1]} v1={t[2]} v2={t[3]} size={t[4]} alignedclasses={t[5]}\n')
        for x in allwords:
            f.write(''.join('1' if x>>i&1 else '0' for i in range(n))+'\n')
    if verbose:
        print('wrote',outfile,'size',len(allwords),'terms',terms)
    return len(allwords),terms

def construct_best(n,w,outfile):
    best,rows=product_bound_var(n,w)
    total,n1,n2,eps,details=best
    tm={(w1,w2):(v1,v2) for w1,w2,val,v1,v2 in details}
    return construct(n,w,n1,eps,outfile,tm)

if __name__=='__main__':
    n=int(sys.argv[1]);w=int(sys.argv[2]);out=sys.argv[3]
    construct_best(n,w,out)
