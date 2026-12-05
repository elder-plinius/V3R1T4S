#!/usr/bin/env python3
"""rebuild.py n seed iters [slack] : keep FP top layer + AND gates verbatim, re-synthesise bottom XOR layer with rpaar,
write out/n<n>_<gates>.slp, verify with tools/check_polymult.py."""
import sys,re,subprocess,os
sys.path.insert(0,os.path.dirname(__file__)); from extract import load
n=int(sys.argv[1]); seed=sys.argv[2]; iters=sys.argv[3]; slack=sys.argv[4] if len(sys.argv)>4 else '0'; od=sys.argv[5] if len(sys.argv)>5 else 'out'
src=f'../../baseline/fp_slp/n{n}.slp'
d=load(src,n)
# keep lines up to and including the last AND, plus any XOR on f/g wires (top layer)
lines=[l.strip() for l in open(src) if l.strip()]
lin={f"f{i}":'f' for i in range(n)}; lin.update({f"g{i}":'g' for i in range(n)})
alias={}; keep=[]; andw=[]
for l in lines:
    m=re.match(r'^(AND|XOR) (\S+) (\S+) (\S+)$',l)
    if not m:
        mm=re.match(r'^(\S+) = (\S+)$',l)
        if mm: alias[mm.group(1)]=mm.group(2)
        continue
    op,o,a,b=m.groups(); a=alias.get(a,a); b=alias.get(b,b)
    if op=='AND': lin[o]='p'; keep.append(f"AND {o} {a} {b}"); andw.append(o)
    elif lin[a] in 'fg': lin[o]=lin[a]; keep.append(f"XOR {o} {a} {b}")
    else: lin[o]='q'
assert len(andw)==d['nand']
P=d['nand']; rows=[[i for i in range(P) if o>>i&1] for o in d['outs']]
inp=f"{P} {len(rows)}\n"+"\n".join(f"{len(r)} "+" ".join(map(str,r)) for r in rows)+"\n"
res=subprocess.run([os.path.join(os.path.dirname(__file__),'rpaar'),seed,iters,slack],input=inp,capture_output=True,text=True).stdout.split('\n')
name=lambda c: andw[c] if c<P else f"u{c}"
out=list(keep); cost=None
for l in res:
    t=l.split()
    if not t: continue
    if t[0]=='COST': cost=int(t[1])
    elif t[0]=='g': out.append(f"XOR u{t[1]} {name(int(t[2]))} {name(int(t[3]))}")
    elif t[0]=='R':
        r=int(t[1]); cols=list(map(int,t[2:]))
        if len(cols)==1: out.append(f"h{r} = {name(cols[0])}")
        else:
            cur=name(cols[0])
            for j,c in enumerate(cols[1:]):
                o=f"h{r}" if j==len(cols)-2 else f"v{r}_{j}"
                out.append(f"XOR {o} {cur} {name(c)}"); cur=o
gates=sum(1 for l in out if l.startswith(('AND','XOR')))
os.makedirs(od,exist_ok=True); fn=f'{od}/n{n}_{gates}_s{seed}.slp'; open(fn,'w').write("\n".join(out)+"\n")
chk=subprocess.run(['python3','../../tools/check_polymult.py',fn,str(n)],capture_output=True,text=True).stdout.strip().split('\n')[-1]
print(f"n={n} FP={d['ftop_xor']+d['gtop_xor']+d['nand']+d['bot_xor']} bottom FP={d['bot_xor']} new={cost} -> {fn} | {chk}")
