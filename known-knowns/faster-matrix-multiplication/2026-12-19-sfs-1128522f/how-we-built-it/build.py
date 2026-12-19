#!/usr/bin/env python3
"""Rebuild the selected integer program using only a public seed and two short job lists.

The first 94-job order reproduces the starting improvement. A further paired
coordinate change and an 82-job order produce a different schedule. Transpose
the latter, change the required outputs back and search signed pair closures.
The final object has every stored and output coefficient in {-1,0,1}.
"""
import argparse
import hashlib
import itertools
import json
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
import exact
import seed
import balance

LATER="a2b68003cbd77482cee5815aaf411606f79a012eb3e91fab7c7a1d0dc203c4e4"
RECORD="1128522fada7b83b394f511a6121a696499b2773a6082893ab9e9a5059241ea8"
require=exact.require

def sign(t):
    require(t!=0,"Zero wire")
    return 1 if t>0 else -1

def transpose(program):
    """Reverse a signed addition graph. Charge a binary sum for each extra use."""
    n,gates,out=program
    uses=[[]for _ in range(n+len(gates))]
    for i,t in enumerate(out):
        uses[abs(t)-1].append((i+1)*sign(t))
    emissions=[]
    result=[None]*n
    for j in reversed(range(len(uses))):
        row=uses[j]
        require(row,"Unused wire")
        current=row[0]
        for d in row[1:]:
            require(abs(current)!=abs(d),"Repeated operand")
            emissions.append((current,d))
            current=len(out)+len(emissions)
        if j<n:
            result[j]=current
        else:
            for t in gates[j-n]:
                uses[abs(t)-1].append(sign(t)*current)
    require(len(emissions)==len(gates)+len(out)-n,"Transpose count")
    return len(out),emissions,result

def evaluate(program):
    n,gates,out=program
    wires=seed.units(n)
    def ref(t):
        return tuple(sign(t)*x for x in wires[abs(t)-1])
    for a,b in gates:
        wires.append(seed.signed_sum(ref(a),ref(b)))
    return wires,[ref(t)for t in out]

def ordered(rows):
    return sorted(set(map(seed.direction,rows)),key=lambda v:v[::-1])

def closure(n,targets,optional=()):
    """All exact signed triples on allowed directions, then least closure from inputs."""
    units=seed.units(n)
    nodes=ordered(units+list(targets)+list(optional))
    vocab=set(nodes)
    relations=[]
    for a,b in itertools.combinations(nodes,2):
        c=seed.signed_sum(a,b)
        if c in vocab:
            relations.append((a,b,c))
    available={x:i+1 for i,x in enumerate(units)}
    goals=set(ordered(targets))-set(available)
    gates=[]
    while goals:
        start=len(gates)
        for a,b,c in relations:
            x,y,z=available.get(a),available.get(b),available.get(c)
            if x and y and not z:
                gate,vec=(x,y),c
            elif x and z and not y:
                gate,vec=(z,-x),b
            elif y and z and not x:
                gate,vec=(z,-y),a
            else:
                continue
            gates.append(gate)
            available[vec]=n+len(gates)
            goals.discard(vec)
            if not goals:
                break
        if len(gates)==start:
            return None
    outputs=[available[seed.direction(x)]*(1 if seed.direction(x)==x else -1) for x in targets]
    needed=set(map(abs,outputs))
    for j in reversed(range(len(gates))):
        if j+n+1 in needed:
            needed.update(map(abs,gates[j]))
    mapping={i:i for i in range(1,n+1)}
    def ref(i):
        return sign(i)*mapping[abs(i)]
    kept=[]
    for j,(a,b) in enumerate(gates,n+1):
        if j in needed:
            kept.append((ref(a),ref(b)))
            mapping[j]=n+len(kept)
    slp=n,kept,[ref(v)for v in outputs]
    require(evaluate(slp)[1]==list(targets),"Incomplete closure")
    return slp

def removable(n,targets,stock):
    """Bit j models deletion of stock[j]. Derive every constructible direction."""
    inputs=seed.units(n)
    goals=set(ordered(targets))
    nodes=ordered(inputs+list(goals)+stock)
    allbits=(1<<len(stock))-1
    allowed={x:allbits for x in nodes}
    for i,x in enumerate(stock):
        allowed[x]^=1<<i
    reachable={x:0 for x in nodes}
    for x in inputs:
        reachable[x]=allbits
    triples=[]
    for a,b in itertools.combinations(nodes,2):
        c=seed.signed_sum(a,b)
        if c in reachable:
            triples.extend(((a,b,c),(a,c,b),(b,c,a)))
    changed=True
    while changed:
        changed=False
        for a,b,c in triples:
            new=reachable[a]&reachable[b]&allowed[c]&~reachable[c]
            if new:
                reachable[c]|=new
                changed=True
    healthy=allbits
    for x in goals:
        healthy&=reachable[x]
    return {i for i in range(len(stock)) if healthy>>i&1}

def write_maps(programs):
    doc={"n":[2,6,7],"m":65,"z2":False}
    def ref(wire):
        return {"index":abs(wire)-1,"value":sign(wire)}
    for k,(_,gates,out) in zip("uvw",programs):
        doc[k+"_fresh"]=[[ref(a),ref(b)]for a,b in gates]
        doc[k]=[[ref(x)]for x in out]
    _,costs,naive=seed.expand(doc)
    doc["complexity"]={"reduced":sum(costs),"naive":naive}
    exact.check(doc)
    return doc

def read_order(name,digest):
    return [list(map(int,row.split()))for row in seed.pinned(ROOT/name,digest).splitlines()]

def generate(source):
    public=json.loads(seed.pinned(source,seed.SEED))
    exact.check(public,262)
    # Regenerate the first timetable before the second frame is introduced.
    initial=seed.generate(public,read_order("start-order.txt",seed.TIMETABLE))
    require(hashlib.sha256(initial).hexdigest()==seed.WITNESS,"First timetable")
    old,_,_=seed.expand(json.loads(initial))
    u,v,w=old
    # Matched change on the 6-axis, row 1 += row 0 of V and column 0 -=
    # column 1 of U. This auxiliary program is not the final result.
    change_u=[list(row)for row in u]
    change_v=[list(row)for row in v]
    for t in range(65):
        for i in range(2):
            change_u[t][6*i]-=change_u[t][6*i+1]
        for j in range(7):
            change_v[t][7+j]+=change_v[t][j]
    seed.verify_tensor((change_u,change_v,w))
    later=seed.middle([tuple(row)for row in change_v],read_order("later-order.txt",LATER))
    basis=transpose((42,later.gates,later.outputs))
    wires,cols=evaluate(basis)
    require(cols==list(zip(*change_v)),"Second timetable")
    stock=ordered(wires[65:])
    require(len(stock)==128,"Wrong transpose stock")
    # Reversing index order in dimensions 6 and 7 restores the selected
    # basis order. Thus V reverses all its 42 coordinate positions.
    U=[tuple(x[6*i+5-j]for i in range(2)for j in range(6)) for x in u]
    V=[tuple(x[::-1])for x in v]
    W=[tuple(x[2*(6-k)+i]for k in range(7)for i in range(2))for x in w]
    seed.verify_tensor((U,V,W))
    goal=list(zip(*V))
    print("Stock",len(stock),"new goals",len(set(ordered(goal))-set(stock)))
    # Being dispensable alone does not imply simultaneous dispensability.
    # Calculate all single deletions, then test the joint deletion by closure.
    omitted=removable(65,goal,stock)
    print("Individually removable",sorted(omitted))
    middle=closure(65,goal,[x for j,x in enumerate(stock)if j not in omitted])
    require(middle and len(middle[1])==124,"Transpose support selection")
    programs=[closure(12,U),transpose(middle),transpose(closure(14,W))]
    raw=write_maps(programs)
    exact.check(raw,261,262)
    # The original secondary tie rule alternated two costs by recursion level.
    final=balance.balance(raw,"alternating")
    print("Depth before and after balancing",balance.metric(raw)[1],balance.metric(final)[1])
    for program in (raw,final):
        m,_,_=seed.expand(program)
        require(m==[U,V,W],"Changed coefficient data")
        seed.verify_tensor(m)
    measured=exact.check(final,261,262)
    print("Final circuit",measured)
    payload=(json.dumps(final,separators=(",",":"))+"\n").encode()
    digest=hashlib.sha256(payload).hexdigest()
    print("SHA-256",digest)
    require(digest==RECORD,"Final digest")
    return payload

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("seed",type=Path)
    p.add_argument("--out",type=Path)
    p.add_argument("--compare",type=Path)
    args=p.parse_args()
    payload=generate(args.seed)
    if args.compare:
        require(args.compare.read_bytes()==payload,"Mismatch with recorded object")
        print("Byte comparison passed")
    if args.out:
        if args.out.exists():
            require(args.out.read_bytes()==payload,"Refusing to replace a different file")
        else:
            with args.out.open("xb")as out:
                out.write(payload)
    print("PASS")

if __name__=="__main__":
    main()
