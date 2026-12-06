"""Independent complete n6 low-host signature and branch audit.

The literal n6 graph is K3,3 plus the edge joining its two degree-four
vertices (Table 1 of Forbes-Griggs). Every L host occurs in five degree-three
roles. A records third-A roles, B records opposite-side roles. The eight H
neighbors must each occur once; for two L hosts their total cross A/B block
count must be exactly one. Per-block A and B capacities reconstruct maps.
No solver modules are imported.
"""
import argparse,collections,datetime,hashlib,itertools,json,time
from pathlib import Path
R=Path(__file__).resolve().parents[1]
H=R/'attempts/reduction/result';P=R/'attempts/reduction/result-L'

def sha(file):
    h=hashlib.sha256()
    with file.open('rb') as f:
        while b:=f.read(1024*1024):h.update(b)
    return h.hexdigest()

class Cursor:
    def __init__(self,base,family,position=None):
        self.files=sorted(base.glob(family+'-*.jsonl'));self.index,self.offset=position or (0,0);self.file=None;self.raw=None
    def __iter__(self):return self
    def __next__(self):
        while self.index<len(self.files):
            if self.file is None:self.file=self.files[self.index].open('rb');self.file.seek(self.offset)
            line=self.file.readline()
            if line:self.offset=self.file.tell();self.raw=line;return json.loads(line)
            self.file.close();self.file=None;self.index+=1;self.offset=0
        raise StopIteration
    def position(self):return [self.index,self.offset]

def expected_signatures(blocks):
    # A-first enumeration is independent of the solver's choose-five/32-role
    # generator. Every disjoint A/B pair with five total roles is visited.
    allowed=[i for i,b in enumerate(blocks) if b['third_A_H'] is None]
    answer=[]
    for na in range(6):
        for aa in itertools.combinations(allowed,na):
            available=sorted(set(range(12))-set(aa))
            for bb in itertools.combinations(available,5-na):
                counts=[0]*8
                for i in aa:
                    for v in blocks[i]['B_H']:counts[v]+=1
                for i in bb:
                    for v in blocks[i]['pair']:counts[v]+=1
                    if blocks[i]['third_A_H'] is not None:counts[blocks[i]['third_A_H']]+=1
                if counts!=[1]*8:continue
                am=sum(1<<i for i in aa);bm=sum(1<<i for i in bb)
                answer.append((am,bm,aa,bb))
    answer.sort()
    return [{'signature_id':i,'A_mask':am,'B_mask':bm,'A_blocks':list(aa),'B_blocks':list(bb)} for i,(am,bm,aa,bb) in enumerate(answer)]

def compatible(a,b):
    return sum((i in a['A_blocks'] and i in b['B_blocks'])+(i in b['A_blocks'] and i in a['B_blocks']) for i in range(12))==1

def audit(allow_prefix=False):
    hcp=json.loads((H/'checkpoint.json').read_text());cp=json.loads((P/'checkpoint.json').read_text())
    assert hcp['complete'] and hcp['phase']=='H_complete_L_pending'
    assert cp['H_checkpoint_sha256']==sha(H/'checkpoint.json')
    hashes={file.name:sha(file) for file in sorted(P.glob('*')) if file.is_file()}
    source=sha(Path(__file__));statefile=R/'gates/L-audit-state.json'
    saved=json.loads(statefile.read_text()) if statefile.exists() else None
    stack=[];sid=0;nodes=branches=0;root_closed=False;signature_count=0;patterns=None;blocks=None
    if saved and saved.get('input_hashes')==hashes and saved.get('auditor_sha256')==source:
        stack=saved['stack'];sid=saved['sid'];nodes=saved['nodes'];branches=saved['branches'];root_closed=saved['root_closed'];signature_count=saved['signature_count']
        tree=Cursor(P,'L-tree',saved['tree_position']);skeletons=Cursor(H,'skeletons',saved['skeleton_position'])
        current=saved['current'];patterns=current['patterns'] if current else None;blocks=current['blocks'] if current else None
    else:
        tree=Cursor(P,'L-tree');skeletons=Cursor(H,'skeletons');current=None
    def save():
        value={'format':'independent-L-audit-v1','input_hashes':hashes,'auditor_sha256':source,'tree_position':tree.position(),'skeleton_position':skeletons.position(),'stack':stack,'sid':sid,'nodes':nodes,'branches':branches,'root_closed':root_closed,'signature_count':signature_count,'current':current,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
        temp=statefile.with_suffix('.tmp');temp.write_text(json.dumps(value)+'\n');temp.replace(statefile)
    nextsave=time.monotonic()+45
    for event in tree:
        kind=event['event']
        if kind=='open':
            assert event['node']==nodes and event['skeleton_id']==sid
            if not stack:
                assert not root_closed and event['parent'] is None and event['entered_signature'] is None
                skeleton=next(skeletons);assert skeleton['skeleton_id']==sid
                blocks=sorted(skeleton['blocks'],key=lambda b:b['edge_index'])
                patterns=expected_signatures(blocks)
                supplied=json.loads((P/('patterns-S%d.json'%sid)).read_text())
                assert supplied['skeleton_id']==sid and supplied['skeleton_record_sha256']==hashlib.sha256(skeletons.raw).hexdigest()
                assert supplied['patterns']==patterns,'missing or incorrect signature domain'
                assert cp['signature_counts'][str(sid)]==len(patterns)
                signature_count+=len(patterns)
                current={'patterns':patterns,'blocks':blocks}
                selected=[];am=0;bc=[0]*12
                assert event['A_used']==am and event['B_counts']==bc
            else:
                parent=stack[-1];assert parent['domain'] is not None and parent['cursor']<len(parent['domain'])
                pi=parent['domain'][parent['cursor']];parent['cursor']+=1
                assert event['parent']==parent['node'] and event['entered_signature']==pi
                selected=parent['selected']+[pi];am=parent['am']|patterns[pi]['A_mask'];bc=parent['bc'][:]
                for block in patterns[pi]['B_blocks']:bc[block]+=1
                assert event['A_used']==am and event['B_counts']==bc
            assert event['selected_signature_ids']==selected
            stack.append({'node':nodes,'am':am,'bc':bc,'selected':selected,'domain':None,'cursor':0,'dead':False})
            nodes+=1
        elif kind=='branch':
            node=stack[-1];a=event['A_block']
            assert event['node']==node['node'] and node['domain'] is None
            target_a=sum(1<<i for i,b in enumerate(blocks) if b['third_A_H'] is None)
            assert target_a>>a&1 and not node['am']>>a&1 and len(node['selected'])<8
            capacities=[3-len(b['B_H']) for b in blocks]
            domain=[]
            for pattern in patterns:
                if not pattern['A_mask']>>a&1 or pattern['A_mask']&node['am']:continue
                if any(node['bc'][i]+1>capacities[i] for i in pattern['B_blocks']):continue
                if any(not compatible(pattern,patterns[j]) for j in node['selected']):continue
                domain.append(pattern['signature_id'])
            assert event['candidate_signature_ids']==domain,'L branch omission or repetition'
            node['domain']=domain;branches+=len(domain)
        elif kind=='dead':
            node=stack[-1];assert event['node']==node['node'] and not node['dead']
            reason=event['reason'];ta=sum(1<<i for i,b in enumerate(blocks) if b['third_A_H'] is None);tb=[3-len(b['B_H']) for b in blocks]
            if reason=='empty_A_domain':assert node['domain']==[]
            elif reason=='eight_hosts_capacity_mismatch':assert len(node['selected'])==8 and (node['am']!=ta or node['bc']!=tb)
            elif reason=='too_few_unfilled_A_slots_for_nonempty_A_signatures':assert (ta&~node['am']).bit_count()<8-len(node['selected']) and all(p['A_mask'] for p in patterns)
            else:raise AssertionError('unrecognized dead-state lemma')
            node['dead']=True
        elif kind=='close':
            node=stack[-1];assert event['node']==node['node']
            assert node['dead'] or (node['domain'] and node['cursor']==len(node['domain']))
            stack.pop()
            if not stack:root_closed=True
        elif kind=='skeleton_complete':
            assert event['skeleton_id']==sid and not stack and root_closed
            sid+=1;root_closed=False;current=None;patterns=None;blocks=None
        elif kind=='solution':raise AssertionError('candidate present: no nonexistence claim')
        else:raise AssertionError('unknown L tree event')
        if time.monotonic()>=nextsave:save();nextsave=time.monotonic()+45
    complete=not stack and not root_closed and sid==hcp['skeleton_count']
    if not allow_prefix:assert complete and cp['complete'] and not cp['solution_found'] and next(skeletons,None) is None
    assert nodes==cp['next_node_id'] and sid==cp['skeletons_closed']
    save()
    result={'verdict':'VERIFIED_L_SEMANTICS','L_complete':complete,'skeletons_closed':sid,'nodes':nodes,'branches':branches,'signatures':signature_count,'scope':'all supplied H skeleton completions; DRAT/LRAT and fresh scientific panel still required','utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
    (R/'gates/L-semantic-audit.json').write_text(json.dumps(result,indent=2)+'\n');return result

def main():
    p=argparse.ArgumentParser();p.add_argument('--allow-prefix',action='store_true');a=p.parse_args();print(json.dumps(audit(a.allow_prefix),sort_keys=True))
if __name__=='__main__':main()
