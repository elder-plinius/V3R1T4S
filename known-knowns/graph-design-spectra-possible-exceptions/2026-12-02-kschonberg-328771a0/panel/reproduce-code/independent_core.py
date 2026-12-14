"""Independent REPRODUCE checker core, written before reading supplied code.

Literal definition quoted from claim.md:
"edges {01,03,04,05,13,14,15,23,24,25}. Equivalently K3,3 on
{0,1,2}|{3,4,5}, plus edge01. ... a design would have12 injective
six-vertex maps covering each host edge once."

The core below derives the finite necessary/sufficient model directly. Artifact
serialization and LRAT adapters will be added only after this file is saved.
It imports no author implementation.
"""
import itertools as it
import json
from pathlib import Path

EDGE = tuple((a,b) for a in range(8) for b in range(a+1,8))
EINDEX = {e:i for i,e in enumerate(EDGE)}
LITERAL = {(0,1),(0,3),(0,4),(0,5),(1,3),(1,4),(1,5),(2,3),(2,4),(2,5)}

def edge(a,b):
    return (min(a,b), max(a,b))

def literal_design(maps):
    covered = []
    for row in maps:
        assert len(row)==6 and len(set(row))==6 and all(0<=v<16 for v in row)
        covered.extend(edge(row[a],row[b]) for a,b in LITERAL)
    return len(maps)==12 and len(covered)==120 and set(covered)==set(it.combinations(range(16),2))

def degree_derivation():
    degrees=[sum(v in e for e in LITERAL) for v in range(6)]
    assert degrees==[4,4,3,3,3,3]
    sols=[(h,l) for h in range(16) for l in range(16) if 4*h+3*l==15]
    assert sols==[(0,5),(3,1)]
    assert 12*2==8*3 and 12*10==120
    return degrees,sols

def cubic_graphs():
    """All normalized labeled cubic graphs. Distinct paths fix distinct edges."""
    initial={(0,1),(0,2),(0,3)}
    def rec(edges):
        d=[sum(v in e for e in edges) for v in range(8)]
        unfinished=[v for v in range(8) if d[v]<3]
        if any(x>3 for x in d): return
        if not unfinished:
            yield tuple(sorted(edges)); return
        a=unfinished[0]
        available=[b for b in range(a+1,8) if d[b]<3]
        need=3-d[a]
        for more in it.combinations(available,need):
            yield from rec(edges|{(a,b) for b in more})
    return list(rec(initial))

def canon(F):
    F=set(F); candidates=[]
    for r in range(8):
        n=[v for v in range(8) if edge(r,v) in F]
        o=[v for v in range(8) if v!=r and v not in n]
        for ns in it.permutations(n):
            for os in it.permutations(o):
                order=(r,)+ns+os
                old_to_new={v:i for i,v in enumerate(order)}
                candidates.append(tuple(sorted(edge(old_to_new[a],old_to_new[b]) for a,b in F)))
    return min(candidates)

def hrows(F):
    """Return all locally possible H projections, without assuming R is L."""
    F=tuple(sorted(F)); Fs=set(F); missing=[e for e in EDGE if e not in Fs]
    missing_index={e:i for i,e in enumerate(missing)}
    out=[]
    for block,(p,q) in enumerate(F):
        available=[v for v in range(8) if v not in (p,q)]
        for r in [None]+available:
            low=[v for v in available if v!=r]
            for k in range(4):
                for bs in it.combinations(low,k):
                    rs=[] if r is None else [r]
                    crossed={edge(a,b) for a in [p,q]+rs for b in bs}
                    if crossed & Fs: continue
                    assert len(crossed)==(2+len(rs))*len(bs)
                    cols={block}|{12+v for v in rs+list(bs)}|{20+missing_index[e] for e in crossed}
                    mask=sum(1<<c for c in cols)
                    out.append((block,r,tuple(bs),mask))
    assert len(out)==len(set(out))
    return out

def hchildren(rows,used,column):
    """Every compatible row of any valid exact-cover branching column."""
    assert not used>>column&1
    return [i for i,x in enumerate(rows) if x[3]>>column&1 and not x[3]&used]

def hsolution_check(F,rows,selection):
    assert len(selection)==12
    used=0
    for i in selection:
        assert not used&rows[i][3]
        used|=rows[i][3]
    assert used==(1<<36)-1
    t=sum(rows[i][1] is not None for i in selection)
    ys=[len(rows[i][2]) for i in selection]
    assert sum(ys)==8-t
    assert sum((2+(rows[i][1] is not None))*len(rows[i][2]) for i in selection)==16
    assert sum(len(rows[i][2]) for i in selection if rows[i][1] is not None)==2*t
    assert t<=2
    return tuple(sorted((rows[i][0],rows[i][1],rows[i][2]) for i in selection))

def signature_set(F,skeleton):
    """Brute-force every five-block choice and all 32 A/B assignments.
    Return (A bitset,B bitset) sorted, including zero-A trials before rejection.
    """
    pairs=tuple(sorted(F))
    sk={block:(r,bs) for block,r,bs in skeleton}
    assert set(sk)==set(range(12))
    out=[]
    for five in it.combinations(range(12),5):
        for ab in range(32):
            A=B=neighbours=0
            valid=True
            for j,b in enumerate(five):
                r,bs=sk[b]
                if ab>>j&1:
                    if r is not None: valid=False; break
                    A|=1<<b
                    ns=bs
                else:
                    B|=1<<b
                    ns=pairs[b]+(() if r is None else (r,))
                nm=sum(1<<v for v in ns)
                if nm&neighbours: valid=False; break
                neighbours|=nm
            if valid and neighbours==255:
                assert A and not A&B and (A|B).bit_count()==5
                out.append((A,B))
    assert len(out)==len(set(out))
    return sorted(out)

def cross(x,y):
    return (x[0]&y[1]).bit_count()+(y[0]&x[1]).bit_count()

def lchildren(signatures,chosen,used_a,bcounts,caps,column):
    """Complete domain of one uncovered A-slot, no heuristic exclusion."""
    assert not used_a>>column&1
    candidates=[]
    for i,(A,B) in enumerate(signatures):
        if not A>>column&1 or A&used_a: continue
        if any(bcounts[b]+1>caps[b] for b in range(12) if B>>b&1): continue
        if any(cross(signatures[j],(A,B))!=1 for j in chosen): continue
        candidates.append(i)
    return candidates

def ldead(signatures,chosen,used_a,bcounts,required_a,caps):
    if len(chosen)==8:
        return used_a!=required_a or tuple(bcounts)!=tuple(caps)
    return (required_a&~used_a).bit_count()<8-len(chosen)

def assemble(F,skeleton,signatures,chosen):
    """Construct literal six-maps for any alleged successful terminal state."""
    sk={block:(r,list(bs)) for block,r,bs in skeleton}
    thirds={b:r for b,(r,bs) in sk.items()}
    for offset,s in enumerate(chosen):
        A,B=signatures[s]; v=8+offset
        for b in range(12):
            if A>>b&1:
                assert thirds[b] is None
                thirds[b]=v
            if B>>b&1: sk[b][1].append(v)
    maps=[list(pair)+[thirds[b]]+sk[b][1] for b,pair in enumerate(sorted(F))]
    assert literal_design(maps)
    return maps

if __name__=='__main__':
    print('Independent core only; artifact adapter not yet written.')
