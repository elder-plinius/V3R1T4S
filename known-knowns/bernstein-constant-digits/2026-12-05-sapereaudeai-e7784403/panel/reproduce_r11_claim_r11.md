# REPRODUCE review: claim_r11 (274 decimals of Bernstein's constant)

context: independent REPRODUCE reviewer, a Claude agent run as a subagent by the coordinator, on the operator's Windows 11 laptop, 2026-12-05 07:38 to 08:30 (+0100). Python 3.11.15 from v3r1t4s/.venv run with -I -u (python-flint 0.9.0, numpy 2.4.6), Git Bash. I read the claim folder, plus these run-directory items it names: code/merge_exact_certs_2026-12-01.py (read), logs/certs_ext_401-486_dps450.jsonl (used as data), and the file listings of the run directory, code/, logs/ and data/. I hashed claim_r10/CLAIM.md and claim_r10/DESIGN_PROVENANCE.md without reading them. I did not list or open anything under panel/ or outbox/. No network, no git writes, nothing installed. The run was cut off once by a transport failure and then resumed. All scratch work is in <SCRATCH>/r11/.

## Verdict in one paragraph

The arithmetic holds. The claimed 274 decimals follow exactly from the shipped certificates. I checked this with my own exact-rational code, and the shipped programs print what REPRODUCE.md says they print. Every one of the 486 certificate rows passes my own de la Vallee Poussin bracket check. I also re-ran from scratch the 1,126,409-pair adjacent enumeration that the folder says is not reproducible here, and every headline figure matches. The documents are another matter. The folder's own integrity manifest fails. The documents contradict each other, and sometimes themselves, on several counted facts: six vs seven, 4 vs 6/7, two vs eleven, and whether rows above 400 exist. Several statements are false: "the largest overclaim measured anywhere is 4", "monotone across all five", "every figure in the table is the output of measure_overclaims", "three figures". Finally, the folder does not disclose that M = 4 depends on a licence window (>= 240) that the margin rule never states. These are material defects in accuracy, so the verdict is pass: false. None of them changes a digit.

## Was the folder stable during my run

Yes. CLAIM.md and DESIGN_PROVENANCE.md hashed bf531c63... and 40d896d3... at 07:42, 08:03 and 08:26. They are byte-identical to the snapshots I took at 07:42. MANIFEST.sha256 hashed 9ca8944d... at 08:03 and 08:26. All other 32 files matched the manifest at 07:42 and at 08:26. The folder held 35 files throughout, and nothing was modified after 07:36:27. My first read of CLAIM.md came after 07:38, so I reviewed the current text.

## What I ran

1. `sha256sum -c MANIFEST.sha256` and `sha256sum -c object/certificates.sha256`, both from the folder root.
2. `code/extrapolate_disjoint_2026-12-03c.py` with the shipped certificates and `record/b073001.txt`. I also ran the 12-01, 12-02, 12-03 and 12-03b versions, `extrapolate_parity_2026-12-01.py`, `extrapolate_v2_certified.py` and `design_survey_2026-12-01d.py`.
3. The nine-line AST lineage check from REPRODUCE.md lines 387-426, copied verbatim into a scratch script.
4. `code/measure_overclaims_2026-12-03c.py` twice: once on the shipped certificates, and once on a 1-486 file I built in scratch from the shipped rows plus a de-duplicated copy of logs/certs_ext_401-486_dps450.jsonl.
5. My own code, none of it derived from the shipped programs:
   - myverify.py: exact rationals with integer Lagrange weights w_i = prod n_i^2/(n_i^2-n_j^2). It covers the three pairs, the three witnesses, the 298 reference, the b-file, the Yang enclosure, the eleven pairs, the parity splits and the parity block offsets.
   - rowcheck.py / rowcheck_all.py: an independent bracket check in Arb at 6000 bits from exact rational inputs, run on all 486 rows. For L it checks n+2 increasing points in [0,1], strict alternation, and min|g| >= L. For U it checks that n disjoint root intervals in (0,1] each hold a sign change of g'. Descartes' rule caps g' at n positive roots, since g' has n+1 terms. It then applies Markov's bound on T_2k'' and checks the result is <= U. VERIFICATION_METHOD.txt asks for interval subdivision to bound U. I used this root-count argument instead because subdivision to 1e-441 relative is impractical; it is equally rigorous. I also ran negative tests: raising L, lowering U, squaring the points and duplicating a root interval each made the check fail, as it should.
   - enum_blocks.py: outward-rounded fixed-point enclosures for all 112,101 contiguous blocks of at least 8 nodes with n <= 480. Forty blocks matched exact-rational enclosures exactly.
   - analyze.py and follow-ups: exhaustive adjacent and gapped pair enumerations, with exact-rational confirmation of every pair I cite below.

## Verified myself (no defect)

- Digits. My exact arithmetic gives the three pairs 10-214|215-333, 40-220|221-333 and 80-230|231-333 pins 367/345, 365/348 and 363/352, and licences 281, 285 and 279. Pairwise agreement is 279. The first 274 decimals of each pair equal object/beta_decimals_274.txt byte for byte. Decimals 275-285 are 98567872180, which matches CLAIM.md line 25 ("9, 8, 5, 6, 7"). The witnesses 10-257|258-400, 40-264|265-400 and 80-276|277-400 license 326, 328 and 334 and agree with all 274 decimals. 97-248|249-400 licenses 298 and agrees with the 334-decimal reference on all 298. The first 50 decimals match record/b073001.txt (offset 0,1). The value lies inside the Yang enclosure quoted at CLAIM.md lines 439-440, whose width is 3.1404539e-11.
- Claim program. 03c prints exactly the output REPRODUCE.md lines 356-366 describe, and with a third argument it writes a file identical to the object. The 12-03, 12-03b and 12-03c outputs are byte-identical. 12-01 and 12-02 print the 276-decimal string, of which the 274 claim is a prefix. All nine AST lines print True. The measure files carry 16, 18 and 27 NAMED entries.
- measure_overclaims_2026-12-03c.py, shipped rows. Every figure in the CLAIM.md lines 130-145 table and in the DESIGN_PROVENANCE.md section 2 tables (lines 200-209 and 275-288) matches its output. That covers the LIC, C334, CLASH and step columns, including 327/327/327/328/328/328/319 and the needs-rows values 480, 411, 418, 428, 435, 444 and 480. The single-blocks lines also match: 371/247, 345/305, 367/281, 363/283 and 352/279.
- measure_overclaims, de-duplicated 1-486 file. The seven designs that cannot be stepped from the shipped rows step and revert, licensing 319, 328, 327, 330, 328, 326 and 325. That is the multiset 319, 325, 326, 327, 328, 328, 330 given at CLAIM.md line 203 and DESIGN_PROVENANCE.md line 664.
- design_survey output. It matches the DESIGN_PROVENANCE.md section 3 table (lines 492-509), including notes 1-3 at lines 464-479.
- The eleven pairs licensing exactly 274. Their 274th digits are 3, 4, 5, 4, 5, 3, 5, 4, 5, 4, 5, consistent with "3, 4 and 5" at CLAIM.md line 152.
- Parity splits:
  - [50,333], [70,333] and [82,333] overclaim by 1 (licences 291, 286, 282).
  - [114,333], [122,333] and [130,333] license 267, 263 and 258, contradict at those decimals, and have 110, 106 and 102 nodes per block.
  - The parity blocks of [96,333] sit 0.1584 and 0.5196 units of 1e-276 below the reference centre.
  - All of this matches DESIGN_PROVENANCE.md lines 131-145. The three contradicting splits revert both at [n0,400] (licences 332, 328, 324) and at the strict [n0,401] (333, 328, 325).
- Certificates, shipped rows. 400 rows, n = 1..400, ascending, no duplicates. Every row has verdict PASS, clears_1e-60 true, exact_recheck fmpz ok, dps 450 and solver remez4, and relative_width reads 0.0 in all 400. The exact widest relative width is 4.17376457895e-441 at n = 149 (REPRODUCE.md line 144). All 400 pass my independent bracket check. The tightest L-side margin is 1.96e-703 relative, at n = 396, which matches REPRODUCE.md line 184.
- Certificates, extension rows 401-486. All 86 pass my independent bracket check. All carry exact_recheck null, as CLAIM.md lines 179-180 disclose. The merge filter (qualifies() in code/merge_exact_certs_2026-12-01.py) would reject them, as CLAIM.md line 181 says.
- The adjacent enumeration, reproduced independently. The folder says this is not reproducible from its code; I re-ran it.

  | figure | my result |
  |---|---|
  | adjacent pairs, blocks >= 8, n <= 400 | 9,585,345 |
  | of those, licensing >= 240 | 1,126,409 |
  | overclaiming | 2,454, plus 27 clipped (2,481 with them) |
  | contradicting the 276-decimal string / the 274 claim | 935 / 907 |
  | licensing >= 276 | 466,132 |
  | of those: overclaiming / contradicting the 276-string / contradicting the claim | 1,535 / 16 / 0 |
  | licensing >= 275 and contradicting the claim | 0 |
  | max overclaim (licence >= 240) | 4 |
  | max licence among contradicting pairs | 274 |
  | pairs at that licence | exactly the eleven named |
  | contradicting pairs that cannot be stepped / can be stepped | 283 / 624 |
  | survivors among the 624 | 0 |
  | the 283, stepped with rows to 480 | all revert |
  | best adjacent pair in [96,333] | 96-232|233-333 at 275, unique |
  | 5,410,240 family (blocks >= 8, b <= 333) | size confirmed |

  Of the 16 that contradict the 276-string, 14 clash at 276 and 2 at 275 (56-215|216-318 and 100-234|235-334), as DESIGN_PROVENANCE.md lines 418-424 say.
- Gapped and adjacent disjoint pairs, n <= 400, blocks >= 20 (719,469,390 pairs):
  - No pair that contradicts the claim licenses more than 276 (3-207|242-339).
  - Contradicting pairs at licence 275 / 276 number 78 / 4, matching DESIGN_PROVENANCE.md line 383.
  - Contradicting pairs licensing >= 265: 13,414. With rows to 480 all of them step, and none still contradicts. This supports CLAIM.md lines 209-220 within this range. Their 14,489 uses n <= 405, which I did not reproduce exactly.
- Smaller items, all checked: the file sizes, MANIFEST coverage (every file except itself), certificates.sha256 covering exactly two files, record/b073001.txt identical to data/b073001.txt with sha256 3743af34..., the n = 1 four-reading table at CLAIM.md lines 407-412, the +20% raises, the node counts, and 167 = 274 - 107.

## Findings (defects), most serious first

1. The folder's own integrity check fails.
   - CLAIM.md lines 365-370 tell the reader to verify the whole folder with `sha256sum -c MANIFEST.sha256`. That command reports `CLAIM.md: FAILED` and `DESIGN_PROVENANCE.md: FAILED`.
   - The manifest lists b43bf0bb... and 243e310f.... The files are bf531c63... and 40d896d3..., and they do not match the claim_r10 copies either.
   - Modification times: MANIFEST.sha256 07:35:30, CLAIM.md 07:36:20, DESIGN_PROVENANCE.md 07:36:27. The two documents were edited after the manifest was written.
   - So the two documents a reader most relies on are not the ones the manifest certifies.

2. Six vs seven, in the same section. CLAIM.md line 176 says "With those rows the step can be applied to all six, and all six revert." Lines 158-159 of the same file say seven of the fourteen are untestable, and note that "earlier drafts of this sentence said six". Lines 200-204 say "the seven this folder's own ladder cannot reach ... All fourteen revert." The measured number is seven; see the measure_overclaims runs above.

3. "Largest overclaim" contradicts itself and is false.
   - CLAIM.md line 82 says "The largest overclaim measured anywhere is 4."
   - The same file, lines 115-117, reports 6 and 7. REPRODUCE.md line 565 and the 03c docstring (lines 40-43) also say 4.
   - CLAIM.md lines 115-118 contradict themselves. The 6 is defined "among contradicting pairs licensing 265 or more", yet the next sentence says "Those figures occur at licences 37 and 87, far below this claim's window".
   - I find the 6 at licence 272, inside the window: 3-203|218-316 is gapped, 201+99 nodes, licenses 272, correct to 266, and contradicts the claim at decimal 267 (exact rationals). So I confirm the 6 itself.
   - At licences 37 and 87 the adjacent overclaims are 5, not 6 or 7. Examples: 14-32|33-46 (licence 37) and 59-92|93-121 (licence 87).
   - In the pre-registered class (blocks >= 20, any disjoint pair) the worst overclaim with no window is 7, at licences 145-194. Examples: 32-112|199-242 at 147 and 82-157|196-251 at 174.
   - Among disjoint pairs with blocks down to 8 it is 9: 90-99|221-228 at licence 41, exact.
   - The "reported 7" for that population is therefore also an undercount. That figure is attributed to a reviewer, but the folder uses it to argue the large overclaims sit far from the window.

4. The margin's pre-registration is misdescribed in a way that favours the claim.
   - PREREG_extension_2026-12-01.md lines 53-54 and 69-71 define M as the largest excess over an enumeration of adjacent pairs. They state no licence window.
   - The folder's M = 4 is the maximum over adjacent pairs licensing >= 240. I reproduce that.
   - Over all adjacent pairs the maximum is 5. One example, 59-92|93-121 (34+29 nodes, licence 87, correct to 82), even meets PREREG.md's 20-value floor.
   - Read literally, the rule therefore gives MARGIN 6 and D = 273. No document says M = 4 depends on the >= 240 window.
   - CLAIM.md lines 110-124 do disclose the class mismatch, and so the reading that gives 272. But DESIGN_PROVENANCE.md lines 412-414 say "So the margin was pinned to 5 either way by that file". Neither the measured branch nor the fallback branch of the amendment actually fired. DESIGN_PROVENANCE.md never mentions the class mismatch.
   - REPRODUCE.md lines 448-449 and 565-566 say the margin "is calibrated directly against that measured 4" without either caveat.

5. Two vs eleven. REPRODUCE.md lines 479-481 say "907 that contradict the claimed digits, two of them licensing exactly 274". That is the stale figure the 12-03c file was created to correct (03c docstring lines 60-64). It contradicts REPRODUCE.md's own line 313 ("at least eleven"), CLAIM.md line 151, measure_overclaims output, and my enumeration, which finds exactly eleven.

6. The claim program contradicts CLAIM.md.
   - code/extrapolate_disjoint_2026-12-03c.py docstring lines 96-99 say: "The rows the step would need do not exist. A pre-registered attempt to build them failed".
   - CLAIM.md lines 168-176 and DESIGN_PROVENANCE.md lines 310-315 call exactly this false.
   - The folder flags the same error in measure_overclaims' closing summary (CLAIM.md lines 205-208, DESIGN_PROVENANCE.md lines 665-669). It nowhere flags it in the claim program, which REPRODUCE.md line 313 presents as the corrected file.

7. "Every figure in the table" is false.
   - CLAIM.md lines 155-156 and DESIGN_PROVENANCE.md lines 297-298 say every figure in the contradicting-designs table is output by measure_overclaims_2026-12-03c.py. Its NAMED list (lines 239-268) holds no parity design. The parity row (CLAIM.md line 146, DESIGN_PROVENANCE.md line 289: 267, 263, 258, "all three revert") is printed by no shipped program.
   - DESIGN_PROVENANCE.md lines 18-20 claim the same for "every licensed count, accuracy and overclaim for a named pair in section 2". The section 2 parity figures (lines 131-145) and the 0.158 / 0.520 offsets come from no shipped program either.
   - I reproduced these numbers and they are correct, so the error is in provenance, not in the values.
   - The folder also does not say which step "all three revert" uses. Its own line 454-455 says the parity step to 400 fails the strict reading. Both readings revert (see Verified).

8. A false monotonicity claim. DESIGN_PROVENANCE.md lines 559-560 say "the ordering is monotone across all five". Its own table (lines 551-557) and the measure_overclaims output show otherwise: 80-230 pins 363 and is correct to 283, while 231-333 pins 352 and is correct to 279. Fewer pins and fewer correct decimals breaks the claimed anti-ordering.

9. "Three figures" understates. REPRODUCE.md lines 7-10 say "Three figures quoted in DESIGN_PROVENANCE.md ... are not reproducible ... that file lists them in its opening paragraph". That list (DESIGN_PROVENANCE.md lines 39-84) has about ten items: 239/300, 227/300, 0/509, 37/509, 3243, the 1,126,409 enumeration and its sub-figures, the 16,950 grid, 5,410,240/4,548/1,588/354, 283/624, and the Spearman figure. The folder's own 14,489 enumeration is also unreproducible (CLAIM.md lines 215-216).

10. Missing-file accounting is wrong, and some named files are not where a reader would look.
    - REPRODUCE.md lines 21-27 list five items missing from the folder. They say "Two of them have shipped equivalents and three do not". The second equivalent given is data/b073001.txt, which is not one of the five and is shipped in this folder (claim_r11/data/b073001.txt, manifest line 29). Of the five, one has an equivalent and four do not.
    - LOG.md is said to "live in the run directory above". It is at v3r1t4s/LOG.md, two levels higher.
    - The shipped RESULT_extension_2026-12-02.md (lines 18-19 and 72-73) names `code/extrapolate_extension_2026-12-02.py`, `logs/extrapolate_extension_2026-12-02.log`, `code/diagnose_saturation_2026-12-02.py` and `code/diagnose_highblock_2026-12-02.py`. None is in claim_r11/code/; they exist only in the run directory. PREREG_extension line 5 likewise names `logs/rowcache_dps450.jsonl`.
    - REPRODUCE.md's disclosure covers none of these.
    - No document names the file that holds rows 401-486, although seven condition (c) verdicts and the 14,489 enumeration rest on it. That file is logs/certs_ext_401-486_dps450.jsonl in the run directory.
    - CLAIM.md line 287 calls RESULT_extension "in the run record", while line 170 says it is shipped in this folder.

11. A reproduction instruction that fails as written.
    - CLAIM.md lines 205-206 and DESIGN_PROVENANCE.md lines 661-664 say measure_overclaims "prints the per-pair verdict for all fourteen when given a certificates file reaching 486".
    - The only such data, logs/certs_ext_401-486_dps450.jsonl, has 92 lines: rows 401-406 appear twice, as byte-identical restart duplicates. Concatenating it with the shipped file makes the program exit with `duplicate row n=401`.
    - After I de-duplicated it, the figures reproduce. This step is not disclosed.

12. Smaller inaccuracies:
    - CLAIM.md lines 184-186 say the merge filter tests "n + 2 points, n + 1 coefficients and n root intervals". qualifies() tests none of those; it tests dps, verdict, clears_1e-60, the exact_recheck record and the shape of the L/U pairs.
    - "Measured twice independently" (CLAIM.md line 193; REPRODUCE.md line 580) conflicts with "three times independently" (DESIGN_PROVENANCE.md lines 334-335; 03c docstring lines 55 and 88).
    - RESULT_extension line 58 says "Both give D = 320 or 321". With margin 5 both give 320.
    - DESIGN_PROVENANCE.md lines 60-62 describe the panel's 4,548 as the contradicting pairs of the 5,410,240 family, "all of which revert". I count 6,358 contradicting pairs in that family; 4,548 is the count licensing >= 100.
    - Under the shipped program's own per-pair test ("STILL CONTRADICTS"), 140 of those 4,548 still contradict after the step. Example: 26-170|171-254 licenses 222 and clashes at 221. Its step, 26-204|205-305, licenses 267 and clashes at 267 (exact rationals). None reproduces its own contradicting digit, so "none satisfies (a) and the strict step and still contradicts" holds, but "all revert" does not under the folder's own definition of revert.

## Not verified by me

- The Zenodo record's content, the OEIS revision history (including the agreement with the 107 reverted digits), and the live A073001 term count. All of these need the network.
- The 14,489 enumeration and its per-length counts. My range was n <= 400; theirs was n <= 405.
- The 16,950-pair grid, the random-interleaving counts (239/300, 227/300), the 1,588 / 354 gapped samples and the Spearman figures.
- The certifier chain itself (certify_ladder_v2.py / remez4.py), and REPRODUCE.md's four-row rebuild. I checked the brackets from the definition instead.
- The DESIGN_PROVENANCE.md section 7 account of panel/ files, which I am forbidden to inspect.
- The timestamps in PREREG.md and PREREG_extension_2026-12-01.md beyond file modification times. Those are consistent: RESULT_extension's mtime is 2026-12-02 18:28 +0100 (= 17:28Z), and PREREG_extension's mtime is after its 13:55Z amendment.

pass: false
