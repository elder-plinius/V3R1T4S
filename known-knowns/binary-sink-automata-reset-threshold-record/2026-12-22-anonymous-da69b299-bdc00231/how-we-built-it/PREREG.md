# PREREG

date_utc: 2026-12-22T16:39:08Z
target: binary-sink-automata-reset-threshold-record

## Criterion (verbatim, bank/targets.json success_criterion)

Success means an explicit binary complete DFA with n states, n in {16, 28}, that
has a sink state and is synchronizing, whose exact reset threshold (computed by
BFS over subsets) is STRICTLY GREATER (direction: max) than n^2/4 + 2n - 9 (87
for n = 16, 243 for n = 28). It must also exceed every value for that n in any
newer source found by a fresh search before claiming (Volkov's list, papers
citing Ananichev-Vorel 2019). Two independent programs must confirm the reset
threshold.

## Checker / statistic

Exact reset threshold rt(A) by BFS over subsets from the full set Q, depth of
the first singleton reached (the bank's verification_method). This run's
instrument is Go (impl E, new this run) cross-checked against the pure-Python
BFS with witness replay from runs/2026-12-22-1310 lens-instrument (impl B).

Success object (n = 16): a DFA with exact rt >= 88. Current best of ours: 89.

## Thresholds

- A claim needs exact rt >= 88 at n = 16 (strictly greater than 87), agreed by
  impl B and impl E, plus a live-table novelty check before any claim.
- p1 (n = 17): exact rt >= 99 (strictly greater than ceil(17^2/4 + 2*17 - 9) = 98).

## Attack

- lens-tail-exhaustive: enumerate the structured family (a: permutation fixing
  the sink q0 = 0; b: permutation of Q\\{r} with b(r) = q0; Vorel tail k = 0 or 6
  for n' = 16 or 10) EXHAUSTIVELY for n' <= 8 by all permutations, and for n' >= 9 by
  a fixed set of random permutations; score every automaton with the exact rt.
  Question: is 89 the family's ceiling or only where SA stopped?
- lens-n17-longsa: long multi-seed anneal at n = 17 warm started from the saved
  94 object plus complete 2-opt around the best; question: can it pass 99 (p1)?

## Null design

null_test: not needed because this is an explicit object checked by a
deterministic checker (BFS) against a published table value; the comparison
object is the published bar 87 and the controls recorded earlier (400 random
controls reach at most 19, recorded in the dossier and in
runs/2026-12-22-1310/attempts/lens-family-search/code/null_test_400.txt).

## What would kill the run's line

- exhaustive family enumeration with max rt <= 89 at n = 16 (the family is
  exhausted at 89: the 89 object is the family optimum, nothing better there);
- n = 17 anneal below 99 after the full schedule (p1 not reached by this method).
