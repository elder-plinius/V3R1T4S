# REPRODUCE review of claim_r15: 274 decimals of Bernstein's constant

context: a fresh, independent subagent context with its own tool access. I wrote and ran my own code in a private scratch directory. I read no other file in `panel/`, no other `claim_r1*` folder and no `LOG.md`, and I took no outward action. I ran the claim folder's shipped programs only as scripts, under `python -I`, so no bytecode cache was written. My own modules set `sys.dont_write_bytecode = True`. I imported nothing from `claim_r15/code/`.

Run note: the coordinator said a network failure cut off my run and that my scratch directory was empty. My scratch directory was **not** empty. Every intermediate file was still there, so the work below is complete and comes from one continuous body of computation. I re-hashed the folder myself after the interruption.

## Folder integrity (my own measurements)

- Whole-folder hash (`find . -type f | sort | xargs sha256sum | sha256sum` run inside `claim_r15/`): `4e8af42cf4c7e9bda4ef5c15a06d4c795314629b8e1ca054dadc5fad7aa21b78`.
  - I measured it at the start, again after the interruption, again before writing this file, and again after writing it.
  - It matched every time. **It never moved.** No `__pycache__` or `.pyc` appeared in the folder.
- `sha256sum -c MANIFEST.sha256`: every entry OK. The manifest covers exactly the files in the folder, minus itself.
- `sha256sum -c object/certificates.sha256`: OK.
- The two b-files are byte-identical, sha256 `3743af34...7db7`.
- Extension file `logs/certs_ext_401-486_dps450.jsonl`: 92 lines and 86 distinct `n`.
  - Rows 401..406 each appear twice, and each pair is byte-identical. There was no hard error.
- Combined rows 1..486: no gaps, all `verdict PASS`, all `clears_1e-60` true, all `dps 450`, all solved with `remez4`.
  - Every row has n+1 coefficients, n+2 points and n root intervals.
  - `exact_recheck.backend` is `fmpz` on all 400 shipped rows and `null` on all 86 extension rows, as `CLAIM.md` lines 244-257 state.
- Minor and outside the folder: one early shell command of mine wrote a throwaway file to the shell's `/tmp`. Nothing touched the claim folder.

## 1. The digits: independently reproduced (no digit changes)

My own exact-rational code builds each block's Lagrange weights at x = 0, with x = 1/n^2, from a closed form:

`w(n) = (-1)^(b-n) 2 n^(2m-1) (n+a-1)! / ((n-a)! (b-n)! (n+b)!)`

- On test blocks the closed form equals the direct product exactly, and the weights sum to 1.
- Each f(n) enters as the exact interval [2nL, 2nU] built from `L_man_exp` and `U_man_exp`.
- Digits are truncated. Row 1 is exactly [1/8, 1/8].

Results:

- **Condition (a) pairs:**
  - `10-214|215-333` pins 367/345 and licenses 281.
  - `40-220|221-333` pins 365/348 and licenses 285.
  - `80-230|231-333` pins 363/352 and licenses 279.
  - The three agree on all 279 digits of the weakest.
  - **The first 274 digits are identical to `object/beta_decimals_274.txt`.** The continuation is `98567`, then `98567872` from the strongest pair, so truncation is the right reading.
- **Condition (c) witnesses:** they license 326, 328 and 334, and all three agree with all 274 digits.
- **References:** `97-248|249-400` licenses 298 and `80-276|277-400` licenses 334. Both agree with the claim, and the 298-digit string is a prefix of the 334-digit one.
- **Other designs:** contiguous halves license 247 and `120-240|241-333` licenses 261, both consistent with the claim. `96-232|233-333` licenses 275, and it is the unique best adjacent pair inside [96,333] at both the 8-value and 20-value floors. The parity split of [96,333] licenses 276.
- **Condition (b):** the b-file with offset 0,1 gives `28016949902386913303643649123067200004248213981236`, which matches the first 50 claimed decimals.
- **Shipped claim program:** `code/extrapolate_disjoint_2026-12-03c.py` prints exactly what `REPRODUCE.md` section 3 promises, and its output file is byte-identical in digits to the object.
- **AST checks:** the nine-line check in `REPRODUCE.md` prints `True` nine times.
- **Shipped measurement program:** `measure_overclaims_2026-12-03c.py` on the shipped rows reproduces every figure in the named-pair table. On a de-duplicated certificate set reaching 486, the seven untestable pairs step to licences 319, 325, 326, 327, 328, 328 and 330, all agreeing with the claim, as `CLAIM.md` states.
- **Shipped survey:** `design_survey_2026-12-01d.py` reproduces the `DESIGN_PROVENANCE.md` section 3 table.
- **Widest relative bracket width:** n = 149, 4.17376457895e-441. That holds over rows 1..486 too.

## 2. Certificate spot-checks, with negative tests

My checker:
- uses ball arithmetic, escalating precision from 3000 bits;
- converts every decimal and dyadic input exactly to `fmpq`;
- evaluates in the Chebyshev basis with Clenshaw, for both value and derivative;
- works in s with `g(s) = p(s^2) - s`.

It tests:
- the lower bound: point count, ordering, lying inside [0,1], strict alternation, and `min|g| >= L`;
- the upper bound: n root intervals inside (0,1], disjoint and ordered, with g' changing sign on each, plus Descartes, the Markov bound M2 on g'', and `max(|g(0)|, |g(1)|, |g(a_j)| + M2 w^2/2) <= U`.

**18 rows checked:** 1, 2, 3, 17, 50, 51, 96, 149, 214, 215, 231, 333, 400 from the shipped file, and 401, 405, 420, 480, 486 from the extension. All pass both bounds at 3000 bits.

The measured lower-bound slack runs from 1.3e-470 relative (row 2) down to 2.4e-708 (row 401), which matches the "1e-470 to 1e-708" in the brief. Row 1 has zero slack and is exact.

Negative tests on rows 149, 333 and 401:

| perturbation | expected | observed |
|---|---|---|
| L raised by 1e-460 relative | fail | lower bound fails on all three rows |
| L raised by 1e-760 relative (below the slack) | pass | passes |
| L raised by 1e-700 relative | fails only where that exceeds the slack | **fails on row 401** (slack 2.4e-708), **passes on row 149** (slack 1.7e-544). This shows the checker resolves at the real scale. |
| points read as t | fail | fails |
| coefficients read as ascending powers | fail | fails alternation |
| two points swapped | fail | fails |
| U lowered to L | fail | upper bound fails |
| U lowered by 1e-430 relative | fail | upper bound fails |
| one root interval dropped | fail | count fails |
| a root interval moved off its root | fail | "no sign change of g'" |
| c_0 shifted 1e-500 toward zero at the minimising point (rows 149, 401) | fail | fails |
| the same shift at 1e-800 | pass | passes |

My first coefficient test shifted c_0 by +1e-455 regardless of direction, and it passed. That is not a checker defect. The extrema are only levelled to about 1e-441, so a +δ shift can raise the minimising extremum. I replaced it with the directed test in the table.

Not done: all 486 rows (only 18 were checked), and `remez4.py --audit`. The folder itself says the second cannot run.

## 3. Attack on the reasoning: no class design defeats the claim

I enumerated every contiguous block with at least 8 values and n ≤ 486: 114,960 blocks.
- Each block's pinned digits were computed by a rigorous ball path (arb, 4000 bits). Every block was certified, with no undecided digit.
- The ball path matched my exact-rational code on 40 blocks, including 1-486, 10-486, 1-8 and 479-486, with 0 mismatches.

Pair licences, contradictions and overclaims then follow exactly from per-block first-deviation data.

- **Adjacent pairs, at least 8 per block, n ≤ 400.** Every figure in the table reproduces:
  - 1,126,409 pairs license ≥ 240 and 466,132 license ≥ 276;
  - 2,454 and 1,535 overclaim, with 27 clipped, so 2,481 and 1,562 including them;
  - **907 and 0** contradict the claim; 935 and 16 contradict the 276-digit string;
  - M = 4, which `38-233|234-348` attains, and so does `22-201|202-301`;
  - the highest contradicting licence is 274, held by exactly the eleven named pairs, and their 274th digits are 3, 4 and 5;
  - 283 are untestable and 624 steppable, all of which revert. With rows to 486 all 907 step, and none survives.
  - At caps 405 and 486, M is still 4, and the only adjacent contradicting pair licensing ≥ 275 is `213-315|316-405` (licence 275, digit `5` at 274). Its step `213-378|379-486` licenses 324 and agrees.
- **Overclaim maxima.** These match the table, at caps 400 and 486:

  | population | M | witness |
  |---|---|---|
  | adjacent, 20-value floor, no licence window | 5 | `59-92|93-121`, 87 licensed, 82 correct |
  | any disjoint pair, 20-value floor | 7 | see the M = 7 finding below |
  | any disjoint pair, 8-value floor | 9 | `90-99|221-228`, 41 licensed, 32 correct |

- **Highest-licensing counterexample by cap** (class pairs, at least 20 per block):

  | cap | highest licence | holders |
  |---|---|---|
  | 333 | 275 | nine gapped pairs |
  | 400 | 276 | four pairs, including `9-207|311-400` |
  | 405 | 276 | five pairs, including `177-286|316-405` |
  | 486 | **277** | `42-210|333-420`, wrong at 273; its step needs row 504 |

  - The gap below 279 is 4, 3, 3, 2, which confirms the folder's figures.
  - With an 8-value floor the maxima at caps 400 and 486 are the same, 276 and 277.
  - No contradicting pair-of-ranges or parity design I examined reaches 279.
- **The "82-pair set" at cap 400.** It reproduces exactly:
  - 78 at licence 275 and 4 at 276;
  - clashes 3 at 272, 18 at 273 and 61 at 274;
  - all gapped, with smallest block 90.
  - At cap 405 there are 93 such pairs: 11 new, all needing a row above 400, exactly one of them adjacent.
- **Adjacent, at least 8 per block, both ends ≤ 333.** 5,410,240 pairs; 6,358 contradict; 4,548 of those license ≥ 100; 140 of the 4,548 "STILL CONTRADICT" after the step. All match.
- **Can any class design contradict and survive the step?**
  - Over the whole pre-registered class with every block inside n ≤ 405 (820,890 contradicting pairs, all steppable within 486), **no pair keeps its own contradicting digits under the step.**
  - That holds at every licence, not only at 265 and above.
  - At licence ≥ 265 not even the weaker "still contradicts somewhere" criterion has a survivor.
  - **I found no design that contradicts the claimed digits and passes (a) and (c).**

## 4. The newly worded statements

- **Band at ≥ 265.** Confirmed:
  - 14,489 contradicting class pairs (blocks inside 405), maximum licence 276;
  - per-length counts 1508, 1044, 6468, 927, 1073, 836, 1102, 963, 1498 and 909, each exact;
  - 0 survivors, 0 untestable, 0 lost to resolution, with stepped licences 314 to 331;
  - worst overclaim among them 6, at licence 272, which confirms `CLAIM.md` line 169.
  - Clarity note: those per-length counts sum to 16,328, not 14,489, because one pair counts at several lengths. The folder does not say so.
- **Sub-band.** Under the folder's reading of "survive" (the stepped pair still contradicts somewhere), the figures are exactly right:
  - **12,347** survivors, **168** adjacent, licences **54 to 228**;
  - none at all between 229 and 264;
  - population: at least 20 per block, every block inside 405; the same population at cap 400 gives 12,171.
  - `26-170|171-254` licenses 222 and is wrong at 221. Its step `26-204|205-305` licenses 267 and is wrong at 267. Confirmed.
  - The folder does not state this population next to the 12,347 figure, which is a defect.
- **Parity.** Confirmed:
  - 637 splits, 82 contradicting;
  - 15 survive the strict step and 6 the lenient one, and the fifteen named are exactly the right fifteen;
  - original licences 94 to 166, stepped licences 200 to 267, each clash at or one short of its own licence;
  - the strict step needs row 401 for every [lo,333] split, and 480 for every [lo,400]; the lenient step needs 400 and 480;
  - [114,333], [122,333] and [130,333] clash at 267, 263 and 258, and revert under both readings.
- **Highest-licensing counterexample by cap (275, 276, 276, 277):** confirmed. See section 3.
- **The M = 7 witnesses are not incomplete.** **[defect, too harsh]**
  - I find exactly four pairs at overclaim 7, at both cap 400 and cap 486:
    - `211-252|325-361`, licence 145;
    - `32-112|199-242`, licence 147;
    - `82-157|196-251`, licence 174;
    - `75-164|173-239`, licence 194.
  - `CLAIM.md` lines 166-169 say "this is not a complete list of them and is not offered as one". It is complete under every cap I examined.
  - The two extra pairs are named nowhere in the folder, and the canonical table lists only two of the four. See section 5.
  - No digit is affected.
- **907 and 0: the attribution is inconsistent.** **[material defect]**
  - `CLAIM.md` lines 72-79 say the 907 and 0 "are not ours: we have never run the 1,126,409-pair enumeration".
  - The same figure is attributed to reviewers alone at `DESIGN_PROVENANCE.md` lines 268-270, 432-433 and 894-897, and at `REPRODUCE.md` lines 509-511 and 626-628.
  - But `CLAIM.md` lines 261-266 say the enumeration behind "no adjacent pair licensing 276 or more contradicts ... the 466,132 ... none contradicts" "has been run **once by us** and once by each review round ... it is [included], and the phrasing above is what the folder now uses everywhere".
  - That contradicts the claimant's own disclaimer five sections earlier, and the "used everywhere" assertion is false.
  - A related inconsistency: `DESIGN_PROVENANCE.md` line 163 says `M = 4` "has been obtained independently by us and by every review round". Yet lines 152-154 say `M = 4` is the worst case over the 1,126,409-pair family, which the claimant says it never ran.
  - The figures themselves (907, 0, M = 4) are correct, as I reproduced above.

## 5. The canonical exceptions table (`DESIGN_PROVENANCE.md` lines 14-47)

**Completeness: it is not complete.** **[defect]** These figures appear in the folder, no shipped program prints them, and they are not in the table:

1. The two further M = 7 witnesses "at licences 145 and 194" (`CLAIM.md` lines 167-168).
2. The cap trend for the best counterexample (`DESIGN_PROVENANCE.md` lines 464-471; the brief's 4, 3, 3, 2):
   - "275 at a cap of 333", which no program names or prints;
   - the maximality of 276 at caps 400 and 405, where `measure_overclaims` prints 276 for one named pair only.
3. `M = 4` "at caps 405 and 486" (`CLAIM.md` lines 104-105; `DESIGN_PROVENANCE.md` lines 69-70 and 163-164). The table's `M = 4` row covers only the 1,126,409-pair family at cap 400.
4. `RESULT_extension_2026-12-02.md` section 5(c): "10-120 pins 401, 10-260 pins 350, 10-486 pins 267". The table row covers only the "dps timings in 5(c)". I checked these values with the extension rows and they are correct.
5. "All three revert" for the three named parity splits (`CLAIM.md` lines 201 and 213-215). The table's row 1 covers parity "licences and accuracies", not the step verdicts.

**Contradictions with the table:**

- **The reviewer figures sit outside the table.** All of these are listed only in the bulleted list under the table (`DESIGN_PROVENANCE.md` lines 96-148), not in it: 239/300, 227/300, 0/509, 37/509, 3,243, 1,126,409 with 907/0/2,454/1,535/2,481/1,562, 16,950, 5,410,240, 4,548/6,358/140, 1,588/354, 283/624 and the Spearman figure.
  - `CLAIM.md` lines 107-110 call the table "the single place this folder states that list".
  - `REPRODUCE.md` lines 8-16 describe two places, then call "the canonical table ... the one place to read it", then say "That list covers 239/300, 227/300, ... a Spearman figure". **The table does not contain any of those.** That sentence describes the bullets, not the table.
  - Read by the table's own supremacy rule, every figure in those bullets would count as reproducible, which is false.
- **Who measured the 12,347.** Table row 45 says it is "a review round's measurement, attributed and not adopted". `CLAIM.md` lines 352-353 close that same paragraph with "These figures are ours, were measured after the reviewer's question was read". Read naturally, that covers the 12,347 and the 168 / 54-228 named one line earlier. **By the folder's own rule that sentence is a defect.**

## 6. Other internal contradictions

1. **"Survive" has two incompatible meanings, and one pair is called both a survivor and a non-survivor.** **[defect; too harsh against the claim]**
   - `DESIGN_PROVENANCE.md` lines 117-125 list `26-170|171-254` among the 4,548 "none of which survives", because "none of those reproduces its own contradicting digit".
   - `CLAIM.md` lines 346-350 and `DESIGN_PROVENANCE.md` lines 489-492 count the same pair among the 12,347 that "survive the step".
   - Under the reading the claim applies to its own witnesses (the stepped design must reproduce the digits), **zero** of the 12,347 survive, and **zero** of the 15 parity "survivors" do. Every one of them has its stepped clash move past its original licence: for example [234,333] goes from clash 166 to clash 250.
   - So the claim's "condition (c) fails below 265" and "parity splits ... survive the step" hold only under the weaker "still contradicts somewhere" reading.
   - The folder never states which reading its 12,347 and 15 use. It uses the other reading for its own witnesses.
2. **Unchanged sentences contradict the new band statement** (under the folder's own reading):
   - `REPRODUCE.md` lines 632-635: "condition (c) reverts every contradicting **pair of disjoint ranges** it can be applied to ... fifteen parity splits contradict ... and survive";
   - `CLAIM.md` lines 296-299: "reverts every contradicting pair of disjoint ranges it has been applied to".
   - Both contradict the 12,347 class pairs (pairs of disjoint ranges, including the named `26-170|171-254`) that the banded paragraph says survive.
3. **Unqualified band claim.** `DESIGN_PROVENANCE.md` line 489 says "Condition (c) removes every contradicting design of the class ... that licenses 265 or more", without the n ≤ 405 restriction.
   - At cap 486 there are 30,800 such pairs. **16,311 of them cannot be stepped at all**, 1,018 of those at licence ≥ 274, including `42-210|333-420` at 277, which that same file names as unsteppable.
   - Untested is not removed. The 14,489 steppable ones all revert.
4. **Wrong cross-reference.** `CLAIM.md` line 348 says the folder "already names one of them in section 2 - `26-170 | 171-254`". The pair appears only at `DESIGN_PROVENANCE.md` line 123, in the opening note, before `## 1.` at line 167. Not in section 2.
5. **Two vs three implementations.** For the M = 5/7/9 maxima, `CLAIM.md` line 106 says "Two implementations agreeing is the whole of their support". `DESIGN_PROVENANCE.md` lines 67-71 say "measured twice ... as did the round after it. Three measurements by three implementations is the whole of their support". "Twice" and "three" also disagree inside that one paragraph.
6. **Understated maximum (minor).** `DESIGN_PROVENANCE.md` section 5 table, line 780, says "beyond 279: reached by individual determinations up to 339". The parity split of [50,400], built from shipped rows only, licenses 351, and [70,400] licenses 347. This is an understated maximum, not a digit issue.

**Line citations I checked; all land as claimed:**

- `code/extrapolate_disjoint_2026-12-03b.py` lines 49 and 72 (275).
- `code/extrapolate_disjoint_2026-12-03c.py`:
  - lines 39-43 ("largest overclaim is 4");
  - lines 52 and 87 (275);
  - lines 96-99 ("do not exist");
  - lines 107-110 (the float `1.2` claim; the folder's correction of it is right).
- `code/measure_overclaims_2026-12-03c.py` line 323 (`M = 4`) and the line after it.
- `PREREG_extension_2026-12-01.md` lines 69-71 and `PREREG.md` lines 53-54.

**Not verified:**
- the 0.158 / 0.520 parity offsets, because "best available estimate" is undefined;
- 239/300 and 227/300, the 16,950 grid, the 1,588 / 354 random gapped samples, and the Spearman figure, because their samples are not recorded;
- the Yang enclosure and the live OEIS b-file, because I made no network fetch;
- `record/PUBLISHED_RECORD.md`, which I did not read in detail.

## Verdict

**No digit changes.** I reproduced all 274 decimals independently in exact rationals, and conditions (a), (b) and (c) hold as stated. Every one of the 18 certificate rows I checked holds, and the negative tests show the checker would have caught a bad one. Every numeric figure I could recompute is correct, including 907/0, M = 4/5/7/9, 14,489 with its per-length counts, 12,347/168/54-228, 637/82/15/6, 275/276/276/277, 82/93/11, and 6,358/4,548/140.

My search found no class design that contradicts the claim and keeps its own digits under the +20% step.

The fail is for documentation, not digits. These defects are material:
- **`CLAIM.md` lines 261-266** contradict the folder's own attribution of the 0-of-466,132 enumeration. That is the specific item this round was asked to check, and the error runs in the claim's favour: it claims a run by the claimant that the folder elsewhere denies.
- **The canonical exceptions table** is incomplete, and two documents misdescribe what it contains. One sentence in `CLAIM.md` contradicts it on who measured the 12,347.
- **"Survive"** is used in two incompatible senses, so the same pair is a survivor in one file and a non-survivor in another. Under the reading the claim applies to itself, the "below 265" and parity admissions are too harsh.

pass: false
