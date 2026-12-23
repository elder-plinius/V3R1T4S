# REPRODUCE skeptic: 334 decimals of Bernstein's constant

context: subagent

I am the REPRODUCE skeptic of a three-skeptic panel: a fresh subagent, started by the panel's
orchestrating session and given only the claim folder. I did not read the other reviewers' files
in `panel/`. Paths below are relative to `claim/`, the claim folder, unless prefixed
`package:` (the submission package). All figures below are ones I measured, unless I say I took
them on trust.

## Verdict

Everything the claim rests on reproduces, by my own code, from the definition.

- **Brackets.** I checked all 486 certificates of the published full set, not a sample. The
  check is my own de la Vallee Poussin lower bound plus an upper bound derived by a method
  different from the authors'. Every row's `[L, U]` holds.
- **Value.** My own exact-rational extrapolation gives the six stated agreements exactly
  (342, 351, 339, 411, 423, 408). With the stated rule, D = 339 - 5 = 334. The shipped string is
  exactly the common truncated prefix of all 24 interval ends.
- **Disjointness.** Every determination's two blocks are disjoint.
- **Comparator.** The first 50 decimals match the live OEIS b-file.
- **Determinism.** The claim's arithmetic is deterministic.

What this does **not** establish, and nothing could by this method: that the decimals are digits
of beta. They are an asymptotic determination, and its model-truncation error is unbounded. The
criterion accepts that, and the package says so itself.

I found six statements in the prose that are false or overstated (listed at the end). None
affects the claimed value or any object it depends on. In particular, "every row has
(U-L)/L <= 1e-591" is false at n = 28 (2.08e-591).

## What I was asked to reproduce, and the definition I worked from

`CLAIM.txt`: the 334 decimals in `object/beta_decimals_334.txt` are decimals of
`beta = lim_{n->inf} 2n E_2n(|x|)`.

The definition, quoted from `TARGET.md`:

> Let E_m(|x|) be the error of the best uniform approximation of |x| on [-1,1] by real
> polynomials of degree at most m. Bernstein (Acta Math. 1913/14) proved that
> beta = lim_{n -> inf} 2n E_{2n}(|x|) exists [...]

and the criterion's certification requirement, also quoted:

> Each E_{2n} used must be certified to the working precision by an equioscillation (de la Vallee
> Poussin) bracket.

I took the field conventions from `REPRODUCE.md` and `object/CERTIFICATES.md`:

- `coefficients` are `c_k` with `p(t) = sum c_k T_k(2t-1)`;
- `points` are in `s = sqrt t`;
- `L_man_exp` and `U_man_exp` are exactly `mantissa * 2^exponent`.

The `n = 1` row confirms these readings: my checker gets exactly `L = U = 1/8 = E_2(|x|)`.

## Order of work

1. From the definition and the field conventions only, I wrote my own checker and my own
   extrapolation, standard library only, and ran them on every shipped object.
2. Before opening anything in `code/`, I recorded sha256 values of my programs. I ran the
   full-set check with those same files. After it finished, the hashes still matched.
3. Only then did I read `code/`. I read the package prose (`package:README.md`,
   `package:HOW_WE_FOUND_IT.md`, `package:RUN_IT_YOURSELF.md`,
   `package:how-we-built-it/README.md`) while the full-set run was computing with the frozen
   programs. Nothing in the prose could change a computation already under way, but I state the
   order so a reader can judge it.

## My own checker: what it proves and how

**Reduction (re-derived).** Take any `P` of degree `<= 2n`. Its even part
`P_e(x) = (P(x)+P(-x))/2` approximates `|x|` at least as well, because `|x|` is even and the sup
norm is convex. So `E_2n(|x|)` is attained over even polynomials `q(x^2)` with `deg q <= n`, and
`sup_{[-1,1]} |q(x^2) - |x|| = sup_{s in [0,1]} |g(s)|`, where `g(s) = q(s^2) - s`. Therefore
`E_2n(|x|) = E_n(sqrt t)` on `[0,1]`, with no uniqueness argument needed. Row `n` is about
`E_2n(|x|)`, and `f(n) = 2n E_2n`.

**Lower bound (de la Vallee Poussin).**
- The `n+2` points must be strictly increasing in `[0,1]`, so the `t_i = s_i^2` increase too.
- If `g(s_i)` alternates in sign, then `E_n(sqrt t) >= min |g(s_i)|` for this degree-`n` `p`,
  whatever `p` is. I check alternation and `min|g(s_i)| >= L`.
- `g` is evaluated by Clenshaw's recurrence in fixed-point ball arithmetic on Python integers at
  4096 bits. Every ball provably contains the true value.
- Over all 486 rows the largest ball radius was `2^-3477` (about 1e-1047). The smallest margin
  it had to resolve was about 1e-911.
- Cross-check of that arithmetic: a second program evaluates `g(s_i)` in exact rational
  arithmetic, with no rounding at all, for rows 1, 2, 35, 44 and 72. It agrees on every sign and
  on the size of `min|g| - L`.

**Upper bound (derived my own way, not theirs).** `E_n(sqrt t) <= sup_[0,1] |g|`, because `p` is
a competitor. I bound that supremum with an adaptive cover of `[0,1]` that uses no root count and
no Markov constant. It is therefore independent of the authors' route (a Descartes count, root
intervals and a Markov bound).

- **Cover.** I first refine the extrema with my own Newton step, then cut `[0,1]` into pieces
  between and around them.
- **Taylor model on each piece.** On each piece `[alpha, beta]` I build a degree-24 Taylor model
  of `g` about the midpoint. Its coefficients come from Clenshaw's recurrence on truncated power
  series in ball arithmetic, so they are exact up to rounding, which the balls carry.
- **Tail bound.** The tail beyond order 24 is bounded rigorously by Cauchy's estimate on a disc
  `|z - c| <= r`. That disc is mapped by `z -> 2z^2-1` into a Bernstein ellipse `E_rho`, where
  `|T_k| <= rho^k`, so `|q| <= sum |c_k| rho^k`. All of this is computed with upward rounding.
- **Piece tests.** Each piece must pass one of two tests:
  - **monotone piece**: `|g'|` is bounded away from 0 on the piece, so
    `sup|g| = max(|g(alpha)|, |g(beta)|)`;
  - **convex/concave piece containing an extremum `x`**: `|g''| >= mu > 0` on the piece, so
    `sup|g| <= max(|g(x)| + g'(x)^2 / (2 mu), |g(alpha)|, |g(beta)|)`. This holds for any `x` in
    the piece, so it does not depend on `x` being the true extremum. `g(x)` and `g'(x)` are
    4096-bit balls.
- **Failure handling.** A piece that passes neither test is bisected, up to depth 12. A piece that
  still fails makes the row fail.
- **Result.** The pieces tile `[0,1]` exactly, so I get a proven `B >= sup|g|`, and I check
  `B <= U`.

**Validation of my code.**
- The series-Clenshaw core was compared with exact rational Taylor expansions on 30 random
  polynomials and on a hand-worked case (`n = 1`). Every exact value lay inside its ball.
- The exact-rational lower-bound program agrees with the ball program on real data.

## The full set of 486 certificates, every row checked

`object/CERTIFICATES.md` names the archive that holds the full set. I downloaded it from the
public URL given there and treated it as data only; nothing downloaded was executed.

- The 16 parts match the release's `SHA256SUMS`.
- Reassembled gzip: 158,961,631 bytes, sha256 `6e42ec8b...45b7`, as stated.
- Decompressed: 340,532,602 bytes, sha256 `19021593...71e4`, as stated.
- 486 rows, `n = 1..486`, ascending and contiguous.
- On every row, `L_man_exp`, `U_man_exp`, `verdict`, `dps` and `clears_1e-60` equal
  `object/certs_bounds_1-486_dps600.jsonl`.
- All 19 files in `object/certs_full_sample/` are identical, as JSON, to their full-set rows.

**Result: all 486 rows pass every check.** Every row has `n+1` coefficients and `n+2` strictly
increasing points in `[0,1]`. Signs alternate at all `n+2` points, `min|g(s_i)| >= L`, and my
proven bound on `sup|g|` is `<= U`. No piece failed, and no row needed a single bisection.

| measured over all 486 rows | value |
|---|---|
| `min|g(s_i)| - L` | exactly 0 at n = 1; otherwise from 7.9e-910 (n = 480) to 7.1e-622 (n = 2) |
| `U - (my proven sup bound)` | exactly 0 at n = 1; otherwise from 5.2e-911 (n = 486) to 6.5e-622 (n = 2); never negative |
| largest shift of my Newton step from a stated point | about 1e-595 |
| cost | 75,177 worker-seconds (14 processes, about 1 h 25 min wall) |

On the last row: the stated alternation points coincide with my own extrema to about 595 digits.

Their `U` is extremely tight: it sits only 1e-622 to 1e-911 above a supremum I proved
independently. The bracket width `U - L` comes almost entirely from how much `|g|` varies across
the alternation points, not from slack in `U`.

Without the archive, a reader of the package alone can verify 19 rows (the authors' checker does
13). Rows 345 to 486, which include every upper block, ship only as asserted bounds. The package
says so plainly. My verification of those rows rests on the archive.

## The 19 shipped certificates (`object/certs_full_sample/`)

All 19 pass, with the same results as in the full-set run. Selected margins:

| n | min|g(s_i)| - L | U - (my proven sup bound) | pieces (monotone / convex-concave) |
|---|---|---|---|
| 1 | 0 exactly (`L = U = 1/8`) | 0 exactly | 8 / 1 |
| 2 | 7.1e-622 | 6.5e-622 | 11 / 2 |
| 35 | 2.3e-631 | 2.1e-642 | 110 / 35 |
| 44 | 1.9e-633 | 6.3e-648 | 137 / 44 |
| 72 | 7.9e-640 | 8.5e-640 | 221 / 72 |
| 128 | 3.1e-660 | 6.9e-661 | 389 / 128 |
| 260 | 1.3e-681 | 1.3e-681 | 785 / 260 |
| 344 | 1.8e-702 | 1.1e-702 | 1037 / 344 |

`n = 1` comes out as exactly `1/8 = E_2(|x|)`, so `f(1) = 1/4`. The indexing is right: an index
slip would move the limit by a factor of 2, and `f(n)` runs
`0.25, 0.27048 (n=2), 0.27973 (n=10), 0.2801651 (n=100), 0.2801692 (n=400),
0.28016931 (n=486)` towards 0.28017.

The stated seeded draw, `random.Random(20261201).sample(range(1,401), 10)`, reproduces on Python
3.11.15 as `[35, 44, 72, 73, 77, 85, 99, 118, 120, 128]`.

## The bracket file (`object/certs_bounds_1-486_dps600.jsonl`)

- sha256 `a02ad9b2...ba72` and 811,202 bytes, as stated. `object/beta_decimals_334.txt` has
  sha256 `e4eee1b9...0d82`, as stated.
- 486 contiguous rows. `L <= U` on every row. `verdict PASS`, `clears_1e-60` true and `dps 600`
  on every row. `exact_recheck` is `null` on all 486.
- `(U-L)/L`, computed exactly: largest 2.08e-591 (n = 28, the only row above 1e-591), smallest
  nonzero 1.2e-594 (n = 2), exactly 0 at n = 1. Every row clears partial win p1's `1e-60` bar by
  about 530 orders of magnitude.

## The extrapolation, re-derived with my own exact-rational code

The model is the stated one: `f(n) = 2n E_2n = beta + sum c_k n^-2k`.

- In `x = 1/n^2` this is a polynomial, so `beta = P(0)`.
- The Lagrange weights at `x = 0` are `w_i = prod_{j!=i} n_i^2/(n_i^2 - n_j^2)`, as exact
  `Fraction`s.
- Each row gives the interval `[2nL, 2nU]`. `P(0)` is the exact image interval, choosing each
  row's end by the sign of `w_i`.

Two terms used below:
- **pinned**: the number of decimals on which an interval's two ends agree after truncation;
- **agreement** (of a pair): the common truncated prefix of all four ends of its two blocks.

| design | blocks (disjoint) | pinned | agreement | sum abs(w) (amplification) |
|---|---|---|---|---|
| A | `10-260 \| 261-405` | 500 / 475 | **342** | 1e91.4 / 1e116.6 |
| B | `40-268 \| 269-405` | 496 / 477 | **351** | 1e94.0 / 1e113.8 |
| C | `80-280 \| 281-405` | 494 / 482 | **339** | 1e97.1 / 1e109.1 |
| A' | `10-312 \| 313-486` | 482 / 451 | **411** | 1e109.9 / 1e140.3 |
| B' | `40-322 \| 323-486` | 477 / 455 | **423** | 1e113.3 / 1e136.7 |
| C' | `80-336 \| 337-486` | 474 / 460 | **408** | 1e117.5 / 1e131.3 |

- **Disjoint blocks.** In each of the six determinations, the two blocks share no row. The
  determinations overlap one another, as expected: each one is a single pair.
- **Condition (c) step.** The witnesses raise each block's largest `n` by at least 20%:
  260->312, 268->322, 280->336, 405->486.
- **D.** The minimum agreement is 339, so `D = 339 - 5 = 334`.
- **No contradiction between determinations.** The common truncated prefix of all 24 interval
  ends of the six determinations is 339 decimals.
- **The claimed string.** `object/beta_decimals_334.txt` is exactly that common prefix truncated
  to 334 decimals, and every one of the 24 ends begins with it. The continuation past decimal 334
  is `41236 65644`.
- **Condition (b).** The first 50 decimals equal `record/b073001.txt`. I re-fetched
  `https://oeis.org/b073001.txt` at 2026-12-06T18:22:48Z: HTTP 200, 291 bytes,
  sha256 `3743af34...7db7`, 50 terms. It is identical to the shipped b-file and to the claim's
  first 50 decimals.
- **The claim rule.** The rule is `D = min(six) - (1+M)`, falling back to a pre-registered
  margin of 5 when `M` is not established. `M` was not established, and 5 was used.
  `code/measure_overclaims_2026-12-06b.py` would set `MARGIN = max(5, 1 + worst found)`, so a
  larger overclaim could only have shortened the claim. The rule is applied as stated.
  I did **not** verify the pre-registration's timestamps. That the rule was written before the
  data is taken on trust.
- **The authors' program.** After I had my own result, I ran
  `code/extrapolate_precision_2026-12-06.py` twice. The two outputs are byte-identical, every
  figure equals mine, and it ends ACCEPTED. It wrote no files.

## My own probe of how sensitive the digits are to design choice

The digits come from extrapolation, so I tested whether other reasonable designs contradict them.
This is a **grid probe, not an exhaustive search**.

- **Adjacent disjoint pairs** `a..s | s+1..b`: 5,956 designs. Caps `b` were 300, 333, 350, 380,
  405, 430, 450, 470 and 486; there were 11 lower bounds from 1 to 120; splits were every 4.
  - Three designs contradict the claim inside the decimals they license. They license 250, 290
    and 330 decimals and overclaim by 1, 1 and 2.
  - None of the 1,000 designs that license `>= 334` contradicts any claimed decimal.
  - Scored against the 408-decimal common prefix of the three cap-486 witnesses, the largest
    overclaim is **2**.
- **Gapped disjoint pairs** `a..s | s+1+gap..b`: 10,211 designs, caps 360 to 486, gaps 10 to 80.
  - Eight contradict the claim, with overclaims of 1 to 2, all licensing at most 327.
  - All 965 designs that license `>= 334` agree with every claimed decimal.
- **Interleaved disjoint row sets**, structurally unlike any pre-registered design: even `n` vs
  odd `n`, and residue classes mod 3. All eight are consistent with the claim. Even vs odd over
  100-486 agrees on **418** decimals and reproduces all 334.
- **Ceiling vs cap.** The best agreement on my adjacent grid rises steadily with the cap: 262 at
  cap 300, 355 at 405, 426 at 486.
- **Condition (c) on my contradicting designs.** Ten of my 11 revert under the 20% step. One,
  `150-276 | 357-450`, **cannot be tested**, because its stepped version needs rows to n = 540.
- **The authors' six rival designs**, recomputed by my code, license 163 to 291 decimals and
  overclaim by 1 to 2. All six revert under the 20% step, as stated.

## Non-determinism

- My programs use no randomness and no time-dependent logic. The authors' extrapolation gave
  byte-identical output on two runs.
- **Machine-dependent counts.** `code/find_rivals_334_2026-12-06.py` and both
  `code/measure_overclaims_*` stop on a wall-clock budget (3300 s and 2700 s). How many designs
  they examine therefore depends on machine speed. "12,070 designs, all examined" holds only on a
  fast enough machine. This cannot change `D`, because the margin is `max(5, 1 + worst found)` and
  a smaller search can only find less.
- **Certificates not rebuilt.** Rebuilding needs `python-flint` and about 20 hours, so I did not
  test whether the Remez/certifier pipeline reproduces the same brackets. Their validity does not
  depend on that: I checked them as data.

## What I could NOT establish, or took on trust

- **That the 334 decimals are digits of beta.** Nothing here proves it, and nothing can by this
  method.
  - What I verified are the `E_2n` brackets.
  - The step from brackets to beta is a high-degree interpolation: degree up to 302 in `1/n^2`,
    amplification up to 1e140. No bound exists on its model-truncation error.
  - What I reproduced is the criterion's test: six determinations from disjoint blocks of
    certified rows agree on at least 339 decimals, and my probes found no design licensing 334 or
    more that disagrees. That is strong evidence, not proof. The package says this itself,
    prominently.
- **The pre-registration's timestamps**, and the claim that the designs and rule predate the data.
- **Novelty** (literature, the Zenodo ten-digit enclosure the package cites, OEIS history), beyond
  my single b-file re-fetch.
- **The authors' own checker** (`run_checks.sh` / `verify.py`): I read it but did not run it.
- **Standard theorems and the integer arithmetic underneath**: de la Vallee Poussin, Cauchy's
  estimate, `|T_k| <= rho^k` on `E_rho`, and CPython's integer arithmetic.

## Is anything presented as complete that is actually a sample?

- **Bracket verification inside the package** is a 13-of-486 sample by the authors' own checker.
  `package:README.md` and `object/CERTIFICATES.md` say so plainly, although the README's item 1
  wording is looser (see item 3 below).
- **The rival and overclaim enumerations** are declared grids, and they say so.
- **The digit derivation** is not a sample: it reads every row the claim uses.
- **My own bracket verification** covers all 486 rows of the published archive, so on that
  question my result is complete, not a spot check.

## Statements that my work shows to be false or overstated

In the claim folder and the package prose:

1. **"Every row here has (U-L)/L <= 1e-591"** (`package:HOW_WE_FOUND_IT.md`; also "every row
   (U-L)/L <= 1e-591" in `object/CERTIFICATES.md`). False at `n = 28`, where
   `(U-L)/L = 2.08e-591`; it is the only row above `1e-591`. The error is a factor of 2 and does
   not affect the claim.
2. **"All arithmetic is exact integer or exact rational"**, and "in exact interval arithmetic" in
   item 1 (`package:README.md`, Check It Yourself). The authors' own `verify.py` docstring says
   its section 1 is rigorous directed-rounding `decimal` interval arithmetic and "not exact". The
   rigour is not in doubt; the word "exact" is wrong.
3. **"the de la Vallee Poussin bracket of each shipped full certificate"** (`package:README.md`,
   item 1). The checker covers 13 of the 19, as the same README says a few lines later. Related
   stale text:
   - the `verify.py` docstring says "all fifteen shipped certificates" and "the two it skips -
     n = 260 and n = 280"; it actually skips six;
   - the public release page says the package carries "fifteen complete certificates"; it
     carries 19.
4. **"Phase 2 of the pre-registration was never run. It would have extended the ladder further at
   dps = 600. It is unnecessary: the binding constraint is model truncation, which more rows
   cannot move."** (`package:how-we-built-it/README.md`, section 7). Two problems:
   - Phase 2 in `PREREG_precision_2026-12-05.md` section 7 is the optional exact-integer
     re-check, not a ladder extension, so the bullet misdescribes the pre-registration.
   - "More rows cannot move" the truncation ceiling is contradicted by the package's own table:
     the witnesses, with rows to 486, agree on 408-423 decimals against 339-351 at cap 405. It is
     also contradicted by my probe, where the best agreement rises from 262 at cap 300 to 426 at
     cap 486.
5. **"Six designs of the pre-registered class contradict these digits, all of them gapped ... none
   is untestable here"** (`package:README.md`, Not Claimed), and "6 contradict the claim. Every
   one is a gapped design ... None survives, and none is untestable"
   (`package:HOW_WE_FOUND_IT.md`). These are true of the authors' declared grid only.
   - My grids found 11 contradicting designs, 10 of them not among the six.
   - Three are **adjacent** pairs. One is `60-256 | 257-380`, which licenses 330 decimals and is
     wrong at decimal 329.
   - One, `150-276 | 357-450`, is **untestable** under condition (c): it needs n = 540.
   - All of them overclaim by at most 2, and none licenses 334, so none contradicts a digit of
     this claim within its own licence. The statements are overstated, not damaging.
6. **"12,070 designs, all examined"** (`package:RUN_IT_YOURSELF.md`, section 5) depends on machine
   speed, because of the wall-clock budget (see Non-determinism).

I found no mismatch between any object and any stated figure the claim depends on. Item 1 is a
wrong descriptive figure in the documentation, not a property the claim uses.

pass: true
