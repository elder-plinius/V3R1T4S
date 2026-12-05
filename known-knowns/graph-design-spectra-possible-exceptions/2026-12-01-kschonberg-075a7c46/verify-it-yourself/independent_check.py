"""Independent checker written before opening author-checkers/.
Definition quoted from claim.md:
"host vertices 0..15; every host pair must occur exactly once. Graph n10
has zero-based edges {(0,1),(0,2),(0,3),(0,5),(1,2),(1,3),(1,4),
(2,3),(2,4),(3,4)}. Thus it is a K4 on roles 0..3, roof 4 adjacent
to roles 1,2,3, and leaf 5 adjacent to role 0."
This script accepts the claim directory as its only argument. It does not import
or execute author code. Connected census completeness uses the published count;
all representatives and disconnected completion are checked independently.
"""
import collections
import hashlib
import itertools as it
import json
from pathlib import Path
import sys
import time

BASE = Path(sys.argv[1]).resolve()
OUT = Path(__file__).resolve().parent
START = time.monotonic()
RESULT = {}

def require(ok, message):
    if not ok:
        raise AssertionError(message)

def note(key, value):
    RESULT[key] = value
    print(key, json.dumps(value, sort_keys=True), flush=True)
    (OUT / 'progress.json').write_text(json.dumps(RESULT, indent=2)+'\n')

def edges(n):
    return list(it.combinations(range(n), 2))

def adjacency(n, es):
    a = [set() for _ in range(n)]
    for u,v in es:
        require(0 <= u < v < n, 'non-simple/canonical graph edge')
        require(v not in a[u], 'duplicate graph edge')
        a[u].add(v); a[v].add(u)
    return a

def components(a):
    left = set(range(len(a))); result = []
    while left:
        todo=[min(left)]; found=set(todo)
        while todo:
            u=todo.pop()
            for v in a[u]-found:
                found.add(v); todo.append(v)
        left -= found; result.append(found)
    return result

def signatures(a):
    result=[]
    for root in range(len(a)):
        dist={root:0}; todo=collections.deque([root])
        while todo:
            u=todo.popleft()
            for v in a[u]:
                if v not in dist:
                    dist[v]=dist[u]+1; todo.append(v)
        shells=tuple(sum(x==k for x in dist.values()) for k in range(len(a)))
        tri=sum(v in a[u] for u,v in it.combinations(a[root],2))
        square=sum(len(a[u]&a[v])-1 for u,v in it.combinations(a[root],2))
        result.append((len(a[root]),shells,tri,square))
    return result

def iso(a,b):
    if len(a)!=len(b): return False
    sa,sb=signatures(a),signatures(b)
    if collections.Counter(sa)!=collections.Counter(sb): return False
    mapping={}; used=set()
    def visit():
        if len(mapping)==len(a): return True
        best=None; choices=None
        for u in range(len(a)):
            if u in mapping: continue
            cand=[v for v in range(len(b)) if v not in used and sa[u]==sb[v]
                  and all(((x in a[u]) == (y in b[v])) for x,y in mapping.items())]
            if not cand: return False
            if choices is None or len(cand)<len(choices):
                best=u; choices=cand
        for v in choices:
            mapping[best]=v; used.add(v)
            if visit(): return True
            used.remove(v); del mapping[best]
        return False
    return visit()

def all_small_connected(n):
    # Every labeled degree-three graph is generated once: finish the smallest
    # unfinished vertex by choosing all its remaining neighbors among larger
    # unfinished vertices. Only an impossible residual degree causes pruning.
    a=[set() for _ in range(n)]; reps=[]; labeled=0
    def rec(v):
        nonlocal labeled
        while v<n and len(a[v])==3: v+=1
        if v==n:
            labeled+=1
            if len(components(a))==1 and not any(iso(a,b) for b in reps):
                reps.append([set(s) for s in a])
            return
        need=3-len(a[v]); available=[w for w in range(v+1,n) if len(a[w])<3]
        for subset in it.combinations(available,need):
            for w in subset: a[v].add(w); a[w].add(v)
            if all(3-len(a[w]) <= sum(len(a[z])<3 and z not in a[w]
                       for z in range(v+1,n) if z!=w) for w in range(v+1,n)):
                rec(v+1)
            for w in subset: a[v].remove(w); a[w].remove(v)
    rec(0)
    return reps,labeled

def union_graph(parts):
    out=[]; offset=0
    for a in parts:
        out.extend({offset+v for v in s} for s in a); offset+=len(a)
    return out

def read_g6(line):
    values=[ord(c)-63 for c in line.strip()]
    require(values and values[0]==12 and len(values)==12, 'unexpected graph6 order/length')
    bits=[(value>>k)&1 for value in values[1:] for k in range(5,-1,-1)]
    require(len(bits)==66, 'graph6 bit length')
    pairs=[(u,v) for v in range(1,12) for u in range(v)]
    return sorted(p for p,bit in zip(pairs,bits) if bit)

def check_models():
    literal={(0,1),(0,2),(0,3),(0,5),(1,2),(1,3),(1,4),(2,3),(2,4),(3,4)}
    g=adjacency(6,sorted(literal))
    require([len(s) for s in g]==[4,4,4,4,3,1], 'literal graph degrees')
    require(set(it.combinations(range(4),2)) <= literal, 'literal K4')
    # A known injective copy is accepted; a repeated image is rejected.
    def valid_copy(images):
        return len(images)==6 and len(set(images))==6 and all(0<=x<16 for x in images)
    require(valid_copy([0,1,2,3,4,5]) and not valid_copy([0,1,2,3,4,4]), 'definition fixture')
    models=json.loads((BASE/'object/cubic-models.json').read_text())
    require(len(models)==94, 'model count')
    graphs=[adjacency(12,m['edges']) for m in models]
    require(all(all(len(s)==3 for s in a) for a in graphs),'noncubic model')
    for j,a in enumerate(graphs):
        require(not any(iso(a,b) for b in graphs[:j]), 'isomorphic duplicate models')
    source=(BASE/'sources/cub12.g6').read_bytes()
    record=json.loads((BASE/'sources/cubic-source-record.json').read_text())
    require(hashlib.sha256(source).hexdigest()==record['sha256'], 'census source hash')
    census=[read_g6(line) for line in source.decode().splitlines() if line]
    require(len(census)==85,'connected census source count')
    connected=[i for i,a in enumerate(graphs) if len(components(a))==1]
    require(len(connected)==85,'connected model count')
    require(all(sorted(models[i]['edges'])==[list(e) for e in census[models[i]['source_index']]] for i in connected), 'census/model mismatch')
    require({models[i]['source_index'] for i in connected}==set(range(85)), 'missing census source index')
    small={}; labeled={}
    for n in (4,6,8):
        small[n],labeled[n]=all_small_connected(n)
    expected=[]
    expected.extend(union_graph((small[4][0],a)) for a in small[8])
    expected.extend(union_graph((a,b)) for i,a in enumerate(small[6]) for b in small[6][i:])
    expected.append(union_graph((small[4][0],)*3))
    disconnected=[a for a in graphs if len(components(a))>1]
    require(len(expected)==9 and len(disconnected)==9, 'disconnected model count')
    require(all(sum(iso(a,b) for b in disconnected)==1 for a in expected),'disconnected coverage')
    note('models',{'total':len(models),'connected':len(connected),'disconnected':len(disconnected),
                   'small_connected':{n:len(v) for n,v in small.items()},'small_labeled':labeled})
    return models

def check_cases(models):
    cases=[json.loads(s) for s in (BASE/'object/cases.jsonl').read_text().splitlines()]
    require([c['id'] for c in cases]==list(range(1,len(cases)+1)), 'case ids')
    bymodel=collections.defaultdict(dict)
    for c in cases:
        idx=c['model_index']; require(0<=idx<len(models),'model index')
        ts=[tuple(t) for t in c['triangles']]
        require(len(ts)==16 and all(len(t)==3 and tuple(sorted(set(t)))==t for t in ts),'case triangle syntax')
        key=tuple(sorted(ts)); require(len(set(ts))==16,'duplicate case triangle')
        require(key not in bymodel[idx],'duplicate case')
        bymodel[idx][key]=c['id']
        incidence=[[i for i,t in enumerate(ts) if v in t] for v in range(12)]
        require(incidence==c['core'],'case incidence mismatch')
        require(all(len(q)==4 for q in incidence),'core size')
        covered=[e for t in ts for e in it.combinations(t,2)]
        needed=set(edges(12))-{tuple(e) for e in models[idx]['edges']}
        require(len(covered)==48 and set(covered)==needed,'case complement exact cover')
    counts=[]; search_states=0
    for idx,m in enumerate(models):
        required=sorted(set(edges(12))-{tuple(e) for e in m['edges']})
        eindex={e:i for i,e in enumerate(required)}
        triangles=[t for t in it.combinations(range(12),3) if all(e in eindex for e in it.combinations(t,2))]
        masks=[sum(1<<eindex[e] for e in it.combinations(t,2)) for t in triangles]
        incident=[[j for j,mask in enumerate(masks) if mask&(1<<i)] for i in range(48)]
        full=(1<<48)-1; found=set(); stack=[(full,())]
        while stack:
            remaining,chosen=stack.pop(); search_states+=1
            if not remaining:
                key=tuple(sorted(triangles[j] for j in chosen))
                require(key not in found,'independent cover enumeration duplicate')
                found.add(key); continue
            candidates=None
            for col in range(48):
                if remaining&(1<<col):
                    options=[j for j in incident[col] if masks[j]&remaining==masks[j]]
                    if candidates is None or len(options)<len(candidates): candidates=options
                    if not candidates: break
            for j in candidates:
                stack.append((remaining^masks[j],chosen+(j,)))
        require(found==set(bymodel[idx]),'triangle case coverage mismatch model '+str(idx)+': '+str((len(found),len(bymodel[idx]))))
        counts.append(len(found))
    note('cases',{'total':len(cases),'counts_by_model':counts,'exhaustive_search_states':search_states})
    return cases

def candidate_rows(core):
    hostpairs=edges(16); hindex={p:i for i,p in enumerate(hostpairs)}
    coreedges={e for q in core for e in it.combinations(q,2)}
    require(len(coreedges)==72,'core edge overlap')
    tuples=[]
    for b,q in enumerate(core):
        for head in q:
            tri=sorted(set(q)-{head})
            for roof in range(16):
                if roof in q: continue
                roofedges=[tuple(sorted((roof,t))) for t in tri]
                if any(e in coreedges for e in roofedges): continue
                for leaf in range(16):
                    if leaf in q or leaf==roof: continue
                    extra=tuple(sorted((head,leaf)))
                    if extra in coreedges: continue
                    row=(head,*tri,roof,leaf)
                    mask=(1<<(120+b))|sum(1<<hindex[e] for e in roofedges+[extra])
                    require(mask.bit_count()==5,'candidate edge overlap')
                    tuples.append((row,mask))
    tuples.sort()
    require(len({row for row,mask in tuples})==len(tuples),'candidate duplicate six tuple')
    full=sum(1<<i for i,e in enumerate(hostpairs) if e not in coreedges)|sum(1<<i for i in range(120,132))
    return [mask for row,mask in tuples],full

def check_tree(cases):
    nodes=[json.loads(s) for s in (BASE/'object/tree.jsonl').read_text().splitlines()]
    index={node['id']:node for node in nodes}
    require(len(index)==len(nodes),'duplicate state variable')
    ncases=len(cases)
    require(set(range(1,ncases+1))<=set(index),'missing root')
    require(all(n['id']>0 and 1<=n['case']<=ncases for n in nodes),'state syntax')
    postpos={node['id']:i for i,node in enumerate(nodes)}
    visited=set(); rows_total=0; branch_total=0; dead=0; depthmax=0
    for case in cases:
        masks,full=candidate_rows(case['core']); rows_total+=len(masks)
        incident=collections.defaultdict(list)
        for rid,mask in enumerate(masks):
            for col in range(132):
                if mask&(1<<col): incident[col].append(rid)
        stack=[(case['id'],0,0)]
        while stack:
            sid,used,depth=stack.pop(); depthmax=max(depthmax,depth)
            require(sid not in visited,'reused tree node')
            visited.add(sid); node=index[sid]
            require(node['case']==case['id'],'tree case crossing')
            require(used!=full,'successful exact cover pruned as tree state')
            col=node['column']
            require(isinstance(col,int) and col>=0 and full&(1<<col) and not used&(1<<col),'covered/nonexistent branch column')
            domain=[rid for rid in incident[col] if not masks[rid]&used]
            children=node['children']; declared=[x[0] for x in children]
            require(len(declared)==len(set(declared)) and set(declared)==set(domain),'incomplete branch domain at '+str(sid))
            if not children: dead+=1
            for rid,child in children:
                require(child in index and postpos[child]<postpos[sid],'missing/nonpostorder child')
                branch_total+=1
                stack.append((child,used|masks[rid],depth+1))
    require(visited==set(index),'unreachable tree node')
    require(max(index)==len(index) and set(index)==set(range(1,len(index)+1)), 'non-contiguous variable numbering')
    expected=[list(range(1,ncases+1))]+[[-node['id']]+[child for rid,child in node['children']] for node in nodes]
    text=(BASE/'object/n10-tree.cnf').read_text().splitlines()
    clauses=[]; header=None; pending=[]
    for line in text:
        if not line or line.startswith('c'): continue
        if line.startswith('p '):
            require(header is None and not clauses,'duplicate/misplaced CNF header'); header=line.split(); continue
        for token in line.split():
            value=int(token)
            if value==0: clauses.append(pending); pending=[]
            else: pending.append(value)
    require(not pending and header==['p','cnf',str(len(index)),str(len(expected))],'CNF header/clause termination')
    require(clauses==expected,'CNF clause mismatch')
    note('tree',{'states':len(nodes),'branches':branch_total,'dead_leaves':dead,'max_depth':depthmax,'candidate_rows':rows_total,'cnf_clauses':len(clauses)})
    return clauses,len(index)

def check_lrat(cnf,nvars):
    database={i+1:tuple(c) for i,c in enumerate(cnf)}
    previous=len(cnf); additions=0; hints_checked=0; deletions=0; empty=None
    for lineno,line in enumerate((BASE/'object/n10-tree.lrat').read_text().splitlines(),1):
        tokens=line.split()
        if not tokens or tokens[0]=='c': continue
        cid=int(tokens[0]); require(cid>previous,'LRAT nonincreasing record index')
        if len(tokens)>1 and tokens[1]=='d':
            require(tokens[-1]=='0','deletion terminator')
            for value in tokens[2:-1]:
                target=int(value); require(target in database,'delete unavailable clause'); del database[target]; deletions+=1
            previous=cid; continue
        numbers=[int(t) for t in tokens[1:]]
        first=numbers.index(0); clause=tuple(numbers[:first]); rest=numbers[first+1:]
        require(rest and rest[-1]==0 and 0 not in rest[:-1],'LRAT hint terminator')
        hints=rest[:-1]
        require(all(h>0 for h in hints),'non-RUP hint: unsupported RAT must fail')
        require(all(0<abs(x)<=nvars for x in clause),'LRAT clause variable')
        assignment={}
        for literal in clause:
            variable=abs(literal); truth=literal<0
            require(variable not in assignment or assignment[variable]==truth,'tautological LRAT clause outside expected scope')
            assignment[variable]=truth
        conflict=False
        for position,hint in enumerate(hints):
            require(hint in database,'LRAT unavailable antecedent')
            active=[]; satisfied=False
            for literal in database[hint]:
                value=assignment.get(abs(literal))
                if value is None: active.append(literal)
                elif value==(literal>0): satisfied=True; break
            require(not satisfied,'LRAT satisfied antecedent')
            require(len(active)<=1,'LRAT nonunit antecedent')
            hints_checked+=1
            if not active:
                require(position==len(hints)-1,'LRAT hints after conflict')
                conflict=True; break
            literal=active[0]; assignment[abs(literal)]=literal>0
        require(conflict,'LRAT addition lacks conflict')
        database[cid]=clause; previous=cid; additions+=1
        if not clause: empty=cid
    require(empty is not None and database.get(empty)==(),'missing final empty clause')
    note('lrat',{'additions':additions,'antecedents_checked':hints_checked,'deleted_clauses':deletions,'empty_clause':empty})

def main():
    hashes={str(p.relative_to(BASE)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(BASE.rglob('*')) if p.is_file() and 'author-checkers' not in p.parts}
    note('input_hashes',hashes)
    models=check_models(); cases=check_cases(models); cnf,nvars=check_tree(cases); check_lrat(cnf,nvars)
    note('elapsed_seconds',round(time.monotonic()-START,6)); note('independent_audit_pass',True)

if __name__=='__main__':
    try: main()
    except BaseException as exc:
        note('independent_audit_pass',False); note('failure',repr(exc)); raise

