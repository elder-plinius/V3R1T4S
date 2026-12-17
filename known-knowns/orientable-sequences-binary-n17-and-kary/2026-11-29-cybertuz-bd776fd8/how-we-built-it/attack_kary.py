"""Attack driver: run solve_ilp on the open k-ary cells, smallest first.
Appends one JSON line per finished cell to results/kary_attack.jsonl (flush).
Already-finished cells are skipped based on that file.
NOTE: this script WRITES (results/ next to this file); run it on a copy of the
package, not on the shipped folder, or the package checksums will not match.
Usage: python attack_kary.py <max_seconds_per_cell>

Shipped layout: solver.py (this folder, D1/D2-corrected) and the checker in
../claim/orientable_checker.py. Cell table uses the corrected best-known values
of claim/kary_state.csv; (3,7) is kept for reference only: its result 954
reproduces the published best (Table 4 of arXiv:2603.18646v2), it is not a record.
"""
import sys, os, json, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'claim'))
from solver import solve_ilp
from orientable_checker import check

# (k, n, best_known, upper_bound, budget_s) — from claim/kary_state.csv, open+in-scope
# budget: total wall-clock cap per cell; unresolved cells are recorded as such
CELLS = [
    (3, 6, 303, 315, 3600),
    (4, 5, 404, 452, 3600),
    (6, 4, 552, 612, 3600),
    (3, 7, 954, 972, 3600),
    (5, 5, 1420, 1450, 3600),
    (4, 6, 1744, 1958, 3600),
    (8, 4, 1872, 1984, 3600),
    (3, 8, 3006, 3096, 3600),
    (6, 5, 3546, 3684, 3600),
    (5, 6, 7510, 7550, 5400),
    (4, 7, 7480, 7844, 7200),
    (7, 5, 8022, 8085, 5400),
    (8, 5, 15640, 15896, 5400),
    (6, 6, 22272, 23019, 7200),
    (4, 8, 31000, 32390, 7200),
]

RES = os.path.join(HERE, 'results', 'kary_attack.jsonl')

def done_cells():
    done = set()
    if os.path.exists(RES):
        with open(RES) as f:
            for line in f:
                try:
                    r = json.loads(line)
                    done.add((r['k'], r['n']))
                except Exception:
                    pass
    return done

def main():
    tl = float(sys.argv[1]) if len(sys.argv) > 1 else 3600.0
    done = done_cells()
    for (k, n, best, ub, budget) in CELLS:
        if (k, n) in done:
            print(f'[skip] ({k},{n}) already in results', flush=True)
            continue
        print(f'[start] ({k},{n}) best={best} ub={ub} budget={budget}s', flush=True)
        t = time.time()
        try:
            r = solve_ilp(k, n, time_limit=tl, verbose=True,
                          win_target=best + 1, wall_budget=budget)
        except Exception as e:
            print(f'[error] ({k},{n}): {e}', flush=True)
            continue
        p = r['period']
        rec = dict(k=k, n=n, best_known=best, upper_bound=ub,
                   period=p, status=r['status'], bound=r.get('bound'),
                   iters=r['iters'], cuts=r['cuts'],
                   secs=round(time.time() - t, 1),
                   win=bool(p and p > best),
                   proven_optimal=r.get('proven_optimal', False),
                   within_bound=bool(p and p <= ub),
                   sequence=r.get('sequence'))
        if p:
            ok, msg = check(r['sequence'], n, p)
            rec['checker'] = msg
            rec['checker_ok'] = ok
        with open(RES, 'a') as f:
            f.write(json.dumps(rec) + '\n')
        print(f'[done] ({k},{n}): period={p} win={rec["win"]} '
              f'status={r["status"]} t={rec["secs"]}s', flush=True)

if __name__ == '__main__':
    main()
