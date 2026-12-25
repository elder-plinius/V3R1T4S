# Run it yourself

From this folder, in a fresh shell (Python 3.8 or newer, standard library only):

    sh verify-it-yourself/run_checks.sh

Expected output: one VERIFIED line and one "check2 PASS" line per certificate, then PASS
(verify-it-yourself/RECEIPTS.md holds the real run). On this Windows machine the run takes about
two seconds.

What is checked: each certificate lists integer multipliers for the rows of the stabilizer-code LP
(A_0 = 1, sum A_i = 2^(n-k), A_j = B_j below the distance, A_j <= B_j from the distance on, Rains
shadow S_j >= 0, with B and S given by the quaternary MacWilliams transform). The combined row has
every coefficient <= 0 and a positive right-hand side, so the LP is infeasible (Farkas' lemma) and
no [[188,1,d]] code exists for the d named in each certificate file.

Rebuild (needs python-flint 0.9.0 in a virtual environment; about two minutes per LP at n = 188):

    python3 -m venv venv && venv/bin/pip install python-flint==0.9.0
    venv/bin/python how-we-built-it/run_primary.py rebuilt 188 1 63 37

Expected: `infeasible` at d = 63 and d = 62, `feasible` at d = 61. Alternative one-line check:
`venv/bin/python -c "import sys, json; sys.path.insert(0,'how-we-built-it'); import qlp; r = qlp.solve_phase1(188, 1, 62, True, prec=1536, window=8, max_iter=60000); print(r['status']); json.dump(r.get('cert'), open('rebuilt_62.json','w'))"`
then check `rebuilt_62.json` with `verify-it-yourself/check_cert.py` (it need not be byte-identical).

Propagation check: how-we-built-it/parse_table.py and propagate.py on the complete table page
https://codetables.de/QECC/Tables_color.php?q=4&n0=1&n1=256&k0=0&k1=256 (fetch it yourself; the
saved snapshot is not redistributed here). Apply the 68 accepted known-knowns values or not; both
closures at (188,1) are 63.
