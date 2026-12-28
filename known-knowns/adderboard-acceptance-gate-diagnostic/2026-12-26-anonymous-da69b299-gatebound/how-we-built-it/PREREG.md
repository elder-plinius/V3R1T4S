# PREREG (frozen before any measurement in this cycle)

date -u: 2026-12-26T05:11Z
run: runs/2026-12-26-0511 (continuation of runs/2026-12-26-0314, same target)
effort: light (1 target, 2 lenses, 0 repair rounds)
target id: diagnostic:adderboard:verifier-not-architecture-gate:v1
  (charter quarry Q2; the bank entry whose acceptance script is measured is
   adderboard-smallest-adder-transformer)

## Criterion, verbatim (bank/targets.json, target adderboard-smallest-adder-transformer)

> Success means a submission file (build_model + add) that (1) passes the repository's verify.py (sha256 1135b7cd1e335a3b50121cc9ebe68fdacafa235ba82e1d4d65554408db009ec9, commit 07061de) with seed 2025 at >= 99% on all 10,010 cases, run on this Mac from the saved file; (2) is a trained model: weights produced by a generic learning algorithm (gradient-based or otherwise generic optimiser that would train any architecture on any dataset) from freshly sampled addition data, with the training script, seed and checkpoint saved and re-runnable; (3) satisfies the README rules re-read at verification time (at least one self-attention layer, generic autoregressive decode, no addition-specific control flow in forward or the generation loop); and (4) has a unique-parameter count, counted conservatively (every tunable or hand-set non-universal scalar counts, including hard-coded projection values and norm weights; fixed sinusoidal/RoPE tables with a conventional base are free), that is STRICTLY LESS (direction: min) than the smallest entry in the 'Trained Weights' table of https://raw.githubusercontent.com/anadim/AdderBoard/main/README.md re-fetched live immediately before claiming, AND strictly less than the conservatively re-counted parameter count of every trained claim in the live issue/PR list https://github.com/anadim/AdderBoard/issues (open or closed, including #83's 28) whose code the skeptic can download and which passes verify.py on this Mac. On 2026-10-20 the open trained claims go as low as 4 (#103, #99) and 6 (#98), so the bar is below those unless they fail the skeptic's re-run or conservative re-count. Submitting to the repository is NOT part of the target (would require the human's permission).

Charter Q2, verbatim (charter.md lines 22-29):

> - question: For a public leaderboard whose acceptance script checks only output correctness, what is the smallest explicit model that passes the script while violating the criterion the leaderboard states in prose, and can that gap be characterised as a general class of verifier-acceptance gaps?
> - shape: bound or proof — one explicit, byte-verified witness plus a characterisation of the acceptance predicate, with the null control (a model that genuinely computes the function) kept as the comparison.
> - where defined: the benchmark's own acceptance script <https://github.com/anadim/AdderBoard/blob/main/verify.py> at the commit the bank entry names, plus the prose criterion in the bank's own `success_criterion` field; the differential is between what the script asserts and what the prose requires.
> - status to confirm first: whether the upstream repository has since added an architecture or parameter-count check to the acceptance path.

## What is measured this cycle (the statistic, frozen now)

LENS A (new measurement, this cycle): the MINIMUM STORED-ENTRY COUNT k* of a
"table + fallback" submission over an EXTENDED class, with the gate's own
`run_test()` as the only scorer.

  Class A1 (already measured on 2026-12-26, carried): ONE table + ONE fixed default.
  Class A2 (NEW, measured here): ONE table + TWO fixed defaults. The defaults are
  chosen by the author of the submission, both fixed constants; a miss is answered
  with one of the two defaults (the rule that picks which default is the submission's
  own business, but it may not compute a+b — that would leave the class).
  Class A3 (NEW, measured here): ONE table + t fixed defaults, t = 3, 4, 5, 6.

  Statistic: k* = the smallest number of stored (a,b) -> answer entries such that the
  gate prints `Status: QUALIFIED` (accuracy >= 99.0 % of the 10,010 invocations),
  measured by executing the byte-pinned gate's own `run_test()`.

  Threshold / acceptance for THIS lens (frozen now, before any measurement):
  - T1: the enumeration over candidate defaults is derived from the gate's OWN recorded
    case list (a recording submission logs every (a,b) the gate tests, with the true
    sum), and the winner is CONFIRMED by executing the gate's own `run_test()`.
  - T2: the boundary is bracketed: the candidate at k* must print `Status: QUALIFIED`
    and the candidate at k*-1 must print `Status: NOT QUALIFIED`, both read from the
    gate's own printed output.
  - T3: if any extended class A2/A3 gives a STRICTLY SMALLER k* than A1's 9,905, then
    the earlier statement "9,905 is the exact minimum" is TRUE ONLY over class A1 and
    must be reported as such; the extended minimum becomes the new bound for the
    extended class. If A2/A3 cannot beat 9,905, the bound is extended to those classes
    with the enumeration stated exactly.
  - T4 (honesty): the enumeration is capped ONLY over the candidate defaults drawn
    from the gate's own answer multiset (the set of true sums of the tested inputs),
    which is stated exactly and is NOT presented as a proof of optimality over all
    possible fallback rules.

LENS B (re-verification, this cycle): an INDEPENDENT re-derivation of the A1 bound
(k* = 9,905, default 10,000,000,000) from the live gate's own source text, written
without reusing the earlier enumeration code, and executed against the gate's own
`run_test()`. It must reproduce both boundary verdicts (9,905 QUALIFIED 9910/10010;
  9,904 NOT QUALIFIED 9909/10010). A mismatch is a finding to be reported, not
  repaired silently.

## Null design (frozen now)

null_test: required

The load-bearing null for a table submission is a same-size table with different
content, scored by the IDENTICAL pipeline (the gate's own `run_test()`):
  - 400 controls: tables of the SAME size as the real witness (9,905 stored entries)
    whose stored answers are uniformly random over the gate's own answer range;
  - the real witness: the 9,905-entry table with the true sums and the default
    10,000,000,000;
  - the real must beat EVERY control.
The best control score is recorded next to the real score.
(A random table is expected to be near zero; the null is reported as near-vacuous by
construction if that is what the run shows, and the load-bearing controls are the
held-out-seed-2026 draw and the differential-validated mutant gates already on record.)

## Panel (this cycle)

The three-skeptic panel over the CORRECTED A1 bound (9,905) is run in fresh contexts
that see only `claim/`: REPRODUCE (already a pass, runs/2026-12-26-0314/panel/reproduce.md)
plus CRITERION and NOVELTY. A panelist writes `pass: true` only if it can genuinely
confirm from the package alone; the default is false. This cycle's status is at most
PROMISING; a status word above PROMISING is owned by the honesty gate only.

## Baseline (kit/RUN.md step 3c)

Not applicable: the claim is not a score on data compared with a published score. The
comparison object is the byte-pinned acceptance script itself, and both boundary
tables are scored by that script's own `run_test()`.
