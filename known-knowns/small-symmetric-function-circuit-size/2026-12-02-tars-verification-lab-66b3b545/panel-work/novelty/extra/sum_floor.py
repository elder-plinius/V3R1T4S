# MAJ_13 from published SUM_m circuits: fix m-13 inputs to constants, add comparator gates on the sum bits, propagate.
import sys, itertools; sys.path.insert(0,'claim/tools')
import ckt, simp
n=13; t13,full=ckt.inp_tts(n); tgt=ckt.target_maj(13)
def build(path,m,z,o):
    i,g,outs=ckt.parse(path); g=dict(g)
    # sum + o (ones fixed) >= 7  <=>  sum' >= 7 - o where sum' over m inputs incl zeros; build generic comparator: OR over needed patterns
    k=7  # sum over all m inputs (zeros contribute 0, ones contribute 1) must be >= 7+o? no: total = s13 + o; MAJ13 <=> s13>=7 <=> total>=7+o
    T=7+o; bits=outs  # LSB first in circuit_improvement? determine numerically below
    return i,g,outs,T
best={}
for f,m in [('extra/sum13_size43.ckt',13),('extra/sum14_size48.ckt',14),('extra/sum15_size51.ckt',15),('extra/sum16_size59.ckt',16)]:
    i,g0,outs=ckt.parse(f)
    for z in range(m-13+1):
        o=m-13-z
        for c in list(itertools.permutations(range(m),m-13))[:60]:
            tts=[];kk=0
            for j in range(m):
                if j in c[:z]: tts.append(0)
                elif j in c[z:]: tts.append(full)
                else: tts.append(t13[kk]);kk+=1
            v=ckt.ev(i,g0,full,tts)
            # identify bit order
            pc=[bin(x).count('1')+o for x in range(1<<n)]
            order=None
            for perm in (list(range(len(outs))),list(range(len(outs)))[::-1]):
                if all(sum(((v[outs[perm[b]]]>>x)&1)<<b for b in range(len(outs)))==pc[x] for x in range(0,1<<n,97)): order=[outs[p] for p in perm]
            if order is None: continue
            T=7+o
            # comparator total>=T built greedily: ge(bitsfrom MSB)
            g=dict(g0); cnt=[0]
            def new(a,b,tt):
                cnt[0]+=1; w=f'c{cnt[0]}'; g[w]=(a,b,tt); return w
            # recursive: ge(j,T) means value of bits[0..j] >= T
            def ge(j,T):
                if T<=0: return '1'
                if T>=(1<<(j+1)): return '0'
                b=order[j]; h=1<<j
                if T>=h:
                    r=ge(j-1,T-h); 
                    return b if r=='1' else (None if r=='0' else new(b,r,'0001'))
                r=ge(j-1,T)
                return b if r=='0' else (r if r=='1' else new(b,r,'0111'))
            out=ge(len(order)-1,T)
            try: free,ng,no=simp.simplify(i,g,[out],tts,full)
            except Exception as e: continue
            vv=ckt.ev(free,ng,full,t13)
            if vv[no[0]]==tgt:
                key=f'{f} z{z} o{o}'; best[key]=min(best.get(key,999),len(ng))
for k,v in best.items(): print(k,v)
print('SUM-derived floor',min(best.values()))
