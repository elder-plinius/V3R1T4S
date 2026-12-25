"""Exact lower bound from a certificate, in integers:  python check_bound.py FILE.wcnf.xz CERT.json   (needs gbdc and python-sat)
bnlib.load checks on the original clauses (unit propagation) that every node needs one of its parent sets, and that each set puts every parent at
a smaller position number than the child, so chosen sets never form a cycle. Hence for every node cluster C at least one node of C has a chosen
set without a parent in C. The certificate gives a weight q >= 0 to some clusters. With reduced cost r(x) = cost(x) - sum of q over the clusters
that x serves, every assignment costs at least  sum q + sum over nodes of min r(x).  (At most one set per node is also checked.)"""
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from bnlib import load; from pysat.solvers import Solver
d=load(sys.argv[1]); c=json.load(open(sys.argv[2])); assert c['file']==d['h']; W=d['W']; par=d['par']; g=Solver(name='glucose4',bootstrap_with=d['H'])
for G in d['groups']:
    for x in G: assert set(-y for y in G if y!=x)<=set(g.propagate([x])[1]),'two sets of one node possible'
r=dict(W)
for C,q in c['clusters']:
    assert isinstance(q,int) and q>=0 and len(set(C))==len(C)>=2; C=frozenset(C)
    for i in C:
        for x in d['groups'][i]:
            if not par[x][1]&C: r[x]-=q
B=sum(q for _,q in c['clusters'])+sum(min(r[x] for x in G) for G in d['groups']); assert B==c['bound']
print(d['h'],'nodes',d['n'],'parent sets',len(W),'parent-child pairs ordered',sum(len(P) for _,P in par.values()),'clusters',len(c['clusters']),'NO ASSIGNMENT COSTS LESS THAN',B)
