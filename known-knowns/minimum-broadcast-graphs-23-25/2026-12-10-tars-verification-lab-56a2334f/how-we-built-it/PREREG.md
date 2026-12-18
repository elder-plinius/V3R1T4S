# PREREG — minimum-broadcast-graphs-23-25, FULL criterion only (written 2026-12-10T11:41:25Z)
Disclosure: lens sat-sym batch was launched at ~11:53Z, a few minutes before this file was written; no result of that batch had been read when it was frozen. Calibration on known n=17..22 ran before (attempts/sat-sym/calib).
Criterion (verbatim): see target.md.
Object: graph (edge list) + explicit 5-round schedules from all n sources (expanded from orbit representatives by the automorphism, then checked as a plain list).
Statistic/threshold: edges <= 33 (n=23), <= 35 (n=24), <= 39 (n=25), checker PASS on every source.
Checker: tools/check_bcast.py (independent of the SAT code), plus a second independent checker written at pre-check.
Lenses: L1 sat-sym (automorphism k-cycles + f fixed points, all feasible (k,f), 900 s/job); L2 sat-free (no or involution symmetry with degree constraints). Two failed approaches -> stop and report. Hard compute stop 14:27Z (enforced by timeout).
null_test: not needed because the claim is an explicit graph and schedules checked exhaustively against the published table value. One object per claim.
