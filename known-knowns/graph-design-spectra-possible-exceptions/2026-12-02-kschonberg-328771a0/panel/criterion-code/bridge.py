"""Independent audited-state-to-CNF and actual LRAT verification.
Written after independent.py from the literal definition; author source is used
only to learn the serialization. No author modules imported or executed.
"""
import gzip,hashlib,itertools as it,io,json,pickle,tarfile,time
from pathlib import Path,PurePosixPath
from independent import edge,local_rows,signatures,canonical
HERE=Path(__file__).resolve().parent
CLAIM=HERE.parent.parent/'claim'
T0=time.monotonic();LAST=T0;SNAP={}
def sha(b):return hashlib.sha256(b).hexdigest()
def save(force=False):
    global LAST
    if force or time.monotonic()-LAST>45:
        (HERE/'bridge-full-state.pickle').write_bytes(pickle.dumps(SNAP,protocol=4))
        (HERE/'bridge-checkpoint.json').write_text(json.dumps({'phase':SNAP['phase'],'elapsed':time.monotonic()-T0,'progress':SNAP.get('progress')},sort_keys=True))
        LAST=time.monotonic()
def unpack(base,chunks,logical):
    raw=[]
    for m in chunks:
        assert Path(m['name']).name==m['name'] and '\\' not in m['name']
        b=(base/m['name']).read_bytes();assert len(b)==m['compressed_bytes'] and sha(b)==m['compressed_sha256']
        b=gzip.decompress(b);assert len(b)==m['uncompressed_bytes']<=512000 and sha(b)==m['uncompressed_sha256'];raw.append(b)
    b=b''.join(raw);assert len(b)==logical['bytes'] and sha(b)==logical['sha256'];return b

def main():
    bundle=json.loads((CLAIM/'bundle.json').read_bytes());manifest=json.loads((CLAIM/'proof/proof-manifest.json').read_bytes())
    raw=unpack(CLAIM/'aux',bundle['aux']['chunks'],bundle['aux']['logical_object'])
    expected={m['name']:m for m in bundle['aux']['members']};members={}
    with tarfile.open(fileobj=io.BytesIO(raw)) as tf:
        for ent in tf:
            name=ent.name;assert ent.isfile() and name in expected and name not in members
            p=PurePosixPath(name);assert not p.is_absolute() and '..' not in p.parts and '\\' not in name
            b=tf.extractfile(ent).read();assert len(b)==expected[name]['bytes'] and sha(b)==expected[name]['sha256'];members[name]=b
    assert set(members)==set(expected)
    def obj(name):return json.loads(members['attempts/reduction/'+name])
    hp=obj('result/checkpoint.json');lp=obj('result-L/checkpoint.json')
    assert sha(members['attempts/reduction/result/checkpoint.json'])==manifest['H_checkpoint_sha256']
    assert sha(members['attempts/reduction/result-L/checkpoint.json'])==manifest['L_checkpoint_sha256']
    graphs=obj('result/graphs.json')['graphs'];nh=hp['next_node_id'];nl=lp['next_node_id'];nv=nh+nl;nc=nv+1
    assert nv==manifest['variables'] and nc==manifest['initial_clauses'] and manifest['complete']
    independent=json.loads((HERE/'independent-H.json').read_text())
    asserted=[tuple(sorted(tuple(e) for e in g['F_edges'])) for g in graphs]
    canon=[canonical(g) for g in asserted]
    assert len(canon)==len(set(canon))==6
    assert set(canon)=={tuple(tuple(e) for e in h['graph']) for h in independent}
    sklines=[line for name in sorted(members) if '/skeletons-' in name for line in members[name].splitlines()]
    sk=[json.loads(line) for line in sklines];assert len(sk)==hp['skeleton_count']
    rows=[]
    for fi,g in enumerate(asserted):
        ours,ncols=local_rows(g);assert ncols==36
        rowmap={(k,r,bs):mask for k,r,bs,mask in ours}
        author=obj('result/rows-F%d.json'%fi)['rows'];seen=set()
        for ix,row in enumerate(author):
            r=-1 if row['third_A_H'] is None else row['third_A_H'];key=(row['edge_index'],r,tuple(row['B_H']))
            assert row['row_id']==ix and key not in seen and key in rowmap
            assert row['pair']==list(g[key[0]]) and row['mask']==rowmap[key]
            assert row['columns']==[c for c in range(36) if row['mask']>>c&1];seen.add(key)
        assert seen==rowmap.keys();rows.append(author)
    patterns=[];blocks=[]
    for sid,s in enumerate(sk):
        assert s['skeleton_id']==sid
        bs=sorted(s['blocks'],key=lambda x:x['edge_index']);assert [x['edge_index'] for x in bs]==list(range(12))
        skeleton=tuple((b['edge_index'],-1 if b['third_A_H'] is None else b['third_A_H'],tuple(b['B_H'])) for b in bs)
        ours=signatures(asserted[s['F_index']],skeleton)
        author=obj('result-L/patterns-S%d.json'%sid)
        assert author['skeleton_id']==sid and author['skeleton_record_sha256']==sha(sklines[sid]+b'\n')
        assert len(author['patterns'])==len(ours)
        for ix,((a,b),entry) in enumerate(zip(ours,author['patterns'])):
            assert entry=={'signature_id':ix,'A_mask':a,'B_mask':b,'A_blocks':[k for k in range(12) if a>>k&1],'B_blocks':[k for k in range(12) if b>>k&1]}
        assert all(a for a,b in ours)
        patterns.append(ours);blocks.append(bs)
        SNAP.update(phase='domain reconstruction',progress=sid,patterns=patterns,blocks=blocks);save()
    families={f:unpack(CLAIM/'proof',m,manifest['logical_objects'][f]) for f,m in manifest['artifacts'].items()}
    cnf=io.BytesIO(families['cnf']);assert cnf.readline()==('p cnf %d %d\n'%(nv,nc)).encode()
    frames=[];closed=set();roots={0:{},1:{}};opened={0:0,1:0};done={0:set(),1:set()};hseen=set();clauses=[];counts={'H_dead':0,'L_dead':{},'events':0,'H_solutions':0}
    semantic=io.BytesIO(families['semantic-tree']);phase=1
    for line in semantic:
        x=json.loads(line);s,kind=x[:2];assert s in (0,1)
        if phase==0:assert s==0
        if s==0 and phase==1:assert not frames and done[1]==set(range(len(sk)));phase=0
        if kind==0:
            nid,parent,entered,model=x[2:6];assert nid==opened[s];opened[s]+=1
            var=nid+1+(nh if s==1 else 0);assert 1<=var<=nv and var not in closed
            if not frames:
                assert parent is None and entered is None and model not in roots[s] and model not in done[s]
                roots[s][model]=var
                if s==0:assert model in range(len(graphs));used=0;selected=[];assert x[6]==0
                else:assert model in range(len(sk));used=0;bc=[0]*12;selected=[];assert x[6:]==[0,bc,[]]
            else:
                p=frames[-1];assert p['surface']==s and p['model']==model and parent==p['node'] and p['domain'] is not None
                assert p['cursor']<len(p['domain']) and entered==p['domain'][p['cursor']];p['cursor']+=1;p['children'].append(var)
                selected=p['selected']+[entered]
                if s==0:
                    mask=rows[model][entered]['mask'];assert p['used']&mask==0;used=p['used']|mask;assert x[6]==used
                else:
                    a,b=patterns[model][entered];used=p['used']|a;bc=[p['bc'][k]+((b>>k)&1) for k in range(12)]
                    assert x[6:]==[used,bc,selected]
            f={'surface':s,'model':model,'node':nid,'var':var,'used':used,'selected':selected,'domain':None,'cursor':0,'children':[],'terminal':None}
            if s==1:f['bc']=bc
            frames.append(f)
        elif kind==1:
            f=frames[-1];assert s==f['surface'] and x[2]==f['node'] and f['domain'] is None and f['terminal'] is None
            col,domain=x[3:]
            if s==0:
                assert 0<=col<36 and not f['used']>>col&1
                expected=[i for i,r in enumerate(rows[f['model']]) if r['mask']>>col&1 and not r['mask']&f['used']]
            else:
                sid=f['model'];bs=blocks[sid];pp=patterns[sid]
                assert 0<=col<12 and bs[col]['third_A_H'] is None and not f['used']>>col&1 and len(f['selected'])<8
                expected=[]
                for i,(a,b) in enumerate(pp):
                    if not a>>col&1 or a&f['used']:continue
                    if any((b>>k&1) and f['bc'][k]>=3-len(bs[k]['B_H']) for k in range(12)):continue
                    if any((a&pp[j][1]).bit_count()+(pp[j][0]&b).bit_count()!=1 for j in f['selected']):continue
                    expected.append(i)
            assert domain==expected;f['domain']=domain
        elif kind==2:
            f=frames[-1];assert s==f['surface'] and x[2]==f['node'] and f['terminal'] is None and not f['children']
            if s==0:assert f['domain']==[];counts['H_dead']+=1
            else:
                why=x[3];sid=f['model'];bs=blocks[sid];goal=sum(1<<k for k in range(12) if bs[k]['third_A_H'] is None);caps=[3-len(b['B_H']) for b in bs]
                if why=='empty_A_domain':assert f['domain']==[]
                elif why=='eight_hosts_capacity_mismatch':assert len(f['selected'])==8 and (f['used']!=goal or f['bc']!=caps)
                elif why=='too_few_unfilled_A_slots_for_nonempty_A_signatures':assert (goal&~f['used']).bit_count()<8-len(f['selected'])
                else:raise AssertionError('unknown dead reason')
                counts['L_dead'][why]=counts['L_dead'].get(why,0)+1
            f['terminal']='dead'
        elif kind==3:
            f=frames[-1];assert s==0 and x[2]==f['node'] and f['terminal'] is None and f['domain'] is None and f['used']==(1<<36)-1
            sid=x[3];assert sid not in hseen and sid in roots[1];hseen.add(sid);record=sk[sid]
            assert record['F_index']==f['model'] and record['chosen_row_ids']==f['selected']
            actual=sorted((rows[f['model']][i] for i in f['selected']),key=lambda row:row['edge_index'])
            assert blocks[sid]==[{k:r[k] for k in ('edge_index','pair','third_A_H','B_H')} for r in actual]
            f['terminal']='projection';f['children']=[roots[1][sid]];counts['H_solutions']+=1
        elif kind==4:
            f=frames.pop();assert s==f['surface'] and x[2]==f['node']
            if f['terminal']=='dead':assert not f['children'] and f['domain'] in (None,[])
            elif f['terminal']!='projection':assert f['domain'] and f['cursor']==len(f['domain'])==len(f['children'])
            assert all(v in closed for v in f['children']) and f['var'] not in closed
            clause=(-f['var'],*f['children']);assert cnf.readline()==(' '.join(map(str,clause))+' 0\n').encode()
            clauses.append(clause);closed.add(f['var'])
        elif kind==5:
            assert not frames and x[2] in roots[s] and x[2] not in done[s] and roots[s][x[2]] in closed;done[s].add(x[2])
        else:raise AssertionError('unknown semantic event')
        counts['events']+=1
        SNAP.update(phase='full semantic and CNF bridge',progress=counts['events'],frames=frames,closed=closed,roots=roots,opened=opened,done=done,hseen=hseen,clauses=clauses,semantic_offset=semantic.tell(),cnf_offset=cnf.tell(),counts=counts);save()
    assert not frames and opened=={0:nh,1:nl} and len(closed)==nv and hseen==set(range(len(sk)))
    assert done=={0:set(range(len(graphs))),1:set(range(len(sk)))}
    rootclause=tuple(roots[0][i] for i in range(len(graphs)));assert cnf.readline()==(' '.join(map(str,rootclause))+' 0\n').encode() and cnf.read()==b''
    clauses.append(rootclause);assert len(clauses)==nc
    learned={};last=nc;steps=0;empty=False;lrat=io.BytesIO(families['lrat'])
    for line in lrat:
        xs=list(map(int,line.split()));cid=xs[0];z=xs.index(0);new=tuple(xs[1:z]);hints=xs[z+1:]
        assert cid>last and hints[-1]==0 and all(0<i<cid for i in hints[:-1]) and all(0<abs(v)<=nv for v in new)
        values={}
        for v in new:
            assert abs(v) not in values or values[abs(v)]==(v<0);values[abs(v)]=v<0
        conflict=False
        for index,h in enumerate(hints[:-1]):
            clause=clauses[h-1] if h<=nc else learned[h]
            un=[]
            for v in clause:
                if abs(v) not in values:un.append(v)
                else:assert values[abs(v)]!=(v>0)
            assert len(un)<=1
            if not un:assert index==len(hints)-2;conflict=True;break
            values[abs(un[0])]=un[0]>0
        assert conflict;learned[cid]=new;last=cid;steps+=1;empty|=not new
        SNAP.update(phase='actual positive-hint LRAT',progress=steps,learned=learned,last_clause_id=last,lrat_offset=lrat.tell());save()
    assert empty
    result={'criterion':'p2','H_nodes':nh,'L_nodes':nl,'all_semantic_events':counts['events'],'H_skeletons':len(sk),'L_signatures':sum(map(len,patterns)),'variables':nv,'initial_clauses':nc,'LRAT_steps':steps,'H_dead':counts['H_dead'],'L_dead':counts['L_dead'],'logical_objects':manifest['logical_objects'],'verdict':'INDEPENDENT_COMPLETE_SEMANTIC_CNF_LRAT_PASS'}
    (HERE/'bridge-results.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');SNAP.update(phase='complete',progress=result);save(True)
    print(json.dumps(result,sort_keys=True),flush=True)
    print('INDEPENDENT COMPLETE SEMANTIC CNF LRAT PASS',flush=True)
if __name__=='__main__':main()
