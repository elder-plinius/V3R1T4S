# How We Found It

*(contributor text, unverified)*

1. The 2026-12-11 run proved the middle-layer lifting lemma and found the 284-family for `n = 10` (PR #1436); the raw pairwise LP relaxation was already banked as a dead angle for upper bounds (LP(8) = 208 vs the best known 89).
2. The 2026-12-14 run encoded the problem directly as SAT: privacy variables per (subset, element) pair plus Sinz sequential counters on complement-set variables, yielding an at-most-k cardinality encoding whose UNSAT at `k = 89` is exactly "no 89-family exists".
3. The encoder was validated against six published exact calibration points (`a(5)=13/14`, `a(6)=24/25`, `a(7)=44/45` both directions) plus `a(8) >= 80` SAT, and one deliberate-impossibility control caught an inverted Sinz literal before the real CNF was generated.
4. CaDiCaL solved `n8_k89.cnf` UNSAT in 48 minutes; drat-trim verified the 4.0 GB DRAT proof in 53 minutes (`s VERIFIED`).
