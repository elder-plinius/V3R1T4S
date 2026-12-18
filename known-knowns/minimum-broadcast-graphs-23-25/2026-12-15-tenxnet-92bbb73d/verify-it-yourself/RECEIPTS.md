# Receipts

Output of `sh verify-it-yourself/run_checks.sh` from this folder, 2026-12-15T08:55:52Z, Python 3.13.18:

```
check_schedules: OK: simple graph, n=23, 33 edges, every source informs all vertices within 5 rounds
check_exhaustive: OK: every one of the 23 vertices informs all others within 5 rounds
PASS
```

Negative controls (not part of run_checks.sh):

- Each of the four 32-edge graphs obtained by deleting edge 0, 10, 20 or 32 of the object fails
  `check_exhaustive.py OBJECT 23 32 5` at several sources.
- A schedule with one call changed to a non-edge fails `check_schedules.py`.
- Boolean vertex labels, a non-integer label in a call, and a duplicated JSON key are rejected.
