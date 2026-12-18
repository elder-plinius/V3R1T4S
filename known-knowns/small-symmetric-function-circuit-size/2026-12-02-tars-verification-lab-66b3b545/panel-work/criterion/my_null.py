import sys,itertools; sys.path.insert(0,'tools'); import ckt,simp
t13,full=ckt.inp_tts(13); tgt=ckt.target_maj(13)
def run(path,m,z,o):
    i,g,outs=ckt.parse(path); best=None
    for zs in itertools.combinations(range(m),z):
        rest=[j for j in range(m) if j not in zs]
        for os_ in itertools.combinations(rest,o):
            tts=[];k=0
            for j in range(m):
                if j in zs: tts.append(0)
                elif j in os_: tts.append(full)
                else: tts.append(t13[k]);k+=1
            v=ckt.ev(i,g,full,tts)
            for oo in outs:
                if v[oo] in (tgt,full^tgt):
                    try: fr,ng,no=simp.simplify(i,g,[oo],tts,full)
                    except Exception: continue
                    if ckt.ev(fr,ng,full,t13)[no[0]]==tgt: best=len(ng) if best is None else min(best,len(ng))
    return best
for f,m in [('maj15_size48',15),('sort14_size68',14),('sort15_size73',15),('sort16_size83',16)]:
    for z in range(m-13+1):
        print(f,z,'zeros',run(f'published/{f}.ckt',m,z,m-13-z),flush=True)
