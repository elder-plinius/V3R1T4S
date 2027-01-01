"""map.py PLAN OUT.units : decode the actions of the WCNF, match them to the planning task, and write the unit assignment of the plan
(all facts, all actions, first supporter of every fact)."""
import sys,re,heapq,collections
NF,ND,NP,NQ=6003,8993,171793,419183
pre=collections.defaultdict(list); qa={}; sup=collections.defaultdict(list); cost={}; goals=[]
for l in open('inst.wcnf'):
    if l[0]!='h':
        if l[0]!='c':
            w,v,_=l.split(); cost[-int(v)]=int(w)
        continue
    x=[int(z) for z in l[2:].split()[:-1]]
    if len(x)==1: goals.append(x[0]); continue
    f=[z for z in x if z<0]
    if len(f)!=1: continue
    f=-f[0]
    if f<=NF:
        if all(NP<z<=NQ for z in x if z>0): sup[f]=[z for z in x if z>0]
    elif f<=NP:
        if len(x)==2 and 0<x[0]<=NF: pre[f].append(x[0])
    elif f<=NQ and len(x)==2 and NF<x[0]<=NP: qa[f]=x[0]
add=collections.defaultdict(list)
for f,qs in sup.items():
    for q in qs: add[qa[q]].append((f,q))
print('facts with suppliers',len(sup),'goals',len(goals),'supplier vars',len(qa))
# planning task
L=open('p09.txt').read().split('\n'); n,m,T,P=map(int,L[0].split()); E=[tuple(map(int,z.split())) for z in L[1:m+1]]; rt=list(map(int,L[m+1].split())); OD=[tuple(map(int,z.split())) for z in L[m+2:m+2+P]]
arcs=[(a,b,c) for a,b,c in E]+[(b,a,c) for a,b,c in E]
# drives of the file: components
dr=[(pre[a][0] if pre[a] else None,add[a][0][0],cost[a],a) for a in range(NF+1,ND+1)]
assert all(len(add[a])==1 and len(pre[a])<=1 for *_,a in dr)
par={}
def fd(x):
    while par.setdefault(x,x)!=x: par[x]=par[par[x]]; x=par[x]
    return x
for u,v,_,_ in dr:
    if u: par[fd(u)]=fd(v)
comp=collections.defaultdict(list)
for d in dr: comp[fd(d[1])].append(d)
print('drive components',[len(c) for c in comp.values()])
def wl(nodes,ar,root,rounds=40):
    col={v:int(v==root) for v in nodes}; I=collections.defaultdict(list);O=collections.defaultdict(list)
    for u,v,c in ar: O[u].append((c,v)); I[v].append((c,u))
    for _ in range(rounds):
        col={v:hash((col[v],tuple(sorted((c,col[u]) for c,u in O[v])),tuple(sorted((c,col[u]) for c,u in I[v])))) for v in nodes}
    return col
at={}; drv={}; used=set()
F=[wl({x for d in c for x in ((d[0] or 'R'),d[1])},[((d[0] or 'R'),d[1],d[2]) for d in c],'R') for c in comp.values()]; C=list(comp.values())
import functools
adj=collections.defaultdict(list)
for a,b,c in arcs: adj[a].append(b)
@functools.lru_cache(None)
def reach(r,ban):
    S={r}; st=[r]
    while st:
        for v in adj[st.pop()]:
            if v!=ban and v not in S: S.add(v); st.append(v)
    return S
for k in range(T):
    ar=[(a,b,c) for a,b,c in arcs if b!=rt[k] and a in reach(rt[k],b)]; print(len(ar),end=' '); col=wl(range(n),ar,rt[k]); inv=collections.defaultdict(list)
    for v,c in col.items(): inv[c].append(v)
    hit=[j for j in range(len(C)) if j not in used and sorted(F[j].values())==sorted(col.values())]; assert len(hit)==1,(k,hit); used.add(hit[0]); j=hit[0]
    amb=sum(len(v)>1 for v in inv.values()); print('truck',k,'matched, ambiguous places',amb); assert amb==0
    name={x:inv[c][0] for x,c in F[j].items()}
    for x,v in name.items():
        if x!='R': at[x]=(k,v)
    for u,v,c,a in C[j]: drv[(k,name[u or 'R'],name[v])]=a
# packages: goal fact g = at(p,dest); its suppliers are drops by truck t at dest, with in(p,t) among the preconditions
inn={}; atp={}; gd=collections.defaultdict(list)
for i,(o,d) in enumerate(OD): gd[d].append(i)
loc={}  # action -> (truck,place) or None
facts_cap=collections.Counter(f for a in range(ND+1,NP+1) for f in pre[a])
def tl(a): 
    r=[at[f] for f in pre[a] if f in at]; return r[0] if r else None
res=collections.defaultdict(list)
for a in range(ND+1,NP+1): res[a]=[f for f in pre[a] if f not in at]
addf={a:[f for f,_ in add[a]] for a in range(ND+1,NP+1)}
# facts: cap facts are added by actions of many packages; in(p,t) needed by >=500 drops; find package components by union over non-cap facts
big=sorted(facts_cap.items(),key=lambda z:-z[1])[:140]; print('most needed facts',[c for f,c in big if f not in at][:20],'...',[c for f,c in big if f not in at][95:115])
caps={f for f,c in facts_cap.items() if f not in at and c>2000}; print('capacity facts',len(caps))
p2={}
def g2(x):
    while p2.setdefault(x,x)!=x: p2[x]=p2[p2[x]]; x=p2[x]
    return x
for a in range(ND+1,NP+1):
    z=[f for f in res[a]+addf[a] if f not in caps]
    for f in z[1:]: p2[g2(f)]=g2(z[0])
PC=collections.defaultdict(set)
for f in list(p2): PC[g2(f)].add(f)
print('package components',sorted(len(v) for v in PC.values()))
comp2={}; G=set(goals); byc=collections.defaultdict(list)
for a in range(ND+1,NP+1):
    z=[f for f in res[a]+addf[a] if f not in caps]; byc[g2(z[0])].append(a)
# identify each component by destination (place where goal fact is dropped) and origin (pick without an at(p,l) precondition)
pick={}; drop={}
taken=set()
for c,acts in byc.items():
    fs=PC[c]; g=[f for f in fs if f in G]; assert len(g)==1
    # in-facts: needed by the suppliers of the goal
    infs=set(f for a in acts if g[0] in addf[a] for f in res[a] if f not in caps); assert len(infs)==T,len(infs)
    dest={tl(a)[1] for a in acts if g[0] in addf[a] and tl(a)}; assert len(dest)==1; dest=dest.pop()
    it={f:{tl(a)[0] for a in acts if f in res[a] and tl(a)} for f in infs}; assert all(len(v)==1 for v in it.values()); it={f:v.pop() for f,v in it.items()}
    picks=[a for a in acts if any(f in infs for f in addf[a])]; drops=[a for a in acts if any(f in infs for f in res[a])]
    org={tl(a)[1] for a in picks if tl(a) and not [f for f in res[a] if f not in caps]}; assert len(org)==1,org; org=org.pop()
    i=[i for i in gd[dest] if OD[i][0]==org and i not in taken]; assert i,(org,dest); i=i[0]; taken.add(i)
    for a in picks:
        t=it[[f for f in addf[a] if f in infs][0]]; l=tl(a)[1] if tl(a) else rt[t]; pick.setdefault((i,t,l),[]).append(a)
    for a in drops:
        t=it[[f for f in res[a] if f in infs][0]]; l=tl(a)[1] if tl(a) else rt[t]; drop.setdefault((i,t,l),[]).append(a)
print('packages matched',len(taken),'pick/drop actions',sum(map(len,pick.values())),sum(map(len,drop.values())))
# plan
S=open(sys.argv[1]).read().split('\n'); IN=[list(map(int,z.split())) for z in S[1:T+1]]; PL=[tuple(map(int,z.split())) for z in S[T+1:T+1+P]]
nb=collections.defaultdict(list)
for a,b,c in arcs: nb[a].append((b,c))
chosen=[]
for k in range(T):
    seen={rt[k]}; h=[(c,rt[k],v) for v,c in nb[rt[k]] if IN[k][v]]; heapq.heapify(h)
    while h:
        c,u,v=heapq.heappop(h)
        if v in seen: continue
        seen.add(v); chosen.append(drv[(k,u,v)])
        for w,c2 in nb[v]:
            if IN[k][w] and w not in seen: heapq.heappush(h,(c2,v,w))
    assert len(seen)==sum(IN[k])
def choose(d,key): # the variant that needs no capacity fact that has to be earned
    return min(d[key],key=lambda a:sum((f in caps)*(2 if f not in earned else 1) for f in pre[a]))
earned=set()
for key,A in pick.items():
    for a in A:
        if not any(f in caps for f in pre[a]): earned|={f for f in addf[a] if f in caps}
print('capacity facts earned by a first pickup',len(earned))
for i,(t,l,b) in enumerate(PL):
    o,d=OD[i]
    chosen+=[choose(pick,(i,t,o))]
    if b<0: chosen.append(choose(drop,(i,t,d)))
    else: chosen+=[choose(drop,(i,t,l)),choose(pick,(i,b,l)),choose(drop,(i,b,d))]
ch=set(chosen); tot=sum(cost[a] for a in ch); print('plan actions',len(ch),'cost',tot)
have={}; order=[]; done=set(); prog=True
while prog:
    prog=False
    for a in chosen:
        if a in done or not all(f in have for f in pre[a]): continue
        done.add(a); order.append(a); prog=True
        for f,q in add[a]:
            if f not in have: have[f]=q
print('applied',len(done),'goals reached',sum(g in have for g in goals))
assert len(done)==len(ch) and all(g in have for g in goals)
pos={f:i for i,f in enumerate(have)}
T1=set(have)|ch|set(have.values())
open(sys.argv[2],'w').write(' '.join(str(v if v in T1 else -v) for v in range(1,NQ+1))+'\n')
