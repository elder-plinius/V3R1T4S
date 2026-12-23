# CRITERION verdict: constant-weight-codes, cell A(26,6,11)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-23T16:22:02Z

## 1. Bank entry

- `curl` of https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json at 2026-12-23T16:13:56Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- One entry with id `constant-weight-codes`. My script compared its `success_criterion` and `verification_method` with the text quoted in the brief, character by character: `success_criterion identical 582 582`, `verification_method identical 413 413`.

## 2. My own all-pairs check

I wrote this check from the verification method before reading verify-it-yourself/. It reads the words as Python ints, asserts popcount == 11 and distinctness, and computes `(x ^ y).bit_count()` for every pair. It ran on the object, with the `#` header line skipped.

- sha256 of object/A-26-6-11-13926words.txt: 85a0b8e3e58624b2f67326524b0a873bd252dfe93c48fa65fe7a067cbabde1a4 (it matches INDEX.csv and README.md).
- Output: `M 13926 pairs 96959775 mindist 6`, distance histogram `6:1200717 8:5397014 10:17457171 12:29331096 14:26169050 16:13612835 18:3353607 20:422033 22:16252`, all words length 26 and weight 11, all distinct, d = 6 even, `PASS`.
- After that I ran the claimant's verify-it-yourself/run_checks.sh. Its output matches RUN_IT_YOURSELF.md and its last line is `PASS` (my run: real 14.14 s).

## 3. Table cell, mirror cell, papers, repository

- `curl` of https://aeb.win.tue.nl/codes/Andw.html at 2026-12-23T16:13:56Z: HTTP 200, Last-Modified Mon, 21 Dec 2026 20:43:07 GMT, Content-Length 133813. sha256 c08a2b7e80945bbfd90e19de81ec8d0a4d3dc8401b814a1ab027c1ef122e9aaf, the same as in the-record-we-beat/RECORD.md, so the page has not changed since the claimant read it.
- Section "Bounds on A(n,6,w)", row 26, eighth cell (columns w = 4..13): `<td><a href="cwc/d6/a26.6.11.13887H">13887</a><sup>Smi</sup>-42017<sup>Mo</sup></td>`.
  - Lower bound 13887, label Smi ("Smi: Warren Smith, emails 2026-11-02, 17, 2026-12-21 with 1+4+3 codes.").
  - Upper bound 42017, label Mo (B. Mounits, T. Etzion & S. Litsyn, Advances of Math. in Communications 1 (2007) 173-195, which shows A(26,6,11) <= 42017).
  - 13887 < 13926 <= 42017.
- Mirror cell: the table lists only w <= n/2, so A(26,6,15) has no separate entry. Complementing every word of a weight-11 code gives a weight-15 code with the same distances, so the same cell decides both. The package says so.
- Echols, arXiv:2608.13906 (HTML v1, Table 1): the d = 6 rows are (21,6,5), (43..59,6,5), (30,6,6), (34,6,6), (35,6,6), (20,6,8) and (22,6,8). There is no value for (26,6,11) or (26,6,15).
- Lysenstoen, arXiv:2607.19550 (abstract and PDF text): the cells are A(23,6,10), A(24,6,10), A(23,6,11) and A(24,6,8), and the paper also mentions A(24,6,12), A(25,6,8) and A(26,6,8). There is no value for A(26,6,11).
- Newer arXiv papers: one arXiv search for "constant-weight codes", newest first, turned up two later papers on lower bounds. arXiv:2610.24025 (prescribed-automorphism search) names A(26,6,9) but gives no value for A(26,6,11). arXiv:2611.24958 (thirteen improved codes) has no n = 26, d = 6 row.
- GitHub search API, one request each:
  - `"A(26,6,11)"`: HTTP 200, 13 items. The largest claim is #1544 (13920, Benjamin Meadows, opened 2026-12-23T02:06:05Z, open, draft). The others are #1517 (12750, closed 2026-12-22T18:01:55Z, not merged), #1460 (12741, merged 2026-12-16T13:06:03Z), #1396 (12724, masoud-al, open draft), #1276, #1316, #1425 (merged), #1445, #1448 (Benjamin Meadows), and #1364, #1384, #1439 (Denys Piven). #1509 matched but is about A(28,8,11).
  - `"A(26,6,15)"`: HTTP 200, the same 12 cell claims and nothing else.
  - The pulls API gives #1396 created 2026-12-09T09:13:53Z, the same as RECORD.md.
- Every authorship, date, state and size in README.md and RECORD.md agrees with these reads. The PR #1544 body confirms "ruin and recreate only, from the same start code with other seeds and settings". The #1460 and #1517 bodies confirm that they started from a26.6.11.12504H.
- TROPHY_CASE.md (main, HTTP 200): row 12 reads `A(26,6,11) ≥ 12222`. Main head is f74d96a764569e8c1b6c59984784c593bca07cc4, the commit RECORD.md names.
- DenysPiven/constant-weight-codes codes/d6 holds files for this cell of 12723 to 12750 words and nothing larger. Musab-Banat/constant-weight-codes-records codes/ has no file for this cell.
- M = 13926 is above every value found: the table's 13887, #1544's 13920, #1517's 12750, the repository files and the papers.

## 4. Package statements

### Start code and what was taken from it

I downloaded https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.13887H once: HTTP 200, sha256 a4e03c8a2dc02bf86363d0ecd443c9dbbb40fd891bf543984b44c876f5691422, the same as in COMMANDS.md and rebuild.sh. The file contains no licence text. I decoded it with my own script (character i = coefficient of 2^(25-i)):

- 13887 distinct words, all of weight 11, minimum distance 6.
- Overlap with the object: 13163 shared words, 763 new, 724 of Smith's words not in the object, and 28 shared when Smith's coordinates are reversed. All four counts are as stated.

My own program applied T, L, Q and B as the README defines them and counted the words whose whole orbit lies in the code:

| group | order | words in full orbits |
|---|---|---|
| T | 5 | 13615 |
| L | 5 | 13325 |
| Q | 5 | 13005 |
| B | 5 | 12985 |
| <T,L> | 25 | 12900 |
| <T,L,Q> | 125 | 11250 |
| <T,B,L> | 125 | 10875 |
| <T,L,Q,B> | 625 | 9375 |

- Per-block shifts: 124 non-trivial quadratic shifts keep 13102 to 13750 words, and the 3000 other shifts keep at most 258.
- Every number above equals how-we-built-it/logs/structure-of-start-code.txt.
- The start code contains exactly 15 full orbits of <T,L,Q,B>, all of size 625 (9375 words).
- Burnside's lemma over the 625 group elements gives 12464 orbits of weight-11 words, as stated. The stated orbit-size split sums to C(26,11) = 7726160.

### Copies of the start code

No file of the package contains the hosted hexadecimal numbers. Only the object holds rows equal to Smith's words: the 13163 shared words, which are part of the claimed code and are disclosed in README.md, RECORD.md and "Not claimed". The package says the file is hosted on Brouwer's site with no licence statement and is not copied in.

### Credits

- The table's author is credited, with the page as source.
- Warren Smith is credited by name with the label entry quoted exactly and the start code's URL. What was taken from his code is stated correctly: the block structure, the maps T, L, Q and B, the 15 orbits and the 13163 words.
- The method sources are credited: Piven #1364, Schrimpf et al., and Andrade, Resende and Werneck. The upper bound is credited to Mounits, Etzion and Litsyn.
- None of the words "solved", "first ever", "breakthrough" or "world record" appears. The only "Record breaking" is in the title of the cited Schrimpf et al. paper.

### Source code (rr.cpp, cwlib.hpp, orb.cpp)

- **Exact solve (check e).** `max_independent` uses the exact branch and bound when g.V <= 64 and the iterated local search otherwise. Fill uses 10 x `--iters` iterations.
- **Ruin sizes.** lo = fmin·M and hi = fmax·M. The work cap is 2e7 / 5941 = 3366 (ball = 1 + 165 + 5775 = 5941), which is above 3% of 13926 (417), so it does not bind. A pattern ruin fixes 1 to 8 coordinates, takes the first of up to 400 draws that falls in range, and otherwise takes the closest draw cut to hi. The ball ruin and the "keep when not smaller" rule match the README and COMMANDS.md text.
- **Local search.** The undo rules (a gap of 2 or more, probability 1/2 at a gap of 1, a log over 200000 entries, the end of the search) and the early stop when every candidate is in the solution are as described.
- **Ruin sizes in the logs.** Every progress line has R between 0.5% and 3% of M: R runs from 71 to 402 in both logs.
- **`--rounds` and `--iters`.** `--rounds` only bounds the round loop and is written into the header. orb's `--iters` only bounds the chunk loop. read_code drops everything after `#` and main sorts the code. rr uses no threads. orb uses threads only up to `--threads` (1 here).
- **Byte-identical rr.cpp.** sha256 of orb.cpp, cwlib.hpp and rr.cpp equal the values in COMMANDS.md. The git blob hashes of rr.cpp (9d609a34...) and cwlib.hpp (2ce9f88e...) equal those in the file lists of pull requests #1460, #1517 and #1544, so the files are byte for byte the same as stated.

### Logs and stated figures

- **Stage 2 original run (check f).** how-we-built-it/logs/original-rr-seed202-run.log has its last IMPROVE at round 16067 (M 13926), round lines at 13926 through round 20000, and last line `RESULT start 13135 best 13926 rounds 20000`. The object's header line is `# rr 26 6 11`, then the two file names (written in angle brackets by the program), then `--seed 202 --rounds 16067 --iters 50000 --fmin 0.005 --fmax 0.03 | round 16067 M=13926`, which agrees with the stage 2 command in rebuild.sh and COMMANDS.md.
- **Rebuild log against the original logs.** The start M, fill, IMPROVE and round lines of the stage 2 rebuild log (204 lines) are identical to those of the original log up to round 16067. The stage 1 lines of the rebuild log are identical to original-orb-run.log through the end of chunk 0.
- **Run times (check a).**
  - Rebuild wall time: 09:55:15Z to 15:55:53Z, stated as 6 h 0 min.
  - Rebuild CPU time: 282m25.87s + 2.19s = 16948.06 s, stated as 16948.1.
  - Stage 1 CPU time: 3m18.07s.
  - These figures agree across README.md, RUN_IT_YOURSELF.md, RECEIPTS.md, COMMANDS.md and rebuild-run.log. The 15.04 s checker time is the claimant's own receipt; my run took 14.14 s.
- **Other descriptions (check c).** No sentence promises a later addition to the package. HOW_WE_FOUND_IT.md is labelled "contributor text, unverified" and keeps its side runs out of the claim. The sentence "it is to be sent to A. E. Brouwer after this claim is reviewed" states an intent outside the package, not an addition to it.
- **Names and paths (check d).** A grep of every file other than the object found no AI system, model or company name, no host name and no local absolute path. The only path-like string is the placeholder `/path/to/a26.6.11.13887H` in RUN_IT_YOURSELF.md.
- **Scope sentence.** The first paragraph under "## What" claims only what is shown: the object's size, its distance, and its relation to the cell and to the repository claims. "Not claimed" rules out optimality, a new method, invariance of the object, and maximality.

### Not checked by me

The figures below are outside the success criterion, and I did not rebuild them. They are internally consistent with the logs.

- Stage 1's internal counts (12338 and 7820 orbits, the graph size, 13135 words, 13097 of them shared with Smith's code).
- The 13185-word overlap with #1544's code.

## Problems found

None that are material. One observation: the object necessarily contains 13163 of the start code's 13887 words. The package discloses this, and it is not a copy of the start code.

## Reasoning

- The object is an explicit list of 13926 distinct weight-11 words of length 26 with every pairwise distance at least 6 (d even), checked exhaustively by my own script.
- 13926 is strictly greater than the lower bound 13887 shown now in the A(26,6,11) cell, which also decides the mirror cell A(26,6,15). It does not exceed the upper bound 42017.
- No value at or above 13926 exists in Echols, in Lysenstoen, in the two newer arXiv papers checked, or in the repository's pull requests, issues and trophy case.
- The package's statements that I could check against the object, the code, the logs and the live pages are true, and it claims no more than that.

pass: true
