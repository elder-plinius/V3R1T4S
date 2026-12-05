"""Re-run the four proven-optimal cells with the D2-corrected subtour cut
(panel 3 defect D2: sum_{delta+(S)} y >= x_{w0} - sum_{u in S, u != w0} x_u),
no early stopping, to re-establish optimality (status Optimal, dual bound ==
period) for (4,4), (3,6), (3,8), (5,5).

Read-only (prints to stdout only; redirect to a log if wanted).
Usage: python rerun_optimal_d2.py            # all four cells (hours: see RECEIPTS)
       python rerun_optimal_d2.py 4 4        # one cell, e.g. the 4-second smoke test
"""
import sys, os, json, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'claim'))
from solver import solve_ilp
from orientable_checker import check

CELLS = [(4, 4, 88, 112), (3, 6, 303, 315), (3, 8, 3006, 3096), (5, 5, 1420, 1450)]
if len(sys.argv) == 3:
    CELLS = [c for c in CELLS if (c[0], c[1]) == (int(sys.argv[1]), int(sys.argv[2]))]

for (k, n, best, ub) in CELLS:
    t = time.time()
    r = solve_ilp(k, n, time_limit=1800.0, verbose=True,
                  win_target=None, wall_budget=None)
    p = r['period']
    ok, msg = check(r['sequence'], n, p)
    rec = dict(k=k, n=n, best_known=best, upper_bound=ub, period=p,
               status=r['status'], bound=r.get('bound'), iters=r['iters'],
               cuts=r['cuts'], secs=round(time.time() - t, 1),
               proven_optimal=bool(r.get('proven_optimal')),
               optimal=bool(r['status'] == 'Optimal' and
                            r.get('bound') is not None and
                            abs(r['bound'] - p) < 1e-6),
               checker=msg, checker_ok=ok)
    print('RESULT ' + json.dumps(rec), flush=True)
