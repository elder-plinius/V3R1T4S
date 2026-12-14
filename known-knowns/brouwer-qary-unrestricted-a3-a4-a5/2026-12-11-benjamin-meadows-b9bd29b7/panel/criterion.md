# CRITERION verdict: brouwer-qary-unrestricted-a3-a4-a5, cell A3(12,5)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-12T04:25:40Z

## 1. Bank entry and package rules

- `bank/targets.json` fetched once at 2026-12-12T04:20:27Z: HTTP 200, 6427050 bytes, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2. Entry `brouwer-qary-unrestricted-a3-a4-a5` found once (category `record-tables`, disclosure `open harvest`, so not commit-only and not a null-test category).
- My program compared the stored strings with the text quoted in the brief: `success_criterion equal: True`, `verification_method equal: True`.
- `kit/SUBMIT.md` fetched once at 2026-12-12T04:20:29Z: HTTP 200, sha256 c454adb405e7beeb994e5676f3706b91cc88be9d63257875081124e930c8f1a0. I also fetched `kit/check_run.py` once (2026-12-12T04:25:02Z, HTTP 200, sha256 087e1538b7c1424775a45d0bc4ce0c34a1ae07beb580cfd7f727a74a387ffb08) to see which files the rules enforce.
- What the package has: README.md with `## What`, `## Check it yourself`, `## Compared to`, `## Not claimed` and `## Credits`; RUN_IT_YOURSELF.md; INDEX.csv with the required header and one row; object/; verify-it-yourself/ (a standalone checker, run_checks.sh, RECEIPTS.md); how-we-built-it/ (programs, exact commands, logs); HOW_WE_FOUND_IT.md marked "contributor text, unverified"; the-record-we-beat/RECORD.md (URL, UTC time, status, headers, page sha256, extracted cell, and no copy of the page). No third-party page or dataset is copied in. It holds one object and one cell.
- Not present yet: panel/ and SHA256SUMS. Under SUBMIT.md section 1 these are added after the gate, so their absence is expected at this stage, but check_run.py will fail without them. SUBMIT.md's prose also lists "the run's PREREG.md" under how-we-built-it/, and there is no PREREG.md in the package. check_run.py looks for PREREG.md in the run folder, not in the package, so I count this as a packaging point to settle before check_run.py is run. It is not a criterion failure and not an overstatement.

## 2. My own all-pairs check (written from the definition before I read verify-it-yourself/)

My script (standard library, in my scratch folder) skips `#` lines, checks the length of every word and that each symbol is in {0,1,2}, checks distinctness, then computes the Hamming distance of every pair with no sampling.
```
sha256 b9bd29b7f6c2f020ff80a8071da74089fe1011661b381b706bae14dd2d73204c
M 756 distinct 756
pairs 285390 mindist 5
PASS
```
It gave the same output on this machine and on a Linux x86-64 machine. A second check written independently (numpy one-hot inner products, Linux machine) gave `numpy all-pairs min distance 5 pairs at 5 28674`.
Planted faults, each rejected with exit 1:
- word 1 moved toward word 0: `mindist 3`, FAIL. The edit also brought it close to another word, which is still a reject.
- a symbol 3: `BADSYM`, FAIL.
- a duplicated word: `distinct 755`, FAIL.
- a word cut to 11 symbols: `BADLEN`, FAIL.

After my own check I read the claimant's checker and ran `sh verify-it-yourself/run_checks.sh` on the Linux machine. Its output matches RECEIPTS.md and RUN_IT_YOURSELF.md line for line, last line `PASS`, exit 0, and it took 1.18 s wall time ("a few seconds" holds). Its method (no two words agree after deleting any 4 of the 12 places) is a correct exact test.

## 3. The live table cell, its notes, and the literature

- `https://aeb.win.tue.nl/codes/ternary-1.html` fetched once with curl at 2026-12-12T04:20:29Z: HTTP 200, 10352 bytes, sha256 2adc836d4f035bf700511747f039d2107d838148c123c19506a0ef99a7db67ef, `last-modified: Fri, 04 Dec 2026 09:52:01 GMT`, `etag: "2870-661cbd3eb07b7"`, `content-length: 10352`. The sha256, Last-Modified, ETag and length are the same as in RECORD.md, so the page has not changed since the claimant's fetch.
- Header row: columns d = 3..15. Rows for n = 12:
  `12ub ... 19683 | 6839 | 1557 | 729 ...` and `12lb ... = | 4374 | 729 | = ...`. In the d = 5 column the lower bound is 729 and the upper bound is 1557. The cell is not an `=` entry. 729 < 756 <= 1557, so the code passes the lower bound by 27 and stays at or below the upper bound.
- Notes: the only note naming A3(12,5) is "A3(12,5) ≤ 1557", credited to Gijswijt, Schrijver and Tanaka (preprint 2004; JCT (A) 113 (2006) 1719-1731). No note gives a lower bound for A3(12,5), and the page says the table is the one from Brouwer, Hämäläinen, Östergård and Sloane, IEEE Trans. Inf. Th. 44 (1998) 140-161. The improvement does not appear in the notes.
- My literature search on the day:
  - Web searches for `"A3(12,5)" ternary code lower bound` (no results) and for ternary codes of length 12, minimum distance 5, new lower bounds. The results were the table itself, Laaksonen and Östergård (ICMCTA 2017), the Golay code pages and unrelated items.
  - Laaksonen's results page (HTTP 200): no A3(12,5) entry.
  - The arXiv API query "ternary codes" AND "lower bounds", newest 40 (the http URL gave 301; one https request gave 200): no relevant paper.
  - The Zenodo API query `"A3(12,5)"`: 2 hits, one unrelated and the Hashimoto preprint.

  I found no value at or above 756 for A3(12,5).
- The Zenodo preprint (record 24912280, published 2026-12-07, creator Hashimoto, Katsutoshi). Its abstract gives A_3(12,5) <= 1556. Its PDF, Table 2, has the row `A3 (12, 5)  729  1,557  [11]  1,556  −1`, which lists 729 as the known lower bound. This is exactly what README.md says the preprint gives, and 756 < 1556.

## 4. The package's statements

Rebuild, run with `nice -n 10` on 2 cores on a Linux x86-64 machine (g++ (Debian 14.2.0-19) 14.2.0, Python 3.13.5, numpy 2.5.5):
- `sh how-we-built-it/rebuild.sh` exited 0 with last line `PASS`.
- Every output line matches how-we-built-it/logs/rebuild-run.log except the CPU time: `RESULT ... beststep=6 ... minweight=5`, `wrote gen_S_12_6_5.txt k6 chosen 69730 43653 2389`, `CF2STATS ... syndromes=19683 good=13888`, `CF2GRAPH badedges=30562720 avgdeg=4401.313 mind=3192 maxd=5304`, `CF2SEED nonzero=26 total=27`, `CF2START energy=1 size=27 mode=seed`, `CF2KICK it=100001`, `CF2BEST it=111206 energy=0`, `CF2VERIFY pairwise=1 totalclique=28 words=756`.
- The generator files match, the step 4 output is byte-for-byte the object (sha256 b9bd29b7...), and the coset representatives and expansion match.
- CPU time here was 28.0 s, against 25.4 s in the log on a different machine and compiler. Every run time in README.md, RUN_IT_YOURSELF.md and COMMANDS.md is 25.4 CPU seconds, which agrees with the log. The rebuild reproduces under a newer g++ than the one stated.

My own counts (numpy, Linux machine, written from the definitions and independent of the package's programs):
- C: 27 words, weights `{0: 1, 5: 16, 6: 8, 8: 2}`, as stated.
- D: the rows of C with 0000 appended; 27 words; places 8-11 all zero; minimum weight 5.
- S: 729 words; minimum weight 5 (weights `{0:1, 5:66, 6:84, 7:72, 8:228, 9:152, 10:90, 11:30, 12:6}`); its first three generator rows are D's; S is a union of 27 cosets of D.
- Object: a union of 28 complete cosets of D. The smallest words of those cosets equal how-we-built-it/coset_reps.txt. Only one coset is shared with S, and it is D itself, as stated.
- Cosets of D: 19683, of which 13888 nonzero ones have minimum weight >= 5. Incompatible pairs: 30562720, minimum degree 3192, maximum 5304, average 4401.313, the same as the program's CF2GRAPH line.
- Maximality: of all 531441 words of {0,1,2}^12, `0` are at distance >= 5 from every code word. The statement "The code is maximal" is true.
- Neighbouring cells:
  - Shortening at place 9, symbol 0 gives 378 words with minimum distance 5, the unique largest of the 36 choices (the next is 297).
  - Puncturing at any place keeps 756 distinct words.
  - The table's lower bounds 729 (`=`) for A3(11,5), 1458 for A3(11,4), 2187 for A3(13,5) and 4374 for A3(12,4) match the live rows. "None of these is above the table" holds.

I compared the descriptions of the programs in COMMANDS.md with the source:
- linhill: acceptance rule, restart after 100000 steps, and the final recount before writing.
- randextend: coset leaders found by BFS, representative placed in the non-pivot places, random pick from the seed.
- cayleyfixed2: the 12/100 most-conflict pick; tabu 7 + rng(40); the uphill probabilities, including the extra 1/200 chance for +1/+2; the kick test and CF2TRACE only on iterations with a swap; the 48-sample kick; the `.state` file; comment lines without the uphill argument.

They agree. The randomness comes only from the SplitMix generator (no clock, no environment). The only build flag is `-O2`: no `-march=native` or similar. The OpenMP pragma is inert without `-fopenmp`, and each row of the table is computed independently.

Other checks:
- Scope sentence (first paragraph under `## What`): 756 distinct words, length 12, symbols 0-2, minimum distance 5, above 729 and not above 1557 in the cell as fetched at 2026-12-12T04:01:41Z. Every part is established above. It claims nothing more.
- Credits: Brouwer is credited as the table's author, and the 1998 paper as the source of the table. README.md and RECORD.md both say plainly that the page gives no note for the lower bound. The upper bound is credited to Gijswijt, Schrijver and Tanaka, as the page credits it. The preprint is credited and described correctly. The claimant's credit line is "Benjamin Meadows".
- Wording: no "solved", "first ever", "breakthrough", "world record" or similar (grep, no hits).
- (a) No third-party code is copied in. The linear codes C, D and S and the coset set are regenerated from seeds by the package's own programs, as the rebuild shows.
- (d) The runs and files outside the package (the original step 4 run and its log, the earlier copies of the programs, the other runs) are each described as not part of this package. Every script and file the package names exists in it.
- (e) A grep of every file, logs included, for absolute paths, home-folder markers, user names, host names, e-mail addresses and AI system, model or company names found nothing. The first broad grep matched only "improve"/"incompatible" substrings, and a tighter pattern returned no matches.
- (g) No promise of a later addition or action. The only "later" is in "no later note".

## Problems found

None that affect the criterion or the claim text. One packaging point, outside the claim: panel/ and SHA256SUMS still have to be added. They are expected after the gate, and check_run.py requires them. SUBMIT.md's prose also lists the run's PREREG.md under how-we-built-it/, and the package has none.

## Reasoning

Each part of the bank criterion holds for this object and cell:
- the object is an explicit list of M = 756 distinct words over {0,1,2}^12;
- two independent scripts of mine confirm that all 285390 pairwise distances are >= 5, and the planted faults are rejected;
- the live table, re-fetched by me unchanged from the claimant's fetch, gives lower bound 729 (not an `=` entry), so 756 is strictly greater, and it is below the upper bound 1557;
- the improvement is not in the page's notes, and my searches on the day found no value at or above 756.

Every count, setting, time and source statement I could check against the object, the rebuild, my own computations, the code and the live pages is true, and the scope sentence claims no more than is established.

pass: true
