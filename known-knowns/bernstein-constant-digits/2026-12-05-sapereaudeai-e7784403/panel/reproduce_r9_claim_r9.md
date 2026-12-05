context: subagent, fresh context, blocked from panel/

# REPRODUCE verdict on claim_r9 (bernstein-constant-digits, 274 decimals)

All file names below are relative to the claim folder. Every number labelled "mine" came
from code I wrote before reading theirs, from the definition quoted in `REPRODUCE.md`
section 0 and the field conventions in section 2. I read their programs only after my own
checker and my own extrapolator were written and running.

## 0. Method, so the scope of each figure is clear

Two independent implementations of my own:

1. **Certificate checker.** flint `arb` ball arithmetic at 3400 bits, with *certain*
   comparisons only (python-flint `>`/`<` are true only when the relation holds for the
   whole ball), escalating precision instead of passing when a comparison is undecided.
   Structural tests (point ordering, interval positivity, disjointness, `L <= U`) in exact
   rationals.
   - lower bound: `g(s) = p(s^2) - s` with `p(t) = sum_k c_k T_k(2t-1)`; I require `n+2`
     strictly increasing points in `[0,1]`, strictly alternating signs of `g`, and
     `min_i |g(s_i)| >= L`. This is de la Vallee Poussin on the Haar system
     `{1,t,...,t^n}` of dimension `n+1` on `[0,1]`.
   - upper bound: my own argument, not theirs. `p(s^2) = sum_k c_k T_{2k}(s)` (using
     `T_k(T_2(s)) = T_{2k}(s)`), so in monomial form `g'` has non-zero coefficients only at
     degrees `0,1,3,...,2n-1` - at most `n+1` terms, hence at most `n` sign changes, hence
     at most `n` positive roots by Descartes. I verify `a_j > 0`, `b_j <= 1`, disjointness
     and ordering, and a certified strict sign change of `g'` across each interval (or an
     exact zero). Those `n` roots therefore exhaust `g'`, so `sup|g|` is at `s=0`, `s=1`,
     or one of the `n` critical points, and each critical value is bounded by
     `|g(a_j)| + min(M2 (b_j-a_j)^2/2, M1 (b_j-a_j))` with `M1 = 1 + sum_k |c_k| (2k)^2`
     and `M2 = sum_k |c_k| (2k)^2((2k)^2-1)/3` from the Markov bound
     `max_{[-1,1]} |T_m^{(j)}| = T_m^{(j)}(1)`. I then require that maximum `<= U`.
     `g'` is evaluated as `2s sum_{k>=1} 2k c_k U_{k-1}(2s^2-1) - 1`.
2. **Extrapolator.** Exact integer fixed point with directed rounding (scales `10^540`,
   `10^800`, `10^900`, `10^1200`, used as cross-checks of each other), Lagrange weights at
   `y = 1/n^2 = 0` written as `w_i = prod_{j!=i} n_i^2/(n_i^2 - n_j^2)`. I checked
   algebraically that this equals their `prod_{j!=i} (-x_j)/(x_i-x_j)` on a 15-node block
   (identical as exact rationals) and that `sum_i w_i = 1` exactly. The returned interval
   is a rigorous enclosure given the certificates; "pinned decimals" is the common prefix
   of the truncated decimal expansions of the two endpoints, and a pair's "licence" is the
   common prefix of its two blocks' pinned strings.

**This was not a sample.** All 400 certificate rows were checked, and the adjacent-pair
enumeration was exhaustive over all 9,585,345 adjacent pairs with at least 8 nodes per
block and `n <= 400`. The one place I used a sample is the gapped-pair search, and I say so
below.

## 1. The certificate file: 400/400, by my own checker

Streaming the 177 MB file: 400 lines, no blanks, 400 records, `n` ascending and exactly
`1..400`, one record per `n`, no duplicates and no gaps.

Structural, every row: `len(coefficients) = n+1`, `len(points) = n+2`,
`len(root_intervals) = n`; `points` strictly increasing inside `[0,1]`; every root interval
has `a_j > 0`, `b_j <= 1`, `a_j <= b_j`, and the `n` intervals are disjoint and ordered;
`L <= U`; `L > 0`. `verdict` is `PASS` and `solver` is `remez4` in all 400;
`dps = 450` in all 400; `prec_bits` 1564..2362; `exact_recheck.ok` true and
`exact_recheck.problems` empty in all 400; `exact_recheck.backend` is `fmpz` in all 400.

**Mathematical verdict: 400/400 PASS at 3400 bits.** No row needed escalation; no row
produced a problem of any kind. 685.6 s of my own compute. The only row where
`min_i |g(s_i)| = L` exactly rather than strictly is `n = 1`, which is the exact anchor
`E_2(|x|) = 1/8`.

My own figures that agree with theirs:

| quantity | mine | folder |
|---|---|---|
| widest exact relative width `(U-L)/L` | `4.1737645789533409409e-441` at `n = 149` | `4.1738e-441` at `n = 149` |
| rows whose exact relative width is not `< 1e-60` | none | none (`400/400`) |
| rows with exactly zero relative width | `n = 1` only | `n = 1` only |
| `relative_width` and `exact_recheck.relative_width` fields | `0.0` in all 400 | `0.0` in all 400 |
| decimals in `L_rounded_down` / `U_rounded_up` | exactly 80 in all 400 | "rounded to 80 decimals" |
| tightest `(min_i |g(s_i)| - L)/L` over all 400 rows | `1.96149e-703` at `n = 396` | "about `1e-703` relative" |
| loosest such gap | `1.31510e-470` at `n = 2` | - |

The `1e-703` figure and the "roughly 700 or more significant digits" requirement are
**correct and non-obvious**; I measured the gap on every row to check it. The second
tightest is `2.3676e-702` at `n = 395`; 26 rows are tighter than `1e-600`.

**My checker is not vacuous.** Negative controls, all of which it refuses to pass:
one coefficient changed in its last (450th) decimal; `c_0` shifted by `+1e-100`;
`L` raised by relative `1e-300`; `U` lowered by relative `1e-300`; one root interval
deleted; one root interval collapsed to its left end; the first root interval moved to
start below 0; two alternation points swapped; `coefficients` misread as ascending powers
(sign pattern comes out `+++...+---`); `points` misread as `t` (sign pattern
`++-++--+-+-...`). It does accept a 1-ulp tightening of `L` or `U` and a last-digit change
to one alternation point - correctly, because the true `min|g| - L` gap is about `1e-703`
relative and because de la Vallee Poussin holds for *any* alternating point set, not only
the exact extrema.

**The four-reading table** in `CLAIM.md` item 5 and `REPRODUCE.md` section 2 is exactly
reproduced by my own evaluation of row `n = 1`:
`+0.1250, -0.1250, +0.1250` (Chebyshev/`s`, alternates, magnitude ok);
`+0.6250, +0.2500, +0.1250` (powers/`s`, does not alternate);
`+0.1250, -0.0821, +0.1250` (Chebyshev/`t`, alternates, magnitude fails);
`+0.6250, +0.1679, +0.1250` (powers/`t`, does not alternate). The accompanying warning -
that rows two and four both fail alternation and row three fails only on magnitude, so
neither test alone suffices - is correct.

## 2. The claimed value, re-derived by my own extrapolator

| determination | my pins | my licence | folder | reproduces all 274 claimed decimals |
|---|---|---|---|---|
| `10-214 \| 215-333` | 367/345 | **281** | 281 | yes |
| `40-220 \| 221-333` | 365/348 | **285** | 285 | yes |
| `80-230 \| 231-333` | 363/352 | **279** | 279 | yes |
| `10-257 \| 258-400` (c) | 351/326 | **326** | 326 | yes |
| `40-264 \| 265-400` (c) | 349/328 | **328** | 328 | yes |
| `80-276 \| 277-400` (c) | 346/334 | **334** | 334 | yes |
| `97-248 \| 249-400` (ref) | 357/323 | **298** | 298 | yes |
| `96-214 \| 215-333` | 345 high block | **247** | 247 | prefix only (247) |
| `120-240 \| 241-333` | 364/356 | **261** | 261 | prefix only (261) |
| `96-232 \| 233-333` | 364/353 | **275** | 275 | yes |
| `96-236 \| 237-333` | 362/355 | **269** | 269 (12-01 docstring) | yes |
| parity of `[96,333]` | 384/384 | **276** | 276 | yes |

Pairwise agreement of the three condition (a) pairs: 281, 279, 279, so **all three agree on
all 279 decimals of the weakest** - confirmed. Decimals 275-279 common to all three are
`9, 8, 5, 6, 7`, so a checker rounding to 274 places gets `7` where the claim truncates to
`6`; the continuation I compute is `98567872...`, matching the program's printed
`98567872`.

**My 274-decimal string is byte-identical to `object/beta_decimals_274.txt`** and to the
string printed by `code/extrapolate_disjoint_2026-12-03b.py`.

Step ratios I computed for condition (c), strict reading: `257/214 = 1.2009`,
`264/220 = 1.2000` exactly, `276/230 = 1.2000` exactly, `333 -> 400 = 1.2012`. Every
block's own largest `n` rises by at least 20%.

The parity blocks of `[96,333]` sit **0.158** and **0.520** units of `1e-276` below the
334-decimal reference, on the same side - their figures exactly.

## 3. The criterion, clause by clause

- **`D >= 60`**: `D = 274`. Met.
- **Strictly greater than the live A073001 digit count**: I re-fetched
  `oeis.org/A073001` and `oeis.org/A073001/b073001.txt` myself during this review
  (HTTP 200, 291 bytes, sha256
  `3743af34dd4e5dec92cdc1b06635eb004a49d4635d3200d5c12444ee075d7db7`, **byte-identical to
  `record/b073001.txt` and to `data/b073001.txt`**, including its
  `# A073001 (b-file synthesized from sequence entry)` header line - so the folder's claim
  that the shipped copy is byte-identical to what OEIS serves is true today). 50 terms,
  indices 0..49, OFFSET `0,1`, KEYWORD `cons,nonn,more`, b-file link `n=0..49`. The DATA
  field carries 50 terms and the EXAMPLE line 46, as `STATUS_SOURCE.txt` says.
  `274 > 50`. Met.
- **Strictly greater than any published value found by a literature search**: my own arXiv
  API query `all:"Bernstein constant"` returns exactly 7 hits, newest `2610.31546v1`
  (2026-10-22, the *convex* constant), and no abstract contains `0.2801`. The cited Zenodo
  record `10.5281/zenodo.22106775` exists, is a single version 1.0.0 dated 2026-08-26 by
  Hanyu Yang, CC-BY-4.0, Dataset, with the enclosure
  `0.280169499016595460711186 <= beta <= 0.28016949904799999998`, width `3.140454e-11`,
  upper bound certified at `m = 64000` in Arb, and states that no priority claim is made -
  every one of those details as quoted. It publishes 10 proved decimals, not more. The
  claimed value lies inside that enclosure (checked by me). Met.
- **(a) two independent determinations agree on all D decimals**: met, in the weak sense
  the criterion's own first example sanctions (extrapolation from two disjoint `n` ranges).
  Each of the three pairs' two blocks share no row, are extrapolated separately, and agree
  on 281/285/279 decimals, all 274 of which match the claim. The folder's disclosure that
  this is not independence of method, and that the criterion's other example (two Remez
  implementations) is not satisfied, is accurate and prominent.
- **(b) the first 50 decimals match A073001**: met. The 50 b-file digits equal the first 50
  of my own independently computed string. The claim program opens the published file at
  line 267, after the claim string is fixed at line 247, so `PREREG.md`'s stopping rule
  about decimals 40-50 is satisfied non-circularly - I checked the order of operations in
  the source.
- **(c) digits stable when the largest `n` used is increased by at least 20%**: met in the
  strict reading, with the three witnesses above. I reproduced all three.
- **Each `E_{2n}` used certified to the working precision by an equioscillation bracket**:
  met. All 400 rows verified by my own checker; the rows used run to `n = 400`. Relative
  widths `1e-441` to `1e-444` against a working precision of `dps = 450`.

**Partial win `p1`, for the record**: as worded ("all `n <= 200`") it is not fully met,
because there is no `n = 0` row. The folder states this itself under "Coverage note" and
does not claim `p1`. Rows `1..200` all carry brackets of relative width below `1e-60`,
verified by me.

## 4. The attack: exhaustive enumeration, run with my own implementation

`DESIGN_PROVENANCE.md` says the enumeration figures are **not** reproducible from anything
shipped. I reproduced them independently. 77,421 blocks (every consecutive run of at least
8 nodes with `n <= 400`), all determinations computed from the certificates, then every
adjacent pair scored.

| quantity | mine | folder |
|---|---|---|
| blocks | 77,421 | 77,421 |
| adjacent pairs, blocks `>= 8`, ends `<= 400` | 9,585,345 | - |
| adjacent pairs licensing `>= 240` | **1,126,409** | 1,126,409 |
| of those, overclaiming, excluding clipped | **2,454** | 2,454 |
| pairs clipped by the 334-decimal reference | **27** | 27 |
| overclaiming including the clipped | **2,481** | 2,481 |
| contradicting the superseded 276-decimal string | **935** | 935 |
| contradicting the 274 claimed | **907** | 907 |
| adjacent pairs licensing `>= 276` | **466,132** | 466,132 |
| of those, overclaiming (excl. / incl. clipped) | **1,535 / 1,562** | 1,535 / 1,562 |
| of those, contradicting the 276 string | **16** | 16 |
| of those, contradicting the 274 claimed | **0** | 0 |
| largest unclipped overclaim `M` | **4** (at `22-201 \| 202-301`, licence 268, correct 264) | 4 |
| best adjacent pair with `96 <= a,b <= 333` | **275, at `96-232 \| 233-333`** | 275 at `96-232 \| 233-333` |
| adjacent pairs, blocks `>= 8`, both ends `<= 333` | **5,410,240** | 5,410,240 |

Minimum pin over all 77,421 blocks is 300 and the maximum is 441, so my 470-digit rendering
cap never clipped a pin, and every block pins at least 240 - meaning my enumeration covers
*every* adjacent pair, not a filtered subset.

**The load-bearing threshold holds, exhaustively.** The highest licence among all 907
contradicting adjacent pairs is **274**. So "no adjacent pair licensing 275 or more
contradicts these digits" is true, and I verified it over the whole family rather than
taking it from a reviewer.

**Condition (c) on every contradicting pair.** Of the 907, **624 can be stepped** inside
the certified set under the claim's own rule (each block's own largest `n` multiplied by
1.2 and rounded up; I used the same rule, and it reproduces the folder's three documented
witnesses exactly). **All 624 stop contradicting. Zero survivors.** 283 cannot be stepped.

**Gapped pairs (a sample, stated as such).** 4,000,000 random gapped pairs drawn from the
77,421 blocks: 354 distinct contradicting pairs, highest licence 274, 255 of them not
steppable inside the certified set, and **0 survivors** of the strict step among the
steppable ones. This is a sample and establishes nothing exhaustive; it does not contain
the folder's own `9-207 | 311-400`, which I checked directly (licence 276, contradicts at
273, not steppable).

**Conclusion of the attack: I could not find any determination that satisfies conditions
(a), (b) and (c) and contradicts the claimed digits.** Under the strict "same design,
larger `n`" reading of (c) the rivals are untestable, so they do not establish (c); under
the loose "any design with a larger largest `n`" reading, the designs with larger largest
`n` agree with the claim and not with the rivals, so the rivals fail (c) outright. Either
way no rival satisfies all three.

## 5. Defects I MEASURED

### D1. There are eleven adjacent pairs licensing exactly 274 that contradict the claim, not two

- `CLAIM.md`, immediately after the table of contradicting determinations: "**The two
  adjacent pairs licensing exactly 274** were found by a panel and not by us; the first of
  them is wrong at exactly the last decimal this claim makes, which is the worst
  counterexample it has".
- `DESIGN_PROVENANCE.md` section 2, first bullet of "What supports the digits instead":
  "... and **the highest-licensing adjacent contradictions are the two pairs at 274 in the
  table above**."

What is wrong: there are **eleven**. My exhaustive enumeration, confirmed at two
independent fixed-point scales (`10^540` and `10^900`) and two digit caps (470 and 460):

| pair | licence | correct to | contradicts at | their 274th decimal (claim has `6`) | strict +20% step |
|---|---|---|---|---|---|
| `36-209 \| 210-312` | 274 | 272 | 273 | `3` | `36-251 \| 252-375`, reverts |
| `44-211 \| 212-314` | 274 | 273 | **274** | `4` | `44-254 \| 255-377`, reverts |
| `48-212 \| 213-315` | 274 | 273 | **274** | `5` | `48-255 \| 256-378`, reverts |
| `65-217 \| 218-319` | 274 | 273 | **274** | `4` | `65-261 \| 262-383`, reverts |
| `67-218 \| 219-320` | 274 | 273 | **274** | `5` | `67-262 \| 263-384`, reverts |
| `80-223 \| 224-324` | 274 | 273 | **274** | `3` | `80-268 \| 269-389`, reverts |
| `118-244 \| 245-342` | 274 | 273 | **274** | `5` | needs `n = 411`: **untestable** |
| `129-251 \| 252-348` | 274 | 273 | **274** | `4` | needs `n = 418`: **untestable** |
| `142-260 \| 261-356` | 274 | 273 | **274** | `5` | needs `n = 428`: **untestable** |
| `152-267 \| 268-362` | 274 | 273 | **274** | `4` | needs `n = 435`: **untestable** |
| `164-276 \| 277-370` | 274 | 273 | **274** | `5` | needs `n = 444`: **untestable** |

All eleven also match the first 50 published decimals, so each is a determination
satisfying (a) at `D = 274` and (b) whose 274 decimals disagree with the claim's. Nine of
the eleven are named nowhere in the folder.

Correct statement: "eleven adjacent pairs license exactly 274 and contradict the claim;
two of them were named by a panel. Six revert under the strict +20% step; on the other
five condition (c) cannot be tested inside the certified set." The error runs in the
claim's favour, which is the same direction the folder elsewhere flags and corrects
(935 vs 907).

### D2. The band in which condition (c) cannot be tested is mis-stated as "designs that already reach n = 400"

- `CLAIM.md`, condition (c) bullet: "The other two already reach `n = 400`, so the step
  would need rows to `n = 480` and condition (c) is untested on them rather than passed."
- `DESIGN_PROVENANCE.md` section 2: "the pairs that **already reach `n = 400`** cannot be
  stepped at all, because the step would need certified rows to `n = 480` and the ladder
  stops at 400".
- `code/extrapolate_disjoint_2026-12-03b.py` docstring: "a design that **already reaches
  `n = 400`** cannot be stepped at all, because the rows it would need do not exist".

What is wrong: the boundary is not `n = 400` but `n > 333`, because `400/1.2 = 333.33`.
Any design whose largest `n` exceeds 333 cannot be stepped inside the certified set. My
measurement: **283 of the 907** contradicting adjacent pairs (31%) are untestable, and the
highest licence among them is **274** - the claimed `D`. Five of the eleven pairs in D1 top
out at `n = 342, 348, 356, 362, 370`, all below 400, and are untestable. By licence, the
untestable counts are 5 of the 11 at licence 274, 7 of 14 at 273, 3 of 9 at 272, 8 of 17 at
271, 4 of 9 at 270, 4 of 5 at 269, 5 of 11 at 268, 24 of 64 at 267, and so on.

Correct statement: "a design whose largest `n` exceeds 333 cannot be stepped at all; 283 of
the 907 contradicting adjacent pairs are in that position, including five of the eleven
that license exactly 274." The folder states the right boundary once, in
`DESIGN_PROVENANCE.md` section 6 item 7 ("both ends `<= 333` - the range in which the step
stays inside the certified set"), which makes this an internal inconsistency as well as an
understatement. It also explains why the panel's sweep was restricted to both ends `<= 333`
- a restriction whose effect the three sentences above do not convey.

Note what this does **not** do: it does not produce a design satisfying (a), (b) and (c)
that contradicts. All 624 steppable contradicting pairs revert, and the untestable ones
fail (c) under either reading.

### D3. Two of the sixteen contradict the superseded 276-decimal string at decimal 275, not "at its last decimal"

`PREREG_extension_2026-12-01.md`, amendment of 2026-12-02T13:55Z: "overclaims reach **4**,
and 16 determinations that license 276 or more contradict the 276-decimal string **at its
last decimal**."

My measurement of all 16 (the count 16 is exactly right): fourteen clash at decimal 276,
but `56-215 | 216-318` (licence 276, correct to 274) and `100-234 | 235-334` (licence 276,
correct to 274) clash at decimal **275**. So "at its last decimal" is false for two of the
sixteen.

`DESIGN_PROVENANCE.md` section 5 words it correctly ("16 are wrong somewhere inside their
first 276 decimals"), and `DESIGN_PROVENANCE.md`'s "Why the margin is `1 + M`" subsection
quotes that amendment sentence but cuts it off just before the false clause, while
asserting "the 16 is correct". The count is correct; the location clause is not, and the
folder - which flags one other superseded sentence in that same file - does not flag this
one.

### D4. `code/remez4.py` documents an `--audit` mode that cannot run from this folder

`code/remez4.py` usage line and docstring advertise `--audit` ("run `remez4_flint`'s
exchange loop beside this one, degree by degree ... and compare every matrix entry,
coefficient, level, node, spread, residual bound and step count"). Running
`code/remez4.py --audit` from the claim folder fails with
`ModuleNotFoundError: No module named 'remez4_flint'`. `remez4_flint.py`,
`remez4_batch.py`, `remez4_clenshaw.py` and `remez4_caching.py` - the four "verified
candidates" that file says it is combined from, and whose bit-for-bit equality with it the
docstring asserts repeatedly - are not shipped.

`REPRODUCE.md` carries an explicit inventory of cross-references that are cited but not
present ("It cites five things that are not in this folder ... a reviewer should not have
to discover that by failing to find them") and that inventory does not mention these four,
while the same document says of the solver chain "all six ship here, and the chain needs
only `mpmath` and `python-flint`". That is true of the documented re-check path
(`--solver=remez4`, which I ran successfully) and false of `remez4.py`'s own audit mode.
Nothing in the claim depends on it; the bit-for-bit-equality assertions in that docstring
are simply not checkable here.

### D5. `record/PUBLISHED_RECORD.md` mis-describes the external enclosure it cites

"It is **not** peer reviewed, **it rests on nothing beyond the ~50-digit Varga-Carpenter
estimate**, it publishes no longer estimate, and it states that 'No priority claim is
made'."

The cited record says the opposite of the middle clause. Its own description reads "Every
bound is proved in interval arithmetic; **no step relies on a numerical estimate**", and,
of the Varga-Carpenter 50-digit value specifically, "an estimate, not a proved bound, and
**nothing in this release rests on it**". The other three clauses are accurate (I checked
the Zenodo API record: single version 1.0.0, Dataset, CC-BY-4.0, the stated endpoints and
width, `m = 64000`, the no-priority sentence).

Correct statement: "it publishes no estimate longer than its ten proved decimals". As
written the sentence attributes to that record a dependence it explicitly disclaims.

### D6. `CLAIM.md` attributes the `1e-60` width bar to the wrong document

`CLAIM.md`, under "A field that reads zero and is not": "the widest relative width in the
file is `4.1738e-441` at `n = 149`, **against a criterion requirement of `1e-60`**."
`REPRODUCE.md` section 2 repeats "against a criterion requirement of `1e-60`".
`CRITERION_full.txt` contains no width requirement; it requires each `E_{2n}` to be
"certified to the working precision by an equioscillation (de la Vallee Poussin) bracket".
`1e-60` is the requirement of the enumerated partial win `p1` in
`CRITERION_partial_wins.json`, and a threshold `PREREG.md` adopts. The figure is in the
right direction either way (the widths clear both bars by 380 orders of magnitude), but the
attribution is wrong.

## 6. Defects I SUSPECT (not measured, or not decidable from this folder)

- **The condition (c) gate in the claim program is a floating-point comparison.**
  `code/extrapolate_disjoint_2026-12-03b.py` line 253 computes `rA, rB = A2[1]/A[1],
  B2[1]/B[1]` as doubles and gates on `rA < 1.2`. Two of the three witnesses sit exactly on
  `1.2` (`264/220` and `276/230`), so the gate is decided on the knife edge by double
  rounding. It happens to be correct here (both ratios and the literal `1.2` round to the
  same double, so `<` is false), and the documents' "no floating-point step" claims are
  scoped to the extrapolation, which is genuinely exact. But a step rule differing only
  below the double rounding would not be caught - a limitation
  `code/measure_overclaims_2026-12-03b.py` states about its own self-check and the claim
  program does not state about its gate.
- **`CLAIM.md` and `DESIGN_PROVENANCE.md` give different lists of overclaiming parity
  splits.** `CLAIM.md` names `[50,333]`, `[70,333]`, `[82,333]` as overclaiming by one and
  `[261,400]` by two; `DESIGN_PROVENANCE.md` section 2 adds `[114,333]`, `[122,333]` and
  `[130,333]` at one. I measured all seven and both documents are *correct as far as they
  go* (`[50,333]`, `[70,333]`, `[82,333]`, `[114,333]`, `[122,333]`, `[130,333]` all
  overclaim by 1; `[261,400]` by 2; `[96,333]` by 0). Neither list is presented as
  exhaustive, so this is a presentation inconsistency rather than a false figure.
- **A tension with `PREREG.md`, not a violation.** `PREREG.md` commits that the reverted
  A073001 digits `a(50)-a(106)` "will not be used as a target, a seed or a check, and
  agreement with them will not be offered as evidence". `CLAIM.md` and
  `record/PUBLISHED_RECORD.md` do state the agreement - but only to reduce the claim's
  novelty from 224 decimals to 167, i.e. against the claim's own interest, and both say
  plainly that matching them establishes nothing. I read this as consistent with the
  commitment's purpose, and I verified the underlying fact myself (see section 7).
- **Model truncation.** Nothing in the folder bounds it, and nothing in my work bounds it
  either. The 274 decimals are an asymptotic determination, not a theorem. The folder says
  this in four places and names the rigorous ten-decimal alternative. I have no evidence
  against the digits; I also have no proof of them, and neither does the folder.

## 7. Cross-references, lineage and determinism: all checked, all hold

- **`MANIFEST.sha256`**: 32 entries, `sha256sum -c` passes on all 32. The folder holds
  exactly 33 files; the only one not in the manifest is `MANIFEST.sha256` itself, as
  documented.
- **`object/certificates.sha256`**: exactly 2 lines, both verify from the folder root, and
  it fails with "No such file or directory" when run from `object/` - exactly as the
  document warns.
- **`record/b073001.txt`** sha256 `3743af34dd4e5dec92cdc1b06635eb004a49d4635d3200d5c12444ee075d7db7`,
  byte-identical to `data/b073001.txt` and to the file OEIS served to me during this
  review.
- **The seven AST lineage lines in `REPRODUCE.md` section 3 all print `True`.** I ran the
  one-liner verbatim: 12-01 vs 12-02 AST-identical with docstrings removed; 12-03 holds
  exactly one `CLAIM_D = 274`; reverting it reproduces the 12-02 AST; the 12-03 AST does
  differ from 12-02; 12-03b vs 12-03 AST-identical; `measure_overclaims_2026-12-03b.py`
  minus its two added `NAMED` rows is AST-identical to the 12-03 file; and it does differ
  with them.
- **12-03 and 12-03b print the same output byte for byte** - confirmed. The 12-02 to 12-03
  stdout diff is exactly the `276 -> 274` and `3 -> 5` lines. The 12-01 and 12-02 stdout
  are byte-identical. The `measure_overclaims` 12-03 to 12-03b stdout diff is exactly the
  two added table rows and their two condition (c) lines - nothing else.
- **Determinism**: all six extrapolators, the survey and both measurement programs
  reproduce byte-identical stdout across repeated runs (the claim program across three
  runs). The certifier does not, exactly as documented: `certify_ladder_v2.py 1-4 120 0 -
  --solver=remez4` is byte-identical across runs because every timing rounds to `0.0`,
  while `30,60` differs only in the `solve s`, `cert s` and re-check-seconds columns, with
  every computed value identical.
- **The documented four-row rebuild** gives `verdict PASS` on each row, `rel width
  0.000e+00` on row 1, `E_1` printed as a zero-width bracket to 70 decimals, and
  `backend: "int"` for `n <= 50` with `fmpz` at `n = 60` - matching `AUTO_INT_MAX_N = 50`
  and the rule `"int" if n <= 50 else "fmpz"` at `certify_ladder_v2.py` lines 66 and 261.
  The default solver really is `remez3` (line 192), so the `--solver=remez4` flag really
  does matter. At `dps = 120` the rows 1-4 relative widths are `0`, `1.07e-114`,
  `3.29e-114`, `4.87e-114` - i.e. representable as doubles, which independently corroborates
  that the shipped `0.0` fields are an underflow of `~1e-441` and not an exact bracket. The
  `dps = 120` brackets overlap the shipped `dps = 450` ones and in fact contain them for
  rows 1-4, exactly as the document says (while correctly telling a checker to test only
  overlap).
- **`code/extrapolate_v2_certified.py` on this folder's certificates** reports
  `best agreement at m = 151`, blocks `97..248` and `249..400`, 357/323 pinned, 298
  decimals agreed - matching the table row and my own 357/323/298 - and closes with the
  documented wrong `worst relative width ... 0.000e+00` line. Its unshipped default path
  `logs/certs_0-200_dps120.jsonl` is where the document says it is (line 155).
- **`code/design_survey_2026-12-01d.py`** reproduces all 16 rows of the
  `DESIGN_PROVENANCE.md` section 3 table, including the last column, and does print the
  three stale things the document warns about: the `<- THE CLAIM` label on parity `96-333`,
  the superseded parity condition (c) block, and the closing "0 in 509 pairs of disjoint
  ranges" (line 221).
- **`code/extrapolate_parity_2026-12-01.py`** prints the documented wrong closing note: its
  first block's continuation is `409...`, from which rounding would *not* alter decimal 276,
  so "Rounding would alter it" does not follow. Its docstring line 47 does say "decimal 277
  of the claim is 5", which is true of the `n_max = 400` determinations (I compute decimals
  275-282 as `98567872`) and not of its own blocks. Both as documented.
- **`sum_i |w_i|`**: only `code/extrapolate_v2_certified.py` prints it (I grepped all
  fifteen programs; the two mentions in the 12-03/12-03b files are prose). As documented.
- **No randomness, network, threading or subprocess import anywhere in `code/`** - checked.
- **Every named figure in the documents that I could recompute, I recomputed.** All of
  these matched mine: licences 247, 261, 265, 266, 269, 274, 275, 276, 277, 278, 279, 281,
  285, 298, 301, 303, 307, 326, 328, 334; "correct to" 275, 276, 297, 299, 303; the parity
  contradictions at decimals 267, 263, 258 for `[114,333]`, `[122,333]`, `[130,333]`;
  mod-4 licensing 277 and correct to 276; the shells at 274 and 265; the gapped pairs
  `118-245 | 293-385` and `87-228 | 305-396` at licence 279 and correct to 275 (overclaim
  4, wrong at 276, contradicting nothing claimed); `10-211 | 232-333` at 279 correct to
  277; `151-267 | 310-400` at 276 wrong at 275; `9-207 | 311-400` at 276 wrong at 273;
  `100-228 | 239-333` at 266 wrong at 266; the `+20%` versions at 327, 328 and 319; and the
  single-block "pins versus correct" table (371/247, 345/305, 367/281, 363/283, 352/279).
  I found no stale figure among them.
- **The OEIS revision history**, fetched by me: revision #41 by Michel Marcus,
  2026-08-30 16:09:54 EDT, reverting `EXTENSIONS a(50)-a(106) from Ankith Burki, Aug 24
  2026`, after editors asked how the digits were computed and the submitter asked for the
  submission to be closed. The 57 deleted digits are
  `139312425396783922992472572659505009293822826324688601240`, which are **exactly**
  decimals 51-107 of the claimed string. So `CLAIM.md`'s "decimals 51 to 107 have been
  readable in the OEIS revision history since 2026-08-24, in a submission that was reverted
  for stating no method" and "only decimals 108 to 274 - 167 of the 274 - are new" are both
  exactly right.

## 8. What I did not verify

- **Nothing was re-solved.** I did not run a Remez solve at `dps = 450` to re-derive any
  polynomial. My checker verifies the certificates *as certificates*, which is what the
  criterion asks and what makes a bracket checkable without trusting the solver. I ran the
  shipped certifier only on rows 1-4 and 30, 60 at `dps = 120`, as a cross-check.
- **Model-truncation error**: not bounded by me or by anything in the folder.
- **Gapped pairs are not exhausted.** My gapped search is a 4,000,000-pair random sample
  plus the named designs. The folder's own `9-207 | 311-400` shows gapped pairs can
  contradict at licence 276. I cannot rule out a gapped design licensing more than 276 that
  contradicts and is steppable; I found none, and 255 of the 354 contradicting gapped pairs
  I found were not steppable.
- **Figures attributed to reviewers that no shipped program reproduces**: the 239-of-300
  and 227-of-300 randomised interleavings, the 16,950-pair grid search, the 1,588 gapped
  contradictions from about 3,000,000 random gapped designs, and the Spearman `-0.73` /
  `-0.67`. I did not reproduce any of these. I *did* independently establish the
  conclusions of the two largest sweeps over a **larger** family than they used: my
  enumeration covers all 9,585,345 adjacent pairs with ends `<= 400`, a superset of the
  5,410,240 with ends `<= 333` (a count I confirmed arithmetically), and finds no
  survivor of the strict step.
- **The published 50 decimals** I checked against the live OEIS b-file and record page only,
  not against the Varga-Carpenter papers.
- **Anything outside the claim folder.** I did not read `panel/`, `LOG.md`, `REPORT.md`,
  `BRIEF.md`, any `*.jsonl` transcript in the run folder, any other `claim_*` folder, or
  anything under `private/`. I loaded no `.p` file. My external fetches were: the OEIS
  record page, its b-file, both spellings of the b-file URL, the OEIS revision history, the
  arXiv API, and the Zenodo API for the cited DOI and its version list. No HTTP refusal
  occurred, so none had to be recorded or worked around.
- **Historical claims about earlier drafts** (the dozens of "an earlier draft said X; that
  is withdrawn" statements) are not checkable from this folder, which ships only the
  current drafts plus the unedited programs. Where a withdrawal names a line in a shipped
  program, I confirmed the line is there and says what the withdrawal says it says.

## 9. Verdict and how I am reading it

The claimed value is reproduced from the saved files by my own code, from six block
determinations in three disjoint-range pairs, from three strict condition (c) witnesses,
and from the independent 298-decimal reference, all agreeing; it is byte-identical to
`object/beta_decimals_274.txt`; and it lies inside the only rigorous published enclosure.
Every clause of `CRITERION_full.txt` is met as written, including the certification
requirement, which I verified on **all 400 rows and not a sample**. I ran the attack the
folder asks for and could not break it: exhaustively over all 9,585,345 adjacent pairs, the
highest licence at which any pair contradicts is 274, none of the 466,132 licensing 276 or
more contradicts, and every one of the 624 contradicting pairs that can be stepped reverts.
I reproduced every enumeration figure the folder said was not reproducible, and all of them
were right.

The six defects are documentation defects. D1 and D2 are the serious ones: the folder
understates the number of its own worst counterexamples by a factor of five and
mis-describes the band in which its own stability filter cannot be run, and both errors
run in the claim's favour. I weighed failing on them. I am not failing on them, because
neither changes a digit, neither changes any criterion verdict, and the properties the
digits actually rest on - no adjacent pair licensing 275 or more contradicts, and no
steppable contradicting pair survives the step - are true, and I established both myself
over a larger family than the folder did. The honest correction is additive: the folder
should say eleven rather than two, and `n > 333` rather than `n = 400`, and should say that
283 of the 907 contradicting pairs are untestable rather than implying a handful. That is
the reading I am passing on; a panel that holds documentation completeness to the same bar
as the digits would be entitled to fail D1 and D2 on the folder's own stated standard
("read literally, the property stated was still false"), and I would not argue with that
call.

pass: true
