"""Independent exhaustive semantic audit of the n6 H projection artifacts.

Rows are reconstructed by mapping the ten literal Table 1 edges, with fresh
distinct L placeholders. No search code is imported. A tree is accepted as
complete only when every branch domain and all six cubic-model roots close.
"""
import argparse,collections,datetime,hashlib,itertools,json,time
from pathlib import Path

R=Path(__file__).resolve().parents[1]
P=R/'attempts/reduction/result'
PAIRS=list(itertools.combinations(range(8),2))
LITERAL=[(5,1),(5,2),(5,0),(4,1),(4,2),(4,0),(3,1),(3,2),(3,0),(1,0)]

def pair(a,b):return (a,b) if a<b else (b,a)

def normalized_cubics():
    # Independent adjacency-row enumeration. Previous rows have already
    # determined each degree contribution from smaller labeled vertices.
    adjacency=[set() for _ in range(8)]
    for w in (1,2,3):adjacency[0].add(w);adjacency[w].add(0)
    def visit(v):
        if v==8:
            if all(len(s)==3 for s in adjacency):
                yield frozenset((a,b) for a in range(8) for b in adjacency[a] if a<b)
            return
        need=3-len(adjacency[v])
        possible=[w for w in range(v+1,8) if len(adjacency[w])<3]
        if need<0 or need>len(possible):return
        for chosen in itertools.combinations(possible,need):
            for w in chosen:adjacency[v].add(w);adjacency[w].add(v)
            # Every later vertex must be able to reach degree three using
            # the still unexamined later adjacency rows.
            feasible=all(len(adjacency[w])<=3 and len(adjacency[w])+sum(len(adjacency[z])<3 for z in range(v+1,8) if z!=w)>=3 for w in range(v+1,8))
            if feasible:yield from visit(v+1)
            for w in chosen:adjacency[v].remove(w);adjacency[w].remove(v)
    yield from visit(1)

def isomorphic(a,b):
    aa=[{w for w in range(8) if pair(v,w) in a} for v in range(8)]
    bb=[{w for w in range(8) if pair(v,w) in b} for v in range(8)]
    mapping={};used=set()
    def extend():
        if len(mapping)==8:return True
        v=max((v for v in range(8) if v not in mapping),key=lambda v:(len(aa[v]&mapping.keys()),-v))
        for w in range(8):
            if w in used:continue
            if any((x in aa[v])!=(y in bb[w]) for x,y in mapping.items()):continue
            mapping[v]=w;used.add(w)
            if extend():return True
            used.remove(w);del mapping[v]
        return False
    return extend()

def graph_audit():
    data=json.loads((P/'graphs.json').read_text())
    reps=[frozenset(tuple(e) for e in g['F_edges']) for g in data['graphs']]
    for g,edges in zip(data['graphs'],reps):
        assert len(edges)==12 and all(sum(v in e for e in edges)==3 for v in range(8))
        assert all(0<=a<b<8 for a,b in edges)
        assert sum(1<<PAIRS.index(e) for e in edges)==g['F_mask']
    for i,a in enumerate(reps):
        assert not any(isomorphic(a,b) for b in reps[:i]),'duplicate isomorphism class'
    counts=[0]*len(reps);seen=set()
    for edges in normalized_cubics():
        assert edges not in seen;seen.add(edges)
        matches=[i for i,g in enumerate(reps) if isomorphic(edges,g)]
        assert len(matches)==1,'missing or duplicated cubic class'
        counts[matches[0]]+=1
    assert len(seen)==data['normalized_graph_count']
    assert counts==[g['normalized_count'] for g in data['graphs']]
    return data,{'normalized_cubic_graphs':len(seen),'cubic_classes':len(reps),'normalized_counts':counts}

def rebuild_rows(fi,graph):
    edges=sorted(tuple(e) for e in graph['F_edges'])
    remaining=sorted(set(PAIRS)-set(edges))
    labels=([('block',i) for i in range(12)]+[('low',v) for v in range(8)]+[('HH',*e) for e in remaining])
    lookup={x:i for i,x in enumerate(labels)}
    expected={}
    for ei,(a,b) in enumerate(edges):
        for third in [None]+[v for v in range(8) if v not in (a,b)]:
            for size in range(4):
                available=sorted(set(range(8))-{a,b,third})
                for bs in itertools.combinations(available,size):
                    # Complete the graph map using distinct formal L hosts.
                    c=8 if third is None else third
                    fresh=9 if third is None else 8
                    image=[a,b,c]+list(bs)+list(range(fresh,fresh+3-size))
                    assert len(image)==len(set(image))==6
                    hh={pair(image[u],image[v]) for u,v in LITERAL if image[u]<8 and image[v]<8}
                    assert (a,b) in hh
                    hh.remove((a,b))
                    if hh&set(edges):continue
                    columns={lookup[('block',ei)]}|{lookup[('low',v)] for v in image[2:] if v<8}|{lookup[('HH',*e)] for e in hh}
                    key=(ei,third,bs)
                    expected[key]=sum(1<<i for i in columns)
    saved=json.loads((P/('rows-F%d.json'%fi)).read_text())
    assert saved['F_index']==fi and saved['F_mask']==graph['F_mask']
    asserted=[]
    for rid,row in enumerate(saved['rows']):
        assert row['row_id']==rid
        key=(row['edge_index'],row['third_A_H'],tuple(row['B_H']))
        assert row['pair']==list(edges[key[0]])
        assert key in expected and row['mask']==expected[key]
        assert row['columns']==[i for i in range(36) if row['mask']>>i&1]
        asserted.append(key)
    assert len(asserted)==len(set(asserted))==len(expected) and set(asserted)==expected.keys(),'incomplete row domain'
    return saved

class Cursor:
    def __init__(self,family,position=None):
        self.files=sorted(P.glob(family+'-*.jsonl'))
        self.index,self.offset=position or (0,0)
        self.file=None
    def __iter__(self):return self
    def __next__(self):
        while self.index<len(self.files):
            if self.file is None:
                self.file=self.files[self.index].open('rb');self.file.seek(self.offset)
            line=self.file.readline()
            if line:
                self.offset=self.file.tell();return json.loads(line)
            self.file.close();self.file=None;self.index+=1;self.offset=0
        raise StopIteration
    def position(self):return [self.index,self.offset]

def input_hashes():
    result={}
    for file in sorted(P.glob('*')):
        if not file.is_file():continue
        h=hashlib.sha256()
        with file.open('rb') as f:
            while chunk:=f.read(1024*1024):h.update(chunk)
        result[file.name]=h.hexdigest()
    return result

def bits(mask):
    while mask:
        bit=mask&-mask;yield bit.bit_length()-1;mask-=bit

def column_bits(rows):
    cols=[0]*36
    for row in rows:
        for col in row['columns']:cols[col]|=1<<row['row_id']
    return cols

def without_conflicts(active,mask,cols):
    excluded=0
    for col in bits(mask):excluded|=cols[col]
    return active&~excluded

def semantic_audit(graphs,allow_prefix=False):
    cp=json.loads((P/'checkpoint.json').read_text())
    full=(1<<36)-1;stack=[];fi=0;root_closed=False;rows=None;cols=None
    state_path=R/'gates/H-audit-state.json';hashes=input_hashes();auditor_hash=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    saved=json.loads(state_path.read_text()) if state_path.exists() else None
    if saved and saved.get('input_hashes')==hashes and saved.get('auditor_sha256')==auditor_hash:
        stack=saved['stack'];fi=saved['fi'];root_closed=saved['root_closed']
        nodes=saved['nodes'];branches=saved['branches'];solutions=saved['solutions']
        counts=collections.Counter({tuple(map(int,k.split('/'))):v for k,v in saved['counts'].items()})
        tree=Cursor('H-tree',saved['tree_position']);skeletons=Cursor('skeletons',saved['skeleton_position'])
        if stack:rows=rebuild_rows(fi,graphs[fi])['rows'];cols=column_bits(rows)
    else:
        tree=Cursor('H-tree');skeletons=Cursor('skeletons');counts=collections.Counter();nodes=branches=solutions=0
    def save_audit():
        snapshot={'format':'independent-H-audit-v1','input_hashes':hashes,'auditor_sha256':auditor_hash,'tree_position':tree.position(),'skeleton_position':skeletons.position(),'fi':fi,'root_closed':root_closed,'stack':stack,'nodes':nodes,'branches':branches,'solutions':solutions,'counts':{'%d/%d'%k:v for k,v in counts.items()},'utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
        tmp=state_path.with_suffix('.tmp');tmp.write_text(json.dumps(snapshot)+'\n');tmp.replace(state_path)
    lastsave=time.monotonic()
    for event in tree:
        what=event['event']
        if what=='open':
            assert event['node']==nodes and event['F_index']==fi
            if not stack:
                assert not root_closed and event['parent'] is None and event['entered_row'] is None and event['used']==0
                manifest=rebuild_rows(fi,graphs[fi]);rows=manifest['rows'];cols=column_bits(rows);selected=[];active=(1<<len(rows))-1
            else:
                parent=stack[-1];domain=parent['domain'];cursor=parent['cursor']
                assert domain is not None and cursor<len(domain)
                rid=domain[cursor];parent['cursor']+=1
                assert event['parent']==parent['node'] and event['entered_row']==rid
                assert not parent['used']&rows[rid]['mask']
                assert event['used']==parent['used']|rows[rid]['mask']
                selected=parent['selected']+[rid]
                active=without_conflicts(parent['active'],rows[rid]['mask'],cols)
            stack.append({'node':nodes,'used':event['used'],'active':active,'selected':selected,'domain':None,'cursor':0,'leaf':False})
            nodes+=1
        elif what=='branch':
            node=stack[-1];col=event['column']
            assert event['node']==node['node'] and node['domain'] is None and node['used']!=full
            assert 0<=col<36 and not node['used']>>col&1
            domain=list(bits(node['active']&cols[col]))
            assert event['candidate_row_ids']==domain,'branch omission or repetition'
            node['domain']=domain;branches+=len(domain)
        elif what=='dead':
            node=stack[-1]
            assert event['node']==node['node'] and node['domain']==[] and not node['leaf']
            node['leaf']=True
        elif what=='solution':
            node=stack[-1];assert node['used']==full and node['domain'] is None and not node['leaf']
            assert event['node']==node['node'] and event['skeleton_id']==solutions
            skeleton=next(skeletons)
            assert skeleton['skeleton_id']==solutions and skeleton['F_index']==fi and skeleton['chosen_row_ids']==node['selected']
            chosen=sorted((rows[i] for i in node['selected']),key=lambda r:r['edge_index'])
            assert len(chosen)==12
            blocks=[{k:r[k] for k in ['edge_index','pair','third_A_H','B_H']} for r in chosen]
            assert skeleton['blocks']==blocks
            t=sum(b['third_A_H'] is not None for b in blocks)
            sy=sum(len(b['B_H']) for b in blocks);sxy=sum(len(b['B_H']) for b in blocks if b['third_A_H'] is not None)
            assert (skeleton['t'],skeleton['sum_y'],skeleton['sum_xy'])==(t,sy,sxy)
            assert sy==8-t and sxy==2*t and t<=2
            counts[(fi,t)]+=1;solutions+=1;node['leaf']=True
        elif what=='close':
            node=stack[-1];assert event['node']==node['node']
            assert node['leaf'] or (node['domain'] and node['cursor']==len(node['domain']))
            stack.pop()
            if not stack:root_closed=True
        elif what=='F_complete':
            assert event['F_index']==fi and not stack and root_closed
            fi+=1;root_closed=False
        else:raise AssertionError('unknown tree event')
        if time.monotonic()-lastsave>45:
            save_audit()
            lastsave=time.monotonic()
    assert next(skeletons,None) is None,'unreferenced skeleton'
    complete=not stack and not root_closed and fi==len(graphs)
    if not allow_prefix:assert complete and cp['complete'] and cp['phase']=='H_complete_L_pending'
    assert nodes==cp['next_node_id'] and solutions==cp['skeleton_count'] and fi==cp['F_index']
    assert {'%d/%d'%k:v for k,v in counts.items()}==cp['counts_by_F_t']
    save_audit()
    return {'H_complete':complete,'closed_F':fi,'nodes':nodes,'branches':branches,'skeletons':solutions,'counts_by_F_t':{'%d/%d'%k:v for k,v in counts.items()},'L_complete':False,'scope':'H projection only; no nonexistence proof'}

def main():
    p=argparse.ArgumentParser();p.add_argument('--graphs-only',action='store_true');p.add_argument('--allow-prefix',action='store_true');a=p.parse_args()
    data,stats=graph_audit()
    if not a.graphs_only:stats.update(semantic_audit(data['graphs'],a.allow_prefix))
    stats.update(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),verdict='VERIFIED_H_INPUTS' if a.graphs_only else 'VERIFIED_H_SEMANTICS')
    file=R/'gates'/('H-graphs-audit.json' if a.graphs_only else 'H-semantic-audit.json')
    file.write_text(json.dumps(stats,indent=2)+'\n');print(json.dumps(stats,sort_keys=True))
if __name__=='__main__':main()
