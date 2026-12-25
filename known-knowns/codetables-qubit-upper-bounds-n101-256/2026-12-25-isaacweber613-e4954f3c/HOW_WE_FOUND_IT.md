# How we found it (contributor text, unverified)

The codetables.de qubit table says its upper bounds above n=100 are weak. Previous accepted
results in this repository (68 cells in known-knowns/codetables-qubit-upper-bounds-n101-256)
had scanned mostly small k. We parsed the live full table, computed the propagation closure
under the three standard rules, and looked for unclaimed cells where the live upper bound or
the closure left room for an exact certificate.

The cell [[102,4]] drew attention because the live table lists lower 20, upper 35, while
propagation from (100,5) upper 32 gives (101,4) <= 33, (102,3) <= 34 and (102,4) <= 34
(so the table's 35 is itself a monotonicity slack). A value of 33 would be strictly below
that closure. We solved the quantum weight-enumerator linear program with Rains shadow
constraints in exact arbitrary-precision arithmetic (python-flint phase-1 simplex, 1536-bit
precision, rows through j = d+7, which is a subset of the full LP). The solver returned
infeasible at d=34 and d=35 and feasible at d=33 and at the live lower bound d=20. The dual
multipliers were rationalised to integers, repaired exactly along the normalization row, and
verified in exact integer arithmetic by three independent checkers.

What failed: the first batch of twelve soft cells at their closures gave only this cell
infeasible under the window-8 LP; the other eleven, including high-k (113,73), were feasible.
The descent below 33 was feasible, so 33 is the boundary this LP proves.

Files: `how-we-built-it/qlp.py` (solver and certificate extraction), `scan_cells.py`
(batch runner), `parse_table.py` and `propagate.py` (closure), and `PREREG.md` (frozen rule).
