# 274 decimals of Bernstein's constant

Target: `bernstein-constant-digits` · Status: **`CONFIRMED_SOLUTION`** (`panel/gate.md`)

> **Read `panel/gate.md` before citing this.** Three fresh-context skeptics - REPRODUCE,
> CRITERION and NOVELTY - each returned `pass: true` on the exact folder this package is built
> from, and the comparator was re-fetched live at 2026-12-05T15:09:26Z and had not moved from 50
> decimals. Three things that status line does not say, all of them in the gate:
> **this is an asymptotic determination and not a theorem** - nothing bounds the
> model-truncation error, and the strongest *proved* result on this constant is ten decimals;
> **decimals 273 and 274 are not established as correct**, because a rival of the
> pre-registered class licenses 276 and disagrees at 273, and the certificate row needed to test
> it is not shipped here; and the CRITERION panelist records that on the ordinary meaning of
> "independent" condition (a) would **fail**, adding that a reviewer who reads the word that way
> "should read this verdict as a fail". The gate works through every ground for downgrading, one
> by one, and the whole panel record ships in `panel/` - passing and failing verdicts alike.

## What

<!-- CONFIRMED_SCOPE -->

The confirmed scope, quoted word for word from `panel/gate.md`:

> From the 400 de la Vallee Poussin certified rows of `object/certs_exact_1-400_dps450.jsonl`,
> an independent exact-rational re-derivation reproduces all 274 decimals of
> `object/beta_decimals_274.txt` as the agreed prefix of each of three pairs of disjoint
> n-ranges (agreeing on 279, 281 and 285 decimals) and of three strict +20% witnesses (326, 328
> and 334), with the first 50 decimals matching, blind, the 50-term A073001 copy in
> `record/b073001.txt`, so D = 274 satisfies every enumerated clause of the full criterion
> against the comparator as last recorded on 2026-12-03 - but nothing in this folder establishes
> that decimals 273 and 274 are correct digits of beta, because the gapped pair
> `9-207 | 311-400` is of the pre-registered condition (a) class, licenses 276, disagrees at
> decimal 273, and the row needed to apply condition (c) to it is not shipped here.

That sentence is the CRITERION panelist's, word for word. It names paths **relative to the claim
folder the panel read**: in this package the 177 MB `object/certs_exact_1-400_dps450.jsonl` is
not shipped and appears as the bounds extract `object/certs_bounds_1-400_dps450.jsonl` plus 12
full certificate records (`object/CERTIFICATES.md` explains the split), and
`record/b073001.txt` appears as the extracted cell in `the-record-we-beat/RECORD.md`. The
comparator was re-fetched live *after* the sentence was written, at 2026-12-05T15:09:26Z, and
had not moved.

Bernstein's constant is `beta = lim_{n->inf} 2n E_2n(|x|)`, where `E_m(|x|)` is the error of
the best uniform approximation of `|x|` on `[-1,1]` by real polynomials of degree at most `m`.
Bernstein proved in 1913/14 that the limit exists and that `0.278 < beta < 0.286`, and
conjectured `beta = 1/(2 sqrt(pi))`; Varga and Carpenter disproved that conjecture in 1985 and
computed the 50 decimals that are still the published record. No closed form is known.

The value:

```
0.2801694990238691330364364912306720000424821398123613931242539678392299247257265950500929382282632468860124054435225775649661791574225309617560330321929739247556413039110317377987612933493681267315517231780897031234694585403969375459913817129343839509048416381528327680999786
```

These are **truncated**, not rounded. Truncation is the convention for "the first D decimals"
and it is what OEIS digit listings use. The determinations continue `9, 8, 5, 6, 7` past the
274th, so a checker that rounds to 274 places gets a last digit of `7` where this claim has `6`;
`verify-it-yourself/RECEIPTS.md` records the exact continuation.

The determinations behind it are **pairs of disjoint ranges of `n`** - the criterion's own first
example for condition (a) - and three of them are offered. Each licenses **more** decimals than
is claimed:

| pair | nodes | licenses | agrees with the claim |
|---|---|---|---|
| `10-214 \| 215-333` | 205 + 119 | 281 | all 274 |
| `40-220 \| 221-333` | 181 + 113 | 285 | all 274 |
| `80-230 \| 231-333` | 151 + 103 | 279 | all 274 |

**Those ranges were chosen after the digit counts were known**, and two further pairs of
disjoint ranges fall short of the claim (at 247 and 261) while contradicting nothing.

## Where the five-decimal margin comes from, and why this claim is 274

This is the part of the claim that earlier drafts got wrong, and it is now the part the
package's own checker re-derives rather than asserts.

An earlier version of this work claimed **276** decimals on a 3-decimal margin, justified by
"the worst overclaim found among disjoint pairs is 2". A reviewer refuted that by enumerating
**every** adjacent pair of disjoint blocks with at least 8 nodes per block and `n <= 400` -
77,421 distinct blocks - and comparing what each pair *licenses* against what it gets *right*:

| sample | pairs | overclaim | contradict the **276**-decimal string | contradict the **274** claimed |
|---|---|---|---|---|
| adjacent pairs licensing `>= 240` | 1,126,409 | 2,454 (0.22%) | 935 | **907** |
| adjacent pairs licensing `>= 276` | 466,132 | 1,535 | 16 | **0** |

**The last column is the one that applies to this claim, and an earlier draft of this page did
not have it.** The 935 and the 16 were measured while this work claimed 276 decimals and were
left in place when it was cut to 274, where the counts are **907** and **0**, a pair of figures
two later panels obtained independently and agree on. The error reported more counterexamples
than exist, so it ran against this claim's own interest; read literally it was still false. The
overclaim counts exclude 27 pairs whose licence exceeds the 334-decimal reference and whose
accuracy therefore cannot be scored; a panel including them obtained 2,481 and 1,562.
`DESIGN_PROVENANCE.md` section 2 carries both and says which of these figures are reproducible
from this package (none) and which are the authors' own (none either).

**The largest overclaim is 4, not 2.** Gapped `118-245 | 293-385` licenses 279 - exactly as much
as this claim's weakest pair - and is wrong at decimal 276. So the margin is `1 + M` with
`M = 4`, giving 5, and the claim is `279 - 5 = 274`. `verify-it-yourself/` section 8 recomputes
both of those pairs and that arithmetic, in exact rationals, from the shipped certificates, and
`how-we-built-it/measure_overclaims_2026-12-03c.py` re-measures every named design in
`DESIGN_PROVENANCE.md` section 2 the same way - including the three condition (a) pairs, which
overclaim by **0**, each being correct to exactly what it licenses.

**One measurement trap, because it bit this package twice and a reader scoring designs will hit
it too.** Accuracy is scored against another determination, and a reference of length `R` cannot
score more than `R` decimals of anything. The overclaim figures here are measured against the
**334-decimal** determination `80-276 | 277-400`, the longest in the certified set; measured
instead against the 298-decimal reference, a design licensing 307 can only score 298 and its
overclaim comes out as 9 rather than 4 - an artefact of the reference's length. The first repair
of this section made exactly that mistake and would have cut the claim to 269 on the strength of
it. `DESIGN_PROVENANCE.md` section 2 states the rule and the two caveats on the longer
reference - chiefly that it is not independent of this claim, being one of its own condition (c)
witnesses, which is tolerable only because the two references agree with each other on all 298
decimals of the shorter one.

**What the margin does not do.** It bounds the risk that *these three pairs* overclaim. It does
not mean nothing contradicts these digits. Determinations do, inside the claimed prefix:
adjacent `215-313 | 314-400` is wrong at decimal 267, gapped `9-207 | 311-400` at 273, gapped
`100-228 | 239-333` at 266, and the parity splits `[114,333]`, `[122,333]`, `[130,333]` at 267,
263 and 258. Every one of them **overclaims** - licenses more than it is accurate to - and the
checker re-derives two of them against this claim's own interest.

What stands behind the digits instead:

- **No pair in the enumeration licensing more than 279 contradicts them.** The highest-licensing
  contradicting pairs are two gapped pairs at 279.
- All three condition (c) witnesses, licensing 326, 328 and 334, reproduce every claimed decimal.
- The independent 298-decimal reference determination agrees with every claimed decimal.

`DESIGN_PROVENANCE.md` sets all of that out, withdraws **seven** arguments earlier drafts of
this package made and that reviewers refuted, and reports the designs that **contradict** this
claim. Read it: it is where the evidence against this claim lives.

## Check it yourself

From this folder:

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Measured here: **138 seconds**; allow up to 15 minutes on a slower
machine, and see `verify-it-yourself/RECEIPTS.md` for the run itself. Python 3.8 or newer,
standard library only - no numpy, no mpmath, no flint. All arithmetic is exact integer or
exact rational arithmetic, because the brackets are about `1e-440` wide and every
floating-point path underflows (double bottoms out near `1e-308`).

If `python3` on your machine is a stub - it is on Windows with the Store alias enabled - pass an
interpreter explicitly: `PYTHON=/path/to/python sh verify-it-yourself/run_checks.sh`.

It checks, in order:

0. object integrity against `SHA256SUMS`;
1. the de la Vallee Poussin bracket of each full sample certificate, both bounds, from the
   definition;
2. the 274 decimals re-derived by exact-rational extrapolation over **three pairs of disjoint
   `n`-ranges**, each of which licenses more than is claimed, plus the check that the three
   agree with each other on every decimal the weakest determines (condition a);
3. the first 50 decimals against the published value (condition b);
4. stability under the **strict** reading of condition (c), in which every block's own largest
   `n` rises by at least 20%, not merely the larger of the two;
5. the design-provenance evidence of `DESIGN_PROVENANCE.md`, re-derived rather than asserted -
   including the pre-registered design that gives a prefix of this claim, the superseded
   split-half pair the figure 276 came from, a split-half pair with ample nodes that
   **contradicts** this claim, and the design that reaches 277 and is wrong there;
6. the measured fact that the number of decimals an enclosure *pins* anti-correlates with how
   many it gets *right*, which is one of the arguments earlier drafts got wrong - and got wrong
   twice, the first correction having the sign backwards;
7. two further corrections: a **gapped** disjoint pair that overclaims and contradicts the claim
   at decimal 266, and the fact that this claim needs no row below `n = 96` - an earlier draft
   said it did;
8. **the margin itself**, re-derived against this claim's own interest: two pairs that license
   past 276 and are wrong at or before it, the measured worst overclaim of 4, and the arithmetic
   `279 - (1 + 4) = 274`. It also checks that the reference it scores those pairs against is
   long enough to score them, because measuring an overclaim against too short a reference
   inflates it - a mistake made once while repairing `DESIGN_PROVENANCE.md`;
9. **condition (c) applied to a design that contradicts this claim.** The one named
   contradicting design the certified set is long enough to step, gapped `100-228 | 239-333`
   (wrong at decimal 266), becomes `100-274 | 287-400` under the claim's own `+20%` rule,
   licenses 319, and then agrees with every claimed decimal. The checker first proves the step
   rule it uses is the claim's own, by showing it reproduces the three documented condition (c)
   witnesses. It then records the limit of that argument: the two other contradicting designs
   named here have a largest `n` above 333, so stepping them would need certified rows to
   `n = 480` and **condition (c) cannot be tested on them at all**. Untested, not passed.
   The boundary is a largest `n` of 333, not of 400, because `333 * 1.2 = 399.6` rounds up to the
   certified row 400 while `334 * 1.2 = 400.8` rounds up to 401, which does not exist here; the
   checker asserts both of those arithmetic facts. An earlier draft of this page, and three
   places in the claim's own documents, said the boundary was `n = 400`, which understated how
   many designs escape the test by 67 rows of `n`;
10. **every adjacent design that licenses exactly 274 and disagrees with the
   claim.** There are eleven, and none licenses more, so they are the strongest counterexamples
   that exist here. Six revert under the `+20%` step; the other five cannot be stepped at all,
   because their stepped versions need rows at `n` = 411, 418, 428, 435 and 444. **Those five are
   untested, not passed, and they are the weakest point of this claim.** The checker FAILS the
   package if any of the eleven survives condition (c).

**What that command does and does not establish.** It verifies the brackets of **12 rows of
400** - the target bank's prescribed sample (10 rows drawn by `random.Random(20261201)`) plus
the two exactly-known anchor rows. That is a spot check, not a proof that all 400 rows hold.
The full 400-row verification needs the complete certificates (see `object/CERTIFICATES.md`)
and an arbitrary-precision interval library; `panel/reproduce.md` records a reviewer doing all
400 rows with its own checker written from the definition. The digit derivation in sections 2
to 5 is **not** a sample: it uses every row the claim depends on.

## Compared to

| cell | our value | published value | source | fetched (UTC) |
|---|---|---|---|---|
| decimals of `beta` published | **274** | 50 | OEIS A073001, <https://oeis.org/b073001.txt> | 2026-12-05T15:09:26Z, HTTP 200 |

That fetch is the NOVELTY panelist's own, made during the panel round: 291 bytes, sha256
`3743af34dd4e5dec92cdc1b06635eb004a49d4635d3200d5c12444ee075d7db7`, 50 data lines at contiguous
indices 0..49. The sequence page itself read HTTP 200, 17409 bytes, DATA field 50 single-digit
terms, OFFSET `0,1`, KEYWORD `cons,nonn,more`, STATUS `approved`.

Full fetch record in `the-record-we-beat/RECORD.md`, including the earlier 403s that were
caused by a Python `urllib` client's default user agent and are reported rather than omitted.
The published 50 decimals are an exact prefix of ours.

A proposed extension of A073001 to 107 decimals was added in revision #37 (2026-08-24) with no
method stated and deleted by the editors in revision #41 (2026-08-30); the live sequence has 50
terms. **Our 274 decimals agree with all 107 of those reverted digits.** That is disclosed as a
fact and is *not* offered as evidence - they came with no method, which is why they were
removed. Decimals 51 to 107 were therefore publicly visible before this work began; 274 exceeds
107 by 167, and is not obtainable from 107 by any trivial edit.

## Not claimed

- **This is not a proof.** The enclosures bound **arithmetic amplification only**. They do not
  bound the error from truncating the asymptotic model `beta + sum_{k<=m} c_k n^(-2k)` at `m`
  terms. The fitted coefficients grow like `(k!)^2`, so the model has no disk of analyticity
  and the contour-integral route to a rigorous truncation bound does not exist. The criterion
  does not ask for one - it explicitly accepts Richardson-type extrapolation, which never has
  one - but a reader wanting a theorem should know that the strongest *rigorous* enclosure of
  `beta` we know of certifies ten decimals, and this value lies inside it.
- **The margin is empirical, not a bound.** Five decimals are held back because the worst
  overclaim in an enumeration of over a million pairs is four. That is strong evidence about how
  this family of designs behaves. It is not a guarantee about this one.
- **The decimals past 274 that these same certificates suggest are not claimed.** The three
  condition (a) pairs themselves license 279, 281 and 285, and the three condition (c)
  witnesses license 326, 328 and 334. None of that is claimed.
- **276 in particular is not claimed, and an earlier version of this package claimed it.**
  Sixteen determinations that license 276 or more contradict it, two of them licensing as much
  as our weakest pair. That is the most important fact in this package's history.
- **277 is not claimed, and one surveyed design did reach it.** A mod-4 split licenses 277
  decimals at this claim's own cap, and its 277th decimal is **wrong** - contradicted by every
  determination at `n_max = 400`. It is reported in `DESIGN_PROVENANCE.md` and re-derived by
  this package's own checker.
- **247 is the more conservative figure this data supports**, and it is the one the
  pre-registered design gives - contiguous halves `96-214 | 215-333`.
  `DESIGN_PROVENANCE.md` section 5 states which band of decimals rests on what, so a reader
  who wants the most cautious number can take it.
- **Neither disjointness nor adjacency makes a pair trustworthy.** All three condition (a) pairs
  partition a contiguous range, which is better than a gap - a gapped pair, `100-228 | 239-333`,
  licenses 266, is correct to 265, and contradicts this claim at decimal 266. But adjacency is
  not safe either: 907 of the 1,126,409 enumerated adjacent pairs contradict these digits, and
  eleven of those license exactly 274, the claimed length. (An earlier draft gave that count as
  935, which is the count against the superseded 276-decimal string.)
  Earlier drafts called adjacency "the class that held up in testing"; that is withdrawn. The
  margin, not the design class, is what the extra decimals rest on.
- **The condition (c) witnesses' 326 to 334 are not headroom.** Raising a block's largest `n`
  adds nodes, amplification grows with node count, and past a point the enclosure gets wider.
  On a ladder extended to `n = 486` the same strict 20% step **cost** 19 to 24 pinned decimals
  at every cap measured, and a separately pre-registered attempt to claim past this cap failed
  its own acceptance conditions for exactly that reason. Nothing here depends on that attempt.
- **This claim uses rows from `n = 10` upward.** It does not need them: the best adjacent pair
  using no row below `n = 96` is `96-232 | 233-333`, which licenses 275 and reproduces all 274.
  The pairs offered reach lower only because they license more. There is no `n = 0` row:
  `E_0(|x|) = 1/2` exactly and needs no certificate. The enumerated partial win `p1` says "all
  `n <= 200`", so in the strictest reading the posted table is short that one trivial row.
- **Condition (a)'s two determinations are not independent in the ordinary sense.** They share
  one solver, one certifier, one extrapolation program and one asymptotic model, and differ only
  in which certified rows each consumes; the model-truncation error is common to both. That is
  independence of *input*. The criterion's own parenthesis nominates exactly this construction -
  "extrapolation from two disjoint ranges of n" - as an instance of the condition, which is why
  the CRITERION panelist passed it, and that panelist states plainly that under the ordinary
  reading it would fail. The criterion's *other* example, two different Remez implementations,
  is **not** met here.
- **A reader of this package cannot verify all 400 brackets.** The 12-row sample is a spot
  check, by construction: the full certificate set is 177 MB and over `kit/SUBMIT.md`'s 50 MB
  package limit. `panel/reproduce.md` records a panelist verifying all 400 rows exhaustively
  with its own checker, written from the definition before it opened our code, and feeding its
  own brackets rather than ours into its own extrapolation. That is a reviewer's work, not
  something this folder lets you repeat.
- **`how-we-built-it/remez3.py` and `remez4.py` write into the claim folder if you let them.**
  Run as their own usage lines document, their default output path is the claim folder itself,
  and the write is unconditional with no directory creation anywhere in the code. Today it
  raises `FileNotFoundError` because no `result/` directory exists, which is why the attested
  folder is intact - but create one and it will write there and invalidate the manifest. Pass
  `--out=` to redirect. Found by the REPRODUCE panelist, which declined to run either program
  for this reason; no earlier round had reported it.
- **The full certificate set has no public archive URL yet.** `kit/SUBMIT.md` asks that an
  oversized file be listed with name, size, sha256 **and a public archive URL its owner
  created**. The first three are in `object/CERTIFICATES.md`; the URL does not exist. This is
  the one requirement of `kit/SUBMIT.md` section 1 that this package does not meet, and it is
  recorded rather than worked around.
- **Not a statement about any other target cell.** One claim, one object.

## Credits

Everything here is built on or compared against:

- **S. N. Bernstein**, *Sur la meilleure approximation de |x| par des polynomes de degres
  donnes*, Acta Math. 37 (1913/14) 1-57 - the constant, its existence, and `0.278 < beta <
  0.286`.
- **R. S. Varga and A. J. Carpenter**, *On the Bernstein conjecture in approximation theory*,
  Constr. Approx. 1 (1985) 333-348, and Math. USSR Sb. 57 (1987) - the disproof of Bernstein's
  conjecture and the 50 published decimals this package is measured against. Their 1/n^2
  asymptotic expansion is the model used here.
- **OEIS A073001**, <https://oeis.org/A073001> - the status source and digit-count comparator,
  maintained by the OEIS Foundation and its contributors.
- **Hanyu Yang**, *The Bernstein constant: ten rigorously certified digits*, Zenodo,
  2026-08-26, version 1.0.0, Dataset, CC-BY-4.0. Version DOI
  <https://doi.org/10.5281/zenodo.22106775>; concept DOI
  <https://doi.org/10.5281/zenodo.22106774>. It proves
  `0.280169499016595460711186 <= beta <= 0.28016949904799999998`, a width of `3.14e-11`, in
  interval arithmetic - ten correctly rounded decimals - and the 274 decimals here lie inside
  it, which a reviewer checked in exact rationals. **That record is not superseded by this
  one and does not compete with it**: its ten decimals are *proved*, and this claim's 274 are
  an asymptotic determination that is not. A reader who wants a theorem should take those ten.
  It is not peer reviewed and states that no priority claim is made. An earlier draft of this
  page called it "the only rigorous external check in existence"; that is wrong twice over -
  Varga and Carpenter's own 1985 enclosure is rigorous and determines five correctly rounded
  places, and that record uses it as its baseline rather than replacing it.
- **E. Remez** - the exchange algorithm every row is solved with; **Ch. de la Vallee Poussin**
  - the alternation inequality that makes each row a certificate rather than an assertion;
  **R. Descartes** - the rule of signs the upper bound's root count rests on.
- **Arb / FLINT** (Fredrik Johansson and contributors) and **mpmath** - the ball and
  integer arithmetic the certificates were produced and re-proved with.
  <https://flintlib.org/> · <https://mpmath.org/>
- **The V3R1T4S kit and target bank** (<https://github.com/elder-plinius/V3R1T4S>) - the
  target statement, the success criterion, the prescribed verification method, and the
  three-skeptic panel procedure this package was gated by.

The package's own checker in `verify-it-yourself/` was written from the definition and uses
none of the libraries above, so that it can be read and run without trusting them.
