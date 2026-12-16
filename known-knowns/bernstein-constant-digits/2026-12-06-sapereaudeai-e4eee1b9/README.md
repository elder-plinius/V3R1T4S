# 334 decimals of Bernstein's constant

Target: `bernstein-constant-digits` · Status: **CONFIRMED_SOLUTION** (`panel/gate.md`)

> **Read `panel/gate.md` before citing this.** The status line above is the panel's, not the
> authors'. Three things it does not say, and that matter more than the digit count:
> **this is an asymptotic determination, not a theorem** - nothing here bounds the
> model-truncation error, and the strongest *proved* result on this constant is ten decimals;
> **the five-decimal margin is a pre-registered fallback, not a measured bound**, because two
> enumerations failed to establish any overclaim at all and the margin defaulted; and the limit
> on this work is now **model truncation, not precision** - these node designs' blocks genuinely
> part company at decimals 343, 352 and 340, and no additional precision would move that.

## What

<!-- CONFIRMED_SCOPE -->

The confirmed scope, quoted word for word from `panel/gate.md`:

> The 334 truncated decimals in claim/object/beta_decimals_334.txt are reproduced exactly, by
> the authors' program and by an independent re-derivation, as the common value of three
> pre-registered Richardson-type extrapolations in 1/n^2 over pairs of disjoint ranges of n
> with largest n = 405 (block agreement 342, 351 and 339 decimals) and of three witnesses with
> every block's largest n raised by 20% to 486 (agreement 411, 423 and 408), computed from the
> bracketed E_2n(|x|) values in claim/object/certs_bounds_1-486_dps600.jsonl, with the first 50
> decimals equal to OEIS A073001 (50 decimals when re-fetched live on 2026-12-06); this is an
> asymptotic numerical determination that assumes the 1/n^2 model and bounds no truncation
> error, not a theorem, its two determinations are independent only in the criterion's
> disjoint-ranges sense (one solver, one certifier, one model), its 5-decimal margin is a
> pre-registered fallback rather than a measured bound, and only 17 of the 477 rows it uses
> carry a full certificate in the package (11 of them re-verified here from the definition),
> the other 460 resting on the authors' certifier and an external archive this review did not
> download.


Bernstein's constant is `beta = lim_{n->inf} 2n E_2n(|x|)`, where `E_m(|x|)` is the error of the
best uniform approximation of `|x|` on `[-1,1]` by real polynomials of degree at most `m`.
Bernstein proved in 1913/14 that the limit exists and that `0.278 < beta < 0.286`, and
conjectured `beta = 1/(2 sqrt(pi))`; Varga and Carpenter disproved that conjecture in 1985 and
computed the 50 decimals that are still the published record. No closed form is known.

The value:

```
0.2801694990238691330364364912306720000424821398123613931242539678392299247257265950500929382282632468860124054435225775649661791574225309617560330321929739247556413039110317377987612933493681267315517231780897031234694585403969375459913817129343839509048416381528327680999786985678721807125511549812262579030859041698621685433463502794
```

These are **truncated**, not rounded. Truncation is the convention for "the first D decimals" and
it is what OEIS digit listings use. The determinations continue `4, 1, 2, 3, 6` past the 334th,
so a checker that rounds to 334 places gets the same final digit this claim truncates to.

The determinations behind it are **pairs of disjoint ranges of `n`** - the criterion's own first
example for condition (a) - and six are offered: three claim pairs and three condition (c)
witnesses. Each licenses **more** decimals than is claimed:

| determination | nodes | licenses | agrees with the claim |
|---|---|---|---|
| A  `10-260 \| 261-405` | 251 + 145 | 342 | all 334 |
| B  `40-268 \| 269-405` | 229 + 137 | 351 | all 334 |
| C  `80-280 \| 281-405` | 201 + 125 | 339 | all 334 |
| A' `10-312 \| 313-486` | 303 + 174 | 411 | all 334 |
| B' `40-322 \| 323-486` | 283 + 164 | 423 | all 334 |
| C' `80-336 \| 337-486` | 257 + 150 | 408 | all 334 |

The claim is the weakest of those six less the margin: `339 - 5 = 334`. **All six designs, and
the margin rule, were fixed in writing before any of this data existed** -
`how-we-built-it/PREREG_precision_2026-12-05.md`, and the program that applies it refuses to run
unless the designs still match its pre-registered table.

## What actually limits this, and why that is the finding

Each determination has two independent ceilings: how many decimals its certificates' precision
lets it **pin**, and how many the truncated asymptotic model is **true to**.

At `dps = 450` - the previous submission's ladder - every determination's agreement equalled
`min(pins)` *exactly*. Precision bound every one of them. That had a consequence which killed a
separately pre-registered attempt on 2026-12-02: a condition (c) witness steps to higher `n`,
which adds nodes, and each added node costs about 0.36 decades of amplification against a bracket
width that `dps` holds fixed - so a witness always pinned **less** than the pair it was testing. A
rule that asked witnesses to reach as far as their pairs could not be satisfied at any ladder
length. That attempt was **REJECTED** on its own terms, and both its pre-registration and its
result ship here.

At `dps = 600` the regime changed, and the table above shows it: every determination now agrees on
far fewer decimals than it pins - 339 against 494 for pair C - so precision is no longer binding,
and the witnesses now agree on **more** than the pairs they test (408 to 423 against 339 to 351),
the exact reversal of the behaviour that caused the rejection.

Because truncation binds, the ceiling is now measurable, and this is the first time it has been
measured: the two blocks of each claim pair genuinely disagree at decimal **343** (A), **352** (B)
and **340** (C). Previously it was known only as "above 332". More precision cannot move it; only
more terms in the model would.

## Check It Yourself

From this folder:

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Measured here: **403 to 458 seconds** over three runs on one machine
today - the spread is machine load, not non-determinism; the two clean runs produced
**byte-identical** output. Allow up to 15 minutes, and see `verify-it-yourself/RECEIPTS.md` for
both runs - a clean one and one against a **deliberately corrupted** object, so the checker is on
record rejecting as well as accepting.
Python 3.8 or newer, standard library only - no numpy, no mpmath, no flint. No step uses hardware
floating point, because the brackets are about `1e-591` wide and every such path underflows (a
double bottoms out near `1e-308`). Two kinds of arithmetic do the work, and the distinction is
not cosmetic: the claim itself (sections 2 and 4 to 9) is **exact** integer and rational
arithmetic with no rounding anywhere, while the bracket check (section 1) is **rigorous
directed-rounding interval arithmetic** on `decimal` at 900 digits - every interval provably
contains the true value, but it is not exact, and `verify-it-yourself/verify.py` says so in its
own docstring.

If `python3` on your machine is a stub - it is on Windows with the Store alias enabled - pass an
interpreter explicitly: `PYTHON=/path/to/python sh verify-it-yourself/run_checks.sh`.

It checks, in order:

0. object integrity against `SHA256SUMS`;
1. the de la Vallee Poussin bracket of **13 of the 19** shipped full certificates, both bounds,
   from the definition, in rigorous directed-rounding interval arithmetic at 900 digits - the
   checker names the six rows it skips and why (see the paragraph below this list);
2. the 334 decimals re-derived by exact-rational extrapolation over all six determinations, plus
   the check that the three claim pairs agree with each other on every decimal the weakest
   determines (condition a) - and, independently, that the split points and witnesses are the
   ones the pre-registration's rescaling rule produces, by recomputing that rule's arithmetic;
3. the first 50 decimals against the published value (condition b);
4. all three condition (c) witnesses under the **strict** reading, in which every block's own
   largest `n` rises by at least 20%, not merely the larger of the two;
5. the claim rule re-applied from scratch to the six agreements;
6. **which of the two constraints binds**, measured rather than asserted: for each determination
   it reports what the blocks pin and what they agree on, and that the second is far below the
   first;
7. the margin, and that it is the pre-registered fallback because no overclaim was established;
8. **the six designs that contradict this claim**, each put through condition (c). The checker
   **fails the package** if any of them survives;
9. the limits of the run itself: that section 1 is a 13-of-486 sample and which rows it skipped,
   that `exact_recheck` is `null` on all 486 rows, and that `M` is not bounded above.

**What that command does and does not establish.** It verifies the brackets of **13 rows of
486** - every shipped row with `n <= 128` plus the largest shipped row - and names the six
shipped rows it skips, with the reason. That is a spot check, not a proof that all 486 rows hold;
the full set is 340 MB and over `kit/SUBMIT.md`'s 50 MB package limit, and is published instead
(`object/CERTIFICATES.md`). The digit derivation in sections 2 to 5 is **not** a sample: it uses
every row the claim depends on.

## Compared To

| cell | our value | published value | source | fetched (UTC) |
|---|---|---|---|---|
| decimals of `beta` published | **334** | 50 | OEIS A073001, <https://oeis.org/A073001/b073001.txt> | 2026-12-06T15:30:55Z, HTTP 200 |

That fetch was made immediately before the claim was finalised, as the pre-registration's
acceptance condition 4 requires: 291 bytes, sha256
`3743af34dd4e5dec92cdc1b06635eb004a49d4635d3200d5c12444ee075d7db7`, 50 data lines at contiguous
indices 0..49 - byte-identical to the previous fetch, so the comparator has not moved.

**The comparator was fetched three more times after that**, by all three panelists independently
(17:56:45Z, 17:58Z, 18:22:48Z) and once more at **21:48:57Z**, the last fetch before this claim
was filed. Every one returned HTTP 200, 291 bytes, the same sha256 and 50 terms. Full fetch
record, including earlier 403s caused by a Python `urllib` client's default user agent, is in
`the-record-we-beat/RECORD.md`. The published 50 decimals are an exact prefix of ours.

A proposed extension of A073001 to 107 decimals was added in revision #37 (2026-08-24) with no
method stated and deleted by the editors in revision #41 (2026-08-30); the live sequence has 50
terms. Our 334 decimals agree with all 107 of those reverted digits. That is disclosed as a fact
and is **not** offered as evidence - they came with no method, which is why they were removed. It
also required no new comparison against them: the 274 decimals previously filed for this target
are an exact prefix of these 334, and that filing had already recorded the agreement.
Decimals 51 to 107 were therefore publicly visible before this work began; 334 exceeds 107 by
227, and is not obtainable from 107 by any trivial edit.

## Not Claimed

- **This is not a proof.** The enclosures bound **arithmetic amplification only**. They do not
  bound the error from truncating the asymptotic model `beta + sum_{k<=m} c_k n^(-2k)` at `m`
  terms. The fitted coefficients grow like `(k!)^2`, so the model has no disk of analyticity and
  the contour-integral route to a rigorous truncation bound does not exist. The criterion does
  not ask for one - it explicitly accepts Richardson-type extrapolation, and in the setting here
  no truncation bound is available - but a reader wanting a theorem should know that the
  strongest *rigorous* enclosure of `beta` we know of certifies ten decimals, and this value lies
  inside it. (An earlier draft said Richardson extrapolation "never" has a truncation bound.
  That is too strong as a general statement: where the expansion's remainder can be controlled,
  such bounds do exist. The claim being made is about *this* expansion, whose fitted coefficients
  grow like `(k!)^2`.)
- **The margin is a fallback, and this is weaker than the previous submission's.** There, the
  margin was `1 + M` with `M = 4` measured. Here two enumerations - 99 pairs, then 2,066 of 2,067
  - found **zero** contradictions, so no `M` was established and the margin took the value the
  pre-registration had fixed in advance for that case, 5. Ten of those pairs licensed 424-427
  decimals, past the longest available reference at 423, so their tails could not be scored at
  all. Two searches failing to find a contradiction is evidence that the overclaim is small; it is
  **not** a bound, and `M` is not bounded above anywhere in this package.
- **The decimals past 334 that these same certificates determine are not claimed.** The claim
  pairs license 342, 351 and 339; the witnesses license 411, 423 and 408. None of that is claimed.
- **The truncation ceiling is a measurement, not a theorem.** That the blocks part company at
  decimals 343, 352 and 340 is an observation about *these* node designs. Nothing here shows that
  a different design, or a model with more terms, could not do better.
- **Designs exist that contradict these digits, and the search for them was not exhaustive.** Our
  own enumeration found **six**, all of them gapped, the worst overclaiming by 2, and all six
  revert under condition (c); they are re-tested by this package's own checker, which fails if any
  survives. Three qualifications, two of which retract earlier wording:
  - Those six are **not** of the pre-registered class. The pre-registration's `M` clause fixes
    *adjacent* pairs at cap 486; all six are gapped, at caps 360 to 400. The wider enumeration was
    a strengthening we chose, not the pre-registered test.
  - A panel reviewer's larger grid found **eleven**, ten of them not among our six - three of
    which are *adjacent* pairs, so "all of them gapped" describes our grid and not the space.
  - One of the reviewer's eleven, `150-276 | 357-450`, is **untestable** under condition (c),
    needing rows to `n = 540`. An earlier draft of this bullet claimed none is untestable here,
    contrasting that with the previous submission's five untestable rivals. That contrast does not
    hold, and it is withdrawn.

  What survives: every contradicting design either search found overclaims by **at most 2**, none
  licenses 334 or more, and every design licensing `>= 334` agrees with every claimed decimal.
  The case against this claim is shipped rather than argued away - see `panel/reproduce.md` for
  the reviewer's own figures.
- **A reader of this package cannot verify all 486 brackets.** The 13-row check is a spot check by
  construction. The remaining 473 brackets are assertions in `object/certs_bounds_1-486_dps600.jsonl`
  and are verifiable only from the published full set.
- **No row was re-checked by the independent exact path.** `exact_recheck` is `null` on all 486
  rows: that path was built for the `dps = 450` ladder and was not re-run here. A reader should
  not read `null` as "re-checked and agreed", and the checker reports the count itself.
- **One field in the published certificates is useless.** `relative_width` is `0.0` on all 486
  rows - a double-precision underflow, since the true widths run from about `1.24e-594` to about
  `2.08e-591`. Use `L_man_exp` and `U_man_exp`. `object/CERTIFICATES.md` says so, because a reader
  who trusts that field will conclude the brackets are exact. Every row satisfies
  `(U-L)/L < 1e-590`; an earlier draft of this package said `<= 1e-591`, which is false at
  `n = 28`.
- **Condition (a)'s determinations are not independent in the ordinary sense.** They share one
  solver, one certifier, one extrapolation program and one asymptotic model, and differ only in
  which certified rows each consumes. The model *assumption* is therefore common to all six, so a
  systematic error in the model would not be caught by any amount of agreement between them. The
  truncation *errors* are not identical - they depend on which rows each design uses, which is
  precisely why the blocks disagree at a definite decimal - and an earlier draft of this bullet
  said "the model-truncation error is common to all six", which confused the shared assumption
  with a shared error. What agreement between them tests is the arithmetic and the row selection;
  what it cannot test is the model. That is independence of *input*.
  The criterion's own parenthesis nominates exactly this construction -
  "extrapolation from two disjoint ranges of n" - as an instance of the condition. The
  criterion's *other* example, two different Remez implementations, is **not** met here.
- **The arithmetic behind this claim is the same arithmetic that produced a rejected claim.**
  Every function in `extrapolate_precision_2026-12-06.py` is identical to one in
  `extrapolate_extension_2026-12-02.py`, whose verdict was REJECTED.
  `RUN_IT_YOURSELF.md` section 3 gives the command that proves it. What changed is the
  pre-registered rule applied on top, and the precision of the data underneath.
- **The pre-registration's central estimate failed; its band held, barely.** It predicted `D`
  anywhere in **333-445**, with a central estimate near 445. The answer, 334, is inside that band
  at its very bottom - so the interval was right and the point estimate was off by 111 decimals.
  Its hedging clause, that model truncation might bind first "somewhere above 332", is what
  described reality, and it named the mechanism correctly in advance. (An earlier draft of this
  bullet said the prediction failed outright, which conflated the band with the central estimate.)
- **`how-we-built-it/remez4.py` writes into the claim folder if you let it.** Run as its own usage
  line documents, its default output path is `result/...` relative to the working directory, and
  the write is unconditional with no directory creation anywhere in the code. Today it raises
  `FileNotFoundError` because no `result/` directory exists, which is why the attested folder is
  intact - but create one and it will write there and invalidate the manifest. Pass `--out=` to
  redirect.
- **Not a statement about any other target cell.** One claim, one object.

## Credits

Everything here is built on or compared against:

- **S. N. Bernstein**, *Sur la meilleure approximation de |x| par des polynomes de degres
  donnes*, Acta Math. 37 (1913/14) 1-57 - the constant, its existence, and
  `0.278 < beta < 0.286`.
- **R. S. Varga and A. J. Carpenter**, *On the Bernstein conjecture in approximation theory*,
  Constr. Approx. 1 (1985) 333-348, and Math. USSR Sb. 57 (1987) - the disproof of Bernstein's
  conjecture and the 50 published decimals this package is measured against. Their `1/n^2`
  asymptotic expansion is the model used here.
- **OEIS A073001**, <https://oeis.org/A073001> - the status source and digit-count comparator,
  maintained by the OEIS Foundation and its contributors.
- **Hanyu Yang**, *The Bernstein constant: ten rigorously certified digits*, Zenodo, 2026-08-26,
  version 1.0.0, Dataset, CC-BY-4.0. Version DOI <https://doi.org/10.5281/zenodo.22106775>;
  concept DOI <https://doi.org/10.5281/zenodo.22106774>. It proves
  `0.280169499016595460711186 <= beta <= 0.28016949904799999998`, a width of `3.14e-11`, in
  interval arithmetic - ten correctly rounded decimals - and the decimals here lie inside it.
  **That record is not superseded by this one and does not compete with it**: its ten decimals
  are *proved*, and this claim's 334 are an asymptotic determination that is not. A reader who
  wants a theorem should take those ten. It is not peer reviewed and states that no priority
  claim is made.
- **E. Remez** - the exchange algorithm every row is solved with; **Ch. de la Vallee Poussin** -
  the alternation inequality that makes each row a certificate rather than an assertion;
  **R. Descartes** - the rule of signs the upper bound's root count rests on.
- **Arb / FLINT** (Fredrik Johansson and contributors) and **mpmath** - the ball and integer
  arithmetic the certificates were produced with. <https://flintlib.org/> · <https://mpmath.org/>
- **The V3R1T4S kit and target bank** (<https://github.com/elder-plinius/V3R1T4S>) - the target
  statement, the success criterion, the prescribed verification method, and the three-skeptic
  panel procedure this package was gated by.

The package's own checker in `verify-it-yourself/` was written from the definition and uses none
of the libraries above, so that it can be read and run without trusting them.
