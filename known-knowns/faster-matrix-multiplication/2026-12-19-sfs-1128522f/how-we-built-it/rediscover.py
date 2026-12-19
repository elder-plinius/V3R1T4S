"""Replay both chosen search branches from a public input and source code only.

This is a post-search replay tool. It recovers the chosen branches of the
search from the public input. It does not assert uniqueness of either branch.
"""
from pathlib import Path
from collections import Counter,defaultdict
from hashlib import sha256
import json,sys,shutil,subprocess,os
import argparse
p=argparse.ArgumentParser()
p.add_argument('seed_file',type=Path)
p.add_argument('builder',type=Path)
p.add_argument('output_dir',type=Path,help='New output path. Existing paths are refused.')
p.add_argument('--cxx',default='clang++',help='C++17 compiler, tested with Apple Clang')
args=p.parse_args()
sys.path.insert(0,str(args.builder.resolve()))
import seed
sys.path.insert(0,str(args.builder.resolve()/'search'))
import read_order
from seed import require,sign,Graph,direction,signed_sum,insert

WIDTH=42
START='1c24df8535393ccb170ceede10b42d16a1d869f9aa0845efe04930c99e7c4dc5'
LATER='25f61642490c1de81a651954f70d6461747817afccb97c4f08bfaa357a71c28a'
def original_order(doc):
    order=[]
    for row in doc['v_fresh']+doc['v']:
        j=row[0]['index']
        for term in row[1:]:
            order.append([j,term['index']])
            j=WIDTH+len(order)-1
    return order

def trim(g):
    used=set(map(abs,g.outputs))
    for j in reversed(range(len(g.gates))):
        if j+1+g.n in used:
            used.update(map(abs,g.gates[j]))
    h=Graph(g.n)
    indices={i+1:i+1 for i in range(g.n)}
    def source(x):
        return indices[abs(x)]*sign(x)
    for idx,(a,b) in enumerate(g.gates,g.n+1):
        if idx in used:
            indices[idx]=h.gate(source(a),source(b))
    h.outputs=list(map(source,g.outputs))
    require([g.vectors[abs(i)-1] for i in g.outputs]==[h.vectors[abs(i)-1] for i in h.outputs],'trim changed a target')
    return h

def change(g,mapping):
    h=Graph(g.n)
    ids=list(range(1,g.n+1))
    for i,j in mapping:
        ids[i]=h.gate(i+1,j+1)
    def ref(t):
        return sign(t)*ids[abs(t)-1]
    for x,y in g.gates:
        ids.append(h.gate(ref(x),ref(y)))
    h.outputs=list(map(ref,g.outputs))
    return trim(h)

def relations(rows):
    positions={x:i for i,x in enumerate(rows)}
    for i,y in enumerate(rows):
        for j,x in enumerate(rows[:i]):
            for s in (1,-1):
                z=direction(signed_sum(x,y,1,s))
                k=positions.get(z,-1)
                if k>i:
                    yield j,i,k

class SignedPool:
    def __init__(self,g):
        self.stage=g
        outputs=[g.vectors[abs(t)-1] for t in g.outputs]
        self.required=list(dict.fromkeys(g.vectors[:WIDTH]+outputs))
        self.stock=list(dict.fromkeys(self.required+g.vectors))
        self.optional=list(range(len(self.required),len(self.stock)))
        self.index=[[] for _ in self.stock]
        for triple in relations(self.stock):
            for t in triple:
                self.index[t].append(triple)

    def close(self,removed,emit=False):
        queue=list(range(WIDTH))
        state=bytearray(len(self.stock))
        for j in removed:
            state[j]=2
        for i in queue:
            state[i]=1
        if emit:
            g=Graph(WIDTH)
        for i in queue:
            for a,b,c in self.index[i]:
                if state[a]+state[b]+state[c]!=2:
                    continue
                x,y,z=(b,c,a) if state[a]==0 else ((a,c,b)if state[b]==0 else (a,b,c))
                require(state[x]==1 and state[y]==1 and state[z]==0,'bad closure')
                state[z]=1
                queue.append(z)
                if emit:
                    u,v,t=self.stock[x],self.stock[y],self.stock[z]
                    for sx,sy in ((1,1),(1,-1),(-1,1),(-1,-1)):
                        if signed_sum(u,v,sx,sy)==t:
                            g.gate(sx*g.ids[u],sy*g.ids[v])
                            break
                    else:
                        raise ValueError('impossible signed relation')
        if not all(state[:len(self.required)]):return None
        if not emit:return True
        g.outputs=[sign(x)*g.ids[self.stage.vectors[abs(x)-1]] for x in self.stage.outputs]
        return trim(g)

    def improve(self,order):
        removed=set()
        for i in order:
            removed.add(i)
            if not self.close(removed):
                removed.remove(i)
        return self.close(removed,True)

def support(v):
    return sum((x%2)<<i for i,x in enumerate(v))

def parity(g):
    inputs=[1<<i for i in range(WIDTH)]
    formulas=dict.fromkeys(inputs)
    ids=inputs[:]
    for x,y in g.gates:
        a,b=ids[abs(x)-1],ids[abs(y)-1]
        t=a^b
        ids.append(t)
        if a and b and a!=b:
            formulas.setdefault(t,(a,b))
    outputs=[ids[abs(t)-1] for t in g.outputs]
    keep=set(outputs)
    for t,ds in reversed(list(formulas.items())):
        if t in keep and ds:keep.update(ds)
    return inputs,outputs,{t:d for t,d in formulas.items() if t in keep}

def groups(g):
    inputs,outputs,defs=parity(g)
    used=Counter(x for d in defs.values() if d for x in d)
    chosen=set(inputs+outputs)|{x for x,n in used.items()if n>=2}
    widths={}
    for i,terms in defs.items():
        if not terms:
            widths[i]=1
            continue
        a,b=terms
        if widths[a]+widths[b]>3:
            if widths[a]<widths[b]:
                a,b=b,a
            chosen.add(a)
            widths[a]=1
        require(widths[a]+widths[b]<=3,'wide job')
        widths[i]=1 if i in chosen else widths[a]+widths[b]
    mandatory=list(dict.fromkeys(inputs+outputs))
    active=mandatory+[x for x in defs if x in chosen and x not in mandatory]
    return mandatory,active,defs

def prioritize(base):
    groups=defaultdict(list)
    for i,x in enumerate(base):
        for j,y in enumerate(base[:i]):
            groups[x^y].append(((1<<i)|(1<<j))>>WIDTH)
    small={}
    for i,x in enumerate(base):
        for row in groups.get(x,()):
            insert(small,row^((1<<i)>>WIDTH))
    reduced=sorted(small.items(),reverse=True)
    scores=[]
    available=set(base)
    for x,rows in groups.items():
        if x in available or len(rows)<2:continue
        basis={}
        for d in rows[1:]:
            y=rows[0]^d
            for i,r in reduced:
                if y>>i&1:y^=r
            insert(basis,y)
        scores.append((-len(basis),-len(rows),x))
    return [x for _,_,x in sorted(scores)]

def packet(g,direct):
    mandatory,active,defs=groups(g)
    suggestions=prioritize(active)
    more=list(map(support,direct.vectors))
    items=list(dict.fromkeys([*active,*defs,*suggestions[:80],*more,*suggestions[80:]]))[:320]
    require(len(items)==320 and all(items),'bad support collection')
    lines=[f'{len(items)} {len(mandatory)} {len(active)}']
    for t in items:
        lines.append(' '.join(str((t>>i)&1) for i in range(WIDTH)))
    return ('\n'.join(lines)+'\n').encode()

def recover(name,direct,digest,cost):
    atlas=SignedPool(direct)
    stage=atlas.improve(atlas.optional)
    require(len(stage.gates)==cost,'Unexpected starting cost')
    blob=packet(stage,direct)
    require(sha256(blob).hexdigest()==digest,'Unexpected support pool')
    (args.output_dir/(name+'.txt')).write_bytes(blob)
    print('Regenerated',name,'direct',len(direct.gates),'prepared',cost,'header',blob.splitlines()[0].decode(),digest)

def search(name,prng,steps,expected):
    here=args.output_dir.resolve()
    # Use a basename because the historical solver recognized a reverse
    # orientation by a substring in the argument.
    with (here/(name+'.log')).open('xb') as log:
        subprocess.run([str(here/'opt'),str(prng),str(steps),name],cwd=here,
                       stdout=log,stderr=subprocess.STDOUT,check=True,timeout=60)
    order=read_order.read(here/(name+'.txt'),here/(name+'-sweep.sol'))
    checksum=sha256(order).hexdigest()
    print('Found',name,'jobs',len(order.splitlines()),'cost',sum(len(t.split())-1 for t in order.splitlines()),checksum)
    require(checksum==expected,'C++ search diverged. Random distributions and math libraries can vary. The saved orders still support the exact Python build.')
    (here/(name+'-order.txt')).write_bytes(order)
    return [list(map(int,row.split()))for row in order.splitlines()]

def main():
    here=args.output_dir.resolve()
    here.mkdir(mode=0o700,exist_ok=False)
    for name in ('seed.py','exact.py','balance.py','build.py'):
        shutil.copyfile(args.builder/name,here/name)
    subprocess.run([args.cxx,'-std=c++17','-O3',str(args.builder.resolve()/'search/xmulti.cpp'),'-o',str(here/'opt')],
                   cwd=here,env=dict(os.environ,TMPDIR=str(here)),check=True,timeout=60)
    doc=json.loads(seed.pinned(args.seed_file,seed.SEED))
    original=seed.expand(doc)[0]
    _,v,_=seed.change_basis(original)
    # Undo the column update to recover the signed public support. Reuse its
    # old binary wiring and solve the signs for the newly selected forms.
    before=[tuple(x-row[i-1] if i%7==4 else x for i,x in enumerate(row)) for row in v]
    starting=seed.middle(before,original_order(doc))
    require(len(starting.gates)==102,'seed restoration')
    source=change(starting,[(7*j+3,7*j+4) for j in range(6)])
    recover('start',source,START,104)
    order=search('start',72115,33000,seed.TIMETABLE)
    mid=seed.middle(v,order)
    require(len(mid.gates)==101,'first timetable')
    aux=change(mid,[(j,7+j)for j in range(7)])
    recover('later',aux,LATER,106)
    search('later',19261,100000,'a2b68003cbd77482cee5815aaf411606f79a012eb3e91fab7c7a1d0dc203c4e4')
    subprocess.run([sys.executable,'-B','-I','build.py',str(args.seed_file.resolve()),'--out','recovered.json'],
                   cwd=here,check=True,timeout=60)
    print('Rebuilt both pools, both orders and the selected integer file')
    print('PASS')

if __name__=='__main__':
    main()
