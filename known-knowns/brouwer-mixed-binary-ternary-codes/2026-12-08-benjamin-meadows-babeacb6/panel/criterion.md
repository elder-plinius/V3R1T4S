# CRITERION verdict: brouwer-mixed-binary-ternary-codes, cell N(2,10,7)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T16:17:51Z

## 1. Bank entry

Fetched once with curl at 2026-12-08T16:14:29Z: https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json, HTTP 200, 6427050 bytes, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.

One entry has id brouwer-mixed-binary-ternary-codes. A program compared its fields with the text quoted in the brief, character by character:

```
matches 1
success_criterion equal: True
verification_method equal: True
```

## 2. My own all-pairs check (written from the definition before I read verify-it-yourself/)

Object: object/N-2-10-7-38words.txt, sha256 babeacb6397fae4c581dccc1d1f5efeb897b63aa30ad5a4cb64ac2407dccc160 (shasum -a 256). My script in my scratch folder skips the one `#` description line, requires each word to have length 12 with places 1-2 in {0,1} and places 3-12 in {0,1,2}, checks distinctness, and computes the Hamming distance of every pair (no sampling):

```
comment lines 1 bad 0
M 38 distinct 38
pairs 703 min distance 7 violations 0
OK
```

Distance distribution from my own count: `7:398 8:184 9:54 10:27 11:8 12:32`. After that I ran the claimant's checker (verify-it-yourself/check_mixed.py) and planted-bug script. Both printed the output shown in RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md, with the same distribution, exit 0 and PASS. All three planted bugs were rejected.

## 3. Live table cell and literature

Fetched once with curl at 2026-12-08T16:14:30Z: https://aeb.win.tue.nl/codes/23codes.html, HTTP 200, 52065 bytes, sha256 846761159fcca6e798ad80433cdccf757497382644f0513c2a53f4538e6af8e7. This is the same sha256 that the-record-we-beat/RECORD.md gives for the claimant's fetch at 15:53:28Z, so the page had not changed between that fetch and mine.

The d = 7 section has one table. Its header row reads `m\n, 0 ... 14`. A parser over that table gave:

```
row m=2 cells ['1', '1', '1', '1', '1', '2', '3', '4', '9', '19-24', '36-56', '77-144', '162-432']
N(2,10,7) cell text: 36-56
```

The page source shows `<td>36-<font color="red">56</font></td>`. The lower bound 36 is not coloured, and no note on the page names N(2,10,7): a search for "N(2,10,7)", "N(2,10," and "(2,10,7)" found nothing, and there is no source comment next to the cell. The page's introduction says the tables are copied from Brouwer, Hämäläinen, Östergård and Sloane (IEEE Trans. Inf. Th. 44 (1998) 140-161), with later improvements shown in red or purple.

- 38 > 36 (strictly greater than the lower bound): holds.
- 38 <= 56 (not above the upper bound): holds.
- m = 2 >= 1 and n = 10 >= 1: holds.

Literature search on the day: one arXiv search for "mixed binary/ternary" sorted by announcement date (newest first), fetched at 2026-12-08T16:15:09Z with HTTP 200. It returned 4 results: 2604.11963 (quantum hardware, unrelated), 2105.14697 (Collatz, unrelated), 1606.06930 (Litjens, semidefinite upper bounds) and 0808.1888 (interlace polynomials, unrelated). None of them gives N(2,10,7) >= 38. The Litjens paper gives upper bounds only.

## 4. Package text against object, logs, code and page

Scope sentence (first paragraph under "## What"): 38 distinct words, 2 binary places followed by 10 ternary places, minimum distance 7, above the lower bound 36 and not above the upper bound 56 of the cell as recorded from the fetch at 2026-12-08T15:53:28Z. My checks and my own fetch confirm each part of this. It claims no more than that.

Source of the lower bound: the package says the page names no source for 36 (README.md, RECORD.md). That is correct. The table's author, A. E. Brouwer, is credited with the page URL, and so is the 1998 paper the tables come from. A search for "solved", "first ever", "breakthrough" and "world record" over the package found only a code comment in mk_pslq.py ("multiplier twists solved exactly over GF(K)"), which describes linear algebra and is not a claim about the result.

Construction and counts, checked independently:
- how-we-built-it/spec.txt encodes, under the rule y[p_j] = map_j[x_j], a map that flips both binary places and permutes the ternary places by (t1 t4 t7 t5)(t2 t9 t8 t3), fixing t0 and t6. This matches the text. groupord.py gives order 4.
- My own Python orbit enumeration over all 236196 points gave `orbits 59778 sizes {2: 1458, 4: 58320} admissible 11016 points 42768`. The object is closed under the generator, so it is a union of orbits. The size of the radius-6 ball, which I computed myself, is 55716, matching the log's ball(d-1).
- I ran mk_pslq.py with arguments `3 10 7 36 8 1 DIR TW 2 1` in my scratch folder. TW = 0 wrote 24 files and TW = 1 wrote 24 files. Their names equal the 48 group names in logs/family-sweep-jobs.txt. spec_pgl9_o4_1-1-4-4_bf_2.txt is byte-equal to how-we-built-it/spec.txt. The script's projective-line groups do include the Frobenius map for q = 9, which supports the PΓL(2,9) statement.
- I compiled orbit_ils.c in my scratch folder and reran the search with seed 1 and 8000 steps. The output is identical to logs/original-run.log after its command line ("target reached at it=711", "done: best=38 words=38"), and the code it writes is byte-equal to the object without its first line.
- Seeds 1 to 4 with 40000 steps and target 57: my output is identical to logs/seed1-40000steps.log through seed4-40000steps.log after their command lines. Every run ends at best=38.
- I reran all 48 family-sweep jobs from logs/family-sweep-jobs.txt. My summary lines are identical to logs/family-sweep-seed1.txt. The best is 38 for pgl9_o4_1-1-4-4_bf_2 and the next best is 36, as stated.
- The tabu length of 7 to 27 steps (7 to 12 at most 1000 candidates), the xorshift generator with no clock, and the standard-library-only build all agree with orbit_ils.c.

(a) The package contains no code made by someone else: the only code it holds is the object, and the generated group files contain no codewords.
(b) Run times: the only stated time is 1.0 CPU seconds for the replay (README.md, RUN_IT_YOURSELF.md, COMMANDS.md). It matches logs/rebuild-run.log. COMMANDS.md says correctly that the original logs record no run times.
(c) All counts, steps, seeds, group counts and file counts agree with the logs and with my own runs, as listed above.
(d) The package names things that are not included, and says so plainly each time: the original run folders ("not included") and the earlier build of orbit_ils.c without ILS_INIT. The planned submission to A. E. Brouwer is stated as future.
(e) A search over every file for AI system, model or company names, local absolute paths, host names and e-mail addresses found none. The only hits were substrings inside the word "improved" in the C source.

## Problems found

None.

## Reasoning

The object is an explicit list of 38 distinct words in {0,1}^2 x {0,1,2}^10 with every pairwise distance at least 7, checked exhaustively by my own script. 38 is strictly greater than the live table's lower bound 36 and does not exceed its upper bound 56, and I re-fetched the page on the day. The arXiv search on the day found nothing at or above 38. The package's statements match the object, the page, the logs and my own reruns of the group-file script and the search, and its scope sentence and credits claim nothing beyond that.

pass: true
