# trivial-edit floor: restriction + propagation + output selection of published circuits -> MAJ_13
import sys, itertools, random; sys.path.insert(0,'tools')
import ckt, simp
CI=''
n=13; t13,full=ckt.inp_tts(n); tgt=ckt.target_maj(13)
def trymap(path, m, zeros, ones, maxtries=400):
    i,g,o=ckt.parse(path); best=None
    combos=[c for c in itertools.permutations(range(m),zeros+ones)]
    random.Random(0).shuffle(combos)
    for c in combos[:maxtries]:
        tts=[];k=0
        for j in range(m):
            if j in c[:zeros]: tts.append(0)
            elif j in c[zeros:]: tts.append(full)
            else: tts.append(t13[k]);k+=1
        v=ckt.ev(i,g,full,tts)
        for oo in o:
            for neg in (0,1):
                if (v[oo]^(full if neg else 0))==tgt:
                    try: free,ng,no=simp.simplify(i,g,[oo],tts,full)
                    except Exception: continue
                    vv=ckt.ev(free,ng,full,t13)
                    if vv[no[0]]==tgt and (best is None or len(ng)<best): best=len(ng)
    return best
res={}
res['maj13_size46 (as is)']=trymap(CI+'published/maj13_size46.ckt',13,0,0)
res['maj15_size48 fix 0,1']=trymap(CI+'published/maj15_size48.ckt',15,1,1,999)
res['sort13_size62 output select']=trymap(CI+'published/sort13_size62.ckt',13,0,0)
for m,f in [(14,'sort14_size68'),(15,'sort15_size73'),(16,'sort16_size83')]:
    for z in range(m-13+1):
        r=trymap(CI+f'published/{f}.ckt',m,z,m-13-z,150); res[f'{f} fix {z} zeros']=r
for k,v in res.items(): print(k, v)
print('FLOOR', min(v for v in res.values() if v))
