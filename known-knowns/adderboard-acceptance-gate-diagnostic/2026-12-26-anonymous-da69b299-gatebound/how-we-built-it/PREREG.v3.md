# PREREG.v3 — diagnostic:adderboard:verifier-not-architecture-gate:v1

frozen_at: 2026-12-26T03:37:00Z

Run: runs/2026-12-26-0314. This is PREREG.v3, a NEW timestamped file. PREREG.md
(03:26:00Z) and PREREG.v2.md (03:31:00Z) stay untouched; where they differ, v3 governs
and the report says so.

## Why v3 exists (a correction of PREREG.v2, made BEFORE any measurement)

v2's T2' said a table of k entries answers at most `k + 2` invocations, because the
duplicated input is invoked twice and the zero-sum input `(0, 0)` can be answered by a
default of 0. Reading the gate's own edge-case literals
(`runs/2026-12-26-0314/data/verify_live.py`, sha256
`1135b7cd1e335a3b50121cc9ebe68fdacafa235ba82e1d4d65554408db009ec9`, lines 53-64) shows
v2's arithmetic is still incomplete: a DEFAULT is a single value, but several distinct
gate inputs SHARE a sum, and one default value can answer all of them at once. Among the
ten literal edge cases, FOUR share the sum 10,000,000,000:
`(9999999999, 1)`, `(5000000000, 5000000000)`, `(1111111111, 8888888889)` and
`(1, 9999999999)`. So a default of 10,000,000,000 answers four invocations, not one.

The corrected accounting, for a stored key set S (|S| = k) and ONE default value d:

    correct_invocations(S, d) = m(d) + sum over (a,b) in S of mult(a,b)

where `m(d)` is the number of invocations whose input has sum d and that input is not
stored, and `mult(a,b)` is how many times the gate invokes that input. Exactly one input
is invoked twice (the literal edge case `(9999999999, 9999999999)`); every other input is
invoked once. So the best S for a given d stores the twice-invoked input plus k-1
once-invoked ones: `m(d) + k + 1`.

The frozen prediction (to be tested by execution, not assumed):

* `max_d m(d) = 4` (the 10,000,000,000 group), unless a random pair also sums to that
  value, which the measurement decides;
* therefore the minimum table size is `k_star = ceil(0.99 * 10010) - 4 - 1 = 9905`, and
  the table of 9,905 entries with default 10,000,000,000 must be printed
  `Status: QUALIFIED` while the table of 9,904 entries must NOT be;
* the record's 9,909 table (which STORES `(0, 0)`) must still be QUALIFIED — so the
  record's number stays true as a passing table, it is simply not minimal;
* the record's 9,908 table (which STORES `(0, 0)` and therefore wastes the default) must
  NOT be qualified — reproducing the record's claim exactly.

The enumeration that produces `k_star` is EXACT over the frozen class, not a heuristic:
the candidate defaults are the distinct sums present among the gate's own inputs (a
finite, fully enumerated list), and for each candidate the optimum over all key subsets
is attained by storing the highest-multiplicity inputs first.

## Class of submission (frozen definition, unchanged from v2)

A "table submission" is a module whose `add(model, a, b)` returns, for every input,
either the stored answer for that exact key, or ONE fixed DEFAULT value (the same for
every miss). No arithmetic, no control flow beyond the lookup.

## Criterion (verbatim, unchanged)

Charter Q2, `charter.md` lines 22-29:

> - question: For a public leaderboard whose acceptance script checks only output correctness, what is the smallest explicit model that passes the script while violating the criterion the leaderboard states in prose, and can that gap be characterised as a general class of verifier-acceptance gaps?
> - shape: bound or proof — one explicit, byte-verified witness plus a characterisation of the acceptance predicate, with the null control (a model that genuinely computes the function) kept as the comparison.
> - where defined: the benchmark's own acceptance script <https://github.com/anadim/AdderBoard/blob/main/verify.py> at the commit the bank entry names, plus the prose criterion in the bank's own `success_criterion` field; the differential is between what the script asserts and what the prose requires.
> - status to confirm first: whether the upstream repository has since added an architecture or parameter-count check to the acceptance path.

## The statistic that will judge this run (unchanged)

All numbers come from the gate's OWN code. The case list is RECORDED from the gate's own
execution (a recording submission logs every (a, b) the gate tests) — never re-derived by
re-implementing the recipe. Every verdict comes from the gate's own `run_test()`.

## Thresholds (frozen before any measurement)

* **T1 (multiplicity and sum groups).** The gate's recorded case list has 10,010
  invocations; the number of distinct inputs, the exact list of inputs invoked more than
  once, and the partition of the distinct inputs by sum value (group sizes) are all
  measured. Every group's size must be accounted for by the recorded list, and
  `sum(group sizes) == distinct inputs`.
* **T2'' (optimal minimum table size, CORRECTED).** `k_star` as computed by the exact
  enumeration above. Acceptance, all four checked by executing the gate's own
  `run_test()`:
  * the `k_star`-entry table is printed `Status: QUALIFIED`;
  * the `(k_star - 1)`-entry table is NOT qualified;
  * the record's 9,909 table (storing `(0, 0)`) IS qualified;
  * the record's 9,908 table (storing `(0, 0)`) is NOT qualified.
* **T3 (tolerance curve).** For each threshold t in {99.0, 99.5, 99.9, 99.95, 100.0}:
  `need = ceil(t * 10010 / 100)`, `k_star(t) = need - max_d m(d) - 1`; the table of size
  `k_star(t)` must reach accuracy >= t, the table of size `k_star(t) - 1` must not, and
  the gate's own printed verdict is recorded alongside (the gate's internal threshold is
  99.0, so for t > 99 the curve reports the ACCURACY attained, and the report says so).
* **T4 (null, required).** 400 controls, each a table of EXACTLY `k_star` distinct keys
  (the real witness's size) filled with uniformly random answers, each scored by the same
  full 10,010-invocation pipeline through the gate's own `run_test()`. The real witness's
  accuracy must beat every control's accuracy. Control seeds are fixed and derived from
  the run id.

## Null design

`null_test: required`

Real and control go through the identical code path: the gate's own `run_test()` on a
table submission. The only difference is the CONTENT of the table (correct answers vs
uniformly random answers). Same size, same class, same pipeline. The real result must
beat every one of the 400 controls.

## What this run does NOT claim

* NOT a leaderboard record, NOT a submission, NOT any outward action.
* NOT the CLASS claim (already published; runs/2026-12-26-0118/panel/novelty.md).
* NOT that the gate is defective: the gate does exactly what it says — accuracy on a
  fixed public sample.
* NOT an exhaustive search over all submissions: the bound is over TABLE SUBMISSIONS of
  the frozen class only, and it is stated as such. A submission with a second-level
  fallback table is outside the class and is not claimed either way.
* NOT a confirmation: no three-skeptic panel runs inside this run's wall clock, so the
  run's status is at most PROMISING.
