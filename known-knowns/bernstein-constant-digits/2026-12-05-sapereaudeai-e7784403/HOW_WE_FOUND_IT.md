# How we found it

**Contributor text, unverified.** This is a plain account of what was tried, including what
failed. Nothing here is part of the claim; the claim is in `README.md` and the checks are in
`verify-it-yourself/`.

## The brief

The target asks for more decimals of Bernstein's constant `beta = lim 2n E_2n(|x|)` than the
50 published by Varga and Carpenter in 1985, with every `E_2n` used certified by an
equioscillation bracket, two independent determinations agreeing on every claimed digit, the
first 50 matching the published value, and the digits stable when the largest `n` is raised by
at least 20%.

Two things in the bank entry shaped everything. First, `|x|` is even, so `E_2n(|x|) = E_n(sqrt
t)` on `[0,1]` with `t = x^2` - the degree halves, which is the difference between a feasible
ladder and an infeasible one. Second, `2n E_2n` has an asymptotic expansion in `1/n^2`, which
Varga and Carpenter exploited; in the variable `x = 1/n^2` that model is a **polynomial**, so
extrapolating to the limit is polynomial interpolation evaluated at `x = 0`, the weights are
exact-rational Lagrange values, and there is no linear solve and no floating-point step in the
extrapolation at all. That was the decision that made the result exact rather than fitted.

## What worked

A ladder of Remez solutions in `t` on `[0,1]`, each warm-started from the previous degree's
alternation set, each certified by a de la Vallee Poussin bracket, then exact-rational
extrapolation to `1/n^2 = 0` over two disjoint blocks of `n`.

The per-row certificate is the load-bearing piece. The lower bound is pure de la Vallee
Poussin: if the error alternates in sign at `n+2` points, then `E_n` is at least the smallest
of those values, **for every polynomial of that degree** - so the row needs no claim that the
Remez iteration converged. The upper bound is a root count: `g'` has at most `n` positive roots
by Descartes' rule of signs, the certificate isolates `n` of them, so those are all of them,
`g` has no other critical point, and the critical values are bounded by Taylor about each root.
A loose second-derivative bound makes the result loose, never wrong.

## What failed, and what it cost

- **Precision as a lever is exhausted, and we spent a day finding out.** At `dps = 450` every
  node count from `k = 20` to `195` is truncation-bound: the enclosure pins 326 to 408 digits
  while two blocks agree on at most 297. About 30 digits of arithmetic headroom sit unused, so
  raising precision buys nothing. A prediction made from a law measured in the
  *arithmetic-limited* regime said this round would reach ~225 digits; it reached 247. The
  prediction was wrong because the regime changed underneath it.
- **A rigorous bound on the truncation error does not exist by this route, and that is
  permanent.** The fitted coefficients grow like `(k!)^2`, with a Borel singularity reading as
  `2 pi`, so there is no disk of analyticity and the contour-integral argument cannot be made to
  work at any precision. This is why `README.md` says the result is not a proof. We stopped
  looking.
- **The exhaustive re-check confirmed the answer and did not improve it.** Eleven hours on
  seven workers made all 400 rows exact in integer arithmetic. `D` did not move. Row precision
  was never the binding constraint - the brackets were already `1e-440` wide against a `1e-60`
  requirement - so the work closed a *completeness* gap, not an *accuracy* one. Worth knowing
  before anyone spends the eleven hours again. What did eventually move `D`, from 247 to 274,
  cost no compute at all: it was a change of node design, read off certificates already on
  disk.
- **We overstated our own parallel speedup by about 1.8x, until we measured it.** The working
  figure was ~5x on 7 workers, from a contention penalty of 38.6%. Both were wrong in the same
  direction and for the same reason: the "solo" baseline was itself a two-process run carrying
  a 31% penalty. Measured on five rows certified **both** solo and under 7-way load, the real
  penalty is 126% and the speedup is 2.66x to 2.89x - 38% to 41% efficiency. Every worker held
  97-98% of a core throughout, so this is memory bandwidth, not CPU starvation, and 7 workers on
  8 physical cores is not oversubscription. The five workers beyond two bought only 1.58x.
- **"The status source refuses automated clients" was our own mistake.** Two 403s from a Python
  `urllib` client with its default user agent were written up as OEIS refusing us, which capped
  this run's gate at `PROMISING` and sent a by-hand item to the operator that was not needed. A
  single `curl` with an explicit generic agent returns 200. Nothing was retried after a refusal
  and no agent, cookie or network exit was rotated; the refusals are recorded in
  `the-record-we-beat/RECORD.md` next to the successes.
- **The first panel round failed on our own documentation.** Every number reproduced, but the
  package described the certificate fields wrongly in three places - Chebyshev coefficients
  called ascending powers, points in `s` called points in `t`, derivative roots called error
  zeros - which would make an honest fresh checker reject every row. See `panel/gate.md`. The
  repair was documentation only; the object bytes never changed.
- **The free lever was the node design, and we nearly left 29 decimals on the table.** A survey
  of competing designs showed the split-half (odd/even) cut reaching **276** decimals at this
  claim's own cap where the pre-registered contiguous-halves cut reached 247 - for no extra
  solver time, from certificates already computed. The design was tried after the counts were
  known, so the claim now carries `DESIGN_PROVENANCE.md` to say so. A future run should
  pre-register the design rule first; this one could not, honestly, because the data was
  already fixed and the answer already known.
- **Two of our own arguments for those 29 decimals were wrong, and a reviewer caught both.**
  Worth recording because both were the comfortable kind of wrong - they pointed the way we
  wanted.
  - We argued from the **enclosure width** that split-half blocks are individually better
    determined (they pin 384 decimals against 345). Measured against an external reference,
    the enclosure does not track accuracy at all: those 384-decimal blocks are correct to 276,
    while the 345-decimal contiguous high block is correct to **298**. The enclosure overstates
    by about 108 decimals and ranks blocks in the wrong order.
  - We wrote that **"designs differ in how many decimals they license, not which"**, and
    proposed "does any design contradict the claim?" as the test. Both are false. A parity
    split of `[217,400]` licenses 265 decimals and is correct to 264, contradicting the claim
    at decimal 265; one of `[261,400]` is wrong from 221. Both have far fewer nodes per block
    than the claim's 119, but the reassurance was still unearned.

  Then a third round found the split-half design itself to be the wrong instrument, and that
  is the change that matters. Many split-half pairs overclaim by a decimal, and three with
  ample nodes **contradict** the claim outright (`[114,333]` at decimal 267, `[122,333]` at 263,
  `[130,333]` at 258) - though not "almost every" one, as we first wrote: three parity rows in
  our own survey table overclaim by nothing. Randomised interleavings of `[96,333]` overclaimed
  in 239 of 300 cases, and a reviewer's independent draw gave 227 of 300, so the effect
  replicates while the count does not, and no shipped program reproduces either figure. An
  earlier version of this paragraph set those counts against "0 of 509 adjacent disjoint pairs";
  **that comparator is withdrawn** - the exhaustive enumeration in `DESIGN_PROVENANCE.md`
  section 2 finds 2,454 adjacent pairs that overclaim and 907 that contradict this claim, so the
  difference is one of rate and not a clean-against-dirty contrast. The `[96,333]` split the
  figure came from is on the benign side of a tendency that goes the other way often enough to
  matter, which is not a place to stand a claim.

  So condition (a) was moved onto pairs of disjoint ranges of `n` - the criterion's own first
  example - and three of them license 279, 281 and 285 against a claim of 274. The claim now
  rests on that margin rather than on any argument about method. Two further disjoint pairs fall
  short, at 247 and 261, and contradict nothing. An earlier draft added that "across 509 such
  splits only 37 reach 276 at all"; that sample is **withdrawn** in favour of the exhaustive
  enumeration of 1,126,409 adjacent pairs described in `DESIGN_PROVENANCE.md` section 2, which
  also refuted the margin and is why the claim is 274 rather than 276.

  **A fourth round then corrected the reason we gave for that move.** We had written that
  disjoint blocks "do not share a truncation error". They can: a disjoint pair with a **gap**,
  `100-228 | 239-333`, licenses 266 decimals, is correct to 265, and contradicts the claim at
  decimal 266. We then wrote that the property which "actually held across 3243 tested pairs" is
  **adjacency** - two blocks partitioning one contiguous range, which all three of ours are.
  **That is withdrawn too, and it was the more consequential error of the two**, because the
  margin was set from it. The exhaustive enumeration found 907 adjacent pairs that contradict
  this claim and overclaims reaching 4, not 2; adjacency lowers the rate and guarantees nothing,
  and the claim now rests on the margin rather than on the design class. The same round found
  that our "best pair confined to `n >= 96`" figure of 269 was wrong (it is 275, at
  `96-232 | 233-333`, from a sweep of every split rather than every tenth), that the statement
  needed an unstated "at cap 333" qualifier, and that our claim about enclosure width had the
  sign backwards. All of it is in `DESIGN_PROVENANCE.md` section 4, and the package's own
  checker re-derives the gapped counterexample in its section 7.

  The corrected survey is `how-we-built-it/design_survey_2026-12-01d.py`. It supersedes three
  earlier scripts, two of which shared a silent bug - forcing the blocks to equal length
  discarded nodes from the *high* end of the longer block, which cost one design four decimals
  and made its printed label describe a design that never ran - and one of which closed by
  asserting a conclusion its own table refutes.
- **One design reached further than we claim, and is wrong there.** A mod-4 split licenses 277
  decimals at the same cap with the same node count. Its 277th decimal is `2`; every
  determination at `n_max = 400` says `5`. Condition (c) catches it with no help. It is kept in
  the package, and re-derived by the package's own checker, because it is the clearest evidence
  that agreement between two determinations can overstate accuracy - and the reason the claim
  stops where it does.

## The trap that would have been easiest to fall into

OEIS A073001 has offset `0,1` and the constant is below 1, so `a(0) = 2` is the **first decimal
digit**, not an integer part. A checker that strips `a(0)` compares a value beginning `0.80169`
against ours beginning `0.28016` and reports condition (b) failing at the very first decimal.
A piece of our own code did exactly that; it was caught before it ran, by noticing that the
other reading contradicts Bernstein's own `0.278 < beta < 0.286`.

The bank warns about a related indexing slip that is worse: `E_{2n+1} = E_2n` for an even
function, so an off-by-one in the ladder shifts the limit by a **factor of two** rather than
slightly. The anchors `E_0 = E_1 = 1/2` and `E_2(|x|) = 1/8` exist in the certificates for
exactly that reason, and row `n = 1` is shipped so any checker can test itself against a value
known in closed form.
