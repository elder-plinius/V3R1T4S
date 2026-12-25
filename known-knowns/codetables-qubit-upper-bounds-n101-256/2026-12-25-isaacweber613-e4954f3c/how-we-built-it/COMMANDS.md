# Commands used (python-flint 0.9.0 in a venv; standard library for checkers)

All commands are relative to the workspace; the package copies the relevant scripts in this folder.

- Parse the live full table snapshot: `python -I parse_table.py table.html parsed_live.json`
  output: `cells 33152 n-range 1 256`.
- Live-only closure: `python -I propagate.py data/parsed_live.json data/prop_live.json`
  output begins: `cells k>=1: 32896  live > implied: 1075  of which n>100: 1072  n<=100: 3`.
- Batch exact LP (run1, 12 cells, 4 workers, window=8, prec=1536):
  `python -I scan_cells.py cells_soft1.json run1 4 8 1536`
  cell (102,4,d=34): infeasible, verified, certificate `cert_102_4_34_sh.json` (wall 4.3 s).
- Literal upper-bound certificate (run3):
  `python -I scan_cells.py cells_102_4_d35.json run3 1 8 1536`
  cell (102,4,d=35): infeasible, verified, certificate `cert_102_4_35_sh.json` (wall 4.7 s).
- Descent (run2): d=33 feasible (4.0 s), d=20 feasible (0.3 s), all d=2..33 feasible.
- Exact checkers: `python -I qubit_check.py object/cert_102_4_34_sh.json` and the same for d=35;
  `python -I check_cert.py ...`, `python -I check2_recurrence.py ...`.
