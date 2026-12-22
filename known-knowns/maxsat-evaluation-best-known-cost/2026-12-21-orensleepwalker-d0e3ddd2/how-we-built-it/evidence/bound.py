"""Is there an assignment of the ORIGINAL file with cost <= K?   python -I bound.py FILE.wcnf.xz K [OBJECT.sol.xz]
Hard clauses as read; soft clauses must all be unit with weight 1 (asserted); 'at most K soft clauses falsified' is added as a
sequential-counter cardinality constraint (PySAT CardEnc). CaDiCaL 1.9.5 decides it. UNSAT = no assignment of cost <= K exists.
With OBJECT (control): its literals are assumed, so K = its cost must give SAT and K = its cost - 1 must give UNSAT.
There is no time limit: this solver cannot be interrupted from PySAT. Needs gbdc and python-sat."""
import sys, lzma, time, gbdc
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver
path, K = sys.argv[1], int(sys.argv[2]); t0 = time.time()
h = path.split('/')[-1].split('.')[0]; assert gbdc.wcnfhash(path) == h, 'fingerprint'
s = Solver(name='cadical195'); soft = []; nv = 0; nh = 0
for line in lzma.open(path, 'rt'):
    f = line.split()
    if not f or f[0][0] == 'c': continue
    assert f[-1] == '0' and f[0] != 'p', 'new WCNF format expected'
    lits = [int(x) for x in f[1:-1]]; nv = max([nv] + [abs(l) for l in lits])
    if f[0] == 'h': s.add_clause(lits); nh += 1
    else: assert f[0] == '1' and len(lits) == 1, ('soft clause not unit weight 1', f); soft.append(lits[0])
card = CardEnc.atmost(lits=[-l for l in soft], bound=K, top_id=nv, encoding=EncType.seqcounter)
for c in card.clauses: s.add_clause(c)
A = [int(x) for x in lzma.open(sys.argv[3], 'rt').read().split() if x not in ('v', '0')] if len(sys.argv) > 3 else []
print(h, 'hard', nh, 'soft', len(soft), 'vars', nv, 'card clauses', len(card.clauses), 'K', K, 'control: object assumed' if A else '', flush=True)
r = s.solve(assumptions=A)
print(h, 'K', K, 'SAT: such an assignment exists' if r else 'UNSAT: no such assignment', f'{time.time()-t0:.0f}s', flush=True)
if r: m = set(x for x in s.get_model() if x > 0); print(h, 'cost of the model', sum(1 for l in soft if l not in m))
