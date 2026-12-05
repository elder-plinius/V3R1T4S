# How to recheck this claim

Everything needed **to recheck the claimed value** is in this folder, and so are the two
pre-registration documents that bear on how the claim was set: `PREREG.md` and
`PREREG_extension_2026-12-01.md`, with the latter's outcome in `RESULT_extension_2026-12-02.md`.
An earlier draft opened with the bare sentence "Everything needed is in this folder" while citing
a pre-registration that was not in it; a reviewer noticed. A number of figures and figure
groups quoted in `DESIGN_PROVENANCE.md` come from implementations not shipped here and are
**not** reproducible from anything in this folder - that file lists them in its opening section,
in two separate places (the bulleted list of reviewers' unreproduced measurements, and the table
of figures no shipped program prints), and says so again wherever they are used. An earlier
draft of this sentence said "three" and a later one "about ten"; **no count is given here any
more**, because both went stale as the list grew. The two places named above hold *different*
figures, and a later draft of this sentence pointed at the table for figures that are in the
bulleted list. The **bulleted list** covers 239/300, 227/300, 0/509, 37/509,
3,243, the 1,126,409-pair enumeration and its sub-figures, the 16,950-pair grid, the
5,410,240 / 4,548 / 1,588 / 354 sweeps, the 283 / 624 split and a Spearman figure. The
**canonical table** carries everything else in this folder that no shipped program prints,
among it the 14,489-pair enumeration reported in `CLAIM.md`, which is ours and is also not reproducible
here, because it needs certificate rows above `n = 400`; the three overclaim maxima **`M = 5`,
`M = 7` and `M = 9`** in that file's margin table, together with the witnesses
`59-92 | 93-121`, `32-112 | 199-242` and `82-157 | 196-251`, none of which any shipped program
names, and the maximality of which no shipped program could establish because the shipped
program enumerates no population; the two pairs `56-215 | 216-318` and `100-234 | 235-334` that
withdrew the "at its last decimal" clause; and the adjacent counterexample
`213-315 | 316-405`, which needs row 405. The `M = 4` the margin actually uses is the one
overclaim figure in that table a shipped program does print, for the pair that attains it.

Paths below are relative to this folder. `python3` means a Python 3.11 or newer; the certifier
additionally needs `python-flint` (for `arb` and `fmpz_poly`). The extrapolation needs only the
standard library (`fractions`, `json`).

### Reading `PREREG.md` against this folder: three things a reviewer will trip on

`PREREG.md` is shipped verbatim, written before any result, and it was written for the run rather
than for this folder. So:

**1. It cites five things that are not in this folder**, and one shipped program cites four more.
`code/dvp_check.py`, `BRIEF.md`,
`data/criterion_verbatim.txt`, `LOG.md` and "the 83a pull request" all live in the run directory,
and none is shipped here - except that `LOG.md` is not in the run directory either; it is
**three** levels above this folder, at the workspace root, and an earlier draft of this sentence
said two. **One of the five has a shipped equivalent and
four do not**, which an earlier draft of this paragraph miscounted as two and three:
`data/criterion_verbatim.txt` corresponds to `CRITERION_full.txt` in this folder. The same draft
offered `data/b073001.txt` as the second equivalent, but that file is not one of the five and
is itself shipped here, as `data/b073001.txt` and again as `record/b073001.txt`, byte-identical;
it is cited for the comparator sha256 `3743af34dd4e5dec`. `code/dvp_check.py` is the early
hand-check, superseded by `code/certify_ladder_v2.py` and `code/certify_extrema_v2.py`, which
are shipped; `BRIEF.md` and `LOG.md` are run notes; the pull request is an unrelated filing held
for the reason that file's last paragraph gives. **Nothing in the claim depends on the five**,
but a reviewer should not have to discover that by failing to find them.

The same is true of a **documented check that cannot be run**, and a reviewer found it rather
than this document disclosing it. `code/remez4.py` advertises `--audit` in its own usage line and
says of it "`--audit` proves it", the claim being that every number it computes is bit for bit
what `remez4_flint.py` computes. **`remez4.py --audit` fails here** with
`ModuleNotFoundError: No module named 'remez4_flint'`: none of the four candidate modules it
names - `remez4_flint.py`, `remez4_batch.py`, `remez4_clenshaw.py`, `remez4_caching.py` - is in
this folder. So the bit-for-bit equality claim in that file's docstring, and the speed comparison
beside it, are **not checkable from what is shipped**, and should be read as unverified. What a
reviewer can check instead is the certificates themselves, from the definition, which is what
section 2 is for and what the claim actually rests on: the rows are either valid brackets or they
are not, however they were found.

**2. The stopping rule about decimals 40-50 is satisfied by condition (b), and here is why that
is not circular.** `PREREG.md` commits: "If the extrapolation cannot recover decimals 40-50 from
`n`-ranges that exclude the information needed to fit them, no decimal beyond 50 will be claimed,
whatever the apparent agreement. Reproducing known digits is the precondition for claiming new
ones." The extrapolation reads `record/b073001.txt` **only after** computing its digits - see
the order of operations in `code/extrapolate_disjoint_2026-12-03b.py`, where the published file
is opened in the condition (b) block, after the claim string is already fixed - so decimals 40
to 50 are produced blind and then compared. They match, in every determination offered, and the
program prints `first 50: match`. The precondition is therefore met rather than assumed.

**3. It pre-registers a design *class*, not the ranges this claim uses.** That is the single
most important thing to get right when reading it, and earlier drafts of this folder got it
wrong. See `DESIGN_PROVENANCE.md` section 1.

## 0. The definition the claim is about, quoted

`E_m(|x|)` is the error of the best uniform approximation of `|x|` on `[-1,1]` by real
polynomials of degree at most `m`:

    E_m(|x|) = min over p of degree <= m  of  max over x in [-1,1] of | p(x) - |x| |

Bernstein's constant is `beta = lim_{n->inf} 2n E_2n(|x|)`.

Because `|x|` is even, the minimiser is even, so with `t = x^2`:

    E_2n(|x|) = E_n(sqrt t)  on [0,1]

and a degree-`n` approximation in `t` does the work of a degree-`2n` one in `x`. All
certificate rows are indexed by this `n`, so row `n` brackets `E_2n(|x|)`.

For the even function `|x|`, `E_{2n+1}(|x|) = E_2n(|x|)`. An off-by-one in this indexing
changes `beta` by a factor of two rather than slightly, so it is worth testing against the
exact anchors `E_0 = E_1 = 1/2` and `E_2(|x|) = E_1(sqrt t) = 1/8`.

## 1. Check the files are the ones described

    python3 -c "import hashlib,sys
    for line in open('object/certificates.sha256'):
        d,p = line.split()
        h=hashlib.sha256(open(p,'rb').read()).hexdigest()
        print(('OK  ' if h==d else 'BAD ')+p)"

## 2. Recheck a certificate row from the definition, without our code

Each record in `object/certs_exact_1-400_dps450.jsonl` is one JSON object. **Read the field
conventions below before writing a checker: three of the numeric fields are not in the form a
reader would naturally guess, and guessing wrong makes every row appear to fail.**

- `n` - the row index. The row is about `E_2n(|x|) = E_n(sqrt t)`.
- `coefficients` - `n+1` exact decimal strings: the coefficients `c_k`, `k = 0..n`, in the
  **shifted Chebyshev basis**, NOT ascending powers:

      p(t) = sum_{k=0}^{n} c_k T_k(2t - 1)

  with `T_k` the Chebyshev polynomial of the first kind. Build `T_k(2t-1)` by the usual
  recurrence `T_0 = 1`, `T_1 = x`, `T_{k+1} = 2 x T_k - T_{k-1}` evaluated at `x = 2t-1`.
- `points` - `n+2` exact decimal strings: the alternation points **in the variable
  `s = sqrt(t)`**, NOT in `t`. The point `s_i` corresponds to `t_i = s_i^2`.
- `L_man_exp`, `U_man_exp` - the exact lower and upper bound, each `[mantissa, exp2]`
  meaning `int(mantissa) * 2**int(exp2)`. **Use these, not the `_rounded` fields**, which
  are rounded to 80 decimals for reading only.
- `root_intervals` - `n` intervals, each enclosing a root of **`g'`**, that is a **critical
  point of the error**, NOT a zero of the error. Each entry is
  `[[a_mantissa, a_exp2], [b_mantissa, b_exp2]]`, giving `[a_j, b_j]`.
- `exact_recheck` - a record of the integer-arithmetic re-check; `backend` is `fmpz`.
- `relative_width` and `exact_recheck.relative_width` - **both read `0.0` in all 400 rows, and
  in 399 of them that is a double-precision underflow, not an exact bracket.** The true relative
  widths are near `1e-441`, which no IEEE double can represent, so the certifier's summary field
  reads zero twice over. Row `n = 1` is the one exception and is genuinely exact: it is
  `E_2(|x|) = 1/8`, bracketed with zero width. Recomputed from `L_man_exp` and `U_man_exp` in
  exact rationals, the **widest** relative width in the file is `4.1738e-441`, at `n = 149`,
  against the `1e-60` threshold of the enumerated partial win `p1`; every other row is
  narrower. (The **full** criterion names no width: it asks only that each `E_2n` be "certified
  to the working precision by an equioscillation (de la Vallee Poussin) bracket". An earlier
  draft of this sentence called `1e-60` a criterion requirement, and a reviewer checked
  `CRITERION_full.txt` and found no width requirement in it.) **A checker must not
  read those two fields as a width, and must not read `0.0` as "exact".** The same underflow
  appears in a closing output line of `code/extrapolate_v2_certified.py`, which is kept as it
  ran; this document's table of programs says so there too. One line of standard-library Python
  recomputes the real figure:

      python3 -c "
      import decimal, json
      from fractions import Fraction as F
      decimal.getcontext().prec = 10
      def val(p):
          m, e = int(p[0]), int(p[1])
          return F(m) * (F(1, 1 << -e) if e < 0 else F(1 << e))
      worst = (0, F(0))
      for line in open('object/certs_exact_1-400_dps450.jsonl', encoding='utf-8'):
          if not line.strip(): continue
          r = json.loads(line)
          L, U = val(r['L_man_exp']), val(r['U_man_exp'])
          w = (U - L) / L
          if w > worst[1]: worst = (int(r['n']), w)
      n, w = worst
      print('widest relative width: n =', n,
            decimal.Decimal(w.numerator) / decimal.Decimal(w.denominator))"

  Expected: `widest relative width: n = 149 4.173764579E-441`. Note that `decimal` is used only
  to print the result; the comparison itself is exact-rational, and a `float` anywhere in this
  loop returns zeros.

All `coefficients` and `points` strings are plain exact decimals - no fractions, no
scientific notation - and must be parsed exactly; Python's `fractions.Fraction` accepts them
directly. Do not route them through `float`: the brackets are about `1e-440` wide and any
double path underflows.

Work in `s` throughout. The error function is

    g(s) = p(s^2) - s      for s in [0,1]

which is exactly `p(x^2) - |x|` at `x = s`: the error of the even polynomial `p(x^2)`, of
degree `2n`, approximating `|x|` on `[-1,1]`.

**The certifier uses the opposite sign.** `code/certify_extrema_v2.py` works with
`g(s) = s - p(s^2)`, the negation of the convention above. Neither `abs(g)`, the alternation
pattern, nor either bound is affected, but a checker that compares signed values row by row
against that code will find every sign flipped, and should not read that as a defect. This
document's convention is the one used everywhere outside that file.

The bracket is a de la Vallee Poussin (equioscillation) bracket. The two halves are
different arguments:

**Lower bound `L`.** De la Vallee Poussin: if `p` is any polynomial of degree `<= n` and
there are `n+2` points `s_0 < s_1 < ... < s_{n+1}` in `[0,1]` at which `g` **alternates in
sign**, then

    E_n(sqrt t) >= min over i of | g(s_i) |

So: take `points`, confirm there are `n+2` of them, confirm they are strictly increasing and
inside `[0,1]`, evaluate `g` at each exactly or in interval arithmetic, confirm the signs
strictly alternate, and confirm `min_i |g(s_i)| >= L`. This needs no optimality claim about `p`
whatsoever - it is a lower bound for *every* degree-`n` polynomial, which is what makes it a
certificate.

**How much precision that actually needs.** An earlier version of this document said "a
precision that separates it from zero", which badly understates it. The quantity that must be
resolved is not `g(s_i)` against zero but `min_i |g(s_i)|` against `L`, and on the tightest
rows that difference is about `1e-703` relative. A checker therefore needs roughly **700 or
more significant digits**, or interval arithmetic that escalates until the comparison is
decided - reviewers used 5000-bit balls with exact-rational fallback, and 1695 to 2501 bits of
fixed point. Double precision is nowhere near, and neither is 100 digits.

**Upper bound `U`.** `E_n(sqrt t) <= max over [0,1] of |g(s)|`, because `p` is *a*
competitor. Bounding that maximum is what `root_intervals` is for, and the argument is a
root count, not a subdivision:

- In monomial form `g(s) = sum_k a_k s^(2k) - s`, so
  `g'(s) = -1 + sum_{k=1..n} 2k a_k s^(2k-1)`, which has at most `n` positive roots by
  Descartes' rule of signs.
- Each supplied `[a_j, b_j]` is shown to contain a root of `g'`: either `a_j = b_j` with
  `g'` exactly zero there, or `g'(a_j)` and `g'(b_j)` have certainly opposite strict signs,
  so a root lies between them by the intermediate value theorem.
- **Confirm `a_j > 0` and `b_j <= 1` for every interval.** Descartes' rule bounds the number of
  **positive** roots, so an interval straddling or below zero contributes nothing to the count,
  and a checker that omits this test could accept a root list that does not exhaust `g'` - which
  would let an invalid `U` pass. Every shipped row satisfies it, and the certifier enforces it;
  it is listed here because the earlier version of this list did not state it.
- The `n` intervals are disjoint and ordered, so they hold `n` distinct positive roots.
  Against the Descartes bound of at most `n`, these are therefore **all** of them, so `g`
  has no other critical point in `(0,1)`.
- Hence `sup_[0,1] |g|` is attained at `s = 0`, at `s = 1`, or at one of those `n` critical
  points. Each critical value is bounded by Taylor expansion about `z_j`: because
  `g'(z_j) = 0`, for any `x` in `[a_j, b_j]`,
  `g(x) = g(z_j) + g''(xi) (x - z_j)^2 / 2`, hence
  `|g(z_j)| <= |g(x)| + M2 (b_j - a_j)^2 / 2` for any `M2` bounding `|g''|` there. A global
  bound suffices, and is the one the certifier uses:
  `|g''(s)| <= M2 = sum_k |c_k| (2k)^2 ((2k)^2 - 1) / 3` on `[-1,1]`.
- Take the maximum of `|g(0)|`, `|g(1)|` and those `n` critical-value bounds, and confirm it
  is `<= U`. A loose `M2` makes `U` loose, never wrong.

An independent check needing none of the above: `L <= U`, and the bracket must contain the
value any other correct method gives for the same `n`.

**Anchor row for testing a fresh checker.** Row `n = 1` is exact. It stores
`coefficients = ["0.625", "0.5"]` and `points = ["0.0", "0.5", "1.0"]` - quoted exactly as the
file stores them, trailing zeros included, since a checker comparing strings will notice. Under the conventions
above, `p(t) = 0.625 T_0(2t-1) + 0.5 T_1(2t-1) = 0.625 + 0.5(2t-1) = 1/8 + t`; the points
are `s = 0, 1/2, 1`, so `t = 0, 1/4, 1`; and

    g(0) = +1/8,   g(1/2) = -1/8,   g(1) = +1/8

which alternates with `min |g| = 1/8`. The record has `L = U = 1/8` exactly. This is the
known exact value `E_2(|x|) = 1/8`.

There are two independent conventions to get wrong - the basis of `coefficients`, and the
variable `points` are in - so there are four readings. With `g(s) = p(s^2) - s` used throughout
and a point believed to be `t` converted as `s = sqrt t`, they give:

| basis | `points` read as | `g` at the three points | alternates | `min abs(g) >= L = 1/8` |
|---|---|---|---|---|
| Chebyshev | `s` — **correct** | `+0.1250, -0.1250, +0.1250` | yes | yes |
| ascending powers | `s` | `+0.6250, +0.2500, +0.1250` | **no** | yes |
| Chebyshev | `t` | `+0.1250, -0.0821, +0.1250` | yes | **no** |
| ascending powers | `t` | `+0.6250, +0.1679, +0.1250` | **no** | yes |

Every value was computed from the shipped row, not asserted.

**Each wrong reading fails at least one of the two tests - but not a different one each time.**
Rows two and four **both** fail alternation; row three fails only the magnitude comparison. So a
checker that tests only alternation passes row three, and one that tests only the magnitudes
passes rows two and four. Neither test alone is sufficient: run both, the alternation of signs
**and** `min abs(g) >= L`. (An earlier draft said "exactly one of the two tests, and a different
one", which the table above contradicts.)

An earlier version of this document gave row three as `0.1250, 0.1250, 0.1250` and described it
as "right magnitude, no alternation". Those are the values of `p(t) - t`, which is not any of
the four readings, and the description was backwards: row three alternates and fails on
magnitude. The table above is the corrected one.

**For an exhaustive claim a sample is a spot check.** The claim above is that *every* row
used carries a valid bracket. There are 400 rows; checking ten does not establish it.

Our own re-checker is `code/certify_ladder_v2.py`. It drives `code/certify_extrema_v2.py`
and `code/remez4.py`, and the solver chain below them is `code/remez3.py` ->
`code/remez2.py` -> `code/remez.py`; all six ship here, and the chain needs only `mpmath`
and `python-flint`. Read it only after writing your own, and treat agreement with it as
weaker evidence than agreement with the definition.

It runs cold, re-solving each row from scratch rather than reading the certificates:

    mkdir -p out
    python3 code/certify_ladder_v2.py 1-4 120 0 - --solver=remez4 --certs=out/recheck.jsonl

The arguments are the row set (`NS`, e.g. `1-4` or `2,17,150`), the mpmath working digits
(`DPS`), an Arb precision override (`PREC`, `0` for the default), and a row cache (`-` for
none, so it solves cold). At `DPS=120` rows 1 to 4 take well under a minute. Expect a four-row
table with `verdict PASS` on each and `rel width 0.000e+00` on row 1, then a brackets block in
which `E_1` is printed as a **zero-width** bracket to 70 decimals:

    E_1   in [0.1250000000000000000000000000000000000000000000000000000000000000000000,
            0.1250000000000000000000000000000000000000000000000000000000000000000000]

That is `E_2(|x|) = 1/8`. Note that row 1's `rel width 0.000e+00` is a **genuinely exact**
bracket, unlike the identical string in the superseded extrapolator's closing line, which is a
double-precision underflow of a value near `1e-440`.

Rows rebuilt by this command record `"backend": "int"` in their `exact_recheck` where the
shipped rows record `"fmpz"`. That is the default `--recheck=auto` rule, not a difference in
what was installed: `code/certify_ladder_v2.py` sets `AUTO_INT_MAX_N = 50` and chooses
`"int" if n <= 50 else "fmpz"`, so the documented four-row rebuild (`1-4`) is always `int` while
every shipped row above 50 is `fmpz`. Pure-Python integers and GMP integers are both exact, so
the bracket values agree; pass `--recheck=fmpz` explicitly to force the same label as the
shipped rows. (An earlier draft said this reflected "which backend was available at the time",
which is wrong.)

Brackets from a lower `DPS` are wider than the shipped ones and must **overlap** them; that
overlap is a useful independent check, and reproducing the shipped `1e-440` widths needs
`DPS=450`. (An earlier draft said the wider brackets must *contain* the shipped ones. Overlap is
all that correctness requires, since both are valid enclosures of the same quantity;
containment does in fact hold for rows 1-4, but a checker should not test for it.)

**`--solver=remez4` is not the default and the flag matters.** The default is `remez3`; the
shipped rows record `"solver": "remez4"`. Omit the flag and the rebuilt rows will not match
the shipped ones.

**Seven extrapolation programs ship here, and only one is the claim.** All seven read the same
certificates and none disagrees with the others on any decimal; they differ in which pair of
determinations they offer for condition (a), and the first five differ only in their margin and
their prose. (An earlier draft of this sentence said "four" and then tabled five; a reviewer
counted them. Three further programs - `code/measure_overclaims_2026-12-03.py` and its
successors `-12-03b.py` and `-12-03c.py` - use the same arithmetic but claim no decimals: they
measure what other designs license and get right, and are described in `DESIGN_PROVENANCE.md`
sections 2 and 6.)

| program | offers for (a) | status |
|---|---|---|
| `code/extrapolate_disjoint_2026-12-03c.py` | three **adjacent** pairs of disjoint `n`-ranges | **the claim.** Section 3. Its code is identical to the 12-03 file: remove the module docstring from each and they parse to the same AST, and running them prints the same output byte for byte. It exists because the 12-03b docstring was wrong twice and both errors flattered the claim: it said **two** adjacent pairs license exactly 274 and contradict, where there are at least **eleven**, and it said condition (c) is untestable on designs that "already reach `n = 400`", where the boundary is a largest `n` above **333**. Declared as a post-results change under the standing rule that such a change becomes a new timestamped file rather than an edit; **verify that nothing but prose moved** with the AST check below |
| `code/extrapolate_disjoint_2026-12-03b.py` | the same three pairs | superseded by the two corrections above, and kept unedited. It was itself a prose-only correction, of three figures in the 12-03 docstring that were measured against the superseded 276-decimal string: the counts are 907 and 0, not 935 and 16, and the threshold is "no **adjacent** pair licensing 275 or more", not "no pair licensing more than 279". The first two of those three corrections stand. **The third is now itself corrected to 276**: 275 is true only of designs confined to the 400 rows shipped here, and the adjacent pair `213-315 \| 316-405` licenses 275 and is wrong at decimal 274. The 275 wording survives in this program's docstring at lines 49 and 72, and in the `12-03c` file at lines 52 and 87, and is corrected in `CLAIM.md` rather than in the code, under the same shipped-unedited rule that produced these three files |
| `code/extrapolate_disjoint_2026-12-03.py` | the same three pairs | superseded by that docstring correction, and kept unedited. Differs from the 12-02 file in exactly one line of code, `CLAIM_D = 274` in place of `CLAIM_D = 276`, because the margin was corrected from 3 to 5 after a reviewer refuted its justification. **Three figures in its docstring are false against the 274-decimal claim** and are listed in the row above; they are not false in the claim's favour - each overstates the number of counterexamples - but they are false |
| `code/extrapolate_disjoint_2026-12-02.py` | the same three pairs | superseded by the margin correction. Its code is identical to the 12-01 file: remove the module docstring from each and they parse to the same AST |
| `code/extrapolate_disjoint_2026-12-01.py` | the same three pairs | the version that actually produced the digits. **Three statements in its docstring are false** - that disjoint blocks "do not share a truncation error"; that the best pair confined to `n >= 96` licenses 269, with no cap stated; and that "essentially every parity split" overclaims. The first two are corrected in the 12-02 docstring; the third survived into the 12-02 docstring and is corrected only in the 12-03 one. All three are withdrawn in `CLAIM.md` and `DESIGN_PROVENANCE.md` section 4 |
| `code/extrapolate_parity_2026-12-01.py` | the parity split of `[96,333]` | superseded; where the figure 276 came from. **Two wrong lines in it**, both about decimal 277: its docstring says "decimal 277 of the claim is 5", which is true of the `n_max = 400` determinations but not of this program's own blocks, which give `4` and `0` there and part company at exactly that decimal; and its closing note cites the `409...` continuation as showing that rounding would alter decimal 276, which does not follow from a leading `4`. The claim's string is a truncation, and `CLAIM.md` states the basis correctly |
| `code/extrapolate_v2_certified.py` | **on the shipped certificates: `97-248 \| 249-400`, at 298 decimals** | superseded; produced the earlier 247-decimal result, but **not from the certificates shipped here**. It does not use a fixed pair at all: it sweeps block sizes and offers whichever pair of equal-length disjoint blocks agrees furthest, so what it offers depends on the certificate set it is given. Run it on this folder's certificates and it reports `best agreement at m = 151`, blocks `97..248` and `249..400`, agreeing on 298 decimals - which is the independent reference this claim cites elsewhere, and it does agree with the claim. The 247 figure came from its unshipped default certificates file, `logs/certs_0-200_dps120.jsonl`, which stops at `n = 200`; that default path is named in its docstring and is not in this folder. **An earlier draft of this table row said it "offers for (a) contiguous halves `96-214 \| 215-333`", which is the first design this run built, not what this program does; a reviewer ran it and found the mismatch. (That earlier draft also called those halves "pre-registered"; `PREREG.md` pre-registers the class and names no ranges.)** Two further known-wrong outputs, both left uncorrected because the program is kept as it ran: that unshipped default path, and a closing `worst relative width ... 0.000e+00` which is a double-precision underflow of a value near `1e-440`, not an exact bracket |

All the superseded programs are kept byte-identical to the versions that ran, so their known
wrong output lines are documented rather than corrected. The one exception is the claim's own
program, where a false docstring would have been shipped as the primary artifact: there every
earlier file is kept unchanged **and** a later dated file carries the corrected text, with the
AST identity as the evidence that nothing but prose moved. That has now happened three times -
12-01 to 12-02, 12-03 to 12-03b, and 12-03b to 12-03c - which is why the series has five files
and only the last is the claim. **Each of the three was prompted by a reviewer finding a false
statement, not by us re-reading our own text**, which is worth knowing when judging how much
weight to put on the prose that is left.

## 3. Reproduce the claimed decimals

    python3 code/extrapolate_disjoint_2026-12-03c.py \
        object/certs_exact_1-400_dps450.jsonl record/b073001.txt

Run it from this folder. It needs only the standard library, takes both paths as arguments, and
reads only the `n`, `L_man_exp` and `U_man_exp` fields. It prints the three condition (a) pairs,
the three strict condition (c) witnesses, condition (b), the parity route for comparison (which
this folder's programs also call the split-half route - see the terminology warning below), and
the claimed digit string; add a third argument to write the digits to a file. Nothing is
written unless you ask for it, and there is no hidden default path.

It computes the enclosure of `beta` implied by the model

    f(n) = 2n E_2n(|x|) = beta + sum_{k=1..m} c_k n^(-2k)

In the variable `x = 1/n^2` this model is a polynomial, so `beta = P(0)` and the
extrapolation is Lagrange interpolation evaluated at `x = 0`. The weights

    w_i = prod_{j != i} (-x_j) / (x_i - x_j)

are **exact rationals**. There is no linear solve and no floating-point step in the
extrapolation: each `f(n_i)` enters as the exact rational interval
`[2 n_i L_i, 2 n_i U_i]`, and the output is an interval.

Expected output: the three condition (a) pairs agreeing on 281, 285 and 279 decimals and on all
279 of the weakest with each other; `THE CLAIM: 274 decimals` with `the weakest of the three
pairs licenses 279, so the claim is 5 below it`; `condition (c), strict reading: HOLDS` with
`all 274 claimed decimals reproduced` on each of the three witnesses; `first 50: match`; and a
274-decimal value identical to `object/beta_decimals_274.txt`. It closes by printing the next
determined decimals, `98567872`, so that a reader can see why a checker that rounds to 274
places gets a last digit of `7` where this claim truncates to `6`.

It also prints, under the heading `THE PARITY ROUTE, reported for completeness and NOT used for
condition (a)`, the parity split of `[96,333]`: two blocks of 119 nodes each, pinning 384
decimals apiece and agreeing on **276**, all of which match the claim. That route is not offered
for condition (a); `CLAIM.md` and `DESIGN_PROVENANCE.md` give the measured reason.

**A terminology warning, because two different designs have similar names here and an earlier
draft of this paragraph called this output "the split-half route" without saying which.** In
this folder's vocabulary - and in `code/extrapolate_parity_2026-12-01.py`, whose own docstring
and output lines use the term - *split-half* means **splitting the node set `[96,333]` into its
two parity classes**, odd `n` against even `n`. It licenses 276. It is **not**
`96-214 | 215-333`, which this folder calls *contiguous halves* and which licenses 247. The
claim rests on neither: it rests on three pairs of disjoint ranges. Where you see "split-half"
in the shipped programs, read "parity". (An earlier draft of this paragraph called the contiguous
halves "the pre-registered design". `PREREG.md` names no pair of ranges; it pre-registers the
*class*. See `DESIGN_PROVENANCE.md` section 1.)

### Verifying the claims this folder makes about its own programs

The claim rests on a program whose docstring was corrected twice after its results were seen, so
do not take the "only prose moved" and "one line of code" statements on trust. This check needs
only the standard library and covers both the claim program's lineage and the measurement
program's:

    python3 -c "
    import ast, pathlib
    def strip(text):
        t = ast.parse(text)
        if (t.body and isinstance(t.body[0], ast.Expr)
                and isinstance(t.body[0].value, ast.Constant)
                and isinstance(t.body[0].value.value, str)):
            t.body = t.body[1:]
        return ast.dump(t)
    def read(p):
        return pathlib.Path('code/' + p).read_text(encoding='utf-8')
    s01 = read('extrapolate_disjoint_2026-12-01.py')
    s02 = read('extrapolate_disjoint_2026-12-02.py')
    s03 = read('extrapolate_disjoint_2026-12-03.py')
    s03b = read('extrapolate_disjoint_2026-12-03b.py')
    s03c = read('extrapolate_disjoint_2026-12-03c.py')
    m03 = read('measure_overclaims_2026-12-03.py')
    m03b = read('measure_overclaims_2026-12-03b.py')
    m03c = read('measure_overclaims_2026-12-03c.py')
    ADDED = ['36-209 | 210-312', '44-211 | 212-314', '48-212 | 213-315',
             '65-217 | 218-319', '67-218 | 219-320', '80-223 | 224-324',
             '118-244 | 245-342', '129-251 | 252-348', '142-260 | 261-356',
             '152-267 | 268-362', '164-276 | 277-370']
    def without(src, labels):
        keep = [l for l in src.split(chr(10))
                if not any(('\"' + x + '\"') in l for x in labels)]
        return strip(chr(10).join(keep))
    print('12-01 vs 12-02, docstrings removed, identical  :', strip(s01) == strip(s02))
    print('12-03 holds exactly one CLAIM_D = 274         :', s03.count('CLAIM_D = 274') == 1)
    print('reverting it reproduces the 12-02 AST         :',
          strip(s03.replace('CLAIM_D = 274', 'CLAIM_D = 276')) == strip(s02))
    print('and the 12-03 AST does differ from 12-02      :', strip(s03) != strip(s02))
    print('12-03b vs 12-03, docstrings removed, identical:', strip(s03b) == strip(s03))
    print('12-03c vs 12-03, docstrings removed, identical:', strip(s03c) == strip(s03))
    print('measure 12-03b minus its 2 added rows  = 12-03:',
          without(m03b, ADDED[:2]) == strip(m03))
    print('measure 12-03c minus its 11 added rows = 12-03:',
          without(m03c, ADDED) == strip(m03))
    print('and measure 12-03c does differ from 12-03     :', strip(m03c) != strip(m03))
    "

All nine lines must print `True`. The first establishes that the prose corrections between the
12-01 and 12-02 files changed no code; the next three that the margin constant is the only code
difference the 12-03 file introduces; the fifth and sixth that **neither** 12-03b nor 12-03c -
and 12-03c is the claim - changed any code at all, only prose; and the last three that the only
code change in the measurement program is the eleven entries added for the eleven adjacent pairs
that license exactly 274 and contradict, two of which 12-03b had already added.

Running the 12-03, 12-03b and 12-03c programs on the same inputs also prints the same output
byte for byte, apart from the output filename if a third argument is given. That is a weaker
check than the AST comparison and is worth doing anyway, because it tests the files as they will
actually be run.

## 4. The conditions, and which run establishes each

- **(a) two independent determinations agree on all D decimals.** The determinations are
  **pairs of disjoint ranges of `n`** - the criterion's own first example - and three such
  pairs are offered: `10-214 | 215-333` (281 decimals), `40-220 | 221-333` (285) and
  `80-230 | 231-333` (279). No row appears in both blocks of any pair, each block is
  extrapolated separately, and the three agree with each other on all 279 decimals of the
  weakest. **The claim is 274, five below the weakest**, so every determination offered for
  (a) reaches past it. The margin of five is `1 + M` where `M = 4` is the largest overclaim
  measured in the enumeration described below - over the adjacent pairs licensing `>= 240` that
  the enumeration covers. The margin rule's wording states no such window, and reading it
  literally gives 273; `CLAIM.md`'s paragraph on the margin sets out that gap, the wider class
  figure of 7, and why the claim stands at 274.

  Four disclosures. **The three ranges were chosen after the digit counts were known**, which is
  this claim's largest weakness. `PREREG.md` pre-registered the design **class** - "two
  determinations from disjoint `n` ranges ... a low block and a high block, each of at least 20
  values" - and no particular ranges; earlier drafts of this document called
  `96-214 | 215-333` "the pre-registered design", and **that is withdrawn**. Not every pair of
  disjoint ranges reaches the claim: of the five in the survey, two fall short - the contiguous
  halves `96-214 | 215-333` at 247 decimals and `120-240 | 241-333` at 261 - and both agree with
  this claim on every decimal they determine, so they are weaker evidence and not contrary
  evidence.

  **The two determinations are not independent in any strong sense, and the criterion does not
  ask them to be.** They come from one solver pipeline, one certifier and one asymptotic model,
  and differ **only in which certified rows each uses**. The criterion names extrapolation from
  two disjoint ranges of `n` as an example of two independent determinations, which is why the
  claim is made this way; it is not independence of method, and the criterion's other example -
  two different Remez implementations - is not satisfied here.

  **The claim does not need rows below `n = 96`.** An earlier draft said it did. Over every split
  with `96 <= a, b <= 333` the best adjacent pair is `96-232 | 233-333`, which licenses **275**
  and agrees with all 274 claimed decimals, so the claim is reachable from `n >= 96` alone. The
  three pairs offered here reach lower because they license more. At cap 400 the pair
  `97-248 | 249-400` lies wholly in `n >= 96` and licenses 298.

  **Neither disjointness nor adjacency is a guarantee.** A **gapped** disjoint pair,
  `100-228 | 239-333`, licenses 266, is correct to 265 and contradicts this claim at decimal 266.
  All three pairs offered here are adjacent partitions of a contiguous range, which is a better
  property than being merely disjoint-with-a-gap - but an earlier draft called adjacency "the
  class that held up in testing", and **that is withdrawn**: an exhaustive enumeration of
  1,126,409 adjacent pairs licensing `>= 240` found 2,454 that overclaim and **907 that
  contradict** the claimed digits, **eleven** of them licensing exactly 274 and so contradicting
  at or one short of the last decimal claimed. An earlier draft of this line said "two", which is
  the stale figure `code/measure_overclaims_2026-12-03c.py` was written to correct; eleven is the
  number its docstring, its output, `CLAIM.md` and this file's own earlier section all give. `DESIGN_PROVENANCE.md` sections 2 and 3 have the
  measurements, and section 4 lists what earlier drafts got wrong - the most important thing to
  read about this claim.

  **An earlier draft of this paragraph gave that figure as 935**, which is the count against the
  superseded 276-decimal string; the enumeration has been re-run independently by each
  review round since - not by us - all agreeing that against the 274 decimals claimed it is **907**, and that **none** of the 466,132 adjacent
  pairs licensing 276 or more contradicts. So the honest threshold is **no adjacent pair
  licensing 276 or more contradicts the claim** - stronger than what the earlier wording
  asserted, and about adjacent pairs only: the enumeration holds no gapped pairs, and gapped
  `9-207 | 311-400` licenses 276 and does contradict, at decimal 273.

  **An earlier draft of this paragraph put that threshold at 275, and so did `CLAIM.md` and
  `DESIGN_PROVENANCE.md`.** 275 is true of this enumeration, which caps `n` at 400, and false at
  a cap of 405: the adjacent pair `213-315 | 316-405` licenses 275 and is wrong at decimal 274.
  It is the only adjacent counterexample licensing 275 or more at any cap we have enumerated, it
  needs a row this folder does not ship, and it reverts under condition (c). The 276 form of the
  threshold holds at both caps. `DESIGN_PROVENANCE.md` section 2 carries the full account; it is
  the most serious defect found in this claim since the margin was cut from 276 to 274, and it
  was found by a reviewer in data we had already produced.
- **(b) the first 50 decimals match A073001.** `record/b073001.txt` is the published data
  file, one `index digit` pair per line, 50 terms at indices 0..49. Note the offset: A073001 is
  `offset 0,1` and the constant is below 1, so `a(0) = 2` is the **first decimal digit**,
  not the integer part. Stripping `a(0)` as an integer part yields 49 decimals and a value
  beginning `0.80169`, and makes this condition appear to fail at the first decimal.
- **(c) the digits are stable when the largest n used is increased by at least 20%.** Satisfied
  in the **strict** reading, in which *every block's own* largest `n` rises by at least 20%,
  not merely the larger of the two:

  | witness | raises | licenses | claimed decimals held |
  |---|---|---|---|
  | `10-257 \| 258-400` | 214→257 (+20.1%), 333→400 (+20.1%) | 326 | all 274 |
  | `40-264 \| 265-400` | 220→264 (+20.0%), 333→400 (+20.1%) | 328 | all 274 |
  | `80-276 \| 277-400` | 230→276 (+20.0%), 333→400 (+20.1%) | 334 | all 274 |

  `333 * 1.2 = 399.6`, so 400 is the smallest cap the certified set allows that clears +20%.
  The witnesses reach 326 to 334 decimals of their own. **Those longer strings are not
  claimed**, because testing +20% on them in turn would need certified rows up to `n = 480` -
  an earlier draft of this sentence said "beyond `n = 480`", which is wrong, and wrong in a way
  that made an available test look impossible. Row 480 exists in the run directory, and we have
  since run that second step: the three witnesses become `10-309 | 310-480`,
  `40-317 | 318-480` and `80-332 | 333-480`, licensing **303, 305 and 311**, and all three agree
  with every one of the 274 claimed decimals. That is further supporting evidence and it is
  **not** offered as part of the claim, for two reasons: the rows it needs are not shipped here,
  and rows above 400 carry one proof of their enclosure rather than the two that rows `1..400`
  carry. The figure is ours and is not reproducible from this folder.

  **Do not read those figures as headroom.** Raising a block's largest `n` adds nodes,
  extrapolation amplification grows with node count, and past a point the enclosure gets *wider*
  rather than narrower. On a ladder extended to `n = 486`, the same strict 20% step **cost**
  between 19 and 24 pinned decimals at every cap measured, and a separately pre-registered
  attempt to claim beyond this cap failed its own acceptance conditions for exactly that reason.
  Nothing in this claim depends on that attempt; it is noted so that 334 is not mistaken for a
  reserve that can be drawn on.

## 5. What the enclosure does and does not bound

This is the load-bearing limitation of the claim and it is stated here so that no reader
has to infer it.

The interval the extrapolation returns bounds **arithmetic amplification only**. Given
that every row's bracket holds, it is a rigorous enclosure of `P(0)` for the `m`-term
model. It does **not** bound the error committed by truncating the asymptotic model at `m`
terms. `sum_i |w_i|` is the amplification factor; only the superseded
`code/extrapolate_v2_certified.py` prints it, and an earlier version of this document wrongly
said it was "reported for every fit". Where it is wanted, the
recoverable digit count is `certified digits per row - log10 sum_i |w_i|`.

Consequently the claimed 274 decimals are **not a proof**. They are an asymptotic
determination whose stability is evidenced by conditions (a) and (c). The fitted coefficients
`c_k` grow like `(k!)^2`, so the model has no disk of analyticity and the contour-integral
route to a rigorous truncation bound does not exist. Any reader wanting a theorem should note
that the strongest rigorous external enclosure of `beta` known to us certifies ten decimals:
Hanyu Yang, *The Bernstein constant: ten rigorously certified digits*, Zenodo, 2026-08-26,
version DOI `10.5281/zenodo.22106775`, which gives
`0.280169499016595460711186 <= beta <= 0.28016949904799999998`. This value lies inside it.
Earlier drafts of this paragraph referred to that enclosure without citing it;
`record/PUBLISHED_RECORD.md` has the full entry and its caveats.

**How much condition (a) actually probes truncation, stated against our own interest.**
Condition (a) bites on truncation because a truncation error large enough to matter would
generally differ between two different node sets. **That argument only works when the two
blocks have genuinely different node distributions**, which is why this claim uses pairs of
disjoint `n`-ranges and not a split-half pair.

The difference is measured, not assumed. Pairs with near-identical distributions err in the
same direction: 239 of 300 randomised interleavings of `[96,333]` agree with themselves further
than either block is correct, and several parity splits with at least 100 nodes per block
contradict this claim inside its own prefix (`[114,333]` at decimal 267, `[122,333]` at 263,
`[130,333]` at 258).

**An earlier draft claimed adjacent pairs of disjoint ranges did this in 0 of 509 cases. That is
withdrawn.** The 509-pair sample was too small and too favourably drawn. The exhaustive
enumeration that replaces it covers every consecutive block of at least 8 nodes with `n <= 400`
- 77,421 blocks - and finds:

| sample | pairs | overclaim | contradict the **276**-decimal string | contradict the **274** claimed |
|---|---|---|---|---|
| adjacent pairs licensing `>= 240` | 1,126,409 | 2,454 (0.22%) | 935 | **907** |
| adjacent pairs licensing `>= 276` | 466,132 | 1,535 | 16 | **0** |

The largest overclaim measured **over this population** is **4**. Being adjacent rather than
gapped helps, but it is not a guarantee, and the margin of five decimals is calibrated directly
against that measured 4. **Two caveats that an earlier draft of this line omitted, and which
`CLAIM.md` now sets out in full:** the 4 is the maximum over adjacent pairs licensing `>= 240`,
and the margin rule's own wording states no licence window - with no window the worst adjacent
overclaim is 5, which would give 273 - and condition (a) admits gapped pairs, over whose class
the worst overclaim is 7, which would give 271. The claim takes 274 and `CLAIM.md` says on what
grounds.

The last column is the one that bears on this claim, and an earlier draft of this table did not
have it: 935 and 16 are counts against the superseded 276-decimal string, and against the 274
claimed the counts are 907 and 0. The overclaim counts exclude 27 pairs whose licence exceeds
the 334-decimal reference used to score accuracy, so a panel that included them obtained 2,481
and 1,562. None of the five figures is reproducible from anything shipped here; see
`DESIGN_PROVENANCE.md`, whose opening paragraph lists what is and is not ours.

So the three pairs offered for condition (a) are the ones the test can actually bite on, and
each licenses more than is claimed - 279, 281 and 285 against a claim of 274, with two further
disjoint pairs falling short at 247 and 261 and contradicting nothing. **That margin, and not
any argument about the method, is what the extra decimals rest on.** What makes it credible is
that no **adjacent** pair in the enumeration licensing 276 or more contradicts the digits - a
threshold measured independently by each review round and not by us, which says nothing about
gapped pairs, where
`9-207 | 311-400` licenses 276 and does contradict, and which earlier drafts of this folder
stated as 275, a sharper form that fails at a cap of 405 on the single adjacent pair
`213-315 | 316-405` - that all three condition (c) witnesses
reproduce them, that condition (c) reverts every contradicting **pair of disjoint ranges** it can
be applied to - an earlier draft said "every contradicting design", which is false: **fifteen** parity
splits contradict the claim and survive the strict step, and `CLAIM.md` names all fifteen - and
that the independent 298-decimal reference agrees.

In `DESIGN_PROVENANCE.md`: **section 2** is the measurement of why a split-half pair is not used,
**section 3** is the survey table, **section 4** withdraws the arguments earlier drafts made in
defence of the extra decimals, **section 5** lays out what supports each band of decimals, and
**section 7** records two notes on the review rounds themselves. (An earlier draft of this
paragraph said "there is no section 7", which was true of that draft of that file and is not
true of this one.) A reviewer who wants the
most conservative number this data supports should take **247**, from equal contiguous halves -
or, for a rigorous bound rather than an asymptotic determination, the ten decimals of the
external enclosure.

## 6. Determinism, and the one place the promise does not hold

Every program in `code/` is deterministic in its **computed values**: no randomness, no
threading, no network access. That covers the seven extrapolators
(`extrapolate_disjoint_2026-12-03c.py`, `-12-03b.py`, `-12-03.py`, `-12-02.py`, `-12-01.py`,
`extrapolate_parity_2026-12-01.py` and `extrapolate_v2_certified.py` - an earlier draft of this
sentence called five of them "the four extrapolators"), the survey
`design_survey_2026-12-01d.py`, the three measurement programs
`measure_overclaims_2026-12-03c.py`, `-12-03b.py` and `-12-03.py`, and
the certifier chain driven by `certify_ladder_v2.py` over
`certify_extrema_v2.py` and `remez4.py` -> `remez3.py` -> `remez2.py` -> `remez.py`.

**The extrapolators and the survey reproduce byte-identical stdout.** Report any difference as a
failure.

**The certifier does not, and an earlier draft wrongly promised that it would.** It prints
elapsed-time columns (`solve s`, `cert s`), so two runs of, for example
`certify_ladder_v2.py 30,60 120 0 - --solver=remez4` differ in those columns while every
computed value - brackets, verdicts, root counts - is identical. The documented four-row rebuild
(`1-4`) only appeared byte-identical because every timing there rounds to `0.0`. Compare the
numeric fields, not the whole stdout, and treat a difference in a timing column as expected
rather than as a defect.
