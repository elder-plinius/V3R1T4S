# PREREG — 2026-12-14T03:18:00Z (frozen before any attack output was scored)

Criterion: bank success criterion and partial win p2, verbatim in target.md. Tonight attacks p2 only: a certified upper bound a(8) <= 88 via an UNSAT proof that no union-free family of 89 subsets of {1..8} exists.

## Encoding (published, regenerable by a skeptic from this description alone)
Variables x_S for every nonempty S subseteq {1..n} (x_S true = S in the family). Union-freeness is encoded exactly as verify.py checks it: for each nonempty S and each e in S an auxiliary p_{S,e} ("e is private to S in the family") with (a) p_{S,e} -> not x_T for every nonempty T proper-subset S with e in T, and (b) x_S -> (OR_{e in S} p_{S,e}). Since any union of other family members equal to S can only use members that are proper subsets of S, forbidding "S is covered by its proper-subset members" forbids S = union of other members (any cardinality). Cardinality: at least k members, via y_i = not x_i and the Sinz (2005) sequential at-most-(N-k) encoding, N = 2^n - 1. Output: plain DIMACS.

## Tonight's statistic/checker
SAT verdicts come from repo/tools/cadical (CaDiCaL) with proof output; proofs checked by repo/tools/drat-trim. Any SAT model with k <= 88 is extracted and re-checked by the independent frozenset checker runs/2026-12-11-0317/claim/verify.py (self-test brute-forces a(1..3) and negatives) on the saved witness file.

## Frozen thresholds
- Calibration controls (must ALL hold before the real run is scored): n=7 k=45 UNSAT; n=7 k=44 SAT with a verify.py-PASS 44-family model; n=8 k=80 SAT with a verify.py-PASS 80-family model. Any control failing = encoding bug, stop, no claim.
- Real run: n=8 k=89. UNSAT with a drat-trim-verified proof = p2 PROGRESS (a(8) <= 88 certified, subject to panel). SAT = contradicts Loo's published a(8) <= 89 = bug in my encoding; report, never claim.
- Timeouts: UNKNOWN, never evidence. Cap: 600s per control, 5400s hard cap for the n=8 k=89 run (detached, nice 10, single process, load < 5 and one solver at a time).
- No local-search retries tonight (n=8/9 heuristics declared dead in night-2 attempts).

null_test: not needed; UNSAT-with-checked-proof and extracted-SAT-model-plus-independent-checker are exact deterministic artifacts, not statistical claims.
