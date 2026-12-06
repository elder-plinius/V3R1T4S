# REPRODUCE review: claim_r12 (274 decimals of Bernstein's constant)

context: Independent REPRODUCE review run by a Claude Code subagent (model Claude Opus 5.5) on 2026-12-05, on the owner's Windows 11 machine, local files only, no network access and no git or gh commands. Python was <WORKSPACE>/.venv/Scripts/python.exe (3.11.15, python-flint 0.9.0, mpmath 1.3.0, numpy 2.4.6), always run with -I -u. Seven other CPU-heavy jobs were running at the same time. Scratch files are in the session scratchpad under r12/. Nothing in the claim folder was edited. I did not read, list or open anything under panel/ or outbox/ or any sibling claim_r* folder. The only files I opened outside the claim folder were two the folder itself names: run/logs/certs_ext_401-486_dps450.jsonl and run/code/merge_exact_certs_2026-12-01.py. I checked that some other named run-directory files exist with `test -e`, without opening them; one of those is data/criterion_verbatim.txt, which REPRODUCE.md line 28 names.

## Verdict in one paragraph

The mathematics reproduces. I wrote my own exact-rational code, and it gives the same 274 truncated decimals. The three condition (a) pairs license 281, 285 and 279. The three strict condition (c) witnesses license 326, 328 and 334 and reproduce all 274 claimed decimals. The first 50 decimals match the b-file. All 16 certificate rows I checked from the definition pass (a seeded random 10, plus n = 149 and 400, plus anchors 1, 2, 3 and 40), with exact rational arithmetic (see section 4). Every shipped program prints what the documents say it prints, and every documented command works as written. I also reproduced, with my own enumeration code, nearly every "attributed, not reproducible" population figure: 1,126,409 / 2,454 / 27 / 935 / 907 / 466,132 / 1,535 / 16 / 0 / M = 4 / 283 and 624 / 5,410,240 / 6,358 / 4,548 / 140, and also the folder's own 14,489 with all of its per-length counts. The documents still contain material defects. (1) A count in DESIGN_PROVENANCE.md disagrees with the folder's own table. (2) A provenance statement says every figure for a named pair comes from a shipped program, and five named pairs do not. (3) A false statement makes the pre-registration look stronger than it was. (4) The folder's own wider enumeration found an adjacent counterexample to the "no adjacent pair licensing 275 or more contradicts" threshold, and the folder does not disclose it. The material issues are D1-D4 in section 1. Under the stated rule, which fails a claim for any false statement, internal contradiction or overstatement of evidence, this is pass: false. None of the defects changes a claimed digit.

## 1. Material defects

D1. Count in prose contradicts the folder's own table. DESIGN_PROVENANCE.md lines 676-679 say: "Among the pairs section 2 names, fourteen contradict inside the claimed 274: adjacent `215-313 | 314-400` at decimal 267, adjacent `44-211 | 212-314` and nine more at 274 or 273, gapped `9-207 | 311-400` at 273, gapped `100-228 | 239-333` at 266." That list adds up to 1 + 1 + 9 + 1 + 1 = 13, not fourteen. The folder's own table (DESIGN_PROVENANCE.md lines 286-296, the same table as CLAIM.md lines 164-174) has `44-211 | 212-314` plus TEN more at licence 274: 48-212, 65-217, 67-218, 80-223, 118-244, 129-251, 142-260, 152-267, 164-276, and 36-209 (wrong at 273). That makes eleven, as CLAIM.md line 182 and DESIGN_PROVENANCE.md line 303 both say. The output of code/measure_overclaims_2026-12-03c.py lists the same eleven. "nine more" should be "ten more". This is the same kind of error the folder has already corrected several times ("two" became "eleven", "six" became "seven", "all five" became "seven").

D2. A false provenance statement about which program produced which figure. DESIGN_PROVENANCE.md lines 18-23 say: "Every licensed count, accuracy and overclaim for a named pair in section 2 comes from `code/measure_overclaims_2026-12-03c.py`". They then list "Two exceptions": the parity figures and the 0.158/0.520 offsets. Section 2 runs from line 135 to line 482. It also names, with licensed count and accuracy:
- `59-92 | 93-121`, licenses 87, correct to 82 (line 436);
- `32-112 | 199-242`, licence 147, and `82-157 | 196-251`, licence 174 (lines 437-438);
- `56-215 | 216-318` and `100-234 | 235-334`, each licensing 276 and clashing at 275 (lines 447-449).

None of these five is in the program's NAMED list (code/measure_overclaims_2026-12-03c.py lines 239-268, 27 entries, which I counted). No shipped program prints them. I recomputed all five with my own exact code, and the figures are correct: 87/82, 147/140, 174/167, 276 with a clash at 275, and 276 with a clash at 275. So the figures are true but the provenance statement is false, and the list of exceptions is incomplete.

A related gap: CLAIM.md line 85 says that every row of the table at lines 87-92 is "exact-rational and reproducible from the shipped certificates". The worst-case values M = 5, 7 and 9 in rows 2-4 are maxima over populations of up to about 10^9 pairs. The worst overclaim of 6 at licence 272 (CLAIM.md lines 149-150) is also a population maximum. No shipped program performs any of these searches, no document says who did, and none of them appears in the folder's lists of figures it cannot reproduce (REPRODUCE.md lines 7-15, DESIGN_PROVENANCE.md lines 42-94). My own enumeration reproduces all four values (section 4), so they are correct. Their provenance is undisclosed.

The same paragraph also contradicts itself in a smaller way. DESIGN_PROVENANCE.md lines 15-16 say the survey is "the only shipped program that prints the figure 261". Lines 16-17 then attribute "the licensed counts ... in sections 1 and 5" to the 12-03c extrapolator and the parity program. But sections 1 and 5 both quote 261 (lines 107 and 630). Section 5 also quotes 275 for 96-232|233-333 (line 630), which only measure_overclaims_2026-12-03c.py prints.

D3. A false statement that overstates the pre-registration. DESIGN_PROVENANCE.md lines 114-115 say: "Every design in rows two to four of that table is of that class". Row three (line 106) is "a survey of competing designs; the parity split of [96,333] was the best of it". PREREG.md lines 53-54 define the pre-registered class as "two ranges with no shared n: a low block and a high block, each of at least 20 values". The parity split of [96,333] uses odd n against even n. That is not two ranges, and it is not a low block and a high block. The same is true of the other survey designs: mod-4, mod-3, both combs, and the shells, which put two ranges into one block (code/design_survey_2026-12-01d.py; DESIGN_PROVENANCE.md lines 520-527). So the 276 figure, which the claim's history rested on until it was withdrawn, came from a design outside the pre-registered class, and the sentence says the opposite. The error favours the claim. The current condition (a) pairs are in the class (I checked: blocks of at least 103 values, no shared n), so the claimed digits are not affected.

D4. Evidence overstated by omission: an adjacent counterexample to the headline threshold, found by the folder's own enumeration and not reported. The folder presents "no adjacent pair licensing 275 or more contradicts the claim" in three places:
- as "the honest threshold" (REPRODUCE.md lines 501-504);
- as "What makes it credible" (REPRODUCE.md lines 597-599);
- as "the test that matters ... Try to find one" (DESIGN_PROVENANCE.md lines 683-686).

Those sentences are scoped to the 1,126,409-pair enumeration, which stops at n = 400. Within that scope they are true; I reproduced the count of 0. But the folder's own 14,489-pair enumeration (CLAIM.md lines 259-266, DESIGN_PROVENANCE.md lines 380-397) covers blocks up to n = 405. Its population includes the ADJACENT pair `213-315 | 316-405` (blocks of 103 and 90 values). I verified that pair with exact rationals. It licenses 275 and is correct to 273 against the 334-decimal reference. It is wrong at decimal 274, with digit 5 against the claim's 6. DESIGN_PROVENANCE.md lines 395-397 cover it only as one of "11 more that only the wider cap can see". The same sentence calls the other 82 "all gapped", and the folder never says that one of the 11 is adjacent. With rows to 405, and also to 486, it is the only adjacent pair licensing 275 or more that contradicts the claim (enumerated with both blocks >= 20 values). Its +20% step, `213-378 | 379-486`, licenses 324 and agrees with all 274 decimals. So it reverts under condition (c) and does not defeat (a) and (c) together. It does contradict the threshold the folder calls the reason the claim is credible. The folder's own data turned this up, and the folder does not report it. (The pair uses rows 401-405, which carry one proof of their bracket rather than two, as the folder notes for those rows.)

## 2. Lesser defects

D5. CLAIM.md line 284 says "Two further things a reader should know", and three bullets follow, at lines 286, 293 and 298.

D6. REPRODUCE.md lines 29-30 say LOG.md "is two levels above this folder, at the workspace root". It is three levels above, at <WORKSPACE>/LOG.md. Two levels above the folder is <WORKSPACE>/runs, which has no LOG.md. (I checked with test -e.) "At the workspace root" is correct.

D7. Smaller wording problems:
- CLAIM.md line 415 says certificates.sha256 does not cover "the three documents". The folder has seven .md documents and five .txt/.json documents, so "the three" is stale or ambiguous.
- CLAIM.md lines 223-224 and DESIGN_PROVENANCE.md line 332 say merge_exact_certs_2026-12-01.py "lives in the run directory". It is in the run directory's code/ subfolder.
- REPRODUCE.md line 591 says "None of the five figures is reproducible", but the table above it holds eight figures (plus 2,481 and 1,562), so it is unclear which five are meant.
- REPRODUCE.md line 58 points to code/extrapolate_disjoint_2026-12-03b.py for the order of operations rather than to the claim program 12-03c. The code is the same, so this is harmless.

## 3. What I ran, command for command, and what it printed

All commands were run from the claim folder unless a line says otherwise.

- `sha256sum -c MANIFEST.sha256`: all 34 entries OK. The manifest covers every file except itself (35 files). `sha256sum -c object/certificates.sha256` run from the top: 2 OK. Run from object/, it fails with "No such file or directory", exactly as CLAIM.md lines 424-426 say.
- REPRODUCE.md section 1 one-liner (lines 89-93): "OK" for both files.
- REPRODUCE.md section 2 width one-liner (lines 134-150): prints `widest relative width: n = 149 4.173764579E-441`, as stated.
- REPRODUCE.md section 3 AST one-liner (lines 395-434): all nine lines print True. The NAMED lists of the three measurement programs hold 16 / 18 / 27 entries, and the NAMED diff of measure 12-03 against 12-03c is exactly the 11 added tuples.
- `code/extrapolate_disjoint_2026-12-03c.py object/certs_exact_1-400_dps450.jsonl record/b073001.txt OUT`. Output:
  - pairs: 10-214|215-333 205+119 pins 367/345 AGREE 281; 40-220|221-333 181+113 pins 365/348 AGREE 285; 80-230|231-333 151+103 pins 363/352 AGREE 279. The three agree on 279.
  - "THE CLAIM: 274 decimals", 5 below 279.
  - witnesses: 326 / 328 / 334, "condition (c), strict reading: HOLDS".
  - "first 50: match".
  - parity of [96,333]: 119+119, pins 384/384, AGREE 276.
  - continuation 98567872.
  - The written digits file is byte-identical to object/beta_decimals_274.txt.
  This matches REPRODUCE.md lines 364-375 line for line. The 12-03 and 12-03b files print byte-identical stdout. 12-01 and 12-02 are identical to each other and differ from 12-03c only in 276/3 against 274/5.
- `code/measure_overclaims_2026-12-03c.py object/certs_exact_1-400_dps450.jsonl object/beta_decimals_274.txt`. Every figure in CLAIM.md lines 161-176, DESIGN_PROVENANCE.md lines 208-219, 237-239, 283-298 and 339-343, and the five items in DESIGN_PROVENANCE.md section 6 item 3, matches this output. Seven pairs step and revert (319-328). Seven need rows 411-480. The closing summary still says "already reaching n = 400", as disclosed.
- The same program on shipped certificates plus logs/certs_ext_401-486_dps450.jsonl:
  - concatenated as-is: exits with "duplicate row n=401", as CLAIM.md lines 216-218 say;
  - after removing duplicate lines (492 lines become 486): all fourteen revert, and the seven that need extension rows license 319, 325, 326, 327, 328, 328 and 330, as CLAIM.md line 249 and DESIGN_PROVENANCE.md line 695 say.
- The extension file holds 92 lines and 86 distinct n (401-486). n = 401-406 appear twice, and each pair of copies is byte-identical. Every row has verdict PASS and clears_1e-60 true. exact_recheck is null in all 92. n+2 points, n+1 coefficients and n root intervals hold in every row. This matches CLAIM.md lines 205-233 and RESULT errata item 3.
- run/code/merge_exact_certs_2026-12-01.py `qualifies()` tests dps, verdict, clears_1e-60, exact_recheck (fmpz, ok, no problems, clears) and the L/U shape, and nothing else, as CLAIM.md lines 226-227 say.
- `code/design_survey_2026-12-01d.py` with the two arguments: the 16 rows match DESIGN_PROVENANCE.md lines 518-535 exactly, including the "vs the claim" column. The three stale outputs described in lines 490-505 are present. Without arguments it fails with IndexError, as section 6 item 2 says.
- `code/extrapolate_parity_2026-12-01.py`: output as REPRODUCE.md line 326 describes. At decimal 277 the odd and even blocks give 4 and 0, and the n_max = 400 determinations give 5.
- `code/extrapolate_v2_certified.py` with the shipped certificates: "best agreement at m = 151", blocks 97..248 | 249..400, 298 decimals, and the 0.000e+00 underflow line. Matches REPRODUCE.md line 327.
- `code/remez4.py --audit`, run on a scratch copy of code/: fails with ModuleNotFoundError: No module named 'remez4_flint', as REPRODUCE.md lines 41-51 say. (The four candidate modules are in run/code/.)
- `certify_ladder_v2.py 1-4 120 0 - --solver=remez4 --certs=out/recheck.jsonl`, run on a scratch copy of code/ so that out/ was not created in the claim folder, with a wrapper adding code/ to sys.path because -I drops it. Output: four rows PASS, rel width 0.000e+00 on row 1, E_1 printed as a zero-width bracket to 70 decimals, backend int. The rebuilt brackets overlap and contain the shipped rows 1-4. AUTO_INT_MAX_N = 50 and the default solver remez3 are as REPRODUCE.md lines 291-308 say. All 400 shipped rows record backend fmpz.
- Metadata of all 400 shipped rows: verdict PASS, clears_1e-60 true, dps 450, solver remez4, exact_recheck ok with backend fmpz and no problems, n+2 / n+1 / n counts correct, no gaps or duplicates. relative_width and exact_recheck.relative_width are 0.0 in all 400 rows, as CLAIM.md lines 391-397 say.

## 4. Independent verification, with my own code (no shipped code reused)

Digits (scratch my_extrap.py and verify_main.py). Exact rationals only. Lagrange weights at x = 0 are computed in closed integer form, w_i = prod_{j != i} n_i^2 / (n_i^2 - n_j^2), and every block passes the checks sum w_i = 1 and sum w_i x_i = 0. Each f(n) enters as the interval [2n L, 2n U] from L_man_exp and U_man_exp. Digits are truncated.
- Pairs: 281 (pins 367/345), 285 (365/348), 279 (363/352). The three agree on 279, and all 274 claimed decimals match.
- Witnesses: 326 / 328 / 334 (pins 351/326, 349/328, 346/334), each reproducing all 274 decimals.
- Raises checked as exact fractions: 257/214, 6/5, 6/5 and 400/333 are all >= 6/5.
- Continuation 98567872. Decimals 263-272 are 3276809997, as DESIGN_PROVENANCE.md line 392 says.
- The b-file has 50 single-digit terms at indices 0..49, and they match the first 50 decimals. data/ and record/ copies are byte-identical.
- The CLAIM.md line 20 string equals object/beta_decimals_274.txt.
- The value, and the value plus 10^-274, both lie inside the cited enclosure [0.280169499016595460711186, 0.28016949904799999998].

Certificate rows from the definition (scratch check_rows.py; exact fmpq arithmetic in python-flint, no balls, no floats):
- Method: g(s) = sum c_k T_2k(s) - s, using T_k(2s^2-1) = T_2k(s). Points: n+2, strictly increasing, in [0,1]; g strictly alternates; min|g(s_i)| >= L exactly. Root intervals: n of them, a_j > 0, b_j <= 1, ordered and disjoint, each with a strict sign change of g' (or exact zero); Descartes sign changes of g' <= number of intervals. Then max(|g(0)|, |g(1)|, |g(a_j)| + M2 (b_j - a_j)^2 / 2) <= U exactly, with M2 = sum |c_k| (2k)^2((2k)^2 - 1)/3.
- Rows checked: 9, 11, 13, 203, 210, 228, 292, 321, 327 and 373 (random.Random(20261205).sample over 2..400), plus 149 (the widest) and 400 (the largest), plus 1, 2, 3 and 40 as anchors. Results: all 16 PASS, with every test true.
  - In every row, the Descartes sign-change count of g' equals n.
  - (min|g| - L)/L ranges from about 2^-1561 (n = 2) to 2^-2295 (n = 373, about 1e-691). That fits REPRODUCE.md lines 192-193 ("about 1e-703 relative" on the tightest rows).
  - Exact relative widths are about 2^-1462 to 2^-1476, which is 1e-440 to 1e-444.
  - Time per row: n = 149 52 s, n = 292 516 s, n = 373 1177 s, n = 400 1461 s.
- Row 1 is exactly 1/8 with zero width.
- VERIFICATION_METHOD.txt asks for the upper bound "by interval subdivision". I used the critical-point (Descartes plus root-interval) argument instead, which is rigorous and is the one REPRODUCE.md section 2 documents.

Population figures (scratch enum_blocks.py, enum_pairs.py, enum_gapped.py, enum_14489.py). This is a fast cross-check path: block centres come from an integer Neville tableau at 10^-1300 fixed point, and half-widths from closed-form |w_i| in log-floats. It agreed with the exact pinned counts on all 11 blocks I compared, and every pair I quote below was re-verified exactly.
- 77,421 blocks of at least 8 nodes, n <= 400. Adjacent pairs licensing >= 240: 1,126,409. Of these, 27 are clipped, 2,454 overclaim, 935 contradict the 276-string and 907 contradict the 274-string.
- Pairs licensing >= 276: 466,132, of which 1,535 overclaim, 16 contradict the 276-string and 0 contradict the 274-string. Adjacent pairs licensing >= 275 that contradict: 0. The highest licence among the 907 is 274, and exactly the eleven named pairs reach it.
- M = 4 over adjacent pairs licensing >= 240. Five pairs reach it: 22-201|202-301, 38-233|234-348, 50-232|233-345, 114-257|258-365 and 168-267|268-352.
- Untestable 283 and testable 624, all 624 reverting. With rows to 486, all 907 revert.
- Family of pairs with both ends <= 333: 5,410,240. Of these, 6,358 contradict, 4,548 contradict with licence >= 100, and 140 of those still contradict after the step. The example 26-170|171-254 (licence 222, clash 221) steps to licence 267 with a clash at 267, as stated.
- The best adjacent pair with a >= 96 and c <= 333 is 96-232|233-333 at 275, and it is unique.
- Worst overclaims:
  - adjacent, 20-value floor, no window: 5, at 59-92|93-121;
  - disjoint with gaps allowed, 20-value floor, no window: 7, at 32-112|199-242, 82-157|196-251 and two others;
  - 8-node floor: 9, at 90-99|221-228;
  - contradicting pairs licensing >= 265: 6, at licence 272 (3-203|218-316).
- The 14,489 enumeration (n <= 405, both blocks >= 20 values, disjoint):
  - exactly 14,489 pairs, with per-length counts 1508/1044/6468/927/1073/836/1102/963/1498/909;
  - the highest licence is 276;
  - every pair reverts and agrees with all 274 decimals;
  - the 82-pair subset at n <= 400 is 78 at 275 and 4 at 276, with clashes 3/18/61, smallest block 90, all gapped;
  - there are 93 at n <= 405, including the adjacent 213-315|316-405 (D4).
- The parity splits [114,333], [122,333] and [130,333] contradict at 267, 263 and 258. Each reverts under both [lo,400] and [lo,401] (licences 332/333, 328/328, 324/325). [50,333], [70,333] and [82,333] overclaim by 1, [261,400] by 2 and [96,333] by 0.
- RESULT_extension figures, recomputed with my code:
  - pairs 325 / 328 / 332;
  - witnesses 301 / 305 / 309;
  - the 5(b) pins table;
  - 5(c) pins 401 / 350 / 267.
- The Spearman figure is -0.727, or -0.668 with the reference-capped blocks excluded, which matches -0.73 / -0.67. The parity offsets come out as -0.158 and -0.520 units of 1e-276.

## 5. The margin: arithmetic and population

- Arithmetic: 279 - (1 + 4) = 274 is correct. M = 4 over the stated population (adjacent pairs, blocks >= 8, n <= 400, licensing >= 240) is correct by my enumeration.
- Rule against population. PREREG_extension_2026-12-01.md lines 69-74 measure M over adjacent pairs "at the new cap" and state no licence window. Without the window the adjacent maximum is 5, which would give 273. This gap is disclosed plainly in CLAIM.md lines 126-140, DESIGN_PROVENANCE.md lines 432-440 and REPRODUCE.md lines 456-460 and 580-585. It is not glossed over.
- The cap. The folder says M was never measured at the new cap (CLAIM.md lines 152-155). I measured it, with a 20-value floor. At cap 405 and at cap 486 the windowed adjacent M is still 4 and the unwindowed M is still 5, so the cap gap changes nothing. PREREG.md's 20-value floor, against the enumeration's 8, also changes nothing: every pair licensing >= 240 already has blocks of at least 20.
- The design class. PREREG.md lines 53-54 admit gapped pairs. Over that class the unwindowed M is 7, giving 271, and this is disclosed (CLAIM.md lines 142-150). The folder does not state one further figure that I measured: with the same >= 240 window over the full gapped class, M = 6 (at 3-203|218-316, licence 272, and 154-249|304-379, licence 243), which would give 272. The folder does disclose the 6 at licence 272 as a fact about contradicting pairs (CLAIM.md lines 149-150). I record this as a gap that is effectively disclosed, not as a defect. The claim openly takes the adjacent figure the rule's wording names.

## 6. What I could not verify

- The randomised-interleaving rates (239/300, 227/300), the 16,950-pair grid, and the random gapped samples (1,588 of about 3,000,000; 354 of 4,000,000): no draws or grid are recorded.
- The statement that the extension rows "were checked separately" for counts beyond what I checked myself (I confirmed the point/coefficient/root counts).
- Rows I did not check from the definition. I checked 12 of 400 plus 4 anchors; for the rest I rely on their recorded verdicts.
- The OEIS live state; no network was used.
- Nothing I could not verify contradicts the folder.

pass: false
