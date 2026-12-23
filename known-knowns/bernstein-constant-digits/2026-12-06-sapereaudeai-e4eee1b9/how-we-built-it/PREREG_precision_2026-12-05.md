# Pre-registration: raising the working precision, after the n > 400 extension failed

Written **2026-12-05T19:12:51Z**, before any row above `n = 60` has been solved at `dps = 600`
and before any determination of `beta` at `dps = 600` exists in any form. Nothing in
`logs/` carries `dps 600`; the only `dps = 600` artefacts anywhere are the three bracket widths
and two wall-clock timings disclosed in section 2 below, from a 59-row cost probe in a scratch
directory that computed no digit of `beta`.

**Everything below is fixed now and will not be changed after seeing a single new row.**

## 1. Why this file exists

`PREREG_extension_2026-12-01.md` fixed a design, a cap and a margin rule before any row above
400 existed, and `RESULT_extension_2026-12-02.md` reported the outcome: **rejected**. The three
pre-registered pairs at cap `N = 405` agree on 325, 328 and 332 decimals, the rule
`D = min(agreement) - MARGIN` specified `D = 322`, and all three strict condition (c) witnesses
determine **fewer** decimals than that - 301, 305 and 309. Acceptance condition 3 failed.

That failure was diagnosed and the diagnosis is the reason for this file. Raising a block's
largest `n` by 20% always adds nodes; extrapolation amplification rises about 0.36 decades per
node while the input bracket width is fixed by `dps`; so a witness always pins **less** than the
pair it tests - measured as -19 decimals at cap 333 and -24 at cap 405. At cap 333 that was
harmless, because the standing claim of 274 sits far below the witness ceiling of 326. At cap
405 the rule put the claim above the ceiling and the same step became fatal.

`RESULT_extension_2026-12-02.md` section 6 states the consequence: **the lever is `dps`, not more
rows**, and any future attempt needs its rule fixed in advance against that failure. This file
does both.

**Why a new rule cannot simply be applied to the rows already in hand.** The witnesses at
`dps = 450` determine 301, 305 and 309 decimals, so a rule reading
`D = min(witness agreement) - 5` would specify `D = 296` today, with no new computation. That is
**not claimed and will not be claimed**, for the reason the 12-01 pre-registration gave in its
own words: *"the arithmetic is deterministic, so re-registering a design and re-running it on
fixed data registers nothing."* Choosing a rule after seeing the numbers it will be applied to is
the defect that sank the 276-decimal claim. New data is the only thing that makes a rule change
worth anything, and new data is what this file commits to.

## 2. Everything already known, disclosed so a reader can judge what could have biased this file

Stated in full, because the value of a pre-registration is exactly the part of the outcome it
could not have known:

- The standing claim is **274 decimals**, filed 2026-12-05 as a draft pull request
  (`elder-plinius/V3R1T4S#1354`, package `2026-12-05-sapereaudeai-e7784403`). It stays as it is;
  see section 9.
- At `dps = 450`, cap 405: pairs A, B, C agree on **325, 328, 332**; witnesses A', B', C' agree
  on **301, 305, 309**. Every pair's agreement equals the smaller of its two blocks' pinned
  counts exactly, so at that cap the determination is **precision-limited** and nothing
  disagrees anywhere inside what the blocks pin.
- The largest overclaim `M` measured on this target is **4**, measured at caps 405 and 486 by two
  review rounds and **not by us**.
- The best adjacent counterexample's licence rises with the cap: 275 at 333, 276 at 400 and 405,
  **277** at 486.
- A **post-hoc side trial on 2026-12-05**, run after results were seen and reported as such:
  merging the shipped 400-row extract with `logs/certs_ext_401-486_dps450.jsonl` and re-running
  the shipped checker shows all eleven designs that satisfy condition (a) at exactly 274 and
  disagree **revert** under condition (c), as do `9-207 | 311-400` and `215-313 | 314-400`. That
  bears on the defence of 274 and not on any figure in this file.
- The pinned count of a low block **falls** as rows are added: `10-120` pins 401, `10-260` pins
  350, `10-486` pins 267.
- From the cost probe of section 7: `dps 450 -> 600` buys **+149.6, +150.8 and +150.1** decades
  of bracket width at `n = 20, 40, 60`, and costs **1.69x** on a 59-row chain, 1.73-1.74x per row
  at `n = 55..60`.

**What is not known and cannot be known before the run:** where the model-truncation limit sits.
At cap 405 and `dps = 450` nothing disagrees inside what the blocks pin, so truncation binds
somewhere **above 332** and has never been measured. It is the quantity that decides whether this
attempt gains 60 decimals or 170.

## 3. The design, fixed in advance - unchanged from 2026-12-01

Not re-chosen. The same three pairs, by the same deterministic rule, at the same cap:

> Let `N` be the claim cap. Keep each pair's lower bound unchanged, and multiply each pair's
> split point by `N / 333`, rounding to the nearest integer. The upper block runs from the split
> point plus one to `N`.

Claim cap **`N = 405`**, because strict condition (c) needs rows to `405 x 1.2 = 486`.

| pair | low block | high block | nodes |
|---|---|---|---|
| A | `10 - 260` | `261 - 405` | 251 + 145 |
| B | `40 - 268` | `269 - 405` | 229 + 137 |
| C | `80 - 280` | `281 - 405` | 201 + 125 |

Condition (c) witnesses, every block's own largest `n` multiplied by 1.2 and rounded up:

| witness | low block | high block |
|---|---|---|
| A' | `10 - 312` | `313 - 486` |
| B' | `40 - 322` | `323 - 486` |
| C' | `80 - 336` | `337 - 486` |

**No other pair will be tried, reported as a witness, or substituted.**

## 4. The precision, fixed in advance

- **`dps = 600` for every row `n = 1..486`**, Arb precision chosen per row by the certifier's own
  `recommended_prec`.
- Every row is **re-solved from scratch** at the new precision. No `dps = 450` row is reused in
  the claim, and the two generations are kept in separate files so neither can be mistaken for
  the other.
- `dps = 600` is chosen because it is the value `RESULT_extension_2026-12-02.md` section 6 costs
  out, so this attempt is priced against a figure written before it. It is **not** chosen by
  trying several and keeping the best.

## 5. The claimed digit count, fixed in advance - and the fix for the 12-02 failure

> **`D = (the minimum agreement across all six determinations A, B, C, A', B', C') - (1 + M)`**

The change from 12-01 is that the **witnesses are inside the minimum**. That is the whole fix:
condition (c) can then confirm `D` by construction, because every witness agrees on at least
`min(...) > D` decimals. Taking the minimum over all six also guarantees `D` never exceeds what
condition (a) licenses. The rule is specified this way *before* the data, which is the only way
it is worth anything.

`M` is **to be measured, not chosen**: enumerate adjacent pairs of disjoint ranges over the
certified set at cap 486, score each pair's licensed count against the determinations that reach
furthest, and take the largest excess. The enumeration, its count and every contradicting pair it
finds are to be published whatever they show. Any enumerator written for it is a program written
after results are seen and will be a **new dated file, reported as such**.

**If `M` cannot be measured, `MARGIN` falls back to 5**, one more than the largest overclaim ever
measured on this target. The fallback is fixed here so it cannot be tuned later.

## 6. Acceptance conditions, all of which must hold

1. Every row used carries a certificate with `verdict PASS` and `clears_1e-60` true.
2. Pairs A, B and C do not contradict each other anywhere inside the prefix all three determine.
3. All three condition (c) witnesses reproduce every one of the `D` claimed decimals.
4. The first 50 decimals match the live A073001 b-file, re-fetched immediately before claiming.
5. `D > 274`.

**If any of these fails, the claim stays at 274 and the failure is reported as a failure** - not
as a reason to look for a different design, a different cap, a different margin or a different
precision.

The stopping rule from the original pre-registration carries over unchanged: no decimal beyond
50 is claimed unless the fit reproduces decimals 40-50 without them as input, and the reverted
A073001 digits `a(50)-a(106)` are **not** a target, a seed or a check, and agreement with them
will not be offered as evidence.

## 7. The compute plan, and the contingency

Measured, not assumed. Fitted from the run's own logs at `dps = 450`:
solve `t = 4.675e-03 * n^1.768` (26% mean residual), certify `t = 2.620e-04 * n^1.863`. Summed
over `n = 1..486`: **12.9 h** solve and **1.3 h** certify. Scaled by the **1.72x** measured
directly in the probe: about **22 h** solve and **2.2 h** certify, the latter parallelisable at a
measured 2.8x on 7 workers.

- **Phase 1, strictly sequential, one process.** The solve chain cannot be parallelised at all:
  cold seeds fail at every `n >= 7`, so each degree warm-starts from the one before. `--recheck=off`.
- **Phase 2, the exact integer re-check, optional.** As in 12-01 section 7: the digits come from
  phase 1's certified brackets, and the exact re-check is a second, independent re-proof of
  brackets already certified. It may be reported as partial or not run, and that status will be
  stated plainly. **If it contradicts any row, acceptance condition 1 fails and the claim is
  withdrawn.** Measured cost at `dps = 450` for only 86 rows was 99 h of per-row time, so at 486
  rows and higher precision it is not affordable here and is expected to be reported as not run.

**Contingency, fixed now.** If the chain stops at `N_max < 486`, the claim cap becomes
`N = floor(N_max / 1.2)` and the three designs are rescaled by `N / 333` under the same rounding
rule. No cap will be chosen by inspecting which one gives more decimals. If `N <= 333`, or if the
resulting `D <= 274`, the claim stays at 274 and this attempt is reported as not having improved
it.

## 8. A prediction, recorded so it can be wrong

The witness ceiling at cap 405 and `dps = 450` is 301 decimals, and precision buys pinned
decimals about 1:1, so the ceiling should land near **451** and `D` near **445** - unless the
model-truncation limit binds first, which it must do somewhere above 332. A plausible outcome is
therefore anywhere in **333 to 445**.

Writing that down is not a commitment to reach it. If the run returns 350, the report will say
350, and will not present 445 as having been expected to be approached. If it returns `D <= 274`,
section 6 applies and the attempt is a failure.

## 9. What is not changed, and what is not authorised

The standing claim stays exactly as it is: package `2026-12-05-sapereaudeai-e7784403` and draft
pull request **#1354** are untouched, and nothing in this file licenses editing either. After a
pull request is open a fix is a new submission, so if this attempt succeeds it becomes a **new
claim folder and a new submission-id**, and #1354 is superseded rather than amended.

**No outward action is authorised by this file**: no submission, pull request, comment, review
reply or message of any kind will be sent without the operator's explicit instruction, and the
submission handshake in `kit/SUBMIT.md` section 3.1 applies in full to anything this produces.
