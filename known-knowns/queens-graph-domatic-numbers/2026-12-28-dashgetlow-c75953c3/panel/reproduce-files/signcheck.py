from direct import *
import itertools
for side in 'AB':
    root=claim/'proof'/side
    flip=json.loads((root/'flip.json').read_text())
    assert sorted(set(flip))==flip
    flip=set(flip)
    with (root/'21.cnf').open() as f,(root/'sat21.cnf').open() as g:
        h=next(f)
        assert h==next(g)
        n=int(h.split()[2])
        assert min(flip)>=1 and max(flip)<=n
        for j,(r,s) in enumerate(itertools.zip_longest(f,g),1):
            assert list(map(int,s.split()))==[-z if abs(z) in flip else z for z in map(int,r.split())]
    print(side,len(flip),'flips, checked every literal of',j,'clauses')
    root=claim/'proof/range'
    with (root/(side+'21.cnf')).open() as f,(root/(side+'.cnf')).open() as g:
        hr=next(f)
        hs=next(g)
        for j,line in enumerate(f,1):
            assert line==next(g)
        print(side,j,'interval clauses are a literal prefix of the restricted control after the headers')
