# REPRODUCE skeptic: bernstein-constant-digits (claim_r16)

context: I am a fresh subagent with no prior knowledge of this run. I saw only
`<WORKSPACE>/runs/2026-11-26-1000/claim_r16/` and nothing else in the workspace. I
read no `private/` or `panel/` directory (none exists inside `claim_r16`; I did not look for one
elsewhere). I had no network access, so I could not re-fetch the live comparator. No tool call
of mine was denied by the permission system. All my own files are in
`<SCRATCH>/skeptic_r16_bernstein/`.

## Verdict

**Reproduced.** The folder claims 274 decimals of Bernstein's constant
(`object/beta_decimals_274.txt`, 274 digits after `0.`), produced by exact-rational
extrapolation to `1/n^2 = 0` from pairs of disjoint ranges of de la Vallée Poussin certified
brackets, stable under a strict +20% rise in every block's largest `n`. I wrote my own checker
from the definition before opening `code/`, and with it I verified **all 400 certificate rows
exhaustively** — not a sample — proving `L_cert <= E_2n <= U_cert` rigorously for every row from
the shipped polynomial alone, by de la Vallée Poussin for the lower bound and by Descartes root
counting plus a Markov-bounded Taylor remainder for the upper. I then rebuilt the extrapolation
from scratch in Arb ball arithmetic, feeding it **my own brackets rather than the certificates'
asserted `L`/`U`**, and obtained the claimed 274 decimals exactly, with the three condition (a)
pairs licensing 281, 285 and 279, the three strict condition (c) witnesses licensing 326, 328
and 334 and reproducing all 274, the first 50 decimals matching `record/b073001.txt`, and the
continuation `98567872` the folder predicts. I also reproduced, independently and exhaustively,
the folder's own 637-parity-split enumeration — 637 splits, exactly 82 contradicting — which
`DESIGN_PROVENANCE.md` lists among figures "not reproducible from this folder". Across roughly
120 separate numeric assertions in `CLAIM.md`, `DESIGN_PROVENANCE.md`, `REPRODUCE.md` and
`RESULT_extension_2026-12-02.md` that depend only on rows `n <= 400`, **I found not one
mismatch**. What I could not verify is listed in section 7 and is substantial: the live
comparator (no network), the 1,126,409-pair enumeration whose maximum `M = 4` sets the claimed
*length*, every figure needing rows above `n = 400`, and — by the folder's own statement — the
model-truncation error, which nothing here bounds, so the 274 decimals are an asymptotic
determination and not a theorem. The folder is accurate and unusually candid about every one of
those limits. The defects I found (section 8) are all disclosed by the folder except one, a
write path in `remez3.py`/`remez4.py` that targets the hash-attested folder itself.

## 4. What I read, and in what order

1. `TARGET_STATEMENT.txt`, `CRITERION_full.txt`, `CRITERION_partial_wins.json`,
   `VERIFICATION_METHOD.txt`, `STATUS_SOURCE.txt` — the definition and the bar.
2. `MANIFEST.sha256` (verified: 34/34 OK), `object/certificates.sha256`,
   `object/beta_decimals_274.txt`, `data/b073001.txt`.
3. `PREREG.md`, `PREREG_extension_2026-12-01.md`, `RESULT_extension_2026-12-02.md`.
4. **The data format only** of `object/certs_exact_1-400_dps450.jsonl` — field names, lengths,
   one row's values (`explore.py`), enough to parse it. No author code.
5. **I then wrote my own checker** (`probe.py`, `rowcheck.py`, `rowcheck2.py`) from the
   definition quoted below, and ran it on rows 1–8 and 398–400, before reading anything in
   `code/` and before reading `CLAIM.md`. I derived the Descartes completeness argument myself;
   I discovered afterwards that `REPRODUCE.md` section 2 describes the same argument. My
   `rowcheck2.py` header records the mathematics I built it from.
6. Only then: `CLAIM.md`, `REPRODUCE.md`, `DESIGN_PROVENANCE.md`,
   `record/PUBLISHED_RECORD.md`.
7. Only then: `code/` — and only to check the folder's statements *about its own code*, and to
   run the shipped programs for comparison against results I already had.

I confirm the checker was written and run before I read `code/`, and before I read `CLAIM.md`.
I did not consult `code/` while writing `extrap.py`, `designs.py`, `designs2.py`,
`parity_enum.py` or `split96.py`; the shipped programs were run afterwards, and agreed.

## 5. The definition I worked from, and the checker I built

Quoted verbatim from `TARGET_STATEMENT.txt`:

> Let E_m(|x|) be the error of the best uniform approximation of |x| on [-1,1] by real
> polynomials of degree at most m. Bernstein (Acta Math. 1913/14) proved that
> beta = lim_{n -> inf} 2n E_{2n}(|x|) exists […]

and from `PREREG.md`:

> **The quantity.** beta = lim_{n->inf} 2n E_{2n}(|x|), with E_{2n}(|x|) = E_n(sqrt t) on [0,1]
> under t = x^2. Indexing is fixed here and will not be reinterpreted later: the limit is taken
> over **even** degrees 2n in x, equivalently degree n in t, and the factor is **2n** (the
> degree in x), not n. Anchor that pins it: E_1(sqrt t) = 1/8 exactly, so 2n E_{2n} = 1/4 at
> n = 1.

From that alone: `|x|` is even, so the minimiser of degree `2n` is even, `p(x) = q(x^2)` with
`deg q <= n`, and with `u = x`, `t = u^2`,

    E_{2n}(|x|) = min_{deg q <= n} max_{u in [0,1]} | u - q(u^2) |.

A row supplies one particular `q` (Chebyshev coefficients `c_k` in `T_k(2t-1)`), `n+2` claimed
alternation points `u_i`, `n` claimed critical-point intervals in `u`, and a dyadic bracket
`[L, U]`. Because *any* `q` gives a valid two-sided bound, I used the printed (possibly rounded)
`q` throughout, which is sound and conservative. My checker (`rowcheck2.py`) proves, per row, in
python-flint Arb ball arithmetic at `prec_bits + 600` bits (651–892 decimal digits):

1. **Lower bound (de la Vallée Poussin).** `g(u) = u - q(u^2)` evaluated at the `n+2` stated
   points; if no value's ball contains 0 and the signs strictly alternate, then
   `E_{2n} >= min_i |g(u_i)| =: Ldvp`. Row passes if `L_cert <= Ldvp`.
2. **Completeness of the critical set (Descartes).** `g'(u) = 1 - Q(u)` with `Q(u) = 4u·P(u^2)`
   and `P(s) = (dq/dy)(2s-1)` of degree `n-1`. `Q` is odd, so `g'` has coefficient sequence
   `+1, -4p_0, -4p_1, …, -4p_{n-1}` in powers of `u`: at most `n` sign changes, hence at most
   `n` positive roots. I computed the `p_j` in Arb by exact Chebyshev→monomial recurrence and
   required every sign to be strict; all 400 rows gave exactly `n` sign changes.
3. **Enclosure of `n` critical points.** Each stated root interval checked ordered, disjoint,
   strictly inside `(0,1)`, and carrying a strict sign change of `g'` at its endpoints. With (2)
   that is every critical point of `g` in `(0,1)`.
4. **Upper bound.** `sup_{[0,1]}|g|` is attained at `u = 0`, `u = 1`, or an interior critical
   point. For each root interval `[lo,hi]`, midpoint `m`, half-width `w`:
   `|g(u)| <= |g(m)| + |g'(m)|·w + B2·w^2/2` with `B2 = M·(2n)^2((2n)^2-1)/3` the Markov bound and
   `M = 1 + sum_k |c_k| >= sup_{[-1,1]}|g|`. (My first attempt evaluated `g` over the interval
   ball directly; the Clenshaw recurrence inflates a non-degenerate input radius by ~2 per step,
   giving a bound loose by ~1e-409 relative at `n = 400`. The midpoint-plus-remainder form is
   tight.) Row passes if `Usup <= U_cert`.
5. **The bracket itself**, in exact `fractions.Fraction` arithmetic: `L = mantissa·2^exp`,
   `L <= U`, `(U-L)/L < 1e-60`, the `clears_1e-60` flag consistent with that, `verdict PASS`,
   `solver_converged`, `exact_recheck.ok`, and `L_rounded_down <= L`, `U_rounded_up >= U`.

Each row also emitted **my own** bracket `[Ldvp - 1e-500, Usup + 1e-500]` as an exact integer
over `10^520`. Those, and not the certificates' `L`/`U`, are the inputs to my extrapolation
(`extrap.py`): `f(n) = 2n·E_{2n}`, `z = 1/n^2`, Lagrange value at `z = 0` with exact weights
`w_i = prod_{j!=i} n_i^2/(n_i^2 - n_j^2)`, each `f(n_i)` entered as a ball covering
`[2 n_i L_me, 2 n_i U_me]`, summed in Arb at 6000–7000 bits. Arb is rigorous, so the printed
enclosure is a rigorous enclosure of the Lagrange value. I also wrote an independent Remez
exchange solver (`remez_mine.py`, mpmath) that never reads a certificate row.

I validated the model empirically before using it: blocks `2-12`, `2-22`, `10-40`, `10-60`
extrapolated in `1/n^2` give `0.28016949902386768…`, `…913303643649112…`,
`…91330364364912306720000424821398123581…`, `…9024821398123613931242539678392299247257…`,
converging onto the published value. The `1/n^2` model is therefore confirmed from the data, not
assumed from the folder.

## 6. Every property and figure I verified independently

**Integrity.** `sha256sum -c MANIFEST.sha256`: 34/34 OK, before and after all my work.
`object/certificates.sha256` has exactly 2 lines and covers only the two object files; run from
`object/` it fails with `No such file or directory`, as `CLAIM.md` says.
`record/b073001.txt` and `data/b073001.txt` are byte-identical, 291 bytes, sha256
`3743af34dd4e5dec92cdc1b06635eb004a49d4635d3200d5c12444ee075d7db7` — the bytes and digest
`record/PUBLISHED_RECORD.md` records. Its first line is the standard OEIS auto-generated header
`# A073001 (b-file synthesized from sequence entry)`; 50 terms at indices 0..49. No `.p` or
`.pickle` file exists in the folder.

**The certificate object, exhaustively (all 400 rows, `rows_a/b/c.jsonl`, `aggregate.py`).**

| property | result |
|---|---|
| rows present, ascending, one per `n` | 400, `n = 1..400`, no gaps, no duplicates |
| `len(coefficients) == n+1`, `len(points) == n+2`, `len(root_intervals) == n` | 400/400 |
| `points[0] = 0`, `points[-1] = 1`, strictly increasing inside `[0,1]` | 400/400 |
| strict alternation of `g` at the `n+2` points (no ball containing 0) | 400/400 |
| **`Ldvp >= L_cert`** (dVP lower bound valid) | **400/400** |
| Descartes sign changes `== n`, no indeterminate sign | **400/400** |
| strict sign change of `g'` in each root interval (`n` of them) | **400/400** (1 degenerate interval, `n=1`, where `g'(1/2)=0` exactly) |
| **`Usup <= U_cert`** (rigorous sup over all extrema) | **400/400** |
| `L <= U`, exact `(U-L)/L < 1e-60` | 400/400 |
| `clears_1e-60` flag consistent with exact arithmetic | 400/400 |
| `verdict PASS`, `solver_converged`, `exact_recheck.ok` | 400/400 |
| my own bracket intersects the certified one | 400/400 |
| `relative_width` field reads exactly `0.0` | **400/400** (true widths ~1e-441) |
| widest exact relative width | **`4.173764579E-441` at `n = 149`** — the figure `CLAIM.md` and `REPRODUCE.md` give, to every printed digit |

So `p1`'s substance holds for all `n <= 200` and in fact for all `n <= 400`: every row carries a
two-sided dVP bracket of relative width far below `1e-60`, and every row is recheckable from the
posted points and coefficients alone. `VERIFICATION_METHOD.txt` asked for 10 random rows; I did
400, and the rigorous upper bound is a root-count argument, not a subdivision, because
subdivision cannot reach `1e-446` (I estimated ~1e35 subintervals would be needed).

**Anchors.** `n = 1`: `L = U = 1/8` exactly, `coefficients = ['0.625','0.5']` giving
`q(t) = t + 1/8`, `points = 0, 1/2, 1`, `g = ±1/8` alternating — so `E_2(|x|) = 1/8` and
`2n E_{2n} = 1/4` at `n = 1`. `CLAIM.md`'s four-reading table at "Five facts about the object"
is correct in every cell: I reproduced `+0.1250,-0.1250,+0.1250` (Chebyshev/`s`),
`+0.6250,+0.2500,+0.1250` (powers/`s`), `+0.1250,-0.0821,+0.1250` (Chebyshev/`t`) and
`+0.6250,+0.1679,+0.1250` (powers/`t`).

**My own Remez, independent of the rows.** Agreement with the certified `L`, limited by my own
working precision, not by any disagreement: `n=1` 1.3e-144, `n=2` 2.1e-141, `n=3` 2.2e-141 (at
`mp.dps=140`); `n=5` 2.5e-161, `n=8` 1.0e-160, `n=12` 1.7e-160 (at `mp.dps=160`). At `n = 20` my
exchange loop failed to converge (my crude finite-difference second derivative), so this
cross-check covers small `n` only. It is redundancy: the dVP + Descartes verification above
needs no solver.

**The claimed value.** `object/beta_decimals_274.txt` holds exactly 274 decimals. Its first 50
match `record/b073001.txt` digit for digit, and its first 46 match the Varga–Carpenter string
quoted in `TARGET_STATEMENT.txt`. Digits 263–272 are `3276809997`, as `DESIGN_PROVENANCE.md`
says. Digit 274 is `6`.

**My extrapolation, from my own brackets** (`extrap.py`, `designs.py`, `designs2.py`):

| design | my pins | my licence | my "correct to" (vs the 334 witness) | folder |
|---|---|---|---|---|
| `10-214 \| 215-333` (205+119) | 367/345 | **281** | 281, overclaim 0 | 281 ✓ |
| `40-220 \| 221-333` (181+113) | 365/348 | **285** | 285, overclaim 0 | 285 ✓ |
| `80-230 \| 231-333` (151+103) | 363/352 | **279** | 279, overclaim 0 | 279 ✓ |
| three pairs' mutual agreement | | **279** | | 279 ✓ |
| `10-257 \| 258-400` (248+143) | 351/326 | **326** | all 274 reproduced | 326 ✓ |
| `40-264 \| 265-400` (225+136) | 349/328 | **328** | all 274 reproduced | 328 ✓ |
| `80-276 \| 277-400` (197+124) | 346/334 | **334** | all 274 reproduced | 334 ✓ |
| `97-248 \| 249-400` (the 298 reference) | 357/323 | **298** | agrees with all 274 | 298 ✓ |
| the two references' mutual agreement | | **298** of the shorter's 298 | | 298 ✓ |

All six condition (a) blocks agree with the claimed string on **all 274** decimals and continue
`98567` (digits 275–279) — exactly the continuation `CLAIM.md` states. Decimals 275–282 from the
strongest pair are `98567872`, the string the shipped program prints. Digit 275 is `9`, so a
checker that *rounds* to 274 places gets `7` where the claim truncates to `6`; the folder states
this and it is correct.

**Every named design I could test, scored against the 334-decimal witness `80-276 | 277-400`.**
All of these reproduce the folder's figures exactly (licence / correct-to / overclaim / first
clashing decimal):

- margin witnesses: `38-233|234-348` 307/303/**4**; `50-232|233-345` 303/299/4;
  `114-257|258-365` 301/297/4; `59-92|93-121` 87/82/**5**; `32-112|199-242` 147/140/**7**;
  `82-157|196-251` 174/167/7; `90-99|221-228` 41/32/**9**.
- contradicting pairs: `215-313|314-400` 267/266, wrong at 267; the ten adjacent pairs
  `44-211|212-314`, `48-212|213-315`, `65-217|218-319`, `67-218|219-320`, `80-223|224-324`,
  `118-244|245-342`, `129-251|252-348`, `142-260|261-356`, `152-267|268-362`, `164-276|277-370`
  each licensing 274 and wrong at **274**; `36-209|210-312` 274/272, wrong at 273; gapped
  `9-207|311-400` 276/272, wrong at 273; gapped `100-228|239-333` 266/265, wrong at 266.
  Their 274th decimals are `4,5,4,5,3,5,4,5,4,5` — the set **{3,4,5}** against the claim's `6`,
  exactly as `CLAIM.md` says.
- just outside the claim: `118-245|293-385` and `87-228|305-396` each licence 279, wrong at 276,
  overclaim 4; `75-222|223-324` 278, wrong at 276; `93-231|232-332` 277, wrong at 276;
  `151-267|310-400` 276, wrong at 275; `56-215|216-318` and `100-234|235-334` each 276, clash at
  **275** — the two pairs that withdrew the "at its last decimal" clause; `10-211|232-333` 279
  but correct only to **277**.
- condition (c) steps on the seven testable contradicting pairs: `44-254|255-377` 327,
  `48-255|256-378` 327, `65-261|262-383` 327, `67-262|263-384` 328, `80-268|269-389` 328,
  `36-251|252-375` 328, `100-274|287-400` 319 — all seven licence 319–328 and then agree with
  all 274. `26-170|171-254` licences 222 and is wrong at 221; its step `26-204|205-305` licences
  267 and is still wrong, at 267.
- `96-232|233-333` licences **275** and agrees with all 274; `96-214|215-333` licences 247;
  `120-240|241-333` licences 261; both fall short and contradict nothing they determine.
- single blocks (`DESIGN_PROVENANCE.md` section 4 item 1): `96-214` pins **371**/correct 247;
  `215-333` pins **345**/correct **305**; `10-214` 367/281; `80-230` 363/283; `231-333` 352/279;
  the parity blocks of `[96,333]` pin **384** and are correct to **276**. Every figure matches,
  including the non-monotonicity the folder admits.
- the whole `DESIGN_PROVENANCE.md` section 3 survey table — all sixteen rows, licences
  276/277/209/274/273/247/274/265/281/285/279/261/265/242/222/199 and the overclaims
  0/+1/0/0/0/0/0/0/0/0/0/0/+1/0/+2/0 — reproduces exactly, including that `comb runs of 7` and
  `shells 96-155+274-333|156-273` reach the claim exactly at 274, and that parity `217-400`
  contradicts at 265 and parity `261-400` at 221.
- the parity-block offsets `DESIGN_PROVENANCE.md` calls "a descriptive statistic, never coded":
  the two parity blocks of `[96,333]` sit **−0.158405** and **−0.519642** units of `1e-276` from
  the `80-276 | 277-400` determination — the folder's `0.158` and `0.520`, both on the same
  (low) side.

**Two exhaustive enumerations I did verify, one of which the folder calls unreproducible here**
(`parity_enum.py`, `split96.py`):

- Parity splits with `hi in {333,400}`, `lo >= 10`, both blocks `>= 20` values: **637 splits**
  (285 at cap 333, 352 at cap 400) — the folder's count. Exactly **82 contradict** the claimed
  274 — the folder's count, which `DESIGN_PROVENANCE.md` lists among "figures no shipped program
  prints […] not reproducible from this folder". Their licences run 83–267, so none reaches the
  claim's weakest leg of 279. The fifteen splits `CLAIM.md` names as strict-step survivors all
  contradict, licensing **94 to 166** ("between 94 and 166"), and each is wrong at its own last
  licensed decimal or the one before. `[114,333]`, `[122,333]`, `[130,333]` are wrong at 267,
  263, 258. The highest licence over all 637 is **354**, reached by exactly **7** designs
  (`lo = 15..21`, cap 400) — the folder's "354 […] with 7 designs tied" — and none of the seven
  contradicts. `[357,400]` has 22 values per block.
- Adjacent splits `96-s | (s+1)-333` with both blocks `>= 20` values, all 199 of them: the best
  is **`96-232 | 233-333` at 275**, uniquely, and it agrees with all 274; **none** of the 199
  contradicts. (This is the `a = 96, b = 333` sub-family only; see section 7.)

**The folder's statements about its own code.** All nine AST lineage checks in `REPRODUCE.md`
section 3 print `True` (`ast_check.py`). `extrapolate_disjoint_2026-12-03.py`, `-03b.py` and
`-03c.py` print **byte-identical** stdout, and the claim program is byte-identical across two
runs — determinism as promised. Its output reproduces my own numbers in every field and prints a
274-decimal value identical to `object/beta_decimals_274.txt`.
`measure_overclaims_2026-12-03c.py` prints the whole overclaim table I had already computed,
hard-codes `M = 4` at line 323 with the disclaiming line immediately after, and exits
`duplicate row n=400` when I fed it a file with a duplicated row — the documented hard error.
`design_survey_2026-12-01d.py` reproduces the section 3 table and does raise `IndexError` with
no arguments. `extrapolate_v2_certified.py` reports `best agreement at m = 151`, blocks
`97..248` and `249..400`, 298 decimals, and closes with `worst relative width […] 0.000e+00`.
`extrapolate_parity_2026-12-01.py` prints parity `[96,333]` pinning 384/384 and agreeing on 276,
and the parity condition (c) figures 339/338/333/313/278. `certify_extrema_v2.py` does use
`g(s) = s - p(s^2)`, the negation of the documents' convention — which is the convention I had
independently chosen. `remez4.py --audit` fails with `ModuleNotFoundError: No module named
'remez4_flint'`, as disclosed. The cold rebuild
`certify_ladder_v2.py 1-4 120 0 - --solver=remez4` gives four `PASS` rows, `rel width 0.000e+00`
on row 1, `E_1 in [0.125…, 0.125…]` as a zero-width bracket, `backend int`, and brackets that
overlap the shipped ones to all 70 printed decimals.

**Arithmetic and external checks.** `333 × 1.2 = 399.6`, so 400 is the smallest admissible cap;
`214→257` is +20.09%, `220→264` and `230→276` are exactly +20%, `333→400` is +20.12%. The float
gate: `(1.2).as_integer_ratio() == (5404319552844595, 4503599627370496)`, **not** `(6,5)`;
`264/220 == 1.2` and `276/230 == 1.2` as doubles, and `264/220 < 1.2` is `False` — so
`DESIGN_PROVENANCE.md` is right that the two boundary witnesses pass by equality and the code
comment's stated reason is wrong. The ten per-length counts 1,508 … 909 do sum to **16,328**.
`279 − (1+M)` gives 274, 273, 271, 269 for `M = 4, 5, 7, 9`. The three condition (a) pairs' lower
blocks do share exactly rows `80-214` and their upper blocks do nest. `477` rows for `n=10..486`;
`405/333 = 1.216216…` giving split points 260, 268, 280 and witness splits 312, 322, 336 and
486 — all as pre-registered. The Zenodo enclosure
`0.280169499016595460711186 <= beta <= 0.28016949904799999998` has exact width
`3.1404539268814e-11` (the folder's `3.140454e-11`), a common prefix of exactly **10** decimals,
and the claimed 274-decimal value lies strictly inside it. `274 − 107 = 167`.

## 7. Everything I could not verify, and why

1. **The live comparator, and the literature search.** `CRITERION_full.txt` requires `D` to
   exceed the digit count of A073001 "re-fetched live" and of any published value from a
   literature search "re-run immediately before claiming". I have **no network access**. I
   verified only that the saved b-file carries 50 terms and matches the digest
   `record/PUBLISHED_RECORD.md` records, and that the folder records four fetches (two of them
   reviewers') all returning 50 terms, the latest 2026-12-03. Today is 2026-12-05. Whether the
   comparator still stands at 50 is **unchecked by me**.
2. **The 1,126,409-pair enumeration and `M = 4`'s maximality.** The claimed *length* is
   `274 = 279 − (1 + M)` with `M = 4` taken as the worst overclaim over every adjacent pair of
   blocks of `>= 8` nodes with `n <= 400` licensing `>= 240` (77,421 blocks). I did not run that
   search — it needs ~80,000 block extrapolations, days of compute here — and the folder states
   plainly that it never ran it either and that no shipped program can. I confirmed the *value*
   of the overclaim on the pair that attains it (`38-233|234-348`, 4) and on the witnesses for
   `M = 5, 7, 9`, but **not that any of the four is a maximum**. Likewise the counts 907, 0,
   2,454/2,481, 1,535/1,562 and the 27 clipped pairs: unverified. On the folder's own account
   "the claimed length rests on an enumeration this folder does not ship" — which is true, and
   is the single largest thing I could not check. Note the direction: a larger `M` would make the
   claim *less conservative than advertised*, while condition (a) is satisfied at 274 by pairs
   licensing 279, 281 and 285 regardless of `M`.
3. **Everything needing rows above `n = 400`.** Rows `401..486` are not in this folder. So:
   `213-315|316-405` (licence 275, wrong at 274) and `177-286|316-405` are **untestable here** —
   my checker reports exactly that; the 14,489-pair enumeration and its 909 at length 274; the
   second `+20%` step licensing 303/305/311; the condition (c) verdicts for the seven
   contradicting pairs needing `n = 411..480`; the strict-step survival of the 15 parity splits
   (needs rows 401 and 480); the cap-486 figures 30,800 / 16,311 and `42-210|333-420` at licence
   277; and every figure in `RESULT_extension_2026-12-02.md` sections 2 and 5. All of these are
   listed in the folder's own canonical table of unreproducible figures, and that table is
   accurate as far as I can tell.
4. **The reviewers' measurements**: 239/300 and 227/300 interleavings, 0/509, 37/509, 3,243, the
   16,950-pair grid and its sixteen, 5,410,240, 4,548 (and the later 6,358 / 140 correction),
   1,588, 354, 283/624, 12,347 / 168 / licences 54–228, the Spearman figures. None is
   reproducible from the folder and none is claimed to be.
5. **"No adjacent pair licensing 276 or more contradicts these digits."** Unverified as a
   universal statement. I found no counterexample in the two populations I enumerated
   exhaustively (637 parity splits; 199 adjacent splits of `[96,333]`), and no contradicting
   design I tested licences more than 279.
6. **"Over every split with `96 <= a, b <= 333` the best adjacent pair is `96-232 | 233-333`."**
   I verified this exhaustively only for `a = 96, b = 333` (199 designs). The full three-parameter
   family is ~2.2 million designs over ~28,000 distinct blocks — out of budget. **A sample is a
   spot check; I state plainly that I did not establish the wider claim.**
7. **`remez4.py`'s bit-for-bit audit** against `remez4_flint`, and its speed figures: not
   checkable, because `--audit` cannot run here. Disclosed in `REPRODUCE.md`.
8. **The 107 reverted OEIS digits.** `record/PUBLISHED_RECORD.md` discloses that the 274
   decimals agree with all 107 of them. No network, so unverified.
9. **The model-truncation error — the load-bearing one.** The enclosure my code and theirs
   compute bounds *arithmetic amplification only*. Nothing in this folder, or known to the
   folder, bounds the error of truncating the `1/n^2` expansion; the fitted coefficients grow
   like `(k!)^2`, so no contour bound exists. My own `10-60` block illustrates the gap starkly:
   it *pins* 422 decimals and is correct to about **72**. The 274 decimals are therefore an
   asymptotic determination supported by conditions (a) and (c), **not a theorem**. The strongest
   rigorous enclosure cited certifies ten decimals. The folder says all of this itself, in
   `CLAIM.md` "Scope of the claim" and `REPRODUCE.md` section 5, and is right to.
10. **Independence of method.** The two determinations in each pair share one solver, one
    certifier, one extrapolator and one model, differing only in which rows they use. The
    criterion names that as an example of condition (a), so the claim meets the bar it is
    measured against; it does not meet the criterion's other example (two Remez
    implementations). My own Remez covers only `n <= 12` and so does not supply that either.
11. **The 274 ranges were chosen after their digit counts were known.** `PREREG.md`
    pre-registers the design *class*, not the ranges. That cannot be repaired by rechecking and
    it is not a reproduction failure; I note it because it bounds what my reproduction means.

## 8. Every defect I found

**1. `p1` is not literally satisfied: there is no `n = 0` row.** — *material but changes no
number.* `PREREG.md` line 49: "p1 is met when the table covers every `n <= 200`".
`object/certs_exact_1-400_dps450.jsonl` starts at `n = 1`, so `E_0(|x|)` is not tabulated.
`E_0(|x|) = 1/2` exactly and needs no certificate, and `CLAIM.md`'s "Coverage note" discloses the
omission in those words. The **full** criterion is unaffected: it names no range and no width.

**2. `remez3.py` and `remez4.py`, run as their own usage lines document, attempt to write inside
the hash-attested claim folder.** — *material but changes no number.* **This is the one defect I
found that the folder does not disclose anywhere.** `remez4.py` line 274 sets
`RUN = os.path.dirname(HERE)` — the claim folder — and its `__main__` sets
`OUT = os.path.join(RUN, "result", "ladder_remez4.tsv")` (or
`ladder_remez4_n{NMAX}_dps{DPS}.tsv`), then calls `ladder(..., rowfile=OUT)`, which does
`open(rowfile, "w")` unconditionally at line 656. `remez3.py` line 182–183 does the same with
`result/ladder.tsv`. There is **no `os.makedirs` anywhere in `code/`**, so with no `result/`
directory present the write raises `FileNotFoundError` and nothing is created — which is why the
folder is still intact. I deliberately did **not** execute either file, to avoid any chance of
touching an attested object; this finding is from reading the code. `REPRODUCE.md`'s determinism
section names both files as part of the certifier chain and says nothing about this. A reader who
runs `remez4.py 60 100` as its own docstring instructs, in a tree that happens to have a
`result/` directory, writes into the attested folder and invalidates its manifest.

**3. `extrapolate_disjoint_2026-12-03c.py` lines 107–110 give a false reason for a float gate's
behaviour.** — *material but changes no number.* It says the two boundary witnesses pass
`rA < 1.2` "because 264/220 and 276/230 are exactly representable ratios of small integers".
Verified false: `1.2` as a double is `5404319552844595/4503599627370496`, not `6/5`;
`264/220 == 1.2` and `276/230 == 1.2` are `True`, and `264/220 < 1.2` is `False`. The gate is
passed by equality, not representability. The conclusion is right. Disclosed and corrected in
`DESIGN_PROVENANCE.md`'s opening note.

**4. Four stale statements survive in shipped programs, all verified present at the cited
lines.** — *material but changes no number* (each is corrected in the documents, under the
folder's stated rule that a program is shipped unedited).
(a) `extrapolate_disjoint_2026-12-03c.py` lines **52** and **87** and
`extrapolate_disjoint_2026-12-03b.py` lines **49** and **72** give the adjacent threshold as
"275 or more"; the true threshold holding at both caps is 276, because `213-315 | 316-405`
licences 275 and is wrong at decimal 274.
(b) `extrapolate_disjoint_2026-12-03c.py` lines **96–99** say the rows the step needs "do not
exist" and that "a pre-registered attempt to build them failed" — contradicting
`RESULT_extension_2026-12-02.md` section 1, shipped beside it, which reports rows `401..486`
built and passing. What failed was that attempt's *claim*, not its ladder.
(c) `extrapolate_disjoint_2026-12-03c.py` lines **39–43** say "the largest overclaim is 4" with
no population named; it depends entirely on which pairs are counted (4 / 5 / 7 / 9).
(d) `measure_overclaims_2026-12-03c.py`'s closing summary repeats both the "rows do not exist"
error and the "already reaching `n = 400`" boundary error, while its own per-pair lines print 411,
418, 428, 435 and 444. I read its per-pair lines, as instructed.

**5. `design_survey_2026-12-01d.py`'s output is stale in three places.** — *material but changes
no number; disclosed.* I confirmed all three: it still labels parity `96-333` `<- THE CLAIM`; its
condition (c) block is the superseded parity one (339/338/333/313/278); and its closing paragraph
still prints the withdrawn "0 in 509 pairs of disjoint ranges" and the withdrawn 239/300
comparison as current.

**6. `extrapolate_parity_2026-12-01.py`'s closing note draws an invalid inference.** — *material
but changes no number; disclosed.* I ran it: it prints "the first block's next determined
decimals are 409…, so decimal 276 of the claim is a truncation. Rounding would alter it and
disagree with the second block." A leading `4` means rounding to 276 places would **not** alter
decimal 276. `REPRODUCE.md` flags exactly this.

**7. `relative_width` and `exact_recheck.relative_width` read `0.0` in all 400 rows.** —
*material but changes no number; disclosed three times.* Verified in 400/400. Genuine only at
`n = 1`; a double-precision underflow of ~1e-441 in the other 399. The same underflow appears in
`extrapolate_v2_certified.py`'s closing `worst relative width […] 0.000e+00`, which I reproduced.
A checker reading those fields as a width, or `0.0` as "exact", would be wrong; the exact fields
are the mantissa/exponent pairs, and `REPRODUCE.md`'s recomputation one-liner reproduces
`n = 149 4.173764579E-441` exactly.

**8. `design_survey_2026-12-01d.py`'s `pins` column is the minimum of the two blocks' pinned
counts and does not say so.** — *minor wording.* It prints `345` for contiguous halves
`96-214|215-333` while `DESIGN_PROVENANCE.md` section 4 quotes `96-214` as pinning `371`. Both
are right under their own convention; nothing in the survey's header or legend distinguishes
them, and a reader comparing the two tables will see an apparent contradiction.

**9. `PREREG.md` cites five files that are not in the folder**, and `data/b073001.txt` is a
byte-identical duplicate of `record/b073001.txt`. — *minor wording; disclosed* in
`REPRODUCE.md`'s "three things a reviewer will trip on". Nothing in the claim depends on the
five.

**10. `RESULT_extension_2026-12-02.md`'s body carries figures its own errata correct** — `D = 320
or 321` (both give 320), "retargeted from 276 to 275" (it was 274), "the largest overclaim ever
measured on this target is 4" (population-dependent), and four file paths that are not in the
folder. — *minor wording; self-corrected* in section 8 of that same file, with the reason for
leaving the body as dated. The arithmetic of the correction checks out: `M = 9` narrows the
acceptance-3 gap from 19 to 14, not widens it.

I found **no defect that changes a claimed number**, and no mismatch between any figure in the
folder that depends only on rows `n <= 400` and my own independent computation of it.

## 9. Sandbox and folder cleanliness

**The claim folder is unchanged.** `sha256sum -c MANIFEST.sha256` reports 34/34 `OK` after all
my work, exactly as before it. `find .` returns the same 35 files and 5 directories as at the
start: no `__pycache__`, no `result/`, no `out/`, nothing new. I ran every Python invocation with
`-I -B` and set `sys.dont_write_bytecode = True` at the top of every script of mine; I passed
absolute paths and ran from my own directory, never from inside the claim folder, and directed
every program's output into my scratch (`--certs=` to my own `out/`, no third argument to the
extrapolators so `OUT` stayed `None`). I deliberately did not run `remez3.py` or `remez4.py`
without `--audit` (see defect 2). I loaded no `.p` or `.pickle` file; the folder contains none. I
opened no `private/` or `panel/` directory.

**My sandbox** holds only my own files, in
`<SCRATCH>/skeptic_r16_bernstein/`
(910 KB: 13 scripts, their outputs, `rows_a/b/c.jsonl` with my own per-row brackets,
`par333/par400a/par400b.jsonl`, and `out/recheck.jsonl` from the cold rebuild). I deleted the
one large derived file I made. I started three to four processes of my own at a time and stopped
only tasks I had started myself; I did not touch the unrelated long-running job.

pass: true
