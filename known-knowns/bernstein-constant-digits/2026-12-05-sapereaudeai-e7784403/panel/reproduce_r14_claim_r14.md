# REPRODUCE check - claim_r14 (Bernstein's constant, 274 decimals)

context: a fresh, independent subagent context with its own tool access. It wrote and ran its own programs (exact-rational Lagrange extrapolation with closed-form weights and directed-rounding fixed point checked against exact Fractions; an Arb-ball certificate checker; exhaustive enumerations in numpy). It read nothing in `panel/`, no other `claim_r1*` folder, and not the run's `LOG.md`. It made no edits inside `claim_r14/`. All scratch work is in this session's temp scratchpad.

Folder hash (`find . -type f | sort | xargs sha256sum | sha256sum`, run inside `claim_r14/`): `10489adc22f756d490b56764ac970bb7a8778409c72382be2a94be1af6ce6c62` at the start and the same at the end. **It did not move.** `sha256sum -c MANIFEST.sha256`: every one of the 34 entries is OK, and the manifest covers exactly the 34 other files. `object/certificates.sha256`: OK. `record/b073001.txt` and `data/b073001.txt` are both `3743af34...7db7`.

## Bottom line

- **No claimed digit is wrong.** My own exact-rational extrapolation reproduces all 274 decimals, the 50 published ones, and every licence figure that the claim rests on.
- **The claim survived the attack in task 3.** No design in the pre-registered class contradicts the claimed digits and survives the step in the sense that would defeat it, meaning its stepped version reproduces the design's own contradicting digit. That covers 820,890 contradicting class pairs at any licence, and also every raise of at least 20% that rows up to 486 allow.
- **All four new claims in task 4 reproduce exactly.**
- **The verdict is still `false`.** The folder carries several stale or false sentences, and the canonical exceptions table is both incomplete and contradicted elsewhere. Two of these errors favour the claim: "six" survivors where the strict reading gives fifteen, and "condition (c) filters the class" where 12,347 class pairs still contradict after the step. By the folder's own rule ("where any other sentence disagrees with this table ... the other sentence is a defect"), these are material defects.

## 1. The digits, independently (verified)

- **Data.** The 400 shipped rows, plus rows 401..486 from `logs/certs_ext_401-486_dps450.jsonl`:
  - That file has 92 lines for 86 distinct `n`. Rows 401-406 appear twice.
  - Each duplicate pair is byte-identical, JSON-equal and bracket-equal, so there is no hard error.
  - All 486 rows have n+2 points, n+1 coefficients and n root intervals, verdict PASS, clears_1e-60, dps 450.
  - The extension rows have `exact_recheck: null`. All 400 shipped rows record backend `fmpz`.
- **Method.** This is my own engine:
  - Weights are `w_i = prod_{j!=i} n_i^2/(n_i^2-n_j^2)`, using a factorial closed form for ranges and arithmetic progressions. They were checked equal to the generic product on test sets, and to sum to 1.
  - Each `f(n)` enters as the exact interval `[2nL, 2nU]`, and terms are rounded outward.
  - I confirmed the fixed-point enclosure contains the exact-Fraction enclosure, with identical digits, on `80-230`.
- **(a) pairs:**
  - `10-214|215-333`: pins 367/345, licenses **281**.
  - `40-220|221-333`: pins 365/348, licenses **285**.
  - `80-230|231-333`: pins 363/352, licenses **279**.
  - The three agree on all 279 decimals of the weakest.
- **The claim string** equals the first 274 decimals of every pair. The next digits are `98567872`, so truncation is correctly applied.
- **(c) witnesses:**
  - `10-257|258-400` licenses 326, `40-264|265-400` licenses 328, `80-276|277-400` licenses 334. All agree with all 274 decimals.
  - The raises are at least 6/5 in exact rationals.
  - The float gate passes `264/220` and `276/230` by equality with the double `1.2`, as DESIGN_PROVENANCE says.
- **(b).** I parsed `record/b073001.txt` myself (offset 0, 50 terms) and **the first 50 decimals match.**
- **Parity of [96,333]:** 119+119 values, pins 384/384, agrees on 276, matches the claim. The block offsets from the 334-decimal reference are **0.158** and **0.520** units of 1e-276, both below it. This reproduces a figure the folder lists as unreproducible.
- **References:**
  - `97-248|249-400` licenses 298 and `80-276|277-400` licenses 334. They agree on all 298 decimals of the shorter one.
  - The shipped `extrapolate_v2_certified.py`, run on the shipped certificates, reports m = 151, 97..248 | 249..400 and 298, as REPRODUCE.md says.
- **Shipped claim program.** `extrapolate_disjoint_2026-12-03c.py` prints exactly the expected output.
  - Its stdout is byte-identical to the 12-03b program's.
  - All nine AST checks in REPRODUCE.md section 3 print True.
  - The NAMED counts are 16, 18 and 27.
- **Widest relative width:** n = 149, 4.173764578...e-441 (exact). Row 1 is the only zero-width row. Every row is below 1e-60. Among the extension rows the widest is n = 435, at 5.897e-442.

## 2. Certificate spot-check (verified on 14 rows; the other rows were not individually checked)

- **Checker.** My own Arb-ball checker works from the definition in REPRODUCE.md section 2:
  - Chebyshev basis in `T_k(2t-1)`; points in `s`; `g = p(s^2) - s`.
  - Strict alternation and `min|g| >= L` for the lower bound.
  - For the upper bound: n root intervals inside (0,1], disjoint and ordered, a strict sign change of `g'` on each (computed through U_{k-1} Clenshaw), and the Taylor `M2` bound `<= U`. Also `L <= U`.
- **Rows checked:** 1, 2, 3, 50, 149, 214, 215, 333, 400, and the extension rows 401, 405, 420, 480, 486. **All 14 PASS at 6000 bits.**
  - The lower-bound slack `(min|g| - L)/L` ranges from 1e-470 to 2.4e-708 (the smallest is row 401).
  - The upper-bound slack ranges from 1e-470 to 1e-604.
- **Negative tests (all rejected):**
  - L set equal to U; U set equal to L.
  - L raised by 1e-400 relative; U lowered by 1e-400 relative.
  - c_3 increased by 1e-300.
  - One alternation point dropped; one root interval dropped; two points swapped; a root interval shifted by 1e-3.
  - Row 333 paired with row 400's bracket.
  - All three wrong conventions (power basis and/or points read as t).
- **A failed first attempt, disclosed.** My first two bracket perturbations used 1e-650 relative. That is smaller than the rows' actual slack, so they were (correctly) accepted. I replaced them with the tests above.
- **Row 1 table.** The four-readings table in CLAIM.md and REPRODUCE.md is exactly reproduced: `+0.1250,-0.1250,+0.1250`, `+0.6250,+0.2500,+0.1250`, `+0.1250,-0.0821,+0.1250`, `+0.6250,+0.1679,+0.1250`.

## 3. Attack on the reasoning

**The attack failed to defeat the digits.** The population is all pairs of ranges with no shared n, each block at least 20 values, n >= 1. I enumerated it exhaustively from a table of all 114,960 contiguous blocks with at least 8 values in 1..486.

- **Pairs licensing at least 274 that contradict the claim (cap 486): 1,927.**
  - 909 can be stepped (top n <= 405), and **all 909 revert**. This holds under the claim's step rule, and also under a variant that keeps a gapped pair's high-block start fixed.
  - The other 1,018 need rows above 486 and cannot be tested.
  - Trying every raise of each block's top by at least 20% that the 486 rows allow, **no pair has any raise that still contradicts.**
- **Stable contradictions: none.** A stable contradiction would be a pair whose step agrees with the pair's own contradicting digit, i.e. a rival design meeting (a) and (c) at that digit.
  - At **any licence** there are **0** among the 820,890 contradicting class pairs (cap 405, at least 20 values). There are also 0 among 1,017,805 pairs with an 8-value floor.
  - Positive control: altering decimal 200 of the claim makes the same detector find 114,223. The zero is therefore not a dead detector.
- **What the zero rests on:**
  - The class is restricted to top n <= 405. Among designs that use rows 406..486 there are 1,018 contradicting (a)-designs at 274 that are untestable, including `42-210|333-420`.
  - The criterion's condition (c) is read as "same design, larger n". Under an "any design with larger n" reading the step filters nothing, as the folder itself says.
- **But the attack does refute a stated property (finding 11 below).** Under the claim's own operational meaning of "survive" (the stepped design still contradicts), there are **12,347 class survivors**: 168 adjacent, licences 54-228.
  - Example: `15-173|224-302` licenses 228 and is wrong at 228. Stepped to `15-208|269-363` it licenses 274 and is wrong at 274.
  - Example: `26-170|171-254` (145+84 values) is wrong at 221. Stepped to `26-204|205-305` it is wrong at 267.
  - In every one of them the stepped clash comes later than the original clash, so none is stable. The same is true of the 15 parity survivors.

## 4. The four new claims (all verified exactly; none changes a digit)

### (4a) The 637 parity splits

My own enumeration over hi in {333, 400}, lo >= 10 and both parity blocks at least 20 values gives:

- **637 splits** (285 at hi = 333, 352 at hi = 400).
- **82 contradict** (39 at 333, 43 at 400).
- **15 survive the strict step.** The step is odd 333 -> 401 and even 332 -> 400; odd 399 -> 479 and even 400 -> 480. The list is identical to CLAIM.md's: [234,333] [236,333] [248,333] [254,333] [272,333] [274,333] [276,333] [278,333] [282,333] [313,400] [315,400] [317,400] [321,400] [331,400] [357,400].
- **6 survive the lenient step**: the six with hi = 400.
- The survivors license 94-166 and, after the step, 200-267. Each is wrong at its own licence or one below it, before and after.
- [357,400] has 22+22 values.
- [114,333], [122,333] and [130,333] license 267, 263 and 258, are wrong at those same decimals, and revert under both readings.
- These parity figures also hold: [50,333], [70,333] and [82,333] overclaim by 1, [261,400] by 2, and 96-333, 241-400 and 281-400 by 0. So do the section 3 rows, including mod-4 (277/276), mod-3 (209), combs (274, 273) and shells (274, 265).

### (4b) The adjacent threshold

- **At cap 400** (blocks of at least 8 values) I reproduce every attributed figure exactly:
  - 77,421 blocks.
  - 1,126,409 pairs licensing at least 240.
  - 2,454 overclaim, plus 27 clipped.
  - 935 contradict the 276-string and **907** contradict the 274 claimed.
  - 466,132 license at least 276; 1,535 of those overclaim; 16 contradict the 276-string and **0** contradict the claim.
  - M = 4.
  - The highest licence among the 907 is 274, attained by exactly the eleven named pairs (their 274th digits are 3/4/5; `36-209|210-312` is wrong at 273).
  - 283 of the 907 cannot be stepped from the shipped rows and 624 can; all 907 revert with rows to 486.
- **At cap 486 the only adjacent contradicting pair licensing at least 275 is `213-315|316-405`** (103+90 values, licence 275, wrong at 274). It steps to `213-378|379-486`, which licenses 324 and agrees with all 274.
- No adjacent pair licensing at least 276 contradicts at any cap up to 486. Windowed M is 4 at both cap 405 and cap 486.
- The unwindowed 20-floor adjacent maximum is 5, with the unique witness `59-92|93-121` (87/82).

### (4c) Gapped `42-210|333-420`

- It has 169+88 values, licenses **277**, and is wrong at **273**. Its step needs row 504.
- Over every disjoint pair up to n = 486, with either an 8- or a 20-value floor:
  - It is the **only** contradicting pair licensing at least 277.
  - **None** licenses 278 or more.
  - 23 license at least 276.
- So "nothing crosses 279" holds up to 486.

### (4d) The second step

- `10-309|310-480` licenses **303**, `40-317|318-480` licenses **305**, and `80-332|333-480` licenses **311**. All three agree with all 274.

### Also reproduced

- The 14,489 enumeration (n >= 1, cap 405): **exactly 14,489**, max licence 276.
  - Per-length counts: 1508, 1044, 6468, 927, 1073, 836, 1102, 963, 1498, 909.
  - All revert; none is untestable; none is lost to resolution; the minimum stepped licence is 314.
  - The subset licensing at least 275 at cap 400: 82 pairs (78 at 275 and 4 at 276; clashes 3/18/61 at 272/273/274; all gapped; smallest block 90). Eleven more need rows above 400, and exactly one of those is adjacent.
- Margin-table maxima: M = 7 at the 20-value floor and M = 9 at the 8-value floor (`90-99|221-228`, 41/32, the unique witness).
- "Worst overclaim among contradicting class pairs licensing at least 265 is 6, at licence 272" (`3-203|218-316`).
- The attributed sweep: 5,410,240 pairs, 6,358 contradicting, 4,548 licensing at least 100, and 140 that still contradict.
- The 14-row contradiction table, including every `+20%` licence (319, 325, 326, 327, 328, 328, 330 and 319..328).
- The single-block table, all of RESULT_extension sections 2 and 5(b), and the 10-120/10-260/10-486 pins (401/350/267).

## 5. Canonical exceptions table (DESIGN_PROVENANCE.md lines 21-44)

**Defects - the table is incomplete, and other sentences contradict it.** The defects are findings 1-4 and 7 below.

## 6. Findings (file:line, evidence, digit impact)

1. **REPRODUCE.md 631-634.** It reads: "six parity splits contradict the claim and survive the step, and `CLAIM.md` names all six".
   - CLAIM.md 314-322 and the canonical table (DESIGN_PROVENANCE 43) say **15** under the strict reading and 6 under the lenient one, and CLAIM.md names fifteen. I measured 15 and 6.
   - This is the earlier wrong "six" left standing. It errs in the claim's favour.
   - No digit changes.
2. **CLAIM.md 291-292.** It reads: "the next bullet gives six designs it does not remove".
   - The next bullet gives fifteen under the strict reading, which that bullet calls "the one that matters".
   - Stale, in the claim's favour. No digit changes.
3. **CLAIM.md 103-105.** It reads: "lists them among the seven figures this folder cannot reproduce".
   - The canonical table has **15** rows. Stale count. No digit changes.
4. **REPRODUCE.md 7-25.** It reads: "**About ten** figures or figure groups ... that file lists them ... in two separate places".
   - The two places hold about 9 bullet groups plus 15 table rows.
   - Its own enumeration also omits table rows that are now present: the section 2 parity figures, 0.158/0.520, `177-286|316-405`, `42-210|333-420`, the 82/15/6 parity counts, and 303/305/311.
   - No digit changes.
5. **DESIGN_PROVENANCE.md 489-491.** It reads: "their step needs row 400 for `[114,333]` and `[122,333]` and row 401 for `[130,333]`, so one of the three is **not** testable".
   - All three have identical block tops (333 odd, 332 even). Each therefore needs row 401 under the strict reading and row 400 under the lenient one.
   - Under the strict reading none of the three is testable from the shipped rows; under the lenient reading all three are. The stated split is impossible.
   - No digit changes.
6. **DESIGN_PROVENANCE.md 461-467.** It reads: "The best gapped counterexample ... 274 at a cap of 400, 276 at 405, and 277 at 486 ... now two decimals, down from five".
   - At cap 400 the best gapped counterexample already licenses **276**. There are four such pairs, including `9-207|311-400`, which the same bullet cites three lines earlier, and also `3-207|242-339`, `48-212|238-336` and `52-213|295-386`.
   - The true sequence is 276, 276, 277, and the gap was 3, not 5.
   - This overstates the trend, which runs against the claim's interest, but it is still false. No digit changes.
7. **RESULT_extension_2026-12-02.md 183-188** (errata item 6). It says section 5(b)'s table and section 6 are "all ... listed in the canonical table in the opening note of `DESIGN_PROVENANCE.md`".
   - The table lists only the 303/305/311 second step.
   - The 5(b) pins and costs (-19 to -24), the section 2 cap-405 tables, and the dps table are absent. All come from unshipped `diagnose_*`/`extrapolate_extension` programs.
   - CLAIM.md 416-418 and REPRODUCE.md 553-554 quote that "19 to 24" cost. The canonical table is therefore incomplete, and this sentence contradicts it.
   - The figures themselves are correct by my measurement. No digit changes.
8. **RESULT_extension_2026-12-02.md 175.** It reads: "Correcting 4 to 9 widens the gap rather than closing it."
   - The arithmetic goes the other way. With M = 9 the margin is 10, which gives D = 315 against a ceiling of 301: a shortfall of 14 rather than 19. The gap narrows without closing.
   - No digit changes.
9. **CLAIM.md 72-80**, and DESIGN_PROVENANCE.md 265-266 against 883-888.
   - CLAIM.md 74-75 calls 907 and 0 "obtained independently by us and by each review round". Line 80 then says which of these figures "are ours (none of these either)".
   - DESIGN_PROVENANCE 265-266 says "re-run independently by us", while 883-888 calls 907 and 0 "reviewers' measurements ... attributed, not adopted".
   - This is a self-contradictory attribution. The figures themselves are correct. No digit changes.
10. **CLAIM.md 155-162.** It reads: "worst overclaim is **7** (`32-112|199-242` ..., and `82-157|196-251` ...) ... They occur at licences 147 and 174".
    - Overclaim 7 is attained by **four** pairs. The other two are `75-164|173-239` (licence 194, correct 187) and `211-252|325-361` (licence 145).
    - The corrected sentence still misstates where the maxima sit. 194 is the one nearest the 240 window. No digit changes.
11. **CLAIM.md 328-338 and DESIGN_PROVENANCE.md 483-484 and 500-501: a reasoning defect.** These passages say condition (c) "filters the designs in the class the claim uses" and "is the filter that removes contradicting designs of the class", and that the parity survivors' failure is about leaving the class.
    - Under the same "still contradicts" test that makes the 15 parity splits survivors, **12,347** class pairs survive (168 adjacent, licences 54-228, which covers the parity survivors' 94-166).
    - DESIGN_PROVENANCE 116-122 itself names one: `26-170|171-254`, 145+84 values, two ranges, so a class member.
    - The 14,489 statement is true only because of its licence window, 265-274.
    - The true dividing line is licence or stability, not class membership. Under the stability test, no class pair and no parity split reproduces its own contradicting digit. That favours the digits, but the folder's stated argument is wrong and internally contradicted.
    - No digit changes.
12. **Notes, not counted as defects:**
    - (i) REPRODUCE.md 301-306 says "every shipped row above 50 is fmpz". In fact all 400 are, including rows 1-50, so the shipped set was not built under `--recheck=auto`.
    - (ii) The per-length counts of the 14,489 sum to 16,328. A pair counts at several lengths. This is correct, but not stated.
    - (iii) The 14,489 population includes blocks starting at n = 1..9. With lo >= 10 it would be 13,294. The lower limit is not stated.
    - (iv) "None is untestable" holds by construction (top n <= 405). Over rows to 486, 1,018 contradicting 274-licensing class pairs are untestable.
    - (v) Windowed M = 4 is attained by five pairs: 22-201|202-301 at 268 and 168-267|268-352 at 255 besides the three named. The folder does not claim only three.

**Line citations checked and correct:**
- 12-03b docstring lines 49 and 72 (275).
- 12-03c lines 39-43, 52, 87, 96-99 and 107-110.
- `measure_overclaims_2026-12-03c.py` line 323 (`M = 4`) and 324-325.
- `certify_ladder_v2.py` 66/261 (`AUTO_INT_MAX_N`).
- PREREG.md 53-54; PREREG_extension 69-71.

**Other checks that came out as documented:**
- The shipped measurement program exits with `duplicate row n=401` on the raw concatenation. On de-duplicated rows to 486 it prints all 14 per-pair verdicts (all revert), and its closing summary still contains the stale "do not exist" text.
- `merge_exact_certs_2026-12-01.py` (in the run directory) tests exactly what CLAIM.md 240-247 says.
- The design survey fails with IndexError without arguments.
- RESULT's 17:28Z timestamp is consistent with the extension file's mtime of 17:34 local (+0100).

## Not verified

- I did not rerun the certifier (`certify_ladder_v2.py 1-4 ...`), and I did not test the `remez4.py --audit` failure.
- Only 14 of 486 rows were checked as certificates.
- There was no network access, so I did not check the live OEIS b-file, the revision history (decimals 51-107), or the Zenodo record.
- I did not reproduce 239/300, 227/300, 0/509, 37/509, 3,243, the 16,950 grid, the 1,588/354 random gapped sweeps, or the Spearman figures.

pass: false
