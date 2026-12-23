# Pre-registration: extending the ladder past n = 400

Written **2026-12-01T22:55Z**, before any row above `n = 400` had been solved at `dps = 450`
and therefore before any digit count beyond the current claim of 276 was known. The highest
certified row at this moment is `n = 400`; `logs/rowcache_dps450.jsonl` holds solved rows
1..400 with no gaps, and nothing above 400 exists in any form.

This file exists because the 276-decimal claim's one weakness is that its node design was
chosen *after* its digit count was known. That could not be fixed retroactively - the
arithmetic is deterministic, so re-registering a design and re-running it on fixed data
registers nothing. New rows are the only way to get a genuinely out-of-sample test, and this
is it. **Everything below is fixed now and will not be changed after seeing a single new row.**

## 1. The design, fixed in advance

The current claim uses three pairs of disjoint ranges of `n`, chosen post hoc. The extension
applies **the same three designs, rescaled**, by a deterministic rule:

> Let `N` be the claim cap. Keep each pair's lower bound `n_lo` unchanged, and multiply each
> pair's split point by `N / 333`, rounding to the nearest integer. The upper block runs from
> the split point plus one to `N`.

With `N = 405` (see section 2), `405 / 333 = 1.216216...`, giving exactly:

| pair | low block | high block | nodes |
|---|---|---|---|
| A | `10 - 260` | `261 - 405` | 251 + 145 |
| B | `40 - 268` | `269 - 405` | 229 + 137 |
| C | `80 - 280` | `281 - 405` | 201 + 125 |

`214 x 1.216216 = 260.27 -> 260`, `220 x 1.216216 = 267.57 -> 268`,
`230 x 1.216216 = 279.73 -> 280`. No other pair will be tried, reported as a witness, or
substituted.

## 2. The caps, fixed in advance

- **Claim cap `N = 405`.** Condition (c) in its strict form requires every block's own largest
  `n` to rise by at least 20%, so the witnesses need rows up to `405 x 1.2 = 486`.
- **Target ladder extent: `n = 486`.**

**Contingency, also fixed now.** If the ladder reaches only `N_max < 486`, the claim cap
becomes `N = floor(N_max / 1.2)` and the three designs are rescaled by `N / 333` under the same
rounding rule. No cap will be chosen by inspecting which one gives more decimals. If
`N <= 333`, the claim stays at 276 and the extension is reported as not having reached far
enough to improve it.

## 3. The claimed digit count, fixed in advance

> `D = (the minimum agreement across pairs A, B and C) - MARGIN`

### AMENDMENT, 2026-12-02T13:55Z - made before any row above n = 440 existed

**`MARGIN` was fixed at 3. It is amended to `1 + M`, where `M` is the largest overclaim measured
at the new cap by the enumeration method described below.**

Why, and why this is not post-hoc tuning. The original 3 came from the 276-decimal claim, where
it was justified by "the worst overclaim found among disjoint pairs is 2". A reviewer then
enumerated **1.13 million** adjacent pairs over the *existing* `n <= 400` rows and refuted that:
overclaims reach **4**, and 16 determinations that license 276 or more contradict the
276-decimal string at its last decimal. A margin of 3 is therefore too thin, and the 276 claim
is being reduced to 275 for the same reason.

That evidence comes entirely from rows that existed before this pre-registration was written. It
says nothing about the extension's results, which did not exist when this amendment was made:
rows 441-486 were still unsolved, and no determination at the new cap had been computed. So this
amends a rule in the light of old data, before the new data exists - which is the only kind of
amendment that is worth anything.

**`M` is to be measured, not chosen**, by the same method: enumerate adjacent pairs of disjoint
ranges over the certified set at the new cap, compare each pair's licensed count against its
accuracy relative to the determinations that reach furthest, and take the largest excess. The
enumeration, its count, and the contradicting pairs it finds are to be published whatever they
show. If `M` cannot be measured for lack of time, `MARGIN` falls back to **5**, which is one
more than the largest overclaim known at the time of writing.

### The original rule, kept for the record

The subtraction of 3 was the margin convention used at 276, where the three pairs licensed 279,
281 and 285 and the claim was set at the weakest minus three.

The condition (c) witnesses, under the same rescaling rule with every block's own `n_max`
multiplied by 1.2 and rounded up:

| pair | witness low block | witness high block |
|---|---|---|
| A | `10 - 312` | `313 - 486` |
| B | `40 - 322` | `323 - 486` |
| C | `80 - 336` | `337 - 486` |

## 4. Acceptance conditions, all of which must hold

1. Every row used carries a certificate with `verdict PASS` and `clears_1e-60` true.
2. Pairs A, B and C do not contradict each other anywhere inside the prefix all three
   determine.
3. All three condition (c) witnesses reproduce every one of the `D` claimed decimals.
4. The first 50 decimals match the live A073001 b-file, re-fetched immediately before claiming.
5. `D > 276`.

**If any of these fails, the claim stays at 276 and the failure is reported as a failure**, not
as a reason to look for a different design, a different cap or a different margin.

A specific prediction, recorded so it can be wrong: the current data suggests `D` near 340.
Writing that down is not a commitment to reach it. If the extension returns, say, 310, the
report will say 310 and will not present 340 as having been expected to be approached.

## 5. Why decimals past `D` will still not be claimed

The pairs will license more than `D`, and the condition (c) witnesses more again, because they
use more rows. Those larger figures are not claimed, for the same reason as at 276: testing
condition (c) on them in turn would need rows beyond `486 x 1.2 = 584`, which will not exist.

## 6. Digits are truncated, not rounded

As at 276. The continuation past the last claimed decimal will be printed so a reader can see
why a rounding checker's last digit may differ by one.

## 7. The compute plan, and why it is shaped this way

Measured from the existing `dps = 450` log at `n = 400`: **solve 128.5 s, certify 13.3 s** per
row, with the exact integer re-check switched off in that run. The solver is walked through
every degree, warm-starting each from the one before, and from cold seeds it fails at every
`n >= 7` - so **the solve chain cannot be parallelised at all**. The 201-400 run parallelised
the *certification and re-check* of rows whose solutions were already cached, not the solving.

Accordingly:

- **Phase 1, strictly sequential, one process:** extend the chain `401..486` with
  `--recheck=off`, appending each solved row to a working copy of the cache. Estimated about
  5 h, from the measured per-row solve cost scaled by the fitted exponent.
- **Phase 2, parallel, 7 workers:** the exact integer re-check (`--recheck=fmpz`) of rows
  `401..486`, read from the completed cache so no row is solved twice. This is the expensive
  part - it is what the 11 h job this morning was - and it is embarrassingly parallel.
- **7 workers, not more.** Measured throughput on this machine is 1.00x / 1.52x / 3.10x at
  1 / 2 / 7 workers: the work is memory-bandwidth bound, every worker holds 97-98% of a core,
  and the five workers beyond two bought only 1.58x. More processes would be slower, not
  faster.

**The digits do not depend on phase 2.** The brackets come from phase 1; the exact re-check is
a second, independent re-proof of brackets already certified. If phase 2 is incomplete by
morning, the claim can still be stated from phase 1 with the re-check reported as partial - and
if phase 2 contradicts any row, acceptance condition 1 fails and the claim is withdrawn.

## 8. What is not being changed

The 276-decimal claim in `claim_r5/` and its package stay exactly as they are. The extension,
if it succeeds, becomes a separate claim folder. Nothing in this file licenses editing the
existing claim, and no outward action is authorised by it: no submission, pull request or
message will be sent without the operator's explicit instruction.
