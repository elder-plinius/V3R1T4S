#!/usr/bin/env python3
"""Extract symmetric-bilinear structure from an SLP: top forms (f side, g side), products, bottom map.
Returns dict with: n, ftop_xor, gtop_xor, nand, bot_xor, prods [(fmask,gmask)], outs [prodmask per h_k]."""
import re,sys,json
def load(path,n):
    kind={}; lin={}; prodmask={}; prods=[]; xf=xg=xb=0; alias={}
    for i in range(n): lin[f"f{i}"]=('f',1<<i); lin[f"g{i}"]=('g',1<<i)
    for line in open(path):
        s=line.strip()
        m=re.match(r'^(AND|XOR) (\S+) (\S+) (\S+)$',s)
        if not m:
            m=re.match(r'^(\S+) = (\S+)$',s)
            if m: alias[m.group(1)]=m.group(2)
            continue
        op,o,a,b=m.groups()
        a=alias.get(a,a); b=alias.get(b,b)
        if op=='AND':
            (sa,ma),(sb,mb)=lin[a],lin[b]
            assert {sa,sb}=={'f','g'}, s
            fm,gm=(ma,mb) if sa=='f' else (mb,ma)
            prods.append((fm,gm)); lin[o]=('p',1<<(len(prods)-1))
        else:
            (sa,ma),(sb,mb)=lin[a],lin[b]
            assert sa==sb, s
            lin[o]=(sa,ma^mb)
            if sa=='f': xf+=1
            elif sa=='g': xg+=1
            else: xb+=1
    outs=[]
    for k in range(2*n-1):
        w=alias.get(f"h{k}",f"h{k}"); s_,m_=lin[w]; assert s_=='p'; outs.append(m_)
    return dict(n=n,ftop_xor=xf,gtop_xor=xg,nand=len(prods),bot_xor=xb,prods=prods,outs=outs)
if __name__=='__main__':
    d=load(sys.argv[1],int(sys.argv[2]))
    fforms={p[0] for p in d['prods']}; gforms={p[1] for p in d['prods']}
    print(d['n'],'top f',d['ftop_xor'],'top g',d['gtop_xor'],'AND',d['nand'],'bot',d['bot_xor'],
          'distinct fforms',len(fforms),'nonunit',sum(1 for x in fforms if x&(x-1)),'sym',fforms==gforms)
