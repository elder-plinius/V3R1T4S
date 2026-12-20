2026-12-19T21:26:30Z
id: subtraction-game-max-period-terms

The weight-five quarry has a dated gap beyond public rows 23 through 26. Time the two complete implementations, stop on disagreement, and restrict this question to A389690 at largest move 27. Do not search binary games.

## Success criterion

CONFIRMED: the exact value of the next unpublished term (A389689 at n = 25, or A389690 at n = 23), or of any later unpublished term once those are filled, using the entries' own definitions (S ranges over all subsets of {1, ..., n} that contain n; the period is the minimal eventual period, found as the first repeat of the length-n window of outcomes or Sprague-Grundy values), with all of: (1) an explicit maximising set S whose period an independent program recomputes exactly; (2) two independently written exhaustive searches over all 2^(n-1) sets that agree on the maximum AND on the full histogram of periods (number of sets with each period); (3) the term is not yet in the OEIS entry, its b-file or its history at verification time, and is not a value in Flammenkamp's 1997 record list (A389689 at n = 24 and 26..29, and 5296 at n = 30): those count as published although the OEIS entry lacks them. Submitting to OEIS is an action for the human only.

## Partial wins

p1 A correction of a published term: for some n already listed (n <= 23 in A389689, n <= 22 in A389690, or n = 24 and 26..30 in Flammenkamp's 1997 record list), an explicit set S with max S = n whose eventual period exceeds the listed value, confirmed by the OEIS Python program and one independent program.

## Frozen rule before scoring

Only A389690(27). The two independent earlier implementations from public PR #1515 (distinct authorship and algorithms) are each to be extended by a different isolated session, with independent audit of representable states. A set is encoded by the lower 26 bits for moves 1..26, always adding 27. Intervals are half open. The score of a set is the least eventual period of the SG values, confirmed by exact full-width state equality. Retain transients. No random fingerprints can establish equality. No truncation, no omissions or timeout exclusions. A failure to finish precludes an exhaustive claim.

Positive threshold: both engines independently cover [0,67108864), agree on every positive frequency and maximum, reproduce all previous maxima of this sequence through 26, and agree with available complete public counts at 23 and 26. A separate pointwise comparison of every 27 mask must agree and must reject a synthetic swap. Rebuild at least the numerically first maximiser from its moves with both the linked OEIS program and an independent direct recurrence. Report the multiplicity only if both exact counts match. Verify each maximising set recovered this way. The full object is the canonical header, one explicit maximiser and increasing positive period-count lines. Distinct inputs need not have distinct periods.

null_test: required
As an extra conservative diagnostic for period searches, generate 400 masks using random.Random(38969027).sample(range(1<<26),400) as single-set controls. Run each control and the actual first maximiser through both complete exact period pipelines on a one-element interval and through a direct independent evaluator. The scores must match for every input, the real score must strictly exceed the best control score, and the actual singleton must attain the exhaustive maximum. A tie fails this extra screen. This is an audit of the same per-set statistic on all 400 controls, not a p-value or evidence that an optimum beats chance. Only the exhaustive coverage establishes the maximum.

Calibration: hand-derived n=1..3, invalid inputs, earlier maxima and counts, deliberate mislabeled controls. A nonzero onset is permitted. No empirical benchmark. Do not infer other cells or a general bound. Require current OEIS entry, b-file and full history, review of older published work, filings and releases, a pre-claim status check and a fresh independent panel. A prior published value or inability to verify current status bars confirmation. No submission or contact.

Light, two lenses, no repair rounds. Start 21:24:53 UTC. Stop new lines at 22:20:53 UTC (80% of 70 minutes). Complete this restricted session by 22:34:53 UTC or earlier on usage stop. All longer work runs at low priority with checkpoints, explicit time caps and PIDs. Run compilation serially. Earlier size-12 pilot peak RSS 1736704 bytes. Measure again before parallel computations. No network mentor or Git pushes.
