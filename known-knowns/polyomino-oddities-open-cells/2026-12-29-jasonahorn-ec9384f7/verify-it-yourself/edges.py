"""Independent check from contacts and signed corners, no import from the object checker."""
from collections import Counter,defaultdict
from pathlib import Path
import json,sys
from itertools import product

def test(check,what):
    if not check:raise ValueError(what)
def exact(pairs):
    test(len(dict(pairs))==len(pairs),'duplicate key');return dict(pairs)
def readpt(a):
    test(isinstance(a,list) and len(a)==2 and all(type(v)==int for v in a),'point type');return complex(*a)
def boundary(S):
    # doubled vertex coordinates: traverse each square CCW, cancelling shared edges.
    edges=set();V=set();corners=Counter()
    for p in S:
        for u in [1,1j,-1,-1j]:
            a=2*p-u-u*1j;b=a+2*u;V.add(a);corners[a]+=int((a-2*p).real*(a-2*p).imag)
            if (b,a) in edges:edges.remove((b,a))
            else:edges.add((a,b))
    return edges,{k:v for k,v in corners.items() if v},V

def free_shape(S):
    # encode all occupied rows as integer bit masks, trim translation
    def word(A):
        lo=min(z.real for z in A);top=min(z.imag for z in A);a=[0]*int(max(z.imag for z in A)-top+1)
        for z in A:a[int(z.imag-top)]|=1<<int(z.real-lo)
        return tuple(a)
    return min(word([u*(z.conjugate() if c else z) for z in S]) for u in [1,-1,1j,-1j] for c in [0,1])

def flood(pool,moves):
    left=set(pool);groups=[]
    while left:
        start=left.pop();part={start};stack=[start]
        while stack:
            for v in moves(stack.pop()):
                if v in left:part.add(v);left.remove(v);stack.append(v)
        groups.append(part)
    return sorted(map(len,groups),reverse=True)

def verify(raw):
    d=json.loads(raw,object_pairs_hook=exact);test(set(d)==set('figure k tiles centre mask'.split()),'metadata')
    test(type(d['k'])==int and d['k']==len(d['tiles'])==17 and d['mask']=='#../###/.#./##.','target')
    turns=(1,1j,-1,-1j);tile0={0,1j,1+1j,2+1j,1+2j,3j,1+3j};kind=free_shape(tile0)
    F=list(map(readpt,d['figure']));A=set(F);c=readpt(d['centre']);test(len(A)==len(F)==119 and all(abs(z)<50 for z in A),'area or range')
    test(c==sum(A)/len(A)==0 and c in A,'area centroid or unoccupied'); print('area',len(A),'fixed',c,'orbits',1+(len(A)-1)//2)
    paint={}; graph=defaultdict(set);bw=[]
    for j,t in enumerate(d['tiles']):
        T=list(map(readpt,t));test(len(T)==7 and set(T)<=A and free_shape(T)==kind,'tile shape')
        for z in T:test(z not in paint,'overlap');paint[z]=j
        bw.append(sum((-1)**int(z.real+z.imag) for z in T))
    test(set(paint)==A,'coverage');test({abs(n) for n in bw}=={abs(sum((-1)**int(z.real+z.imag) for z in tile0))},'colour')
    for z in A:
        for delta in turns:
            if z+delta in A:graph[paint[z]].add(paint[z+delta])
    rows=Counter(int(z.imag) for z in A);test(all(rows[y]==rows[-y] for y in rows),'row mismatch');print('rows',sorted(rows.items()),'imbalance',Counter(bw),'total',sum(bw))
    M=sum(z*z for z in A);print('complex quadrupole',M);test(M.imag!=0 and M.real!=0,'cannot reject all reflections by second moments')
    edge,charge,vert=boundary(A);test({(-u,-v) for u,v in edge}==edge,'unmatched edge');test({-u:a for u,a in charge.items()}==charge,'corner mismatch')
    test(flood(range(len(bw)),lambda j:graph[j])==[len(bw)],'disconnected tile contacts')
    print('tile contact edges',sum(len(v-{j}) for j,v in graph.items())//2,'perimeter',len(edge),'nonzero corners',len(charge))
    # all geometric symmetries send the centroid to itself; square edges allow only D4
    st=[(u,f) for u in turns for f in [0,1] if all(u*(z.conjugate() if f else z) in A for z in A)]
    test(st==[(1,0),(-1,0)],'symmetry');print('symmetries (unit,conjugate)',st)
    B={complex(x,y) for x,y in product(range(-11,12),repeat=2)}-A
    holes=flood(B,lambda z:[z+u for u in turns])[1:];diag=flood(B,lambda z:[z+u*v for u in turns for v in (1,1+1j)])[1:]
    edges_total=(4*len(A)+len(edge))//2;chi=len(vert)-edges_total+len(A)
    print('V,E,F,chi',len(vert),edges_total,len(A),chi,'bounded components',len(holes),'areas4',holes,'areas8',diag)
    test(1-chi==len(holes),'Euler mismatch');return st
if __name__=='__main__':
    try:verify(Path(sys.argv[1]).read_bytes());print('PASS')
    except Exception as e:print(e);print('FAIL');sys.exit(1)
