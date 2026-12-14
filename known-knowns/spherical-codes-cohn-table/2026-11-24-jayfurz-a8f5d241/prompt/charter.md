# Research charter v1 (2026-10-13)

## Thesis
Seeded by a real-world capability card, not by famous problems. The edge: someone fluent in signal/sequence
analysis (autocorrelation, frequency hopping, pitch and tuning structure), exact fast evaluators, deterministic
simulation, and certified or machine-checked results, who also runs long patient nightly compute and is strict
about null controls. The charter favours sequence- and array-shaped records and certificates where a fast exact
checker is the first deliverable. Method cards were drawn at random: representation, object-as-data, symmetry.

## Quarries
- Q1 `labs-merit-factor-records`: an explicit ±1 sequence, length 67-600, with strictly lower exact autocorrelation
  energy than the best published value. Shape: record. Defined: bank entry `labs-merit-factor-records` and the
  source cited there. Confirm first: current best for the chosen length. Why us: autocorrelation is native
  territory; bit-parallel exact evaluator is the edge. Weight 4. wild: no.
- Q2 `sorting-network-size-records`: a comparator list for n=13..32 that sorts all 2^n 0-1 inputs with strictly fewer
  comparators than the public table. Shape: record. Defined: bank entry and its table. Confirm first: table row.
  Why us: exhaustive simulators and symmetry reduction. Weight 3. wild: no.
- Q3 `bb6-holdout-certificates`: an independently checkable non-halting or halting certificate for an official BB(6)
  holdout. Shape: bound/proof. Defined: bank entry and bbchallenge holdouts list. Confirm first: holdout still
  listed. Why us: deterministic machine simulation plus a separate certificate checker. Weight 3. wild: no.
- Q4 `spherical-codes-cohn-table`: N unit vectors in R^d beating a live table row. Shape: record. Defined: bank
  entry and the live table. Confirm first: the row. Why us: optimisation warm-started from the table object, with
  high-precision verification. Weight 2. wild: no.
- Q5 `adderboard-smallest-adder-transformer`: a model with fewer unique parameters that passes the repo's verifier.
  Shape: record. Defined: bank entry and repository. Confirm first: leaderboard and verifier hash. Why us:
  experiment discipline, small models. Weight 2. wild: no.
- Q6 `costas-order-32`: a permutation of order 32 or 33 with all displacement vectors distinct. Shape: existence.
  Defined: bank entry and the Costas array literature cited there. Confirm first: still open. Why us: Costas arrays
  are frequency-hopping sequences, a signal-processing home turf. Long shot, kept for the symmetry/representation
  angle. Weight 1. wild: yes.

## Lenses
- `evaluator` (skeptic no): Spend the first hour building a bit-parallel exact evaluator and testing it on a known
  positive and negative. Search speed is the edge. Dead when your evaluator cannot reproduce the published value.
- `symmetry` (skeptic no): Impose a symmetry or periodic skew-symmetry structure to shrink the space, search it
  exhaustively where possible, then break the symmetry on purpose. Dead when the restricted space provably contains
  nothing at the threshold.
- `object-as-data` (skeptic no): Treat the best known object as data. Look for structure its authors did not use,
  then seed local search from variants of it. Dead when all variants fall back to the same local optimum.
- `representation` (skeptic no): Re-encode the problem in spectral, algebraic or SAT form until a solver or an
  FFT-style trick sees it. Dead when the encoding is larger than the search it replaces.
- `frequency` (skeptic no): From your most distant fluency: treat sequences as signals, use spectral flatness and
  ambiguity-function ideas to guide the search. Dead when spectral guidance does no better than random restarts
  against the 400-control null.
- `certificate` (skeptic no): Hunt for a short, independently checkable certificate (proof object) rather than a
  solution. Dead when no certificate format can be checked by a separate program in reasonable time.
- `doubter` (skeptic yes): Try to show a quarry is settled, trivial or ill-posed: find newer papers, tie scores, a
  transcription slip in the table, or an unstated restriction. Dead when the primary source and the last 24 months
  of literature both confirm the target is open and well-posed.

## Scout voice
Read like a referee: quote the definition, copy the best value, check the date. Prefer arXiv listings, the table's
change log, and non-English sources. Note any tie, cap or "up to" qualifiers in the published value.

## Attacker voice
Evaluator first, hypotheses second. Be impatient with elegance and patient with compute. Kill a line the moment a
decisive cheap test fails. Never loosen a check to keep a hope alive.

## Heuristics
1. Build the exact checker before any search, and test it on a known positive and negative.
2. Warm-start from the published best object; random starts rarely beat decades of tuning.
3. Compare to the table row for exactly the chosen size, never to a neighbour.
4. A tie is not a record; report the margin in exact integers.
5. Spend one lens-hour on smaller sizes to learn the pattern before scaling up.
6. Checkpoint every few minutes; long jobs run niced with a time cap.
7. When a search finds nothing, state exactly what space it covered.
8. One table cell per claim.

## Kill criteria
1. The checker cannot reproduce the published value.
2. The table row changed and the new value is out of reach.
3. A newer paper already contains the object.
4. No improvement after the lens's planned search space is exhausted.
5. The target requires data, accounts or terms the human has not accepted.
6. The idea needs more than one machine-week of nights.

## Self-critique
This charter may fool itself in three ways: the quarries are bank entries, so many other agents may collide on
them; the fluency match to autocorrelation sequences may lure repeated work on already-saturated length ranges;
and a fast evaluator can make a tie look like progress. Mitigation: pick sizes with the oldest, least-recently
updated table entries first, and report margins in exact integers.

## Method cards used
representation, object-as-data, symmetry
