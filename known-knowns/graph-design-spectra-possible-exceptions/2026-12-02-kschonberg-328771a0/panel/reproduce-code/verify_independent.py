"""Artifact adapter for independent_core; no authored modules are imported.
Every state is checked semantically; every CNF clause and actual LRAT hint is checked.
"""
import argparse,collections,datetime,gzip,hashlib,io,json,pickle,tarfile,time
from pathlib import Path,PurePosixPath
import independent_core as C

ROOT=Path(__file__).resolve().parent
START=time.monotonic()

def stamp(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def digest(b): return hashlib.sha256(b).hexdigest()
def readjson(p): return json.loads(p.read_bytes())
def savejson(p,x):
    tmp=p.with_suffix('.tmp'); tmp.write_text(json.dumps(x,sort_keys=True)+'\n'); tmp.replace(p)
def checked_chunks(base,parts,whole):
    h=hashlib.sha256(); n=0
    for m in parts:
        assert Path(m['name']).name==m['name'] and '\\' not in m['name']
        packed=(base/m['name']).read_bytes()
        assert len(packed)==m['compressed_bytes'] and digest(packed)==m['compressed_sha256']
        b=gzip.decompress(packed)
        assert len(b)==m['uncompressed_bytes']<=512000 and digest(b)==m['uncompressed_sha256']
        n+=len(b); h.update(b); yield b
    assert n==whole['bytes'] and h.hexdigest()==whole['sha256']

def prepare(claim,work):
    work.mkdir(exist_ok=True)
    manifest=readjson(claim/'proof/proof-manifest.json'); assert manifest['complete']
    bundle=readjson(claim/'bundle.json')
    raw=b''.join(checked_chunks(claim/'aux',bundle['aux']['chunks'],bundle['aux']['logical_object']))
    expected={m['name']:m for m in bundle['aux']['members']}; aux={}
    assert len(expected)==len(bundle['aux']['members'])
    with tarfile.open(fileobj=io.BytesIO(raw),mode='r:') as t:
        for m in t:
            q=PurePosixPath(m.name)
            assert m.isfile() and not q.is_absolute() and '..' not in q.parts and '\\' not in m.name
            assert m.name in expected and m.name not in aux
            b=t.extractfile(m).read(); assert len(b)==expected[m.name]['bytes'] and digest(b)==expected[m.name]['sha256']
            aux[m.name]=b
    assert aux.keys()==expected.keys()
    objects={}
    for family,parts in manifest['artifacts'].items():
        p=work/(family+'.txt')
        with p.open('wb') as f:
            for b in checked_chunks(claim/'proof',parts,manifest['logical_objects'][family]): f.write(b)
        objects[family]=manifest['logical_objects'][family]
    savejson(work/'integrity.json',{'aux_members':len(aux),'objects':objects,'utc':stamp()})
    return manifest,aux

def load_models(aux,work):
    def get(name): return json.loads(aux['attempts/reduction/'+name])
    hc=get('result/checkpoint.json');lc=get('result-L/checkpoint.json');gd=get('result/graphs.json')
    degree=C.degree_derivation()
    listed=[tuple(sorted(tuple(e) for e in g['F_edges'])) for g in gd['graphs']]
    canonical=[C.canon(g) for g in listed]
    assert len(set(canonical))==len(listed)
    normal=C.cubic_graphs(); assert len(normal)==len(set(normal))==gd['normalized_graph_count']
    cc=collections.Counter(C.canon(g) for g in normal)
    assert set(cc)==set(canonical)
    rows=[]
    for i,F in enumerate(listed):
        g=gd['graphs'][i]
        assert all(sum(v in e for e in F)==3 for v in range(8)) and len(F)==12
        assert sum(1<<C.EINDEX[e] for e in F)==g['F_mask'] and cc[canonical[i]]==g['normalized_count']
        ours=C.hrows(F); ours_by_key={r[:3]:r[3] for r in ours}
        rd=get('result/rows-F%d.json'%i)
        assert rd['F_index']==i and rd['F_mask']==g['F_mask']
        adapted=[]
        for j,r in enumerate(rd['rows']):
            key=(r['edge_index'],r['third_A_H'],tuple(r['B_H']))
            assert r['row_id']==j and r['pair']==list(F[key[0]])
            assert r['mask']==ours_by_key[key]
            assert r['columns']==[c for c in range(36) if r['mask']>>c&1]
            adapted.append((*key,r['mask']))
        assert len(adapted)==len(ours) and {r[:3] for r in adapted}==set(ours_by_key)
        rows.append(adapted)
    skeletons=[]; raw_skeletons=[]
    for name in sorted(aux):
        if '/result/skeletons-' in name:
            for line in aux[name].splitlines(keepends=True):
                raw_skeletons.append(line); skeletons.append(json.loads(line))
    assert hc['complete'] and lc['complete'] and not lc['solution_found']
    assert hc['skeleton_count']==lc['skeletons_closed']==len(skeletons)
    assert digest(aux['attempts/reduction/result/checkpoint.json'])==lc['H_checkpoint_sha256']
    patterns=[]
    for sid,s in enumerate(skeletons):
        assert s['skeleton_id']==sid
        blocks=sorted(s['blocks'],key=lambda b:b['edge_index'])
        assert [b['edge_index'] for b in blocks]==list(range(12))
        sk=[(b['edge_index'],b['third_A_H'],tuple(b['B_H'])) for b in blocks]
        p=get('result-L/patterns-S%d.json'%sid)
        assert p['skeleton_id']==sid and p['skeleton_record_sha256']==digest(raw_skeletons[sid])
        patterns.append(p['patterns'])
    stats={'degrees':degree,'normalized_graphs':len(normal),'classes':len(listed),'class_counts':[cc[k] for k in canonical],'row_counts':list(map(len,rows)),'skeletons':len(skeletons),'utc':stamp()}
    savejson(work/'models.json',stats)
    return hc,lc,listed,rows,skeletons,patterns,stats

def semantic(manifest,models,work):
    hc,lc,graphs,rows,skeletons,patterns,stats=models
    hn=hc['next_node_id'];ln=lc['next_node_id'];total=hn+ln
    assert manifest['variables']==total and manifest['initial_clauses']==total+1
    statepath=work/'semantic-checkpoint.json'
    binding=digest((work/'semantic-tree.txt').read_bytes())+digest((work/'cnf.txt').read_bytes())+digest(Path(__file__).read_bytes())+digest((ROOT/'independent_core.py').read_bytes())
    if statepath.exists():
        st=readjson(statepath); assert st['binding']==binding
    else:
        st={'binding':binding,'offset':0,'cnf_offset':0,'surface':1,'nodes':[0,0],'closed':[0,0],'index':[0,0],'stack':[],
            'lroots':{},'hroots':[],'root_done':False,'clauses':0,'events':0,'signatures':0,'H_solutions':0,'counts':{},'complete':False}
    if st['complete']:return st
    current_key=None; ps=None; target_a=0;caps=None; hr=None;hcol=None
    nextsave=time.monotonic()+40
    with (work/'semantic-tree.txt').open('rb') as stream,(work/'cnf.txt').open('rb') as cnf:
        if st['cnf_offset']==0:
            assert cnf.readline()==f'p cnf {total} {total+1}\n'.encode();st['cnf_offset']=cnf.tell()
        stream.seek(st['offset']);cnf.seek(st['cnf_offset'])
        while line:=stream.readline():
            x=json.loads(line);s,k=x[:2];assert s in (0,1) and k in range(6)
            if s!=st['surface']:
                assert st['surface']==1 and s==0 and not st['stack'] and not st['root_done']
                assert st['index'][1]==len(skeletons) and st['nodes'][1]==st['closed'][1]==ln
                st['surface']=0
            index=st['index'][s]
            if k==0:
                nid,parent,entered,idx=x[2:6]
                assert nid==st['nodes'][s] and idx==index
                if current_key!=(s,index):
                    current_key=(s,index)
                    if s:
                        sk=skeletons[index];blocks=sorted(sk['blocks'],key=lambda b:b['edge_index'])
                        desc=[(b['edge_index'],b['third_A_H'],tuple(b['B_H'])) for b in blocks]
                        ps=C.signature_set(graphs[sk['F_index']],desc)
                        expected=[{'signature_id':j,'A_mask':a,'B_mask':b,'A_blocks':[i for i in range(12) if a>>i&1],'B_blocks':[i for i in range(12) if b>>i&1]} for j,(a,b) in enumerate(ps)]
                        assert patterns[index]==expected and lc['signature_counts'][str(index)]==len(ps)
                        target_a=sum(1<<b['edge_index'] for b in blocks if b['third_A_H'] is None)
                        caps=[3-len(b['B_H']) for b in blocks]
                        if not st['stack']:st['signatures']+=len(ps)
                    else:
                        hr=rows[index];hcol=[[i for i,r in enumerate(hr) if r[3]>>c&1] for c in range(36)]
                if not st['stack']:
                    assert not st['root_done'] and parent is None and entered is None
                    selected=[];used=0;bc=[0]*12
                    var=nid+1+(hn if s else 0)
                    if s:
                        assert str(index) not in st['lroots']; st['lroots'][str(index)]=var
                    else:st['hroots'].append(var)
                else:
                    p=st['stack'][-1]
                    assert p['mode']=='branch' and p['cursor']<len(p['domain'])
                    candidate=p['domain'][p['cursor']];p['cursor']+=1
                    assert parent==p['nid'] and entered==candidate
                    selected=p['selected']+[candidate]
                    if s:
                        A,B=ps[candidate];used=p['used']|A;bc=[v+((B>>i)&1) for i,v in enumerate(p['bc'])]
                    else:used=p['used']|hr[candidate][3];bc=[]
                if s:assert x[6]==used and x[7]==bc and x[8]==selected
                else:assert x[6]==used
                var=nid+1+(hn if s else 0)
                if st['stack']:st['stack'][-1]['children'].append(var)
                st['stack'].append({'nid':nid,'var':var,'selected':selected,'used':used,'bc':bc,'mode':'new','domain':None,'cursor':0,'children':[]})
                st['nodes'][s]+=1
            elif k==1:
                f=st['stack'][-1]; assert x[2]==f['nid'] and f['mode']=='new'
                col=x[3]
                if s:
                    assert 0<=col<12 and target_a>>col&1 and not f['used']>>col&1 and len(f['selected'])<8
                    dom=C.lchildren(ps,f['selected'],f['used'],f['bc'],caps,col)
                else:
                    assert 0<=col<36 and not f['used']>>col&1
                    dom=[i for i in hcol[col] if not hr[i][3]&f['used']]
                assert x[4]==dom,'omitted, repeated, reordered or unsound branch'
                f.update(mode='branch',domain=dom,column=col)
            elif k==2:
                f=st['stack'][-1]; assert x[2]==f['nid'] and f['mode'] in ('new','branch') and not f['children']
                if s:
                    if x[3]=='empty_A_domain':assert f['mode']=='branch' and f['domain']==[]
                    elif x[3]=='eight_hosts_capacity_mismatch':assert len(f['selected'])==8 and (f['used']!=target_a or f['bc']!=caps)
                    elif x[3]=='too_few_unfilled_A_slots_for_nonempty_A_signatures':assert (target_a&~f['used']).bit_count()<8-len(f['selected']) and all(a for a,b in ps)
                    else:raise AssertionError('invalid L leaf')
                else:assert f['mode']=='branch' and not f['domain'] and x[3]==f['column']
                f['mode']='dead'
            elif k==3:
                assert s==0
                f=st['stack'][-1];assert x[2]==f['nid'] and f['mode']=='new' and x[3]==st['H_solutions']
                desc=C.hsolution_check(graphs[index],hr,f['selected']);sk=skeletons[x[3]]
                assert sk['F_index']==index and sk['chosen_row_ids']==f['selected']
                expected=[{'edge_index':b,'pair':list(graphs[index][b]),'third_A_H':r,'B_H':list(bs)} for b,r,bs in desc]
                assert sk['blocks']==expected
                t=sum(r is not None for b,r,bs in desc);sy=sum(len(bs) for b,r,bs in desc);sxy=sum(len(bs) for b,r,bs in desc if r is not None)
                assert (sk['t'],sk['sum_y'],sk['sum_xy'])==(t,sy,sxy)
                key=f'{index}/{t}';st['counts'][key]=st['counts'].get(key,0)+1
                f['children']=[st['lroots'][str(x[3])]]; f['mode']='link';st['H_solutions']+=1
            elif k==4:
                f=st['stack'].pop();assert x[2]==f['nid']
                assert f['mode'] in ('dead','link') or (f['mode']=='branch' and f['domain'] and f['cursor']==len(f['domain']))
                expected=' '.join(map(str,[-f['var']]+f['children']))+' 0\n'
                assert cnf.readline()==expected.encode(),'CNF axiom not equal to checked semantic transition'
                st['closed'][s]+=1;st['clauses']+=1
                if not st['stack']:st['root_done']=True
            else:
                assert len(x)==3 and x[2]==index and not st['stack'] and st['root_done']
                st['index'][s]+=1;st['root_done']=False
            st['events']+=1;st['offset']=stream.tell();st['cnf_offset']=cnf.tell()
            if time.monotonic()>=nextsave:
                st['utc']=stamp();savejson(statepath,st);nextsave=time.monotonic()+40
                print(json.dumps({'stage':'semantics','surface':s,'index':index,'events':st['events'],'utc':stamp()}),flush=True)
        assert not st['stack'] and not st['root_done'] and st['surface']==0
        assert st['nodes']==st['closed']==[hn,ln] and st['index']==[len(graphs),len(skeletons)]
        assert st['H_solutions']==len(skeletons) and st['counts']==hc['counts_by_F_t']
        assert len(st['hroots'])==len(graphs) and len(st['lroots'])==len(skeletons)
        assert cnf.readline()==(' '.join(map(str,st['hroots']))+' 0\n').encode() and cnf.read()==b''
        assert st['clauses']==total
    st['complete']=True;st['utc']=stamp();savejson(statepath,st)
    return st

def lrat_check(work):
    path=work/'lrat-checkpoint.pickle'
    binding=digest((work/'cnf.txt').read_bytes())+digest((work/'lrat.txt').read_bytes())+digest(Path(__file__).read_bytes())
    clauses=[None]
    with (work/'cnf.txt').open('rb') as f:
        h=f.readline().split(); assert h[:2]==[b'p',b'cnf'];nv,nc=map(int,h[2:])
        for line in f:
            c=list(map(int,line.split()));assert c and c[-1]==0 and all(0<abs(v)<=nv for v in c[:-1]);clauses.append(tuple(c[:-1]))
    assert len(clauses)==nc+1
    if path.exists():
        with path.open('rb') as f:st=pickle.load(f)
        assert st['binding']==binding
    else:st={'binding':binding,'learned':{},'offset':0,'last':nc,'steps':0,'empty':False,'complete':False}
    if st['complete']:return {k:v for k,v in st.items() if k not in ('binding','learned')}
    nextsave=time.monotonic()+40
    def save():
        temp=path.with_suffix('.tmp')
        with temp.open('wb') as f:pickle.dump(st,f,protocol=4)
        temp.replace(path)
    with (work/'lrat.txt').open('rb') as f:
        f.seek(st['offset'])
        while line:=f.readline():
            x=list(map(int,line.split()));cid=x[0];assert cid>st['last']
            z=x.index(0);c=tuple(x[1:z]);hints=x[z+1:]
            assert hints and hints[-1]==0 and all(0<h<cid for h in hints[:-1])
            assert all(0<abs(l)<=nv for l in c) and len(c)==len(set(c))
            values={}
            for lit in c:
                v=abs(lit); val=lit<0
                assert v not in values or values[v]==val
                values[v]=val
            conflict=False
            for j,hint in enumerate(hints[:-1]):
                old=clauses[hint] if hint<=nc else st['learned'][hint]
                unset=[]
                for lit in old:
                    if abs(lit) not in values:unset.append(lit)
                    else:assert values[abs(lit)]!=(lit>0)
                assert len(unset)<=1
                if not unset:
                    assert j==len(hints)-2;conflict=True;break
                values[abs(unset[0])]=unset[0]>0
            assert conflict,'not a RUP derivation'
            st['learned'][cid]=c;st['last']=cid;st['steps']+=1;st['empty']|=not c;st['offset']=f.tell()
            if time.monotonic()>=nextsave:save();nextsave=time.monotonic()+40
    assert st['empty'];st['complete']=True;save()
    return {k:v for k,v in st.items() if k not in ('binding','learned')}

def main():
    p=argparse.ArgumentParser();p.add_argument('claim',type=Path);p.add_argument('--work',type=Path,default=ROOT/'work');a=p.parse_args()
    assert __debug__
    manifest,aux=prepare(a.claim,a.work)
    assert digest(aux['attempts/reduction/result/checkpoint.json'])==manifest['H_checkpoint_sha256']
    assert digest(aux['attempts/reduction/result-L/checkpoint.json'])==manifest['L_checkpoint_sha256']
    models=load_models(aux,a.work)
    sem=semantic(manifest,models,a.work);lr=lrat_check(a.work)
    result={'verdict':'INDEPENDENT_EXHAUSTIVE_REPRODUCTION_PASS','models':models[-1],
            'semantics':{k:sem[k] for k in ('nodes','closed','index','clauses','events','signatures','H_solutions','counts','complete')},
            'LRAT':lr,'elapsed_seconds':time.monotonic()-START,'utc':stamp()}
    savejson(a.work/'result.json',result);print(json.dumps(result,sort_keys=True));print('PASS')

if __name__=='__main__':main()
