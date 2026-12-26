"""Independent DIMACS model parser. All variables required, all clauses checked."""
import sys,hashlib
from pathlib import Path
def validate(cnf,model):
    proof=list(map(int,Path(model).read_text().split()))
    with open(cnf) as f:
        p,fmt,n,m=f.readline().split()
        assert (p,fmt)==('p','cnf')
        n,m=int(n),int(m)
        assert len(proof)==n+1 and proof[-1]==0
        literals=set(proof[:-1])
        assert set(map(abs,literals))==set(range(1,n+1))
        for j,row in enumerate(f,1):
            c=list(map(int,row.split()))
            assert c.pop()==0 and all(1<=abs(t)<=n for t in c)
            if literals.isdisjoint(c):raise ValueError(('false clause',j))
        assert j==m
    print('SAT model PASS',cnf,n,m,hashlib.sha256(Path(cnf).read_bytes()).hexdigest())
if __name__=='__main__':validate(*sys.argv[1:])
