import sys, itertools
def parse(path):
    toks=open(path).read().split('\n')
    toks=[l.split() for l in toks if l.strip()]
    n,g,m=map(int,toks[0]); inputs=toks[1]; gates={}
    for l in toks[2:2+g]: gates[l[0]]=(l[1],l[2],l[3])
    outs=[w for l in toks[2+g:] for w in l]
    return inputs,gates,outs
def topo(inputs,gates):
    order=[];seen=set(inputs)|{'0','1'};
    def visit(w,stack=()):
        if w in seen: return
        a,b,_=gates[w]; visit(a); visit(b); seen.add(w); order.append(w)
    sys.setrecursionlimit(10000)
    for w in gates: visit(w)
    return order
def inp_tts(n):
    N=1<<n; full=(1<<N)-1; tts=[]
    for i in range(n):
        t=0
        for x in range(N):
            if (x>>i)&1: t|=1<<x
        tts.append(t)
    return tts,full
def ev(inputs,gates,full,tts,order=None):
    val=dict(zip(inputs,tts)); val['0']=0; val['1']=full
    for w in order or topo(inputs,gates):
        a,b,t=gates[w]; A=val[a];B=val[b]; r=0
        for idx,(ma,mb) in enumerate([(full^A,full^B),(full^A,B),(A,full^B),(A,B)]):
            if t[idx]=='1': r|=ma&mb
        val[w]=r
    return val
def popcnt_tts(n):
    N=1<<n; return [bin(x).count('1') for x in range(N)]
def target_maj(n):
    pc=popcnt_tts(n); t=0
    for x,c in enumerate(pc):
        if 2*c>n: t|=1<<x
    return t
def target_sum(n):
    pc=popcnt_tts(n); k=n.bit_length(); res=[]
    for j in range(k):
        t=0
        for x,c in enumerate(pc):
            if (c>>j)&1: t|=1<<x
        res.append(t)
    return res
def write(path,inputs,gates,outs):
    order=topo(inputs,gates)
    with open(path,'w') as f:
        f.write(f"{len(inputs)} {len(order)} {len(outs)}\n"+' '.join(inputs)+'\n')
        for w in order: a,b,t=gates[w]; f.write(f"{w} {a} {b} {t}\n")
        f.write(' '.join(outs)+'\n')
