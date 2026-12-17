# Corrections after the gate

Contributor text, unverified. This file documents what changed after the panel gate
(panel/gate.md) was issued, following the reviewer's report on the first package draft.
The gate file itself is left exactly as it stood at gate time.

## 1. Solver defect D2 fixed; optimality claims re-proven (2026-11-29 UTC)

panel/model.md (defect D2) found that the conditional subtour cut of the shipped
solver used an invalid naive form: sum of edges leaving S >= x_w0 alone. In the single
scenario where a future solution coincides exactly with cycle S while |S| is optimal
(two or more disjoint co-optimal cycles in one cover), that cut could exclude the true
optimum and the solver could declare Optimal with a suboptimal period. The reviewer's
corrected cut — sum of edges leaving S >= x_w0 - sum over the other vertices of S of
x_u — was applied to how-we-built-it/solver.py (and is what the file now ships).

All four cells claimed proven optimal were then re-solved from scratch with the
corrected cut, no early stopping (how-we-built-it/rerun_optimal_d2.py; filtered log
shipped as how-we-built-it/optimality_rerun_d2.log, full 4.4 MB console log kept in
the run archive; HiGHS 1.16.0, requirements.txt pinned):

- (4,4): period 106, status Optimal, dual bound 106.0, 4.3 s, sequence VALID
- (3,6): period 309, status Optimal, dual bound 309.0, 27.6 s, sequence VALID
- (3,8): period 3030, status Optimal, dual bound 3030.0, 5946 s, sequence VALID
- (5,5): period 1430, status Optimal, dual bound 1430.0, 31024 s, sequence VALID

The object is unchanged. Consequence for the bars: for these four cells the published
upper bounds of Table 7 of arXiv:2507.02526 drop to our proven periods:
(4,4) 112 -> 106, (3,6) 315 -> 309, (3,8) 3096 -> 3030, (5,5) 1450 -> 1430.

## 2. Other fixes from the reviewer's report

- how-we-built-it/attack_kary.py: imports and paths aligned with the packaged layout;
  cell table updated to the corrected best-known values; writes only inside a
  results/ folder next to itself (run it on a copy of the package).
- how-we-built-it/requirements.txt added (highspy==1.16.0), as SUBMIT.md requires.
- README and RUN_IT_YOURSELF: expected last line corrected to ALL CHECKS PASS; the
  manual one-liner now points at the (4,4) record (3rd line of the object).
- verify-it-yourself/check_from_definition.py: unused import removed.
- the-record-we-beat/README.md: paper title corrected to "New orientable sequences".
- INDEX.csv: rows added for the four improved published upper bounds.

## 3. Kit issue found (not fixed here)

The mechanical gate's negative control (corrupted-copy test) and its leak scan skip
.jsonl files, because repo/kit/check_run.py's TEXT_EXT set lacks the extension. The
original kit therefore reports "CHECK_RUN: PASS (1 warnings)" on this package, with
the warning "could not build a corrupted copy of object/". We verified by hand that
the corrupted-copy rejection works (one altered digit of the object is caught, first
by the checksums and, with SHA256SUMS regenerated, by the mathematical check:
"(5,5) only 1428 distinct windows, expected 1430" -> FAIL, exit 1). The one-line kit
fix (add ".jsonl" to TEXT_EXT) makes the gate PASS with no warnings on this package
and should reach the kit through its own separate PR; per SUBMIT.md the pinned kit
copy must not be edited locally, so this package ships against the unmodified kit.
