# REPRODUCE review of claim_r13 (274 decimals of Bernstein's constant)

context: a fresh, independent Claude subagent context, spawned for this review with its own tool
access (file reads, a Python venv with python-flint). I share no memory with the claimant's
session or with earlier panels. I read nothing in `panel/` other than writing this file, no
`claim_r1*` folder other than `claim_r13`, and not the run's `LOG.md`. Outside `claim_r13/` the
only file I read is `logs/certs_ext_401-486_dps450.jsonl`, the extension rows that CLAIM.md
itself cites. No tool call was denied. I took no outward action.

## Folder integrity

- Whole-folder hash at start: `540aad2aa38a344ed71584e31885bc56282148feedfa373178cf5a11ecd90ce6`,
  matching the expected value. At end: see the last section. Nothing was written into `claim_r13/`.
- `sha256sum -c MANIFEST.sha256`: all 34 entries OK. The folder holds 35 files, so the manifest
  covers everything except itself, as CLAIM.md:457-459 says. `object/certificates.sha256`: both
  entries OK.

## Summary

- **Digits: all 274 reproduce.** My own exact-rational extrapolation, written without reference
  to the claim's code, gives 274 decimals identical to `object/beta_decimals_274.txt`. The first
  50 match `record/b073001.txt`.
- **Certificates: valid.** Every row I checked passes an independent de la Vallee Poussin
  checker, and that checker rejects every negative test. That is **all 400 shipped rows**, not a
  sample, plus extension rows 401, 444, 480 and 486.
- **Attack on the reasoning: failed.** I searched every design in the pre-registered class at
  every licence, up to cap 405 and up to 486 where the step fits. No design both contradicts
  the claimed digits and survives the +20% step. That holds under the claim's own step rule
  and under three looser rules, and positive controls show the search does detect survivors
  when they exist.
- **Thresholds: reproduced exactly.** Every enumeration figure I could re-derive matches, at
  caps 333, 400, 405 and 486.
- **Documents: still internally inconsistent.** The remaining defects sit where the brief
  predicted: statements about what is reproducible, what the claim depends on, and how many
  times a figure was measured. Several sentences were left standing after the thing they
  describe changed. None changes a digit. Three of them misstate the provenance of the
  evidence, so the verdict is `pass: false`.

## 1. The digits, re-derived independently (task 1)

Method: `scratchpad/r13/direct_check.py`, standard-library `fractions.Fraction` only.

- Lagrange weights at x = 0 are built from integer products,
  `w_i = prod_{j!=i} n_i^2/(n_i^2 - n_j^2)`, and I assert `sum w_i == 1`.
- Each `f(n) = 2n E_2n` enters as the exact interval `[2n L_n, 2n U_n]`. The value is
  `L = mantissa * 2^exp`, from `L_man_exp` / `U_man_exp`.
- The enclosure is the sum of min/max of `w_i` times the endpoints. Digits are truncated.
- A "block" pins the decimals on which the truncated lower and upper endpoints agree. A pair
  licenses the common prefix of its two blocks' pinned strings.

A second implementation (`neville_blocks.py`) computes every consecutive block `[a,b]` for
`b <= 486` at once, as an exact Neville tableau at x = 0 using `flint.fmpq`. It uses the fact
that Lagrange weights at a point outside the nodes alternate in sign, which makes the half-width
`sum |w_i| h_i` linear as well. Its pinned counts agree with the direct computation on all 15
blocks I compared. Every count below comes from one of these two implementations, never from
the claim's code.

| item | claimed | mine |
|---|---|---|
| `10-214 \| 215-333` pins / licence | 367/345, 281 | 367/345, **281** |
| `40-220 \| 221-333` | 365/348, 285 | 365/348, **285** |
| `80-230 \| 231-333` | 363/352, 279 | 363/352, **279** |
| three pairs agree with each other on | 279 | 279 |
| 274-decimal truncation equals `object/beta_decimals_274.txt` | yes | **yes, byte for byte** |
| decimals 275-282 | `98567872` | `98567872` (so rounding would give 7, truncation 6, as CLAIM.md:25-28 says) |
| witnesses `10-257\|258-400`, `40-264\|265-400`, `80-276\|277-400` | 326, 328, 334, all agree | 326, 328, 334, **all agree with all 274** |
| reference `97-248\|249-400` | 298 | 298; agrees with the 334 one on all 298 |
| b-file, offset 0,1, first 50 | match | **match** |
| inside Yang's 10-digit rigorous enclosure | yes | yes |

The shipped claim program (`code/extrapolate_disjoint_2026-12-03c.py`), run afterwards, prints
exactly the expected output in REPRODUCE.md:374-384.

**This changes no digit.** The 274 decimals are what the stated method gives from the shipped
rows.

## 2. Certificates (task 2)

Checker: `scratchpad/r13/certcheck.py`, my own code, using python-flint `arb` balls at 6000 bits.

- **Conventions**, re-derived from REPRODUCE.md section 2:
  - shifted-Chebyshev coefficients;
  - `points` are in `s`;
  - `g(s) = p(s^2) - s`.
- **Lower bound:**
  - exactly `n+2` points, strictly increasing, inside `[0,1]`;
  - every `g(s_i)` ball excludes 0;
  - the signs strictly alternate;
  - `|g(s_i)| >= L`, certainly, at every point.
- **Upper bound:**
  - exactly `n` root intervals, with `a_1 > 0`, `b_n <= 1`, strictly ordered and disjoint;
  - each shows a certain sign change of `g'`, computed independently as
    `4 s sum k c_k U_{k-1}(2s^2-1) - 1`; the degenerate interval of row 1 must give an exact zero;
  - Descartes then gives at most `n` positive roots;
  - `sup|g| <= max(|g(0)|, |g(1)|, |g(a_j)| + M2 (b_j-a_j)^2/2)` with the Markov bound
    `M2 = sum |c_k| (2k)^2((2k)^2-1)/3`, and this must be `<= U`.

**Coverage.**

- First a sample: a seeded random draw plus chosen rows, n = 1, 2, 3, 11, 13, 15, 17, 58, 98,
  149 (the widest), 205, 212, 230, 294, 323, 329, 375 and 400. All PASS.
- Then **every row 1..400** of `object/certs_exact_1-400_dps450.jsonl`, on 4 processes
  (`certall_*.log`). **400 of 400 PASS.**
- On every row the margin `(min|g| - L)/L` is positive. Its smallest value is **1.96e-703 at
  n = 396**, which bears out REPRODUCE.md:199-205's "about 1e-703 on the tightest rows" and
  shows 6000-bit balls were sufficient.
- I also checked extension rows **401, 444, 480 and 486** from
  `logs/certs_ext_401-486_dps450.jsonl`. **All PASS.** This gives those four rows the second,
  independent proof that CLAIM.md:248-250 says the extension rows lack.

**Negative tests.** Each was run on n = 2, 3, 17, 149, 230, 294, 323, 329, 375, 400, 401 and 444,
and each was **rejected on every one of those rows**:

| perturbation | rejected because |
|---|---|
| `L` raised by `(U-L)/2` (relative change of about 1e-441) | `min|g| < L` |
| `U` lowered by `(U-L)/2` | sup bound exceeds `U` |
| `U` lowered to `L` | sup bound exceeds `U` |
| one coefficient + 1e-300 | `min|g| < L` |
| points 1 and 2 swapped | not increasing |
| last root interval dropped | interval count |
| ascending-power basis | no alternation |
| points read as `t` | no alternation, or `min|g| < L` on rows 1-2 |

On row 1 the width is zero, so the two `(U-L)/2` perturbations do nothing there and acceptance
is the correct answer. The other perturbations are rejected on row 1 too.

Further checks:

- The widest relative width, recomputed exactly, is n = 149, `4.173764579e-441`, as
  REPRODUCE.md:162 says. Only row 1 has zero width.
- Extension file: 92 lines, 86 distinct rows 401..486, no gaps. Rows 401-406 are duplicated and
  byte-identical. Every row is `verdict PASS`, `clears_1e-60` true, `dps` 450, with `n+1`
  coefficients, `n+2` points and `n` intervals, and `exact_recheck` is `null` throughout. This
  matches CLAIM.md:229-247 and RESULT errata 3.

**No certificate defect found.** This changes no digit.

## 3. Attack on the reasoning (task 4)

**Target.** A design in the pre-registered class (PREREG.md:53-54: two ranges with no shared
`n`, low block below high block, each of at least 20 values) that contradicts the claimed
digits and survives the +20% step.

**What "survives" means here.** The stepped design must reproduce the very digit at which the
design contradicts the claim. That is the weakest possible requirement: it corresponds to a
rival claim truncated at its first wrong decimal, so it gives the attack its best chance.

**Step rule.** The claim's own rule, re-implemented from `measure_overclaims_2026-12-03c.py:352-359`:

- every block's own largest `n` becomes `ceil(1.2 n)`;
- for an adjacent pair, the high block starts one past the new split;
- for a gapped pair, the high block's low edge is scaled by 1.2 as well.

**Method.** A pair contradicts the claim at decimal `c` exactly when both blocks are wrong at the
same position `c` with the same digit. So blocks are grouped by that (position, digit) key.
Survival then reduces to a block-level test: the stepped blocks must carry the same key.

**Results.** 0 survivors everywhere.

| population | contradicting pairs | survive the claim's step |
|---|---|---|
| class, cap 333 (steps stay inside the shipped 400 rows), all licences | 477,135 | **0** |
| class, cap 400, all licences | 795,702 | **0** |
| class, cap 405 (steps inside 486), all licences | 820,890 | **0** |
| class, cap 486, all licences | 1,239,439 | **0** among testable; 417,675 gapped pairs need rows > 486 |
| blocks down to 8 values, cap 400 | 988,482 | **0** |
| adjacent pairs, 8-value floor, caps 333, 400, 405 and 486 | 6,358 / 7,479 / 7,556 / 8,685 | **0** |

- Some stepped designs "still contradict elsewhere": 12,179 gapped pairs plus 189 adjacent pairs
  at cap 405. Not one of them reproduces its own wrong digit.
- The 140 cited at DESIGN_PROVENANCE.md:89-92 reproduce exactly. Their maximum original licence
  is 222 and none reproduces its digit.

**Looser step rules** (`variants.py`, cap 405, all 820,890 contradicting pairs). All give
**0** survivors:

- LOOSE: the criterion's literal words, where only the overall largest `n` rises 20% (the low
  block is unchanged);
- UNIF: every block's own largest `n` rises by any common factor `f` from 1.20 to 2.00;
- KEEPLO: the strict 20% step, but the high block keeps its own low end.

**Positive controls.** I altered one claimed decimal (decimal 60), so that correct designs now
"contradict" the altered string. The same code then reports:

- 174,175 survivors (`variants.py`);
- 850,062 survivors (`gapped.py`);
- 180,352 survivors (`adjacent.py`).

So the zeros above are not a silent failure of the detectors.

**Outside the class**, under the claim's own step rule:

- The five contradicting parity splits all revert:
  - `[114,333]`, `[122,333]` and `[130,333]` under both the loose step to 400 and the strict
    step to 401;
  - `[217,400]` and `[261,400]`, stepped to 480: their stepped licences are 352 and 316, and
    both agree with all 274.
- Every odd-run against even-run interleaved pair up to 486 that contradicts licenses at most
  276.

**Highest-licensing contradicting designs I found.**

- In the class at cap 405, the maximum licence is 276, as CLAIM.md:307 says.
- At **cap 486** a design the folder never names appears: gapped **`42-210 | 333-420`
  licenses 277 and is wrong at decimal 273**. Its step needs rows to 504, so it is
  untestable rather than surviving.
- So the gap between the strongest counterexample and the weakest condition (a) leg (279)
  narrows as the cap grows: 274 at cap 400, 276 at 405, 277 at 486.
- CLAIM.md:306, "No contradicting design, **anywhere**, licenses as much as the claim's own
  weakest leg", is true of everything I could test. It is supported only up to the data's
  cap, which is narrower than "anywhere".

**Higher-licence support.** The claim's three condition (c) witnesses can themselves be stepped
a second time using the extension rows:

| stepped witness | licence | agrees with all 274 |
|---|---|---|
| `10-309\|310-480` | 303 | yes |
| `40-317\|318-480` | 305 | yes |
| `80-332\|333-480` | 311 | yes |

The pre-registered cap-405 pairs (licences 325, 328 and 332) and their witnesses (301, 305 and
309) also agree with all 274.

**Verdict on the attack.** I found **no design that defeats the claim**. Condition (c) does act
as a filter over the whole pre-registered class at every licence, up to the cap the data allows.

**The margin.** Its choice remains a judgment call, and it is disclosed. Over condition (a)'s
own class **with the same `>= 240` licence window** the margin rule uses, the worst overclaim is
**6**: `154-249 | 304-379` licenses 243 and is correct to 237. That would give 279 - 7 = 272.
CLAIM.md's margin table (lines 87-92) does not have this row; it appears only partially, at
CLAIM.md:161-162 ("6, at licence 272", counted among contradicting pairs only). This changes no
digit: no surviving counterexample exists at any candidate length.

## 4. Thresholds against my own enumeration (task 5)

All figures below come from my code (`adjacent.py`, `gapped.py`, `misc_checks.py`). The
reference for "correct to" is the 334-decimal pair `80-276 | 277-400`.

**Reproduced exactly:**

*The adjacent enumeration at cap 400:*

- 77,421 blocks; 1,126,409 pairs licensing at least 240;
- 2,454 overclaiming with 27 clipped (2,481 counting the clipped);
- 935 contradicting the 276-string and 907 contradicting the 274 claim;
- 466,132 licensing at least 276, of which 1,535 overclaim (1,562 with clipped), 16 contradict
  the 276-string and **0** contradict the 274 claim;
- windowed M = 4, with `38-233|234-348` at 307 / 303 among its witnesses;
- the eleven pairs at licence 274, with their 274th digits 3, 4 and 5;
- maximum contradicting licence 274;
- 283 untestable and 624 reverting.

*Other caps and floors, adjacent pairs:*

- Windowed M = 4 at caps 405 and 486.
- At cap 405, `213-315|316-405` (licence 275, wrong at 274) is the **only** adjacent pair
  licensing 275 or more that contradicts. That stays true at cap 486, where none licenses 276
  or more.
- At cap 333: 5,410,240 pairs, 6,358 contradicting, 4,548 contradicting with licence at least
  100, of which 140 still contradict after the step.
- Unwindowed M = 5 at the 20-value floor (`59-92|93-121`, 87 / 82).

*The whole class (gapped pairs allowed):*

- M = 7 (`32-112|199-242`, 147 / 140; `82-157|196-251`, 174 / 167);
- M = 9 with 8-value blocks (`90-99|221-228`, 41 / 32);
- the worst overclaim among contradicting pairs licensing at least 265 is 6, at licence 272.

*The 14,489 population (cap 405, 20-value floor, licence at least 265, clash at most 274):*

- the count, **14,489**;
- all ten per-length counts (1,508 / 1,044 / 6,468 / 927 / 1,073 / 836 / 1,102 / 963 / 1,498 /
  909);
- maximum licence 276;
- the 82-pair set at cap 400: 78 at 275 and 4 at 276, clashing at 272 / 273 / 274 for 3 / 18 /
  61, all gapped, smallest block 90;
- 11 more at cap 405, only one of them adjacent;
- all 14,489 revert; the smallest stepped licence is 314.

*Named pairs:* every named pair and step licence in CLAIM.md and DESIGN_PROVENANCE.md section 2.
That includes the seven stepped licences 319, 325, 326, 327, 328, 328 and 330.

*DESIGN_PROVENANCE.md sections 3 and 4:*

- the whole survey table (parity, mod-4, mod-3);
- the parity overclaim statements at DP:180-185;
- the single-block table at DP:633-639;
- the 0.158 / 0.520 parity offsets: I get -0.1584 and -0.5196 units of 1e-276.

*RESULT_extension:* sections 2 and 5(b)-(c) (pins 350/325, 347/328, 344/332, 331/301, 328/305,
324/309, and the step table).

*Other:* `96-232|233-333` at 275 is the best adjacent pair with `a >= 96` and `b <= 333`.

**Not verified** (randomised or unspecified, so no exact re-run is possible):

- 239/300 and 227/300 interleavings;
- the 16,950-pair grid;
- the 1,588 / ~3,000,000 and 354 / 4,000,000 random gapped samples. My exhaustive gapped
  enumeration supersedes their conclusion (zero survivors), but not their counts.
- the Spearman figures;
- the claim that the 274 decimals agree with all 107 reverted OEIS digits. I did not have those
  digits and did not look for them.

## 5. Internal contradictions and stale statements (task 3)

None of these changes a claimed digit. A, B and C misstate the provenance of the evidence and
are the reason for `pass: false`.

**A. A blanket reproducibility claim contradicted by the same file (material).**

- DESIGN_PROVENANCE.md:297 says "**Every overclaim figure in this section is reproducible from
  shipped code**". The section is section 2, lines 167-538.
- The same file's opening table (DP:30-34) lists section-2 overclaim figures as **not**
  reproducible: M = 5, 7 and 9 and their witnesses (DP:492-494 is in section 2).
- Section 2 also quotes the 2,454 / 2,481 / 1,535 / 1,562 overclaim counts (DP:213-216,
  229-230). DP:70-72 and REPRODUCE.md:610-611 ("None of the five figures is reproducible from
  anything shipped here") attribute these to unshipped enumerations.
- Ten lines later, DP:307-310 itself concedes that "M = 4 as a worst case ... remains a
  reviewer's figure".

**B. The "seven exceptions" list is incomplete, and the sentence it qualifies is false (material).**

DP:18-20 says "Every licensed count, accuracy and overclaim for a named pair in section 2 comes
from `code/measure_overclaims_2026-12-03c.py`", subject to "Seven exceptions" (DP:21-34). That
is false for:

- `213-315 | 316-405` (licence 275, wrong at 274, digit 5, stepped licence 324; DP:386-404);
- `177-286 | 316-405` (licence 276, wrong at 274; DP:394).

Neither is in the program's `NAMED` list (measure program, lines 239-268). Both need row 405,
which is not shipped. Neither is in the exceptions table.

The table also omits other figures the claimant owns that this folder cannot reproduce:

- the 14,489 enumeration with its per-length counts, its 909, its maximum licence and the 82 + 11
  split (DP:436-453; flagged as such only where it is used, at DP:450);
- "Exactly eleven contradicting pairs licensing 275 or more need a row past 400" (DP:390-392);
- the M = 9 witness `90-99 | 221-228` (CLAIM.md:92). It is also missing from REPRODUCE.md:17-20's
  list of unreproduced witnesses. No shipped program names it; I grepped `code/`.

I verified every one of these figures myself, so the figures are right. The provenance
statements about them are not.

**C. "Nothing in the claim depends on any of them" (material).**

- DP:117-119 says this of the attributed, unreproduced figures listed at DP:63-115. That list
  includes the 1,126,409-pair enumeration (DP:70-72).
- But the claimed length is `279 - (1 + M)`, with M = 4 taken as the worst case over exactly
  that enumeration. `measure_overclaims_2026-12-03c.py:323-325` hard-codes `M = 4` and prints
  that it comes "from the exhaustive 1,126,409-pair enumeration, not from this program".
- DP:307-310 says the same.
- So the claimed digit count does depend on an unreproduced figure. I independently confirm
  M = 4, so 274 stands, but the sentence is false.

**D. How many independent measurements, stated three ways.** The figure is "0 adjacent pairs
licensing 276 or more contradict".

- CLAIM.md:254-257 says "measured three times independently". It adds that the file
  "previously said 'twice'" and that both DESIGN_PROVENANCE.md section 2 and "the measurement
  program's own docstring" say three.
- But CLAIM.md:73-75, in the same file, still attributes the 907 / 0 figures to "two later
  panels". So do DP:222 and REPRODUCE.md:509-511 and 617-618 ("a threshold two panels measured
  independently").
- DP section 2 therefore says both two (line 222) and three (line 379).
- The "measurement program", the folder's own term for `measure_overclaims_*`
  (REPRODUCE.md:450, 642; DP:28, 54), says nothing about three measurements; I grepped it.
  Only the claim program's docstring does (`extrapolate_disjoint_2026-12-03c.py:42, 55, 87-88`).

**E. An unflagged retracted statement in the claim's own program.**

- `code/extrapolate_disjoint_2026-12-03c.py:39-43`, which CLAIM.md:35 calls "the whole
  derivation", still reads: "The largest overclaim is 4, not 2: two gapped pairs licensing
  279 ... are wrong at decimal 276 ... Three independent enumerations now agree on M = 4 over
  these rows."
- CLAIM.md:82-84 withdraws "the largest overclaim measured anywhere is 4" as false, and RESULT
  errata 4 does likewise.
- Over "these rows", with gapped pairs allowed, M is 7 (I measured it). The enumeration that
  gave 4 contains no gapped pairs.
- REPRODUCE.md:331-332 and CLAIM.md:271-297 list this file's stale lines as 52, 87 and 96-99,
  and miss 39-43.
- The same docstring (lines 107-110) says the float gate passes because 264/220 and 276/230 are
  "exactly representable ratios". 1.2 is not exactly representable in binary. The gate passes
  because both divisions round to the same double as the literal 1.2 (I checked). That error is
  trivial.

**F. A contradicting-design table that is not complete.**

- CLAIM.md:175-194 says determinations that contradict "are reported rather than omitted".
- The table omits **parity `[217,400]`** (licence 265, wrong at 265) and **parity `[261,400]`**
  (licence 222, wrong at 221). Both are marked "contradicts" in DP's section 3 table (DP:588,
  590) and in the shipped survey's own output.
- No file reports their condition (c) status. With rows to 486 both revert (section 3 above).

**G. A stale reason in REPRODUCE.md.**

- REPRODUCE.md:540-541 says the witnesses' longer strings are not claimed because a further
  step "would need certified rows **beyond** n = 480".
- It needs rows up to 480 (DP:467-468 says "to 480"), and rows 401-486 exist (CLAIM.md:220-228).
- I ran that second step: the three witnesses license 303, 305 and 311 and agree with all 274.

**H. Sentences left standing after the claim moved.**

- RESULT_extension_2026-12-02.md:135-136 still says "The retarget of the standing claim from 276
  to 275 is a separate matter".
- Its 2026-12-05 errata (lines 138-174, "Four corrections") does not correct this.
- DP:521-525 corrects the analogous sentence in the PREREG amendment and says it is "superseded,
  and says so only here". That correction does not reach this sentence.

**I. A parity-step wording slip.**

- DP:425-427 says that, of the contradicting determinations, the ones "that can be stepped from
  the rows shipped here" revert, "as do the three contradicting parity splits".
- Under the strict reading the claim holds itself to, those splits need row 401 (the odd block
  must rise from 333 to at least 399.6), and row 401 is not shipped.
- Within 400 only the looser step is possible: the odd block rises 19.8%.
- They do revert under both readings (CLAIM.md:207-208 is right), but not both "from the rows
  shipped here".

**J. Minor counting and arithmetic slips.**

- CLAIM.md:210 and DP:345 speak of "the fourteen contradicting determinations above". The table
  above has fourteen pair rows plus a parity row of three determinations (17).
- PREREG_extension:133-136 says "the five workers beyond two bought only 1.58x". The figure
  1.58 is 3.10 - 1.52, a difference; the ratio is 2.04x. That file is a dated pre-registration
  shipped verbatim.

**Checked and found consistent**:

- the AST-identity claims (REPRODUCE.md:405-451): all nine lines print True, and my two negative
  controls print False;
- the expected program outputs (REPRODUCE.md:374-384);
- the cited stale line numbers (12-03b:49/72, 12-03c:52/87/96-99);
- PREREG.md:53-54 and PREREG_extension:69-71 as quoted;
- node counts and percentage raises in every table;
- 283 / 907 = 31%; 2,454 / 1,126,409 = 0.22%; 274 - 107 = 167;
- the CLAIM.md "five facts" table values;
- the survey's three stale lines, which match DP:546-561.

## 6. What I did not verify

- Everything listed as "Not verified" in section 4.
- The certifier and solver programs (`certify_ladder_v2.py`, `remez*.py`) were not run. I
  checked the shipped certificates directly instead.
- I did not attempt a bound on model-truncation error. None exists here, as the folder says;
  the digits remain an asymptotic determination, not a theorem.
- Extension rows other than 401, 444, 480 and 486 carry only the claimant's single proof. I did
  not re-prove them.

## 7. Files

My scripts and logs are in
`<SCRATCH>/r13/`:
`direct_check.py`, `neville_blocks.py`, `adjacent.py`, `gapped.py`, `variants.py`,
`certcheck.py`, `parity_steps.py`, `interleaved.py`, `misc_checks.py`, `top486.py`,
`offsets.py`, `widths.py` and `astcheck.py`, with their `.log` files.

## End-of-review integrity

Whole-folder hash at end, computed as `find . -type f | sort | xargs sha256sum | sha256sum` from
inside `claim_r13/`, is `540aad2aa38a344ed71584e31885bc56282148feedfa373178cf5a11ecd90ce6`, the
same as at the start. **It did not move.** The folder still holds 35 files, with no
`__pycache__`. I ran the shipped programs from my scratch directory with absolute paths, and
all their output went there.

pass: false
