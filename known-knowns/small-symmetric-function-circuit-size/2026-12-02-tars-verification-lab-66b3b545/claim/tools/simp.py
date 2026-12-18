import ckt
def apply_tt(t,A,B,full):
    r=0
    for idx,(ma,mb) in enumerate([(full^A,full^B),(full^A,B),(A,full^B),(A,B)]):
        if t[idx]=='1': r|=ma&mb
    return r
def simplify(inputs,gates,outs,tts,full):
    """inputs: names with tts (may be constants 0/full). Returns new circuit over free inputs.
    signal = (name,neg). Global functional merging."""
    order=ckt.topo(inputs,gates)
    rep={}  # tt -> (name,neg)
    lit={}
    for nm,t in zip(inputs,tts):
        if t==0: lit[nm]=('0',0)
        elif t==full: lit[nm]=('0',1)
        else:
            if t in rep: lit[nm]=rep[t]
            elif (full^t) in rep: a,ng=rep[full^t]; lit[nm]=(a,ng^1)
            else: rep[t]=(nm,0); lit[nm]=(nm,0)
    rep[0]=('0',0)
    val={nm:t for nm,t in zip(inputs,tts)}; val['0']=0
    newg={}
    def tt_of(l):
        nm,ng=l; t=val[nm]; return full^t if ng else t
    for w in order:
        a,b,t=gates[w]
        la,lb=lit[a],lit[b]
        T=apply_tt(t,tt_of(la),tt_of(lb),full)
        if T in rep: lit[w]=rep[T]; val[w]=val[rep[T][0]] ; continue
        if (full^T) in rep: x,ng=rep[full^T]; lit[w]=(x,ng^1); continue
        # need a gate; build on la,lb names with adjusted tt
        if la[0]=='0' or lb[0]=='0' or la[0]==lb[0]:
            raise Exception('degenerate not caught')
        nt=''
        for idx in range(4):
            ia,ib=idx>>1,idx&1
            nt+=t[((ia^la[1])<<1)|(ib^lb[1])]
        newg[w]=(la[0],lb[0],nt); val[w]=T; rep[T]=(w,0); lit[w]=(w,0)
    # outputs
    newouts=[]
    for o in outs:
        nm,ng=lit[o]
        if ng:
            if nm in newg:
                a,b,t=newg[nm]
                # if nm used elsewhere, need a copy; handle by flipping only if unused else add NOT-gate cost
                newg[nm+'_n']=(a,b,''.join('1' if c=='0' else '0' for c in t)); nm=nm+'_n'
            else: raise Exception('negated input output')
        newouts.append(nm)
    # dead gate removal
    live=set(); st=list(newouts)
    while st:
        w=st.pop()
        if w in live or w not in newg: continue
        live.add(w); st+= [newg[w][0],newg[w][1]]
    # if an _n copy exists and original only used as output -> flip instead
    newg={w:newg[w] for w in live}
    free=[nm for nm,t in zip(inputs,tts) if t not in (0,full)]
    return free,newg,newouts
