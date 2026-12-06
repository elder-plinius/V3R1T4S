# REPRODUCE skeptic: bernstein-constant-digits

context: subagent (Claude Code Agent tool, fresh context, saw only claim/)

**Verdict: FLAWED.** The mathematics and every number reproduce. The reproduction package
does not.

- I wrote my own checker from the definition before reading the authors' code. It
  verifies both halves of the de la Vallee Poussin bracket on **all 400 rows**, and every
  row passes.
- My own exact-rational code, and separately the authors' script, reproduce the 247
  claimed decimals exactly. Conditions (a), (b) and (c) all hold.
- The package has three problems:
  1. `REPRODUCE.md` section 2 describes three certificate fields wrongly. A checker that
     follows it literally rejects every row.
  2. The extrapolation script crashes on a file path that does not exist.
  3. The named re-checker imports a module that is not shipped.

The kit's rule is "fail on any mismatch, missing object or non-determinism", and an outside
verifier following the instructions as written would fail this claim. So I return
`pass: false`. The fix touches only the documentation and packaging; no number changes.
The repair is listed in section 7. Once it is made, my results below support SURVIVES with
no re-computation.

## 0. Which standard I applied, and what I verified in full

- **The bank's method** (`VERIFICATION_METHOD.txt`): recheck both bounds on 10 random rows,
  then rerun both extrapolations.
- **The kit's standard** (RUN.md step 6): every property is checked, and a sample cannot
  pass.

I applied the kit's standard because it is the stricter one. The claim also depends on
every row: the condition-(a) sweep reads rows 2..333, the chosen blocks use rows 96..333,
and the condition-(c) run uses rows up to 400.

**Verified in full (no sampling):**
- All 400 rows (n = 1..400): the lower bound, the upper bound, `L <= U`, the degree, the
  point count and the order. This used Arb ball arithmetic at 6000 bits, with exact
  comparisons.
- All 400 rows: a second, ball-free path for the lower bound, in exact rationals (FLINT
  `fmpq`). Every alternation point of every row was evaluated, and all 400 rows pass.
- Both extrapolations (n <= 333 and n <= 400): my own code and the authors' script.

**Sampled only:**
- Defect injection: 15 mutations on each of 4 rows (n = 2, 17, 150, 333). This tests the
  checker, not the claim.
- Determinism of my own checker: rows 1..60, run twice.

**Not verified:**
- The live OEIS status and the literature search. That is not my role, and I had no network.
- The truncation error of the asymptotic model. The authors state openly that it is
  unbounded, and the criterion does not require a bound.
- The Remez solver. It does not need to be trusted, because every certificate is checked
  without it.

## 1. My checker, written from the definition before I read `code/`

The definition, quoted from `REPRODUCE.md` section 0 and `TARGET_STATEMENT.txt`:
`E_m(|x|) = min over p of degree <= m of max over x in [-1,1] of |p(x) - |x||`, and
`beta = lim 2n E_2n(|x|)`.

The best approximation is even, by symmetrisation and uniqueness. So
`E_2n(|x|) = E_n(sqrt t)` on [0,1], and row n is a claim that `L <= E_n(sqrt t) <= U`.

**How the rows are encoded.** I worked this out from the n = 1 anchor. It is not what
`REPRODUCE.md` section 2 says; see section 6.
- The coefficients are in the shifted Chebyshev basis: `p(t) = sum_k c_k T_k(2t-1)`. For
  n = 1 the stored pair `[0.625, 0.5]` gives `p(t) = 1/8 + t`.
- The points are s = sqrt(t), not t. For n = 1 they are `0, 0.5, 1`, which is t = 0, 1/4, 1.
- Neither reading can produce a false pass. Both bounds hold for any polynomial of degree
  <= n, so a wrong reading can only make a check fail.

I worked in s with `g(s) = p(s^2) - s`, building p exactly as an `fmpq_poly` (Chebyshev to
monomial conversion in integers).

**Lower bound (de la Vallee Poussin).** For each row I checked:
- the row has at most n+1 coefficients, so p has degree <= n;
- there are exactly n+2 points;
- every point is in [0,1], and the points are strictly increasing;
- the sign of `g(s_i)` is certified by an Arb ball that excludes 0, and the signs strictly
  alternate;
- `min_i |g(s_i)| >= L`, with L read exactly from `L_man_exp`.

Because `t_i = s_i^2` is exact and increasing, this is the theorem's hypothesis in t, and
no optimality of p is assumed.

**Upper bound.** For each row I checked:
- **Root count.** `g'(s) = -1 + sum_{k=1..n} 2k a_k s^(2k-1)` has at most n+1 monomials
  (checked structurally: only odd powers plus the constant term, degree <= 2n-1). By
  Descartes' rule it has at most n positive roots.
- **Locating the roots.** I did not use the supplied `root_intervals`. I ran Newton from
  each interior point to a critical point `m_j`, then exhibited n disjoint exact intervals
  `[m_j - 2^-2000, m_j + 2^-2000]` inside (0,1). Across each one, `g'` has a certified
  sign change. Together with the root count, these are all the critical points, and g is
  monotone between them.
- **The bound on each interval.** If `g''` has a certified sign opposite to `g(m_j)` on
  the interval, the bound is `|g(m_j)| + |g'(m_j)| r`. Otherwise it is
  `|g(m_j)| + |g'(m_j)| r + M2 r^2/2`, where `M2` is the exact sum of the absolute values
  of the coefficients of `g''`. The second, cruder form was never needed (0 rows).
- **Endpoints.** `|g(0)|` and `|g(1)|` are computed exactly.
- **Comparison.** The maximum of all these must be `<= U`, with U read exactly from
  `U_man_exp`.

**Indexing anchor.** Row n = 1 gives `L = U = 1/8` exactly, and both checks hold with
equality, so `E_2(|x|) = 1/8` and `2*1*E_2 = 0.25`. The sequence `2nL` runs 0.25, 0.2705,
0.2756, ..., 0.2801692 (n = 400). That is consistent with beta = 0.28017 and rules out the
factor-two indexing error (which would give about 0.14 or 0.56).

**The 80-digit trap.** Every comparison uses `L_man_exp` and `U_man_exp` as exact dyadic
rationals. The `_rounded` fields are never read, except in one injection test.

## 2. Row results: all 400 rows, both halves

Script: `scratchpad/panel_reproduce/rowcheck.py`. Logs: `full_A..F.log`.

| Check | Result |
|---|---|
| Rows checked | 400 of 400 (n = 1..400): ascending, unique, complete |
| Rows that pass the lower bound, the upper bound and `L <= U` | 400; 0 failures |
| Relative width `(U-L)/L` | between 10^-443.96 (n = 2) and 10^-440.38 (n = 149) |
| Rows with width below 10^-60 | all 400 (partial win p1's bar) |
| Lower-bound margin `(min|e_i| - L)/L` | at most 10^-469.9 (n = 2); exactly 0 at n = 1 |
| Upper-bound margin `(U - max-bound)/U` | at most 10^-469.9 (n = 2); exactly 0 at n = 1 |
| Rows with a negative margin | none |

Every margin is non-negative, so every bracket is valid. Every margin is also at most
10^-469.9 relative, so the brackets sit within about 10^-470 of the true min and max of
|e| and are tight.

**The exact-rational lower-bound path.** Script: `exact_lower.py`. It evaluates
`p(s_i^2) - s_i` exactly in `fmpq` at every point of every row, with no balls, and checks
strict alternation and `min |e_i| >= L`.

Result: 400 of 400 rows (n = 1..400, complete, no duplicates). Every alternation point of
every row was evaluated exactly; the alternation is exact and `min|e_i| >= L` holds
exactly on every row; there were 0 failures and 0 exceptions. Rows 1..101, 257, 258, 305
and 338 came from a first batch of workers, which I stopped and relaunched with a finer
split. Those rows' completed lines are kept in `exact_prev_*.log`; the rest are in
`exact_g01..13.log`. The decisive half of every bracket is therefore confirmed by two
independent arithmetic paths: Arb balls and exact rationals.

**Determinism of my checker.** Rows 1..60, rerun, give identical output once the timing
column is stripped.

## 3. Defect injection: is my checker checking anything?

Script: `inject.py`. Log: `inject.log`. I made 15 mutations on each of the rows n = 2, 17,
150 and 333.

**Mutations the checker must reject:**
- L raised by a relative 10^-460;
- U lowered by a relative 10^-460;
- one coefficient perturbed by 10^-300;
- `c_0` increased by 2L;
- one point dropped;
- two points swapped;
- one point moved off its extremum by 10^-5;
- a degree-(n+1) coefficient appended;
- the row relabelled as n+1, or as n-1;
- a point placed outside [0,1];
- L and U swapped.

All of these were rejected.

**Mutations the checker must accept:**
- the original row;
- the weaker bracket L/2, 2U;
- the 80-digit rounded pair.

All of these were accepted.

**Outcome: 60 of 60 correct.**

## 4. Extrapolation: my own first, then the authors'

**My own code.** `extrap_mine.py` uses Lagrange interpolation at `X = 1/n^2 = 0`. The
weights `w_i = prod_{j!=i} n_i^2/(n_i^2 - n_j^2)` are exact integer ratios, and I checked
that they sum to 1. Each `f(n_i)` enters as the exact interval `[2 n_i L_i, 2 n_i U_i]`.

**My own block designs** (`explore1.py`, `explore2.py`):

| Design | Result |
|---|---|
| High-n blocks: [234,333], [200,333], [167,333], [184,333], [300,400], [234,400] | agree with each other on 274 or more decimals; each agrees with all 247 claimed decimals |
| Disjoint pair [300,400] vs [200,299] | agree on 262 decimals; both contain the full 247 |
| My natural disjoint pairs restricted to n <= 333 | mutual agreement of only 202 to 244 decimals |

So the 247 figure at n <= 333 is specific to the authors' design and its maximisation over
m. This is not an error: the n <= 400 determinations confirm all 247 decimals
independently. The 248th decimal is 5 (the consensus continues `...3839 5090484...`), so
the 247 decimals in the file are the truncated digits, not rounded ones.

**The authors' design, re-implemented in my own code** (`sweep_mine.py`). Their design
pairs two disjoint, adjacent blocks of m+1 nodes ending at n_max, and takes the maximum
agreement over m.

| Run | Best agreement | Blocks | Plateau | Digits |
|---|---|---|---|---|
| n <= 333 | 247 decimals at m = 118 | 96..214 and 215..333; pinned 371 and 345 decimals | 247 at every m from 118 to 131 (not a lone spike) | identical to `object/beta_decimals_247.txt` |
| n <= 400 | 298 decimals at m = 151 | 97..248 and 249..400 | — | first 247 equal the file |

The n <= 400 run is condition (c): n_max rises by 20.1% and the 247 decimals are unchanged.

**The authors' script** (`code/extrapolate_v2_certified.py`, run with `-I`). I gave it a
copy of the certificates filtered to n <= 333, made in my scratch folder, and then the full
file.
- It prints the same table and the same results: 247 at m = 118 and 298 at m = 151, with
  the same digit strings.
- Run twice on each input, stdout and stderr are byte-identical (sha256 `8723af22...` for
  n <= 333 and `3295f7ac...` for n <= 400).
- **Both inputs crash** at condition (b), after (a) and the script's internal (c) are
  printed, with
  `FileNotFoundError: ...\claim\data\b073001.txt`. The script reads `RUN/data/b073001.txt`,
  but the file ships at `record/b073001.txt`. The (b) check and the "bank criterion, as
  measured" summary are never printed when the instructions are followed.

**Condition (b), my own check.**
- `record/b073001.txt` has indices 0..49, contiguous, and spells
  `28016949902386913303643649123067200004248213981236`.
- The first 50 claimed decimals equal it. I handled the offset correctly: a(0) = 2 is the
  first decimal.
- The value block in `CLAIM.md` equals the file byte for byte.
- All 15 entries of `certificates.sha256` match.

## 5. Criterion items, as reproduced

| Item | Result |
|---|---|
| D = 247, at least 60, more than the 50 in the recorded b-file | yes (not re-fetched live by me) |
| (a) two disjoint determinations agree on all D | yes: blocks 96..214 and 215..333 |
| (b) first 50 decimals match A073001 | yes |
| (c) unchanged when n_max goes from 333 to 400 (+20.1%) | yes |
| Every E_2n used is certified by a de la Vallee Poussin bracket | yes, all 400 rows, at a relative width of about 1e-441 against 450-digit working precision |

The 247 decimals are an asymptotic determination, not a theorem. The claim says so
itself, in `REPRODUCE.md` section 5.

## 6. Defects: why this is not a pass

1. **`REPRODUCE.md` section 2 misdescribes the object.** A checker that follows the text
   finds no alternation on any of rows 1..20, as `literal_reading.py` shows. For n = 1 the
   values `e = 0.625, 0.168, 0.125` are all positive.
   - It says the coefficients are in "ascending power". They are shifted-Chebyshev
     `T_k(2t-1)` coefficients.
   - It says `points` are "the alternation points in [0,1]", and the lower-bound text
     evaluates e at them as t. They are s = sqrt(t): the n = 1 row stores 0, 0.5, 1, while
     the anchor sentence says t = 0, 1/4, 1.
   - It says `root_intervals` are "enclosures of the roots of p(t) - sqrt t". They enclose
     the n critical points (the zeros of g'). For n = 1 the interval is [1/2, 1/2], which
     is s at t = 1/4, not a zero of e.
   - The correct encoding is documented only in the docstring of
     `code/certify_extrema_v2.py`. That is the file the instructions tell a reviewer to
     read last.
   - The bank's own skeptic (10 random rows) would most likely follow `REPRODUCE.md` and
     reject the claim.
2. **The section 3 command crashes**, as described in section 4 above (wrong path to the
   b-file).
3. **The re-checker cannot run.** `code/certify_ladder_v2.py` and `code/remez4.py` both
   contain `from remez3 import cheb_seeds, warm_seeds`, but `remez3.py` is not in `code/`.
   So the re-checker named in section 2 of `REPRODUCE.md` cannot run from the folder.
   (This does not affect any number: the certificates are checked without a solver.)
4. **Minor.** Partial win p1 asks for "all n <= 200", but the table starts at n = 1; the
   n = 0 row (E_0 = 1/2) is absent. Also, the docstring of `extrapolate_v2_certified.py` is
   stale ("111 certified digits", and a default path to `logs/`). Neither affects the
   claim.

No numerical mismatch, no non-determinism and no invalid row was found.

## 7. Repair hint

1. Rewrite the field list in `REPRODUCE.md` section 2:
   - `coefficients`: `c_k` with `p(t) = sum c_k T_k(2t-1)`;
   - `points`: `s_i = sqrt(t_i)` in [0,1], with `e(t_i) = p(s_i^2) - s_i`;
   - `root_intervals`: exact dyadic enclosures `[a_j, b_j]` of the n zeros of
     `d/ds [p(s^2) - s]`.
   - Restate the n = 1 anchor as "points s = 0, 1/2, 1 (t = 0, 1/4, 1), p(t) = 1/8 + t,
     stored as `[0.625, 0.5]`".
2. Point `published_digits()` at `record/b073001.txt`, or ship `data/b073001.txt`. Then
   rerun section 3 and confirm that it exits 0.
3. Ship `remez3.py` in `code/`, or state that `certify_ladder_v2.py` and `remez4.py` are
   provenance only and give the standalone `certify_extrema_v2.recheck_exact` call as the
   re-checker.
4. Regenerate `certificates.sha256`.

None of this touches `object/`. My results above would then stand unchanged.

## Files

Scratch folder:
`<SCRATCH>\panel_reproduce\`

- **Checkers and scripts:** `rowcheck.py`, `exact_lower.py`, `inject.py`,
  `literal_reading.py`, `extrap_mine.py`, `explore1.py`, `explore2.py`, `sweep_mine.py`,
  `aggregate.py`.
- **Logs:** `full_*.log`, `exact_*.log`, `inject.log`, `sweep_mine_333.log`,
  `sweep_mine_400.log`, `theirs_*.out` / `theirs_*.err`.

Nothing inside `claim/` was modified.

pass: false
