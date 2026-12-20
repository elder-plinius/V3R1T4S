context: subagent (fresh context, sonnet)

## What was implemented

Own Python 3 standard-library program, `skeptic_check.py` (lives in `claim/`), built directly
from `claim/CLAIM.md`'s "Definitions" section, before looking at `claim/object/` in any detail
beyond listing its files and columns. The docstring of the script quotes the definitions it
implements verbatim. Summary of what got built, from `claim/data/sperm-whale-dialogues.csv` only:

- Streams: rows grouped by REC, stable-sorted by TsTo (ties keep file order for free from a
  stable sort).
- Folds: distinct REC strings sorted (plain Python string order), i-th REC -> fold `i mod 5`.
- Per outer fold (5 folds): bin edges from the Duration of every row in that fold's 4-fold
  training union (`d[floor(k*n/5)]` for k=1..4), token = `(min(nClicks,10)-1)*5 + bin` (token
  space 50); click-count-only token = `(min(nClicks,10)-1)*5` (edge/fold-independent).
- Test positions (structural, independent of fold/edges): t>=2 in its stream, Whale(t) !=
  Whale(t-1), Whale(t) seen at some earlier index; s = latest same-whale index < t, o = t-1,
  lag = latest different-whale index < t-1 (missing if none).
- Components U, C, S, O, L exactly per the quoted formulas; U over every coda of the fitting
  REC set; C from the position's own in-stream prefix; S/O/L as smoothed conditional counts
  over test positions of the fitting set, falling back to U(x) when the context is missing or
  unseen.
- Models M_rep=mix(U,C), M_self=mix(U,C,S), M_other=mix(U,C,O), M_full=mix(U,C,S,O),
  M_lagfull=mix(U,C,S,L), plus click-count-only M_self/M_full.
- Weights: for each outer fold f, for each of its 4 training folds g, fit U/S/O/L on the other
  3 training folds (outer fold f's own edges), score g's test positions, pool over the 4 g, run
  EM from uniform weights (<=200 iters, stop at max |Δw| <= 1e-10). Then refit U/S/O/L on the
  full 4-fold training union and score the held-out fold f with those weights.
- CE = mean of -log2 p(true token) over all 2047 test positions of the 5 held-out folds.
- Own paired REC-group bootstrap, 10,000 resamples, seed 777 (deliberately not the author's
  seed), resampling REC groups with replacement, statistic = sum of per-position log-prob
  differences in the resample / number of positions in the resample, percentiles 2.5/97.5.

## Exact command

```
nice -n 19 timeout 1500 python3 skeptic_check.py
```
(run with cwd = `claim/`)

## Real printed output (copied verbatim)

```
n_rows=3840 n_recs=219 n_test_positions=2047
n_test_positions = 2047
CE(M_rep)     = 2.623397
CE(M_self)    = 1.946303
CE(M_other)   = 2.519120
CE(M_full)    = 1.933346
CE(M_lagfull) = 1.939251
G = CE(M_self) - CE(M_full) = 0.012957
CE(M_lagfull) - CE(M_full) = 0.005905
click-count-only CE(M_self) = 0.827032
click-count-only CE(M_full) = 0.827054
click-count-only G = -0.000022
bootstrap G 95% interval = [0.000468, 0.024543]
bootstrap lag-diff 95% interval = [-0.005458, 0.016061]
bootstrap click-count-only G 95% interval = [-0.001888, 0.001834]
per_position_probs.csv rows = 2047; matched on (rec,t) = 2047; missing = 0
max_abs_diff p_self  = 0.000000000
max_abs_diff p_full  = 0.000000000
max_abs_diff p_rep   = 0.000000000
max_abs_diff p_other = 0.000000000
elapsed = 70.6s
```

Also verified independently before running the model: `sha256sum data/sperm-whale-dialogues.csv`
= `1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2`, matching the hash quoted in
CLAIM.md.

## Match / mismatch table

| Quantity | Claimed (CLAIM.md / primary_result.json) | Reproduced | Diff | Within 1e-4 bits? |
|---|---|---|---|---|
| n test positions | 2047 | 2047 | 0 | n/a, exact |
| CE(M_rep) | 2.623397 | 2.623397 | 0.000000 | yes |
| CE(M_self) | 1.946303 | 1.946303 | 0.000000 | yes |
| CE(M_other) | 2.519120 | 2.519120 | 0.000000 | yes |
| CE(M_full) | 1.933346 | 1.933346 | 0.000000 | yes |
| G = CE(self)-CE(full) | 0.012957 | 0.012957 | 0.000000 | yes |
| CE(lagfull)-CE(full) | 0.005905 | 0.005905 | 0.000000 | yes |
| click-count-only G | -0.000022 | -0.000022 | 0.000000 | yes |
| per-position max\|Δp_self\| vs object/per_position_probs.csv | - | 0.000000000 | 0 | yes (exact) |
| per-position max\|Δp_full\| vs object/per_position_probs.csv | - | 0.000000000 | 0 | yes (exact) |
| per-position max\|Δp_rep\| vs object/per_position_probs.csv | - | 0.000000000 | 0 | yes (exact) |
| per-position max\|Δp_other\| vs object/per_position_probs.csv | - | 0.000000000 | 0 | yes (exact) |
| bootstrap G interval (claimed, author's seed) | [0.000509, 0.024331] | [0.000468, 0.024543] (seed 777) | overlaps, same shape | informational only |
| bootstrap lag-diff interval | [-0.005244, 0.015936] | [-0.005458, 0.016061] (seed 777) | overlaps, same shape | informational only |
| bootstrap click-count-only G interval | [-0.001872, 0.001848] | [-0.001888, 0.001834] (seed 777) | overlaps, same shape | informational only |

All four CE values, both difference statistics (G and the lag control), and the click-count-only
G reproduced to the printed 6 decimals with zero difference, well inside the 1e-4 bit tolerance.
All 2047 rows of `object/per_position_probs.csv` matched on (rec, t) with zero missing rows, and
the reproduced p_rep/p_self/p_other/p_full agree with the author's values to the full precision
printed (max abs diff 0 at 9 decimals, i.e. effectively floating-point-identical). The three
bootstrap intervals, built with an independent seed and resampling scheme chosen from the prose
description rather than copied from the author's code, land in essentially the same region as the
claimed intervals (all three overlap substantially and none changes the qualitative conclusion:
G's interval excludes 0 on the low side near 0.0005, the lag-diff interval straddles 0, and the
click-count-only interval straddles 0 and is tiny).

## Ambiguities in the definitions and how they were resolved

1. **Where bin edges are "scored" from across the nested fitting steps.** CLAIM.md titles the
   edges section "Bin edges (per outer fold)" and separately says "tokens use the edges of the
   fold being trained or scored," which could be misread as implying a fresh, inner-level edge
   recomputation during the leave-one-training-fold-out step. No formula for such an inner-level
   edge set is given anywhere in the file. Resolved by computing edges exactly once per outer
   fold f (from f's full 4-fold training union) and reusing that single edge set unchanged for
   every inner g-step and the final refit/scoring inside that same outer pass — i.e. "the fold
   being trained or scored" is read as "the outer fold whose pipeline we are currently inside."
   This is also the only reading consistent with the per-position reference file matching exactly,
   which it does.
2. **"a context never seen in fitting gives U(x)"** is not a separate code path: with the stated
   formula, n_ctx(context)=0 already forces S/O/L down to U(x)/1 = U(x) automatically. Only a
   genuinely *missing* lag (no index < t-1 with a different whale exists at all) needed an
   explicit special case, since there is no context value to look up.
3. **Whether positions with missing lag contribute to L's fitting counts.** Read as: a position
   with no lag value carries no lag context, so it is skipped when building the n_L(lag,x) /
   n_L(lag) tables (it can't be counted under any bucket), but it is still a normal *scoring*
   position for M_lagfull — there its L probability is simply U(x), per point 2.
4. **REC string sort order** for fold assignment: used plain Python string comparison (ASCII/
   Unicode code-point order), since CLAIM.md just says "sort the distinct REC strings."
5. **Bootstrap resampling universe.** "Resample REC groups with replacement" was taken to mean
   the groups that actually carry at least one test position (a REC with zero qualifying
   positions contributes nothing to either the numerator or denominator of the per-resample
   ratio, so whether it is included in the draw pool changes only how often a "blank" draw
   dilutes a given resample, not the quantity being estimated); the resample size per draw was
   set equal to the number of such REC groups, drawn independently with `random.Random(777)`,
   explicitly not the author's seed.

No other ambiguity needed resolving; the EM stopping rule, the mixture definitions per model, and
the CE/pooling definitions were all unambiguous and implemented literally.

## Note on primary_result.json

`object/primary_result.json` also reports bootstrap intervals for `rep-other`, `rep-self`, and
`other-full` differences that are not mentioned in CLAIM.md's claimed-numbers list and are outside
the scope of this reproduction task (REPRODUCE.md asks only for the four CE values, G, the lag
control, and the click-count-only G); they were not recomputed and are not part of the pass/fail
judgment here.

pass: true
