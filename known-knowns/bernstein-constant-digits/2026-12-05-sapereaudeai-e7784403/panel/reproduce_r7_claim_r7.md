# REPRODUCE skeptic verdict -- claim_r7

context: subagent (general-purpose, Claude Code Agent tool)

scope: I opened only files inside the claim folder `claim_r7/` -- `CLAIM.md`,
`REPRODUCE.md`, `DESIGN_PROVENANCE.md`, `CRITERION_full.txt`,
`CRITERION_partial_wins.json`, `TARGET_STATEMENT.txt`, `STATUS_SOURCE.txt`,
`VERIFICATION_METHOD.txt`, `object/beta_decimals_274.txt`,
`object/certificates.sha256`, `object/certs_exact_1-400_dps450.jsonl`,
`record/b073001.txt`, `data/b073001.txt`, and under `code/`:
`extrapolate_disjoint_2026-12-01/-02/-03.py`, `extrapolate_parity_2026-12-01.py`,
`extrapolate_v2_certified.py`, `design_survey_2026-12-01d.py`,
`certify_ladder_v2.py`, plus parts of `certify_extrema_v2.py` and `remez2/3/4.py` --
and in addition only my own scratch directory and this verdict file. I opened no
sibling `claim_*` folder, no `panel/` file other than this one, no `outbox/`, no
`logs/`, no `RESUME.md`, no `PREREG*` and no `RESULT*`. Nothing under `private/`. No
`.p` file was loaded anywhere. Four public URLs were read as comparators:
`oeis.org/A073001`, `oeis.org/b073001.txt`, the MathWorld page and the Wikipedia page
for the constant.

Machine substitution, as instructed: the folder's documented commands say `python3`;
this box has no usable `python3`, so I ran everything with the venv interpreter
(CPython 3.11.15), with `-I` whenever a script reads a data file I did not write.
python-flint 0.9.0 and mpmath 1.3.0 are present. I worked on a copy of the claim
folder and kept my own scripts in a separate directory, so the artifact under review
was never written to.

## The criterion, read for myself

`CRITERION_full.txt` requires: a value with D decimals, D >= 60 and strictly greater
than the live A073001 digit count and than any published value; (a) two independent
determinations agreeing on all D decimals, with "Richardson or Levin-type
extrapolation from two disjoint ranges of n" given as an example; (b) the first 50
decimals matching A073001, or a disagreement confined to its last few decimals and
explained; (c) the digits stable when the largest n used is increased by at least 20%;
and every `E_2n` used certified to the working precision by an equioscillation
(de la Vallee Poussin) bracket.

What the criterion does **not** ask for: a proof, a bound on model-truncation error,
or any margin below what the determinations license. The claim volunteers a
five-decimal margin; by the criterion's own terms it could have claimed 279. Every
unverifiable element of the margin's provenance can therefore only make the claim more
conservative than what I verified, never less.

## What I re-derived myself

### 1. All 400 certificate rows, from the definition, exhaustively

Before reading any author code I wrote my own checker from the quoted definition

    E_m(|x|) = min over p of degree <= m of max over x in [-1,1] of | p(x) - |x| |
    E_2n(|x|) = E_n(sqrt t) on [0,1],  t = x^2

so row n brackets `E_2n(|x|)`. Lower bound by de la Vallee Poussin: n+2 strictly
increasing points in [0,1] at which `g(s) = p(s^2) - s` strictly alternates give
`E >= min_i |g(s_i)|`; I check the count, the ordering, containment in [0,1], the
strict alternation of signs, **and** `min_i |g(s_i)| >= L` (both tests, per the
folder's warning, which I confirmed is needed -- see below). Upper bound: in `s`,
`g'` has at most n+1 nonzero terms (the constant `-1` plus n odd powers), so at most
n positive roots by Descartes; n disjoint ordered intervals with `a_j > 0`,
`b_j <= 1` and a certified strict sign change therefore exhaust the critical points;
each critical value is bounded by Taylor about the root with
`M2 = sum_k |c_k| (2k)^2((2k)^2-1)/3`, which I justified independently from
`T_k(2s^2-1) = T_{2k}(s)` and `max|T_m''| = m^2(m^2-1)/3` on [-1,1]; the maximum over
`|g(0)|`, `|g(1)|` and those bounds must be `<= U`.

Arithmetic: exact integers for the shifted-Chebyshev-to-monomial conversion
(`fmpz_poly`, so the basis change is error-free), Arb balls at 6000 bits for the
evaluations, and every final comparison taken on the **exact rational** endpoints of
the balls. The one zero-width row (n = 1) is done entirely in exact rationals, since
no ball method can certify an exactly tight bracket. No floating-point path anywhere.

**Result: 400 of 400 rows accepted, 0 failures.** Exhaustive, every n from 1 to 400 --
not the ten rows `VERIFICATION_METHOD.txt` asks a skeptic for. Because acceptance
means `min_i|g(s_i)| >= L` and `sup_{[0,1]}|g| <= U`, acceptance implies
`L <= E_2n(|x|) <= U` for every row, which is all the extrapolation needs.

Structural checks, all clean: `n` runs 1..400 with no gap and no duplicate; `n+1`
coefficients, `n+2` points and `n` root intervals on every row; every coefficient and
point is a plain exact decimal; `2n*[L_n,U_n]` is monotone increasing in n with no
violation and never exceeds the claimed beta; relative widths are about `1e-441`,
comfortably inside the `1e-60` bar; both lines of `object/certificates.sha256` verify.

The tightest comparison my checker actually had to decide was a relative slack of
`1e-702.7`, at n = 396. That is REPRODUCE.md's own figure ("about `1e-703` relative")
and justifies its warning that a checker needs roughly 700 or more significant
digits. My 6000-bit working precision left about 1100 decimal digits of headroom, so
nothing was close to undecided.

The four-reading table (`CLAIM.md` item 5 / REPRODUCE.md section 2) I recomputed from
the shipped n = 1 row: `+0.1250,-0.1250,+0.1250` / `+0.6250,+0.2500,+0.1250` /
`+0.1250,-0.0821,+0.1250` / `+0.6250,+0.1679,+0.1250`, and the stated pass/fail
pattern -- rows two and four fail alternation, row three fails only the magnitude test
-- is exactly right, including the correction of the earlier draft. Both tests really
are needed.

### 2. Injected-defect testing of my own checker

Rejected: a coefficient digit flipped at decimal position 20, 300, 400, 430, 440 or
446; a coefficient sign flip; an alternation-point digit flipped at position 10 or
200; two points swapped; a point dropped; L raised by `1e20` units of its exponent;
a root interval collapsed to one endpoint; a root interval widened to `1e-100` while
still holding its root; a root interval given a non-positive left end; a root interval
dropped; two root intervals swapped; the whole bracket (both ends together) shifted by
`1e-440`, `1e-470` or `1e-490`; `U` set equal to `L`; `L` set equal to `U`.

Accepted, and I checked each is a still-valid certificate rather than a missed defect:
moving an alternation point by `1e-400` changes `g` only at second order there, since
the point sits at a critical point; raising L or lowering U by less than the measured
slack still leaves a true two-sided bound. My checker certifies validity, not
byte-identity, which is the right semantics: anything it accepts does enclose `E_2n`.

### 3. The claimed decimals, re-derived with my own extrapolator

I implemented the model quoted in REPRODUCE.md section 3 from scratch -- Lagrange
interpolation in `x = 1/n^2` at `x = 0`, exact rational weights
`w_i = prod_{j != i} n_i^2/(n_i^2 - n_j^2)`, each `f(n_i)` entering as the exact
rational interval `[2 n_i L_i, 2 n_i U_i]`, and a conservative truncated-prefix
measure of pinned decimals. Every figure in the right-hand column is mine, computed
before I opened `code/extrapolate_disjoint_2026-12-03.py`:

| what | the folder says | I get |
|---|---|---|
| `10-214 \| 215-333` pins / licenses | 367/345, 281 | 367/345, **281** |
| `40-220 \| 221-333` | 365/348, 285 | 365/348, **285** |
| `80-230 \| 231-333` | 363/352, 279 | 363/352, **279** |
| the three together | agree on all 279 | hull pins **279** |
| `10-257 \| 258-400` (c) | 326 | **326** |
| `40-264 \| 265-400` (c) | 328 | **328** |
| `80-276 \| 277-400` (c) | 334 | **334** |
| `96-214 \| 215-333` (pre-registered) | 247 | **247** |
| `120-240 \| 241-333` | 261 | **261** |
| `96-232 \| 233-333` | 275 | **275** |
| `97-248 \| 249-400` reference | 298 | **298** |
| parity of `[96,333]` | 276 | **276** |
| the next determined decimals | `98567872` | **98567872** |

All 274 claimed decimals are reproduced by each of the three condition (a) pairs and
by each of the three condition (c) witnesses in my own arithmetic. The value printed
by the authors' program is byte-identical to `object/beta_decimals_274.txt`, which is
identical to the string inline in `CLAIM.md`. Decimal 274 is `6` and decimal 275 is
`9`, so the truncation-not-rounding note is right.

Condition (b): `record/b073001.txt` holds 50 index/digit pairs at indices 0..49; read
with offset `0,1` (a(0) is the first decimal, as the folder insists) the published
string is `28016949902386913303643649123067200004248213981236`, equal to the claim's
first 50 decimals. `data/b073001.txt` is byte-identical to `record/b073001.txt`.

Live comparators, fetched now: `oeis.org/b073001.txt` serves exactly the same 50 lines
as the shipped copy, header included; `oeis.org/A073001` shows a DATA field of 50
terms and offset `0,1`, with the 46-decimal string appearing only on the EXAMPLE line
-- which is what `STATUS_SOURCE.txt` says, including its own correction. MathWorld
shows 10 decimals, Wikipedia 10 and then 12, both citing only Varga-Carpenter. So
D = 274 is strictly greater than every published count I can find, and `D >= 60`.

Condition (c): raising every block's own largest n by at least 20% (214->257,
220->264, 230->276, 333->400; +20.0% or +20.1% each) reproduces all 274 decimals.
`333*1.2 = 399.6`, so 400 is indeed the smallest admissible cap. I also tested five
other readings -- raising only the overall largest n (`10-214 | 215-400`,
`40-220 | 221-400`, `80-230 | 231-400`), raising it by only 8% (`10-214 | 215-360`),
and raising both ends (`10-240 | 241-400`) -- and all reproduce the full 274 with no
contradiction anywhere inside the prefix.

Every `E_2n` used anywhere (n = 9..400) is covered by my exhaustive row check.

### 4. The documented commands and determinism

- the sha256 one-liner: runs, both lines `OK`;
- the AST one-liner proving the 12-03 program differs from the 12-02 one only in
  `CLAIM_D`: all four lines print `True`;
- `certify_ladder_v2.py 1-4 120 0 - --solver=remez4 --certs=out/recheck.jsonl`: 1.5 s,
  four rows, `verdict PASS` each, `rel width 0.000e+00` on row 1, `E_1` printed as a
  zero-width bracket to 70 decimals equal to 0.125, and `"backend": "int"` on rebuilt
  rows -- exactly as documented. The DPS=120 brackets overlap the shipped ones and also
  contain them, as the document says they happen to for rows 1-4;
- going further than the document asks: a cold rebuild of rows 1-4 at `DPS=450` with
  `--recheck=fmpz` reproduces the shipped brackets **bit-identically**, with the same
  `prec` values, so those rows are reproducible from scratch and not merely consistent;
- determinism: the three disjoint extrapolators, the parity extrapolator and the
  survey each produce byte-identical stdout across two runs.
  `certify_ladder_v2.py 30,60 120 0 - --solver=remez4` differs across two runs in
  exactly the three timing columns and in nothing else -- precisely the one exception
  REPRODUCE.md section 6 discloses;
- no hidden digits: the claim's extrapolator computes `digits = agreed[:CLAIM_D]`. The
  only hardcoded 50-digit beta in the tree is a diagnostic print inside
  `remez3`/`remez4`'s `__main__` and cannot reach a computed coefficient;
- all four other extrapolators, run on the shipped certificates, print values that
  agree with the claim on every decimal they produce (276, 276, 276 and 298 decimals);
  the 298 one is the "independent reference" the claim cites, and it does agree;
- the two "known wrong lines" REPRODUCE.md attributes to the parity program are both
  there and both really are wrong: decimal 277 is `5` in the n_max = 400
  determinations but `4` and `0` in that program's own two blocks (which part company
  at exactly decimal 277), and a leading `4` in the continuation does not imply
  rounding would alter decimal 276. The `0.000e+00` "worst relative width" underflow
  in `extrapolate_v2_certified.py` and its unshipped default certs path are both there
  as described. The folder's self-criticism checks out in every case I tested.

### 5. Adversarial work the folder does not do

Every determination the folder names as contradicting the claimed digits, I reproduced
at exactly the stated decimal: `100-228 | 239-333` at 266, `215-313 | 314-400` at 267,
`9-207 | 311-400` at 273, `151-267 | 310-400` at 275, parity `[114,333]` at 267,
`[122,333]` at 263, `[130,333]` at 258, parity `217-400` at 265, parity `261-400` at
221. The self-incriminating evidence is real and correctly located.

I then asked what the folder does not: **can any determination satisfy conditions (a)
and (c) together and still contradict the claimed digits?**

First, on the folder's own named contradicting determinations. Four of them already
reach n = 400, so a +20% step needs certified rows past n = 480 and condition (c)
cannot even be tested on them. The four that can be extended all revert:

| contradicting determination | its digit at the clash | claim's digit | +20% version |
|---|---|---|---|
| parity `[114,333]`, decimal 267 | 7 | 8 | licenses 332, digit 8, whole prefix matches |
| parity `[122,333]`, decimal 263 | 2 | 3 | licenses 328, digit 3, whole prefix matches |
| parity `[130,333]`, decimal 258 | 7 | 8 | licenses 324, digit 8, whole prefix matches |
| gapped `100-228 \| 239-333`, decimal 266 | 4 | 6 | licenses 319, digit 6, whole prefix matches |

Second, by my own search. I enumerated 16,950 adjacent pairs of disjoint ranges with
both block ends `<= 333` (so that a +20% step stays inside the certified set).
**Sixteen contradict the claimed 274 decimals** -- and every one of the sixteen
contradicts at exactly the last decimal it licenses, an overclaim of precisely 1.
For **none** of the sixteen does the +20% version still contradict: three of them then
reproduce all 274 claimed decimals, and the other thirteen no longer license as far as
the position where they had clashed. So in this whole class, condition (c) is exactly
the filter that removes the contradicting designs, and no pair satisfying (a) and (c)
contradicts the claim. That is evidence for the claim which the claim does not itself
present.

In a separate, coarser search over about 20,600 pairs (adjacent and gapped, over a
grid of starts, splits and caps up to 400) the worst overclaim I found was **3**, and
**no pair licensing more than 279 contradicted the claimed digits** -- corroborating
both `M = 4` as an upper bound and the folder's "none above 279 contradicts".

I could not re-run the 1,126,409-pair enumeration, so I checked its stated scope for
internal consistency instead: the number of consecutive blocks of at least 8 nodes
with `n <= 400` is `sum_{len=8..400}(401-len) = 393*394/2 = 77,421`, exactly the
folder's figure, and the total number of adjacent pairs of such blocks is 9,585,345,
making "1,126,409 licensing >= 240" 11.8% of them. Self-consistent.

Sensitivity of my checker, measured: shifting a whole bracket (both ends together, so
it stays a bracket of the same width) by as little as `1e-490` on row 100 or `1e-520`
on row 250 is rejected. I computed the amplification `sum_i |w_i|` myself -- `1e75.0`
for `10-214`, `1e78.6` for `80-230`, `1e89.5` for `231-333`, `1e95.6` for `80-276`,
`1e108.0` for `277-400` -- so moving the extrapolated value by `1e-274` needs a
row-level perturbation around `1e-382`, a hundred decimal orders coarser than what my
checker rejects. As a by-product this confirms REPRODUCE.md section 5's formula
"recoverable digits = certified digits per row - log10 sum_i |w_i|" to the digit: the
per-row width is about `1e-442`, and `442-108 = 334`, `442-95.6 = 346`,
`442-78.6 = 363`, `442-89.5 = 352`, matching the pinned counts 334, 346, 363 and 352
that both implementations report for those blocks.

## Defects found, worst first

1. **A false measured statement in `DESIGN_PROVENANCE.md` section 2.** It reads:
   "adjacent overclaims of 4 occur at high licensed counts too: `38-233 | 234-348`
   licenses 307 and is correct to 303, **as do** `50-232 | 233-345` and
   `114-257 | 258-365`." The first pair checks out exactly (307 / 303). The other two
   do not: I get `50-232 | 233-345` licensing **303** and correct to **299**, and
   `114-257 | 258-365` licensing **301** and correct to **297**. Read literally the
   sentence is false for two of its three examples. The point it is making -- an
   overclaim of 4 at a high licensed count -- does hold for all three, so `M = 4` and
   hence the margin of five are unaffected. A reporting error, not a wrong margin.
2. **The pre-registration that defends the number 274 is not in the folder.**
   `CLAIM.md` and `DESIGN_PROVENANCE.md` both rest the margin on a `1 + M` rule "fixed
   before this figure was computed and stated in `PREREG_extension_2026-12-01.md`".
   That file is not in the claim folder, so the one safeguard against the margin having
   been chosen after the fact cannot be checked from the folder -- while REPRODUCE.md
   opens with "Everything needed is in this folder." The claim does disclose the
   adjacent weakness (the three ranges were chosen after their digit counts were known)
   and holds the claim five decimals below the weakest pair it offers. Note the
   direction of this risk: if the margin had been fitted, the claim would be *less*
   conservative than advertised, but it would still be 274 against determinations that
   license 279, 281 and 285, and the criterion asks for no margin at all.
3. **The margin's empirical basis is not reproducible here, as the folder admits.**
   `M = 4` comes from an enumeration of 1,126,409 adjacent pairs run by a reviewer with
   an implementation that is not shipped; `DESIGN_PROVENANCE.md` lists it among the
   figures no shipped program reproduces. I could not re-run it and a sample cannot
   stand in for it. My own ~20,600-pair search is corroboration, not reproduction.
   This is the one place where the folder presents an exhaustive enumeration that I
   cannot verify -- it bears on how much was held back, not on the digits claimed.
4. **Documented commands that do not do what the documentation says.**
   (i) `DESIGN_PROVENANCE.md` section 6 item 2 says "Re-run the survey:
   `code/design_survey_2026-12-01d.py`." Run as written it exits with `IndexError`; it
   needs two positional arguments, which only its own docstring states. Given them it
   reproduces every LICENSES, CORRECT and OVERCLAIM value of the section 3 table in my
   independent arithmetic. (ii) REPRODUCE.md's program table says
   `extrapolate_v2_certified.py` "offers for (a) contiguous halves `96-214 | 215-333`";
   run on the shipped certificates it instead sweeps and offers `97-248 | 249-400` at
   298 decimals. Explained by its unshipped default certs file, which the same table
   discloses, and the program is marked superseded.
5. **Incompletely disclosed stale output in the survey program.**
   `DESIGN_PROVENANCE.md` section 3 gives "two honest notes" about
   `design_survey_2026-12-01d.py` -- the stale `<- THE CLAIM` label and the superseded
   parity condition (c) block -- and both are accurate. But that program's closing
   paragraph also still prints "0 in 509 pairs of disjoint ranges", which section 4
   item 4 of the same file withdraws, and that third stale line is not among the notes.
   A reviewer following section 6's instruction to re-run the survey therefore reads a
   withdrawn figure presented as current. Withdrawn elsewhere in the folder, so this is
   an incomplete pointer rather than an undisclosed falsehood.
6. **Hash coverage is narrower than `CLAIM.md` says.** `CLAIM.md` calls
   `object/certificates.sha256` "sha256 of every file in this folder". It covers two
   files, both in `object/`. Nothing hashes `record/b073001.txt` -- the comparator
   condition (b) is decided against -- nor any of `code/`, `CLAIM.md`, `REPRODUCE.md` or
   `DESIGN_PROVENANCE.md`. I checked `record/b073001.txt` against the live b-file
   instead; it matches byte for byte, header included.
7. **Cosmetic internal count inconsistencies.** `DESIGN_PROVENANCE.md` section 4 is
   titled "Seven arguments ... withdrawn, plus one milder" and then says twice "All
   five were used ... All five were refuted", while listing seven. REPRODUCE.md says
   "Four extrapolation programs ship here" and then tables five, and section 6 names
   five programs as "the four extrapolators".
8. **Enumerated partial win `p1` is not literally met, and the claim says so.** `p1`
   asks for a table "for all `n <= 200`"; there is no `n = 0` row. `CLAIM.md` discloses
   this and gives the exact value `E_0(|x|) = 1/2`, which is correct. Everything else
   `p1` asks for -- two-sided DVP bracket, relative width below `1e-60`, alternation
   points and coefficients, every row recheckable alone -- holds for n = 1..200, as my
   exhaustive check confirms.

## Verdict

Every property the criterion names, and the claimed value itself, I re-derived from
the saved files in my own independent code: the certificate brackets for **all 400
rows** from the quoted definition, exhaustively; the 274 decimals by exact-rational
extrapolation; condition (a) from three pairs of disjoint ranges licensing 279, 281 and
285; condition (b) against the live published data; condition (c) under six different
readings; and the digit-count comparison against the live OEIS b-file, the live
sequence entry, MathWorld and Wikipedia. Every documented figure I could compute
matched, roughly fifty of them, including every self-incriminating one. My injected
defects were all rejected, and the perturbations my checker accepted were ones that
leave the certificate mathematically valid. Nothing was non-deterministic except the
certifier's timing columns, exactly as disclosed. I went looking for the failure the
folder invites -- a determination satisfying (a) and (c) that contradicts the digits --
and in 16,950 pairs found sixteen contradictions, every one of them killed by condition
(c), which is the strongest thing I can say for the claim and is something the claim
does not say for itself.

The defects I did find are documentation-level. One statement is outright false
(item 1) and two documented instructions do not behave as written (item 4); several
counts and descriptions are loose (items 5-7); and two provenance items cannot be
checked from inside the folder (items 2-3). None of them changes a value I derived,
none lies on the path from the folder's instructions to the claimed result, and the two
unverifiable provenance items bear only on the size of a voluntary margin that the
criterion does not require.

I note explicitly where my judgement is doing work: a panellist applying "fail on any
false statement in the documentation" literally would land on `pass: false` on item 1
alone. I do not, because the test the procedure sets alongside it is that a checker
following the documentation must arrive at the claimed result -- and I followed it and
did, with every load-bearing number reproduced independently and exhaustively.

pass: true
