"""Independent exact-clause reconstruction and positive-hint LRAT checker.

Semantic graph coverage is checked by the separate full H/L auditors. This
program requires the compact events to equal every original audited event,
reconstructs every implication clause, and checks RUP from the actual CNF.
"""
import argparse,array,datetime,gzip,hashlib,json,mmap,time
from pathlib import Path
R=Path(__file__).resolve().parents[1]

def sha(file):
    h=hashlib.sha256()
    with file.open('rb') as f:
        while b:=f.read(1024*1024):h.update(b)
    return h.hexdigest()

def unpack(proof,out):
    manifest=json.loads((proof/'proof-manifest.json').read_text());assert manifest['complete']
    out.mkdir(parents=True,exist_ok=True);objects={}
    for family,chunks in manifest['artifacts'].items():
        digest=hashlib.sha256();size=0;path=out/(family+'.txt')
        with path.open('wb') as f:
            for meta in chunks:
                name=meta['name'];assert Path(name).name==name and name.startswith(family+'-')
                compressed=(proof/name).read_bytes();assert len(compressed)==meta['compressed_bytes'] and hashlib.sha256(compressed).hexdigest()==meta['compressed_sha256']
                raw=gzip.decompress(compressed)
                assert len(raw)==meta['uncompressed_bytes'] and len(raw)<=500*1024 and hashlib.sha256(raw).hexdigest()==meta['uncompressed_sha256']
                f.write(raw);digest.update(raw);size+=len(raw)
        objects[family]={'bytes':size,'sha256':digest.hexdigest()}
        expected=manifest.get('logical_objects',{}).get(family)
        if expected:
            assert expected.get('sha256')==digest.hexdigest()
            assert expected.get('bytes',expected.get('uncompressed_bytes'))==size
    return manifest,objects

def expanded(x):
    surface,event=x[:2];assert surface in (0,1);h=surface==0
    if event==0:
        if h:return {'event':'open','node':x[2],'parent':x[3],'entered_row':x[4],'F_index':x[5],'used':x[6]}
        return {'event':'open','node':x[2],'parent':x[3],'entered_signature':x[4],'skeleton_id':x[5],'A_used':x[6],'B_counts':x[7],'selected_signature_ids':x[8]}
    if event==1:return {'event':'branch','node':x[2],('column' if h else 'A_block'):x[3],('candidate_row_ids' if h else 'candidate_signature_ids'):x[4]}
    if event==2:return {'event':'dead','node':x[2],('column' if h else 'reason'):x[3]}
    if event==3:
        assert h
        return {'event':'solution','node':x[2],'skeleton_id':x[3]}
    if event==4:return {'event':'close','node':x[2]}
    if event==5:return {'event':('F_complete' if h else 'skeleton_complete'),('F_index' if h else 'skeleton_id'):x[2]}
    raise AssertionError('unknown compact event')

def original_events(base,state,family):
    for name,meta in sorted(state['streams'].items()):
        if not name.startswith(family+'-'):continue
        digest=bytes(32);size=0
        with (base/name).open('rb') as f:
            for raw in f:
                digest=hashlib.sha256(digest+raw).digest();size+=len(raw)
                yield json.loads(raw)
        assert size==meta['bytes'] and digest.hex()==meta['chain_sha256']

def check_encoding(out,manifest):
    hb=R/'attempts/reduction/result';lb=R/'attempts/reduction/result-L'
    hs=json.loads((hb/'checkpoint.json').read_text());ls=json.loads((lb/'checkpoint.json').read_text())
    assert sha(hb/'checkpoint.json')==manifest['H_checkpoint_sha256']
    assert sha(lb/'checkpoint.json')==manifest['L_checkpoint_sha256']
    hn,ln=hs['next_node_id'],ls['next_node_id'];total=hn+ln
    assert manifest['variables']==total and manifest['initial_clauses']==total+1
    source={1:iter(original_events(lb,ls,'L-tree')),0:iter(original_events(hb,hs,'H-tree'))}
    stack=[];lroots={};hroots=[];closed=set();clauses=0;event_count=0;phase=1
    with (out/'cnf.txt').open() as cnf,(out/'semantic-tree.txt').open() as compact:
        assert cnf.readline()==f'p cnf {total} {total+1}\n'
        for raw in compact:
            x=json.loads(raw);surface,kind=x[:2]
            assert phase==1 or surface==0
            if surface==0 and phase==1:
                assert not stack and next(source[1],None) is None;phase=0
            record=expanded(x);assert record==next(source[surface]),'compact event differs from audited original'
            event_count+=1
            if kind==0:
                node=x[2];var=node+1+(hn if surface==1 else 0)
                assert 1<=var<=total and var not in closed
                if x[3] is None:
                    assert not stack
                    if surface==1:assert x[5] not in lroots;lroots[x[5]]=var
                    else:hroots.append(var)
                else:
                    assert stack and x[3]==stack[-1]['node'];stack[-1]['children'].append(var)
                stack.append({'node':node,'var':var,'children':[],'branch':None,'terminal':None})
            elif kind==1:
                assert stack[-1]['node']==x[2] and stack[-1]['branch'] is None
                stack[-1]['branch']=len(x[4])
            elif kind==2:
                assert stack[-1]['node']==x[2];stack[-1]['terminal']='dead'
            elif kind==3:
                assert surface==0 and stack[-1]['node']==x[2]
                stack[-1]['terminal']='H_projection';stack[-1]['children']=[lroots[x[3]]]
            elif kind==4:
                frame=stack.pop();assert frame['node']==x[2]
                children=frame['children']
                if frame['terminal']=='dead':assert not children and frame['branch'] in (None,0)
                elif frame['terminal']!='H_projection':assert frame['branch']==len(children)
                assert all(c in closed for c in children)
                expected=' '.join(map(str,[-frame['var']]+children))+' 0\n'
                assert cnf.readline()==expected,'CNF clause differs from exact audited transition'
                closed.add(frame['var']);clauses+=1
            elif kind==5:assert not stack
        assert next(source[0],None) is None and next(source[1],None) is None and not stack
        assert len(closed)==total and len(hroots)==len(hs['graphs']) and len(lroots)==hs['skeleton_count']
        assert cnf.readline()==' '.join(map(str,hroots))+' 0\n' and not cnf.read()
    return {'variables':total,'clauses':clauses+1,'semantic_events':event_count,'H_roots':len(hroots),'L_roots':len(lroots)}

def check_lrat(cnf,proof,checkpoint=None):
    offsets=array.array('Q',[0]);learned={};steps=0;empty=False;start=time.monotonic();nextsave=start+45
    with cnf.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as data:
        header=data.readline().split();assert header[:2]==[b'p',b'cnf'] and len(header)==4
        nv,nc=map(int,header[2:])
        while data.tell()<len(data):
            pos=data.tell();line=data.readline();xs=list(map(int,line.split()))
            assert xs and xs[-1]==0 and all(0<abs(x)<=nv for x in xs[:-1])
            offsets.append(pos)
        assert len(offsets)==nc+1
        def clause(i):
            if i<=nc:
                assert i>0;pos=offsets[i];end=data.find(b'\n',pos)
                if end<0:end=len(data)
                return tuple(map(int,data[pos:end].split()))[:-1]
            assert i in learned;return learned[i]
        last=nc
        with proof.open('rb') as f:
            for raw in f:
                xs=list(map(int,raw.split()));i=xs[0];assert i>last
                z=xs.index(0);new=tuple(xs[1:z]);hints=xs[z+1:]
                assert hints and hints[-1]==0 and all(0<h<i for h in hints[:-1]) and all(0<abs(x)<=nv for x in new)
                assignment={}
                for lit in new:
                    v=abs(lit);value=lit<0
                    assert v not in assignment or assignment[v]==value
                    assignment[v]=value
                conflict=False
                for index,hint in enumerate(hints[:-1]):
                    old=clause(hint);unknown=[]
                    for lit in old:
                        if abs(lit) not in assignment:unknown.append(lit)
                        else:assert assignment[abs(lit)]!=(lit>0),'satisfied LRAT hint'
                    assert len(unknown)<=1,'hint is not unit/conflicting'
                    if not unknown:
                        assert index==len(hints)-2;conflict=True;break
                    lit=unknown[0];assignment[abs(lit)]=lit>0
                assert conflict,'RUP derivation does not reach conflict'
                learned[i]=new;last=i;steps+=1
                if not new:empty=True
                if checkpoint and time.monotonic()>=nextsave:
                    checkpoint.write_text(json.dumps({'verified_steps':steps,'last_id':last,'proof_offset':f.tell(),'learned':learned,'cnf_sha256':sha(cnf),'proof_sha256':sha(proof),'utc':datetime.datetime.now(datetime.timezone.utc).isoformat()})+'\n');nextsave=time.monotonic()+45
        assert empty,'valid prefix lacks empty clause'
    return {'verdict':'VERIFIED_UNSAT','steps':steps,'variables':nv,'initial_clauses':nc,'scope':'the actual checked CNF only'}

def verify():
    proof=R/'attempts/reduction/state-proof';out=R/'gates/reassembled-state-proof'
    manifest,objects=unpack(proof,out)
    encoding=check_encoding(out,manifest)
    lrat=check_lrat(out/'cnf.txt',out/'lrat.txt',R/'gates/LRAT-audit-state.json')
    result={'verdict':'VERIFIED_ENCODING_AND_LRAT','encoding':encoding,'lrat':lrat,'logical_objects':objects,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'exact audited n6 H/L state encoding; independent scientific panel still required'}
    (R/'gates/encoding-and-lrat-audit.json').write_text(json.dumps(result,indent=2)+'\n');return result

def main():
    global R
    p=argparse.ArgumentParser();p.add_argument('--root');a=p.parse_args()
    if a.root:R=Path(a.root).resolve()
    print(json.dumps(verify(),sort_keys=True))
if __name__=='__main__':main()
