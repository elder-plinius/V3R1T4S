"""Independent criterion audit, first written from claim.md/reduction.md only.
Definition: literal edges 01,03,04,05,13,14,15,23,24,25; twelve
injective copies partition all unordered pairs on 0..15.  No author modules.
"""
import itertools as it, json, hashlib, gzip, sys, time, pickle
from pathlib import Path
ROOT=Path(__file__).resolve().parent
START=time.monotonic(); LAST=START
COUNTS={}; LIVE={}
def checkpoint(stage, **kw):
    global LAST
    now=time.monotonic()
    if now-LAST>90 or kw.pop('force',False):
        (ROOT/'checkpoint.json').write_text(json.dumps({'stage':stage,'elapsed':now-START,'counts':COUNTS,**kw},sort_keys=True))
        (ROOT/'full-state.pickle').write_bytes(pickle.dumps(LIVE,protocol=4))
        LAST=now

def edge(a,b): return tuple(sorted((a,b)))
PAIRS=list(it.combinations(range(8),2)); EIDX={e:i for i,e in enumerate(PAIRS)}
def normgraphs():
    # The root has exactly the three prescribed neighbors; sequential filling
    # enumerates every remaining possible edge once, and only degree-3 graphs.
    adj=[set() for _ in range(8)]
    for v in [1,2,3]: adj[0].add(v); adj[v].add(0)
    out=[]
    def fill(v):
        if v==8:
            assert all(len(a)==3 for a in adj)
            out.append(tuple((a,b) for a,b in PAIRS if b in adj[a]));return
        need=3-len(adj[v]); candidates=[w for w in range(v+1,8) if len(adj[w])<3]
        if need<0 or need>len(candidates):return
        for comb in it.combinations(candidates,need):
            for w in comb:adj[v].add(w);adj[w].add(v)
            fill(v+1)
            for w in comb:adj[v].remove(w);adj[w].remove(v)
    fill(1);return out

def canonical(g):
    adj=[set() for _ in range(8)]
    for a,b in g:adj[a].add(b);adj[b].add(a)
    best=None
    for root in range(8):
        for ns in it.permutations(adj[root]):
            for rest in it.permutations(set(range(8))-{root}-adj[root]):
                order=(root,)+ns+rest; inv={old:new for new,old in enumerate(order)}
                mapped=tuple(sorted(edge(inv[a],inv[b]) for a,b in g))
                if best is None or mapped<best:best=mapped
    return best

def local_rows(g):
    forbidden=set(g); missing=[e for e in PAIRS if e not in forbidden]
    columns=[('pair',i) for i in range(12)]+[('low',v) for v in range(8)]+[('edge',e) for e in missing]
    cidx={c:i for i,c in enumerate(columns)}; rows=[]
    for k,(p,q) in enumerate(g):
        for r in [-1]+[v for v in range(8) if v not in (p,q)]:
            avail=[v for v in range(8) if v not in (p,q,r)]
            for size in range(4):
                for bs in it.combinations(avail,size):
                    cross=[edge(a,b) for a in ((p,q) if r<0 else (p,q,r)) for b in bs]
                    if any(e in forbidden for e in cross):continue
                    cs=[('pair',k)]+[('low',b) for b in bs]+([] if r<0 else [('low',r)])+[('edge',e) for e in cross]
                    mask=sum(1<<cidx[c] for c in cs)
                    assert mask.bit_count()==len(cs)
                    rows.append((k,r,bs,mask))
    return rows,len(columns)

def h_solutions(g):
    rows,nc=local_rows(g); domains=[[] for _ in range(nc)]
    for ix,row in enumerate(rows):
        for c in range(nc):
            if row[3]>>c&1:domains[c].append(ix)
    full=(1<<nc)-1; solutions=[]; nodes=0; frames=[]; LIVE.update(H_graph=g,H_solutions=solutions,H_stack=frames)
    def dfs(used, chosen):
        nonlocal nodes
        nodes+=1
        if nodes%2000==0:checkpoint('H',nodes=nodes)
        if used==full:
            sol=tuple(sorted((rows[i][0],rows[i][1],rows[i][2]) for i in chosen))
            assert len(sol)==12
            t=sum(r>=0 for k,r,bs in sol)
            assert sum(len(bs) for k,r,bs in sol)==8-t
            assert sum((2+(r>=0))*len(bs) for k,r,bs in sol)==16
            assert sum(len(bs) for k,r,bs in sol if r>=0)==2*t and t<=2
            solutions.append(sol);return
        best=None
        for c in range(nc):
            if used>>c&1:continue
            opts=[ix for ix in domains[c] if rows[ix][3]&used==0]
            if best is None or len(opts)<len(best):best=opts
            if not best:break
        frame={'used':used,'chosen':chosen,'remaining':best[:]};frames.append(frame)
        while frame['remaining']:
            ix=frame['remaining'].pop(0);dfs(used|rows[ix][3],chosen+(ix,))
        frames.pop()
    dfs(0,())
    assert len(solutions)==len(set(solutions))
    return rows,solutions,nodes

def signatures(g,skeleton):
    # Enumerate exactly five distinct blocks; each low occurrence has one role.
    neighA=[sum(1<<b for b in bs) for k,r,bs in skeleton]
    neighB=[sum(1<<v for v in ((g[k][0],g[k][1]) if r<0 else (g[k][0],g[k][1],r))) for k,r,bs in skeleton]
    out=[]
    for blocks in it.combinations(range(12),5):
        for assignment in range(32):
            covered=0;am=0;bm=0
            for pos,k in enumerate(blocks):
                if assignment>>pos&1:
                    if skeleton[k][1]>=0:break
                    am|=1<<k;nb=neighA[k]
                else:bm|=1<<k;nb=neighB[k]
                if covered&nb:break
                covered|=nb
            else:
                if covered==255:
                    assert am # five B occurrences imply at least ten H edges
                    out.append((am,bm))
    assert len(out)==len(set(out))
    return sorted(out)

def l_exhaust(skeleton,sigs):
    Agoal=sum(1<<k for k,r,bs in skeleton if r<0)
    caps=[3-len(bs) for k,r,bs in skeleton]
    ns=len(sigs); compatible=[]; byA=[0]*12
    for i,(a,b) in enumerate(sigs):
        for k in range(12):
            if a>>k&1:byA[k]|=1<<i
        compatible.append(sum(1<<j for j,(c,d) in enumerate(sigs) if (a&d).bit_count()+(c&b).bit_count()==1))
    nodes=0;dead={'no_candidates':0,'too_few_A':0,'eight_bad':0}; completions=0;frames=[];LIVE.update(L_skeleton=skeleton,L_signatures=sigs,L_stack=frames,L_dead=dead)
    def dfs(used,rem,eligible,chosen):
        nonlocal nodes,completions
        nodes+=1
        if nodes%2000==0:checkpoint('L',nodes=nodes)
        if len(chosen)==8:
            if used==Agoal and not any(rem):completions+=1
            else:dead['eight_bad']+=1
            return
        if (Agoal&~used).bit_count()<8-len(chosen):dead['too_few_A']+=1;return
        # Literal filters, including pair compatibility and all capacities.
        valid=0;todo=eligible
        while todo:
            bit=todo&-todo;todo-=bit;i=bit.bit_length()-1;a,b=sigs[i]
            if not a&used and all(not (b>>k&1) or rem[k]>0 for k in range(12)):valid|=bit
        choice=None
        for k in range(12):
            if (Agoal&~used)>>k&1:
                dom=valid&byA[k]
                if choice is None or dom.bit_count()<choice.bit_count():choice=dom
        if not choice:dead['no_candidates']+=1;return
        frame={'used':used,'rem':rem,'eligible':eligible,'chosen':chosen,'remaining':choice};frames.append(frame)
        while frame['remaining']:
            bit=frame['remaining']&-frame['remaining'];frame['remaining']-=bit;i=bit.bit_length()-1;a,b=sigs[i]
            dfs(used|a,tuple(rem[k]-((b>>k)&1) for k in range(12)),valid&compatible[i],chosen+(i,))
        frames.pop()
    dfs(0,tuple(caps),(1<<ns)-1,())
    return nodes,dead,completions

def main():
    literal={(0,1),(0,3),(0,4),(0,5),(1,3),(1,4),(1,5),(2,3),(2,4),(2,5)}
    assert literal=={(0,1)}|{edge(a,b) for a in range(3) for b in range(3,6)}
    degrees=[sum(v in e for e in literal) for v in range(6)]
    assert degrees==[4,4,3,3,3,3]
    assert [(h,l) for h in range(4) for l in range(6) if 4*h+3*l==15]==[(0,5),(3,1)]
    ng=normgraphs(); gs=sorted(set(canonical(g) for g in ng))
    COUNTS.update(normalized_cubic=len(ng),cubic_classes=len(gs));print(json.dumps(COUNTS),flush=True)
    hdata=[];LIVE.update(graphs=gs,H_completed=hdata)
    for gid,g in enumerate(gs):
        rows,sols,nodes=h_solutions(g);hdata.append({'graph':g,'solutions':sols,'nodes':nodes,'rows':len(rows)})
        print(json.dumps({'H_graph':gid,'rows':len(rows),'states':nodes,'solutions':len(sols)}),flush=True)
        checkpoint('H',force=True,graph=gid)
    (ROOT/'independent-H.json').write_text(json.dumps(hdata,separators=(',',':')))
    total_s=total_nodes=solutions=0; dead={}; lens=[];LIVE['L_completed']=lens
    for gid,h in enumerate(hdata):
        for sk in h['solutions']:
            sigs=signatures(h['graph'],sk);nodes,ds,sol=l_exhaust(sk,sigs)
            total_s+=len(sigs);total_nodes+=nodes;solutions+=sol
            for k,v in ds.items():dead[k]=dead.get(k,0)+v
            lens.append({'graph':gid,'skeleton':sk,'signatures':sigs,'nodes':nodes,'dead':ds,'completions':sol})
            checkpoint('L',force=True,skeletons=len(lens),L_nodes=total_nodes)
    (ROOT/'independent-L.json').write_text(json.dumps(lens,separators=(',',':')))
    COUNTS.update(H_states=sum(h['nodes'] for h in hdata),H_skeletons=len(lens),L_signatures=total_s,L_states=total_nodes,L_completions=solutions,L_dead=dead)
    checkpoint('complete',force=True)
    print(json.dumps(COUNTS,sort_keys=True),flush=True)
    assert solutions==0
    print('INDEPENDENT MATHEMATICAL EXHAUSTION PASS',flush=True)
if __name__=='__main__':main()

