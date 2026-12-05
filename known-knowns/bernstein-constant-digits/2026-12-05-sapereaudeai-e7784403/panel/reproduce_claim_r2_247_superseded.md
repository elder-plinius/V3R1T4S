# REPRODUCE skeptic, round 2: bernstein-constant-digits (claim_r2)

context: subagent (Claude Code Agent tool, fresh context, saw only claim_r2/)

**Verdict: SURVIVES**, with minor documentation defects that should be fixed (listed in section B). They do not stop reproduction and do not change any number.

What I read: `claim_r2/` only (CLAIM.md, REPRODUCE.md, TARGET_STATEMENT, VERIFICATION_METHOD, CRITERION_*, STATUS_SOURCE, record/, data/, object/, and code/ — code only after my own checker was written and run). Nothing else under the run folder, and nothing under `private/`. My scripts and outputs are in
`<SCRATCH>\panel_reproduce_r2\`.
No permission prompt was denied. No network use. `claim_r2/` was not modified (no `__pycache__` appeared; I used `-B`).

## Standard applied

There are three standards:

- **Kit (RUN.md step 6):** write your own checker from the definition, verify every property, and treat a sample as a spot check only.
- **Target bank (VERIFICATION_METHOD.txt):** for 10 random rows, recheck the de la Vallee Poussin lower bound, and recheck the upper bound by interval subdivision. Rerun both extrapolations.
- **Authors (REPRODUCE.md):** they prove the upper bound by a root count, not by subdivision.

I applied the stricter kit standard to all 400 rows, using exact integer arithmetic. For the upper bound I used the root-count argument, re-derived and re-implemented independently. I also ran the bank's subdivision method on a sample: 10 random rows (seeded) plus 4 targeted rows. The subdivision run is a spot check only. The exhaustive check is the root-count one.

Definition used (TARGET_STATEMENT; REPRODUCE section 0): `E_m(|x|) = min_{deg p<=m} max_{[-1,1]} |p(x)-|x||`, and `beta = lim 2n E_2n(|x|)`. Since `|x|` is even, `E_2n(|x|) = E_n(sqrt t)` on [0,1]. Row `n` has `g(s) = p(s^2) - s` with `p(t) = sum c_k T_k(2t-1)`, so the row brackets `E_2n(|x|)`.

## A. Do the numbers reproduce? YES

### A1. File integrity
`object/certificates.sha256`: all 19 listed files are OK, including the 177 MB certificate file. The certificate file has 400 rows, n = 1..400, ascending and unique, all with the same key set.

### A2. Every row's bracket — verified in full for all 400 rows, n = 1..400 (not sampled)
Checker: `mycheck.py`. I wrote it from the definition before opening `code/`. All arithmetic is exact (python-flint `fmpz`), with no floats and no Arb.

How it builds the polynomial:
- It parses `coefficients` and `points` with a strict plain-decimal parser. Every string in the file passed, so there is no scientific notation and no fractions.
- It builds `P(t) = 10^E p(t)` in integer monomial form from the shifted-Chebyshev recurrence.
- It forms `G(s) = P(s^2) - 10^E s`.
- It evaluates at decimal and dyadic points exactly, by divide-and-conquer homogenised Horner.

Lower bound (de la Vallee Poussin): it checks that
- there are n+2 points;
- they are strictly increasing and inside [0,1];
- the signs of `g(s_i)` are exactly nonzero and strictly alternating;
- `min_i |g(s_i)| >= L`, using the exact `L_man_exp`.

Upper bound (root count, re-derived):
- **Descartes count.** It computes the actual number of sign changes V of the monomial coefficients of `g'`. V = n for all 400 rows, so `g'` has at most n positive roots.
- **Root intervals.** It checks the n `root_intervals` exactly:
  - 0 < a_j <= b_j <= 1;
  - strictly disjoint and ordered (b_j < a_{j+1});
  - either a_j = b_j with `g'(a_j)` exactly 0, or `g'(a_j)` and `g'(b_j)` with strictly opposite exact signs.
  
  This gives n distinct roots, so all critical points of g in (0,1) are covered.
- **Bound on |g|.** It checks `|g(0)|, |g(1)| <= U` and `|g(a_j)| + M2 (b_j-a_j)^2/2 <= U`.
  - My M2 is the elementary bound `sum_j j(j-1)|G_j| / 10^E`, valid on [0,1] by the triangle inequality. It is deliberately different from the authors' Markov-based M2.
  - It is very loose (about 2^1000), but `(b_j-a_j)^2 <= 2^-3100`, so every row still passes.

Result: **400/400 rows pass.**
- Relative bracket widths are between 1e-443.96 and 1e-440.38.
- L sits below min|g(s_i)| by a relative 1e-470 to 1e-703.
- U sits above my bound by a relative 1e-444 or more. The one exception is n = 1, which is exact: U = 1/8 is attained.
- Run log: `full_all.jsonl`. Re-running rows 2, 50, 97 and 150 gave identical records.

Anchors and indexing:
- Row n = 1 stores coefficients `0.625, 0.5`, giving `p(t) = 1/8 + t`. Its points are s = 0, 1/2, 1, where g = +1/8, -1/8, +1/8, and L = U = 1/8 exactly. That is `E_2(|x|) = 1/8`. (`E_0 = E_1 = 1/2` has no row; see section B.)
- `2nL` gives 0.25 at n = 1, 0.270484 at n = 2, 0.2800597 at n = 20, 0.28016840 at n = 200 and 0.280169103 at n = 333. The gap `beta - 2nL` scales exactly as n^-2: the gap at n = 200 is 2.772 times the gap at n = 333, and (333/200)^2 = 2.772. So 2n times row n's bracket is indeed `2n E_2n`. A factor-2 indexing slip would give about 0.14 or 0.56.

Checker validation by defect injection (`mutate.py`, `mutate2.py`), on rows 1, 2, 20 and 97:
- There were 80 mutants. Among them:
  - L raised, U lowered, L and U swapped;
  - L or U moved to the bracket midpoint, or moved by width/64;
  - c_0 or c_1 perturbed by ±1000 ulp;
  - points reversed, duplicated, or given in t instead of s;
  - coefficients given in the monomial basis;
  - root intervals duplicated, merged, or shifted off the root;
  - a degenerate interval at a non-root;
  - the bracket doubled or halved (an indexing error).
- Every corrupted row was rejected and every untouched row was accepted.
- Two of my own expectations were wrong, and the checker was right both times:
  - The interval [3/8, 5/8] for n = 1 does contain the root, but it is too wide to prove U = 1/8, so rejecting it is correct.
  - A probe box with the true U was too large, and the checker correctly refused it.

Second evaluation route: mpmath at 1500 digits, Clenshaw directly in the Chebyshev basis with no monomial conversion. On rows 2, 20, 200 and 333 it confirms the alternation, `min|g| - L > 0` (relative 1e-470 to 1e-545), and max|g| at the points just below U.

### A3. Bank method, interval subdivision, on a sample only
Script: `subdiv.py`, my own code. It covers [0,1] with consecutive exact-dyadic boxes. On each box it bounds `sup|g|` rigorously in Arb by the quadratic Taylor model at the midpoint. It maximises exactly over the endpoints, plus the vertex when the vertex may lie inside the box. The remainder is `M3 r^3/6`, with `M3 = sum|c_k| T_2k'''(1)` (Markov). Every box must certainly satisfy bound <= U.

The root intervals are used only as untrusted hints for where to place small boxes; coverage comes from the construction. Validation: U set to the bracket midpoint, U lowered by width/1000, and c_0 + 1000 ulp were all rejected. A box that contains the extremum, with U placed between the endpoint values and the vertex value, was rejected, which shows the vertex logic works.

- Random rows, `random.Random(20261201).sample(range(1,401),10)`: 35, 44, 72, 73, 77, 85, 99, 118, 120, 128. Result: **all 10 pass**, using 7,386 to 89,278 boxes per row, all certified at bound <= U.
- Targeted rows, both block edges and both maxima: 214, 215, 333, 400. Result: **all 4 pass**. Box counts: 248,718 for 214, 251,405 for 215, 598,844 for 333, and 845,882 for 400. Row 400 took 47 minutes.

This is a spot check. The exhaustive guarantee is A2.

### A4. The 247 decimals: my own extrapolation first, then the authors'
`myextrap.py` is my own exact-rational extrapolation from the stated model `f(n) = 2n E_2n = beta + sum_{k<=m} c_k n^-2k`:
- Lagrange interpolation at 1/n^2 = 0, with weights `w_i = prod_{j!=i} n_i^2/(n_i^2-n_j^2)`. This is algebraically the same as the REPRODUCE formula, and I check `sum w_i = 1` exactly.
- It does interval propagation of `[2nL, 2nU]`.

Results:
- Low block n = 96..214 and high block n = 215..333 (m = 118) agree with each other on exactly **247** decimals, by prefix, both on the midpoints and conservatively on all endpoint pairs. Each agrees with `object/beta_decimals_247.txt` on all 247. The enclosure widths are 1e-371.7 and 1e-346.7, so arithmetic is not the limit; the blocks differ by |A-B| = 4.9e-248.
- **No cherry-picking.** A scan over block sizes, with two equal disjoint blocks ending at 333, gives prefix agreement of 236 at size 100, 246 at 115–118, **247 at every size tested from 119 to 130** (119, 120, 121, 122, 124, 126, 130), then 244 at 140 and 219 at 166. The authors' own sweep agrees: 247 at m = 118, 120, 125 and 130. 247 is a broad plateau, not a spike.
- **Other disjoint node sets also confirm all 247.** Even n in 96..332 versus odd n in 97..333 agree with each other on 276 decimals, and each agrees with the claim on all 247.
- **Truth location.** The n ≤ 333 high block (215..333) and the n ≤ 400 high block (249..400) agree on about 305 decimals. Against that best estimate, beta sits 0.509 of the way through the last claimed digit's cell: `...129343839|5090484...`. So the truncated 247-digit string is right with a margin of about 0.49 units on both sides. Two notes:
  - The low block alone lands only 0.016 units above the cell floor. The high block is the accurate one.
  - Decimal 248 is 5. The claim is a truncation, as in OEIS digit listings; correctly rounded to 247 places, the value would end `...3840`.

The authors' `code/extrapolate_v2_certified.py`, run exactly as in REPRODUCE section 3 (I wrote the n ≤ 333 subset into my scratch folder, not into the claim folder):
- **n ≤ 333:** it reports best agreement at m = 118, with blocks 96..214 and 215..333 agreeing on 247 decimals. The printed 247-decimal string is byte-identical to `object/beta_decimals_247.txt`. Condition (b) is met with 50/50 digits.
- **n ≤ 400:** m = 151, blocks 97..248 and 249..400 agree on 298 decimals. That string starts with all 247 claimed decimals, which is condition (c), +20.1%. My own n ≤ 400 blocks give the same result.
- **Determinism:** two independent runs of each input produced byte-identical output.

Criterion check:
- **D = 247.** D >= 60 is met. D > 50, the b-file count in `record/`, is met. I did not re-fetch OEIS live or rerun the literature search; that is not a reproduction task and I had no network. The recorded reverted extension had 107 digits, which is below 247.
- **(a)** Two determinations from disjoint ranges of n agree on 247 decimals: reproduced.
- **(b)** The first 50 decimals equal the b-file digits for indices 0..49, with offset 0 meaning the first decimal: reproduced independently.
- **(c)** Stable when nmax goes from 333 to 400: reproduced.
- **Every E_2n used is certified:** A2, all rows.

Rows used:
- the n ≤ 333 claim uses 96..333;
- the n ≤ 400 witness uses 97..400;
- all of them are inside the 400 rows I verified in full.

### A5. Authors' cold re-solver
I ran the documented `code/certify_ladder_v2.py 1-4 120 0 - --certs=<scratch>`. It exits 0 and gives E_1 = 0.125 exactly. Its DPS-120 brackets for rows 1–4 contain the shipped DPS-450 brackets. I did not re-solve rows at DPS 450.

## B. Does the package as written support reproduction? YES, with minor defects

All documented commands work: the sha256 loop, the n ≤ 333 filter, the extrapolation, and the 1–4 cold re-check. The field specification in REPRODUCE section 2 is accurate on all the points that matter: Chebyshev basis, points in s, root intervals of g', and exact mantissa/exponent pairs. Following it, I built a working checker on the first attempt. The problems I found:

1. **Wrong "misreading signature".** CLAIM.md item 3 and REPRODUCE section 2 say that reading row 1 as ascending powers of t, with points in t, gives `0.625, 0.375, 0.125`. That reading actually gives `0.625, 0.168, 0.125`. The quoted 0.375 is what you get from `p(t) - t`. The qualitative point still holds: all three are positive, with no alternation. But a careful checker reproducing the diagnostic will not get the stated middle number. Fix the number.
2. **Wrong solver named for the re-checker.** REPRODUCE says `certify_ladder_v2.py` "drives ... `code/remez4.py`". Its default is `--solver=remez3`, and the documented command prints "solver remez3". The shipped rows record `"solver": "remez4"`. Regenerating them needs `--solver=remez4`, which is not documented. Fix the text or the command.
3. **False "worst relative width" line.** `extrapolate_v2_certified.py` ends by printing "worst relative width over the rows used: 0.000e+00". That is false; the true value is about 4e-442. It comes from a float underflow of a value near 1e-442. It is cosmetic, but it is a false line in the evidence output.
4. **Row 1 points quoted differently.** REPRODUCE quotes row 1's points as `["0","0.5","1"]`, but the file stores `["0.0","0.5","1.0"]`. The values are equal, so this is harmless.
5. **The script's own condition (c) is a different test.** On the n ≤ 333 input, the script's "condition (c)" compares nmax 277 against 333, which is not the 333→400 test the claim relies on. REPRODUCE section 4 does say the witness is the separate n ≤ 400 run, so following REPRODUCE is not misleading, but the script's "(c) MET" line on the 333 run is not that witness.
6. **Missing n = 0 row.** There is no n = 0 row. This is disclosed. It does not affect the main claim, since no row below 96 is used. Partial win p1 ("all n <= 200") is therefore short one trivial row: E_0(|x|) = 1/2, which needs no certificate but is not posted. Rows 1..200 all certify with relative width below 1e-440 (A2).
7. **Stale docstring default path.** This is disclosed. Also, `python3` and `/tmp` in the commands are Linux conventions; I used the venv interpreter on Windows.

None of these leads a careful checker to a wrong number, and none blocks reproduction. Items 1–3 should be corrected.

## Scope note (not a reproduction defect)
The 247 decimals are a numerical determination, not a theorem. The enclosures bound arithmetic only, not truncation of the asymptotic model. REPRODUCE section 5 states this plainly, and the bank criterion does not require a proof. Within that scope, every claimed property reproduced from the saved files.

pass: true
