# How we found it

## The quantity

Bernstein's constant is `beta = lim_{n->inf} 2n E_2n(|x|)`, where `E_2n(|x|)` is the error of the
best uniform polynomial approximation of degree `2n` to `|x|` on `[-1,1]`. Because `|x|` is even,
the problem can be moved to `t = x^2` on `[0,1]`, where `E_2n(|x|) = E_n(sqrt t)`. That halves
the degree and is what makes a long ladder affordable at all.

## The two halves of the method

**First, certify each rung.** For each `n` from 1 to 486, solve for the best degree-`n`
approximation to `sqrt t` on `[0,1]` by Remez exchange, then bracket its error from both sides:
below by de la Vallee Poussin (alternation at `n+2` points forces `E_n` to be at least the
smallest of those alternating magnitudes), above by a Descartes sign count on `g'` together with
a Taylor/Markov bound. The result is a two-sided interval `[L, U]` enclosing `E_n(sqrt t)`, whose
two ends are **exact** dyadic rationals: `L_man_exp` and `U_man_exp` are `int(m) * 2**int(e)`, so
the bracket a reader checks involves no rounding at all. Every row here has `(U-L)/L < 1e-590`,
the worst being `n = 28` at about `2.08e-591` and the best `n = 2` at about `1.24e-594`.

Two precisions in that sentence are worth stating exactly, because looser versions of both
appeared in earlier drafts of this document and a panel reviewer caught them:

- **"No floating-point step anywhere in the chain" would be wrong.** The certificates were
  produced with Arb ball arithmetic, which carries floating-point midpoints and radii. Arb is
  *rigorous* - every ball provably contains the true value - but it is not exact arithmetic, and
  the two are not the same claim. What is exact is the bracket it outputs and everything done to
  that bracket afterwards.
- **`<= 1e-591` was false**, by a factor of two, at `n = 28`. See `object/CERTIFICATES.md`, which
  records the error and its cause.

**Second, extrapolate to the limit.** The asymptotic model is

```
f(n) = 2n E_2n = beta + sum_{k=1..m} c_k n^(-2k) + (truncation)
```

In the variable `x = 1/n^2` that is a polynomial, and `beta = P(0)`. So `beta` is recovered by
polynomial interpolation through `m+1` certified rows, evaluated at `x = 0`, with exact-rational
Lagrange weights

```
w_i = prod_{j != i} n_i^2 / (n_i^2 - n_j^2)
```

Every row contributes an interval, so `P(0)` comes out as an interval too, and the decimals the
two ends agree on are the decimals that determination **licenses**. Nothing is rounded; the only
approximation is the truncation of the model itself.

## How a claim is made out of that

One interpolation on its own proves nothing: pick a different block of rows and you get a
different interval, and nothing says which to believe. So the claim rests on **pairs of disjoint
node blocks** that share no row at all. Two blocks with no common data that nevertheless agree to
339 decimals are not agreeing by accident.

Three such pairs were fixed in advance, plus three **witnesses** that raise every block's largest
`n` by 20%, and the claim is

```
D = (minimum agreement across all six) - (1 + M)
```

where `M` is the worst overclaim measured on this target. The witnesses sit **inside** the
minimum. That placement is the whole correction to a previous attempt, and section "The attempt
that failed first" below explains why.

## The finding: which constraint actually binds

This is the substantive result, and it is not the digit count.

Each determination has two independent limits. Its blocks can only pin as many decimals as the
certificates' precision allows - call that `min(pins)`. And the model itself is only true to
finitely many decimals, because it is truncated at `m` terms.

**At `dps = 450`, every determination's agreement equalled `min(pins)` exactly.** Precision was
binding. That has a consequence which killed a previous attempt: a witness steps to higher `n`,
which adds nodes, and each added node costs about 0.36 decades of amplification against a bracket
width that `dps` holds fixed. So a witness always pinned **less** than the pair it was testing,
and lengthening the ladder could not help. The 2026-12-02 attempt was rejected on exactly that.

**At `dps = 600` the regime changed.** Agreement now sits far *below* both pinned counts:

| | blocks | pins | agrees | binding |
|---|---|---|---|---|
| A | `10-260 \| 261-405` | 500 / 475 | 342 | truncation |
| B | `40-268 \| 269-405` | 496 / 477 | 351 | truncation |
| C | `80-280 \| 281-405` | 494 / 482 | 339 | truncation |
| A' | `10-312 \| 313-486` | 482 / 451 | 411 | truncation |
| B' | `40-322 \| 323-486` | 477 / 455 | 423 | truncation |
| C' | `80-336 \| 337-486` | 474 / 460 | 408 | truncation |

Two things in that table are worth pausing on. Every determination now agrees on far fewer
decimals than its own blocks can pin - 339 against 494, for instance - so **precision is no longer
the constraint**. And the witnesses now agree on *more* than the pairs they test, 408 to 423
against 339 to 351, which is the exact reversal of the behaviour that caused the earlier
rejection.

**The ceiling, measured for the first time.** Because truncation binds, the pairs' two blocks
genuinely part company at a definite decimal, and that decimal can be read off: **343** for A,
**352** for B, **340** for C. Before this run the ceiling was known only as "somewhere above 332".
No amount of extra precision moves it. Only more terms in the model would - which would need rows
whose certificates are far wider than the model error, and that is a different piece of work.

So `D = 339 - 5 = 334`: the weakest of the six, less the margin.

## The margin, and why it is 5 rather than something derived

`M` is the worst **overclaim** ever measured on this target: how many decimals a design licenses
beyond the ones it actually gets right. Two enumerations looked for one.

- A sparse grid: 99 pairs, zero contradictions.
- A dense grid: 2,067 pairs, of which 2,066 were examined, **zero contradictions**. Ten of them
  licensed 424-427 decimals, past the 423 of the longest available reference, so their tails
  could not be measured at all.

`M` was therefore never established, and the margin fell back to the value the pre-registration
had fixed in advance for exactly that case: `MARGIN_FALLBACK = 5`. **This is a fallback, not a
bound.** Two searches failing to find a contradiction is evidence that the overclaim is small; it
is not proof that it is zero.

The dense grid was written *after* the sparse one, which is a post-hoc strengthening and would
normally be suspect. It cannot flatter the result here, for a reason of direction: a denser
search can only find a **larger** overclaim, and a larger `M` makes the margin larger and the
claim **shorter**. Strengthening this particular search can only cost decimals.

## The case against the claim

Rather than assert that 334 is safe, we enumerated designs that would contradict it: **12,070**
on this machine, spanning nine caps, 22 lower bounds, twelve split fractions and six gap sizes.

- **6 contradict** the claim. Each is a *gapped* design, and the worst overclaims by only 2.
- **848 corroborate** it: they license 334 or more and agree with every decimal throughout.
- 11,216 license fewer than 334 and so say nothing either way.

All six **revert** under condition (c) - raise each block's largest `n` by 20% and every one
agrees with every claimed decimal it licenses - and all six are re-tested independently by
`verify-it-yourself/verify.py` section 8, which **fails the package** if any survives.

**That count is machine-dependent, and the enumeration is a grid, not a proof.** Both enumerating
programs stop on a wall-clock budget (3,300 s and 2,700 s), so a slower machine examines fewer
designs and reports a smaller total. This cannot inflate the claim, for the same reason the dense
grid could not: the margin is `max(5, 1 + worst overclaim found)`, so a shorter search can only
make the claim **shorter**, never longer.

**A panel reviewer searched a larger space and found more contradicting designs than we did.**
Working from the definition with its own code, it covered 5,956 adjacent pairs, 10,211 gapped
pairs and 8 interleaved row sets, and found **11** contradicting designs - 10 of them not among
our six. Three corrections to the paragraph above follow from that, and they are stated here
rather than in a footnote because two of them retract claims this package previously made:

- **"Every contradicting design is gapped" is true of our grid only.** Three of the reviewer's
  eleven are *adjacent* pairs. One is `60-256 | 257-380`: it licenses 330 decimals and is wrong at
  decimal 329.
- **"None is untestable" is true of our grid only, and the retraction matters** because the
  previous submission's weakness was exactly this. One of the reviewer's designs,
  `150-276 | 357-450`, **cannot be put through condition (c) at all**: its stepped version needs
  certified rows to `n = 540` and the ladder stops at 486. The claim that a ladder to 486 "closes
  that gap by arithmetic rather than by argument" was too strong - it closes it for the designs we
  enumerated, not for every design.
- **What survives all of it.** Every one of the eleven overclaims by **at most 2**, and not one
  licenses 334 or more decimals. Across both searches, every design that licenses `>= 334` - 848
  in ours, 1,000 adjacent plus 965 gapped in the reviewer's - agrees with every claimed decimal.
  So the fallback margin of 5 covers the worst overclaim either search found, with 3 to spare.
  It is still a fallback and not a bound.

**One distinction the earlier draft of this section blurred.** The pre-registration's `M` clause
fixes a specific class - *adjacent* pairs at cap 486 - and our six contradicting designs are
gapped, at caps 360 to 400, which is **outside** that class. The broader enumeration was a
deliberate strengthening rather than the pre-registered test, and it should be read as such: the
pre-registered class is the commitment, and everything past it is extra scrutiny we chose to
apply to ourselves.

## The attempt that failed first

A previous attempt on this target, pre-registered 2026-12-01, was **REJECTED** on 2026-12-02 by
its own stated conditions. It ships here in full, pre-registration and result both. Its rule
computed `D` from the three pairs alone and left the witnesses outside the minimum; because
precision was binding at `dps = 450`, a witness could never agree as far as the pair it tested,
so the rule was incoherent in that regime. The fix was not a longer ladder but a higher
precision, plus putting the witnesses inside the minimum.

The arithmetic did not change. Every function in the rejected program and in the claim program is
identical - `RUN_IT_YOURSELF.md` section 3 gives a command that proves it. What changed is the
rule applied on top.

## What the prediction got right, and what it got wrong

The pre-registration predicted `D` in the range **333 to 445**, with a central estimate near 445,
and added a clause hedging that the model-truncation limit might bind first "somewhere above 332".

The answer, 334, is **inside** that band, at its very bottom. So the band held and the central
estimate did not, and the hedging clause - not the central estimate - is the one that described
reality, naming both the mechanism and roughly the right place. A pre-registration consulted only
when it agrees with the outcome is decoration, so: the interval was right, the point estimate was
off by 111 decimals, and the reason it was off is the thing this run measured.

**An earlier draft of this document said flatly that the prediction failed.** That was wrong -
it conflated the band with the central estimate. The shipped
`how-we-built-it/RESULT_precision_2026-12-06.md` has it right; this summary did not.

## What is unverified here, in one place

Three things in this package are **unverified**, and they are collected here so that no reader has
to assemble the list themselves:

- **That the 334 decimals are digits of `beta`.** This is an asymptotic determination. Nothing
  here bounds the model-truncation error, and no method of this kind could. The strongest
  *proved* enclosure of `beta` that we know of certifies ten decimals, and this value lies inside
  it.
- **473 of the 486 brackets, for a reader of this package alone.** The in-package checker verifies
  13 rows; 19 ship in full. The rest are assertions here and are verifiable only from the
  published archive, which a panel reviewer did download and check in full (all 486 rows, by an
  upper-bound method different from ours).
- **`M`, the worst overclaim, which is not bounded above anywhere.** The margin of 5 is a
  pre-registered fallback that took effect because two searches established no overclaim at all.

## Honest limits

- The claim is **334 decimals**. The next decimals are determined but not claimed; the margin of
  5 is the gap.
- Bracket verification inside this package covers **13 rows of 486**. The other 473 are
  assertions here, verifiable from the published archive.
- `exact_recheck` is `null` on all 486 rows: no row was re-checked by the independent exact path.
- `M` is not bounded above.
- The truncation ceiling is a measurement about these node designs, not a theorem about what any
  design could reach.
- **Only the *rescaling* of the node designs was pre-registered, not their shape.** The
  lower bounds `10, 40, 80` and the split fractions come from the earlier 276-decimal claim, where
  - as `how-we-built-it/PREREG_extension_2026-12-01.md` says in its own opening paragraph - they
  were "chosen post hoc" at cap 333 on `dps = 450` rows. What was fixed in writing before this
  data existed is the deterministic rule that carries them to a new cap (keep each lower bound,
  multiply each split point by `N / 333`, round to nearest) and the margin rule. That is a real
  constraint - the rule leaves no freedom once the cap is set, and the program refuses to run if
  the designs do not match its pre-registered table - but it is weaker than "the designs were
  chosen in advance", and this package should not be read as claiming the stronger thing.
- **The 142 rows that cannot ship carry most of the upper blocks.** `kit/SUBMIT.md`'s 1 MB
  per-file limit stops at `n = 344`, so rows 345 to 486 ship only as asserted bounds in the
  brackets file. Those rows are **42% to 49%** of the three claim pairs' upper blocks
  (61 of 145, 137 and 125 rows) and **82% to 95%** of the three witnesses' (142 of 174, 164 and
  150). An earlier draft said they were "the whole upper block" of every pair and witness, which
  overstated it for the claim pairs and understated how complete the archive's role is for the
  witnesses.
