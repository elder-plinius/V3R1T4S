# CRITERION verdict: constant-weight-codes, cell A(27,8,12)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-15T01:38:21Z

## 1. Bank entry

- Fetched https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json at 2026-12-15T01:33:22Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- One entry has id `constant-weight-codes`. A program compared its `success_criterion` and `verification_method` with the text quoted in the brief: `success_criterion identical: True`, `verification_method identical: True`.

## 2. My own all-pairs check

I wrote this check from the verification method before I opened verify-it-yourself/. It stores each word as a Python int, asserts popcount == 12 for every word, asserts that all words are distinct and that every word is below 2^27, and computes popcount(x ^ y) for every pair. The script and its outputs are in my scratch folder.

- object/A-27-8-12-3425words.txt: sha256 34f0be972e731d5a86b4d0f3a13e1961b3854b558fe5f50ce61d8405aac81422. It has one `#` header line and 3425 rows of 27 characters 0/1.
- Result: `M 3425 line lengths {27} mindist 8 ok`. Pairs counted: 5863600 (the expected count is M(M-1)/2 = 5863600). Distance histogram starts `(8, 616188), (10, 344578), (12, 2362808), (14, 1090408)`.
- After my own check I ran the claimant's `sh verify-it-yourself/run_checks.sh`. It ended in `PASS` (real 0.94 s), and its distance distribution agrees with mine.

## 3. Table cell, papers, pull requests

- Fetched https://aeb.win.tue.nl/codes/Andw.html at 2026-12-15T01:33:52Z: HTTP 200, 133358 bytes, sha256 0732e366413fd984c2373c35e1cb0a4c98d205b5e319e1845c3d7c24b054d39d. This is the same sha256 and length that the-record-we-beat/RECORD.md gives, so the page has not changed since the claimant's fetch.
- Section "Bounds on A(n,8,w)", row 27, column w=12: `<td><a href="cwc/d8/a27.8.12.3399H">3399</a><sup>Fra</sup>-10460<sup>KT</sup></td>`.
  - Lower bound 3399, label Fra ("Fra: Thibaud Francony, email 2026-12-07, with 4 new codes.").
  - Upper bound 10460, label KT (Hyun Kwang Kim and Phan Thanh Toan).
- Mirror cell A(27,8,15): the table lists only w up to 13 for n=27, so the mirror is this same cell. The package says so (README and RECORD.md).
- Result: 3399 < 3425 <= 10460, and d = 8 is even. Criterion holds against the table.
- Echols, arXiv:2608.13906 (HTML v1, HTTP 200): the table row reads `27 8 12 3335 3337 +2`, so the value is 3337 and the package's statement is true.
- Lysenstøen, arXiv:2607.19550 (HTML v1, HTTP 200): no match for "27, 8" or for 3399, 3401, 3337 or 3374. The only A(27,...) mention is A(27,6,8). It gives no value for this cell, so the package's statement is true.
- Newer arXiv papers: an arXiv API query for "constant-weight" sorted by date turned up two relevant newer papers.
  - 2611.24958 has no occurrence of 27 at all.
  - 2610.24025 names only d=6 cells and A(28,8,6) and A(29,8,8).
  - Neither gives a value for A(27,8,12).
- Pull requests of elder-plinius/V3R1T4S (GitHub API, HTTP 200 each, all opened by the same contributor):

| PR | size claimed | state | merged |
|---|---|---|---|
| #1262 | 3387 | closed 2026-11-28T13:36:23Z | not merged |
| #1281 | 3393 | closed 2026-12-03T19:43:38Z | not merged |
| #1347 | 3400 | closed | merged 2026-12-13T13:32:50Z (merge commit 3885b257...) |
| #1449 | 3401 | closed | merged 2026-12-14T16:46:16Z (merge commit 03b515a2...) |

- 3425 exceeds every one of these sizes.
- A GitHub search for PRs naming "A(27,8,12)" returned exactly these four.
- The merged objects (3401 words, sha256 f487ad89...; 3400 words, sha256 ffb0a04d...) fetched from the main branch are valid codes by my check.
- Zenodo record 24890726 (M. Drake Stapleton, version 1.0.1) gives A(27,8,12) >= 3396, which agrees with the README.
- DenysPiven/constant-weight-codes codes/d8 holds a27.8.12.3399 and a27.8.12.3400. The 3400 file is the #1347 code with its coordinates reversed (all 3400 words match), so the README's statement is true.

## 4. Package statements

### Scope sentence (first paragraph under "## What")

It states M = 3425, n = 27, w = 12, minimum distance 8, the complement cell, the lower bound 3399 and upper bound 10460 with the fetch time, and that the code exceeds every claim on the cell in the repository (3401, 3400, 3393, 3387) with their states. All of this matches what I checked. It claims nothing beyond that.

### Rebuild scope

- "What the rebuild replays" says plainly that only the last round is replayed, from start-3424words.txt, and that "The rounds before the last one are not replayed by this package". "## Not claimed", HOW_WE_FOUND_IT.md and COMMANDS.md repeat this.
- The union recombinations are flagged as not claimed reproducible.

### Shared-word counts (my own counts; hex rows read as 27-digit binary, the same reading the package uses)

| object shared with | my count |
|---|---|
| start-3424words.txt | 3297 |
| #1449 code (3401) | 2810 |
| #1347 code (3400) | 2809 |
| hosted 3387 code | 2726 |
| hosted 3374 code | 2417 |
| hosted 3399 code | 6 |

- These match README and RECORD.md. My counts with reversed coordinates (6, 4, 4, 5, 3, 3) also match RECORD.md's second column where it gives one.
- start-3424words.txt shares 2798 words with #1449, 2718 with 3387, 2432 with 3374 and 8 with 3399. This matches RECORD.md.

### (a) No copy of anyone else's code

- start-3424words.txt is a valid 3424-word code (minimum distance 8).
- It shares only 8 words with the hosted 3399-word code (a27.8.12.3399H, HTTP 200, sha256 c2828464...) and 2432 with the hosted 3374-word code (a27.8.12.3374H, HTTP 200, sha256 91aff7ff...).
- It is larger than any other code known for the cell, so it cannot be a copy of someone else's code.
- The object and the start code are the only codes in the package.

### Credits

- Brouwer's table is credited as the source page.
- Thibaud Francony (label Fra) is credited with the 3399 code, its use as candidate words in one stage, and 6 shared words.
- Kerem Dilker (label Di) is credited with the 3374 code and 2417 shared words. The legend text "Di: Kerem Dilker, email 2026-11-26 with 31 new bounds." is on the live page. The 3374 entry itself is no longer shown in the cell. Its attribution to Di agrees with the text of #1262 from 2026-11-27.
- The contributor's own 3387, 3400 and 3401 codes are credited as ancestors, with share counts (2726 and 2810 in README, 2809 in RECORD.md).
- Descent from #1449, #1347 and the hosted codes is stated plainly in "## Not claimed".
- Method sources are credited: Andrade, Resende and Werneck; HiGHS through SciPy; Rosin and Echols for the ancestor codes; the KT upper bound.
- None of the words "solved", "first ever", "breakthrough" or "world record" is used. The one "solved" refers to an integer program.

### (b) Run times

- README, RUN_IT_YOURSELF.md, COMMANDS.md and RECEIPTS.md give 1m9.44s user, 0m1.83s system, 71.3 CPU seconds and 42 s wall. how-we-built-it/logs/rebuild-run.log has `started 2026-12-15T01:21:25Z`, `finished 2026-12-15T01:22:07Z` (42 s) and `1m9.440000s 0m1.830000s`, so these agree.
- The receipt time for verify is 1.02 s. My own run of the claimant's checker took 0.94 s.
- RECEIPTS.md's copy of the rebuild log equals how-we-built-it/logs/rebuild-run.log byte for byte (diff empty).
- RUN_IT_YOURSELF.md's excerpt equals the log without its progress lines.
- The original file time 2026-12-13T20:34:27Z is labelled as the contributor's record.

### (c) Counts and code behaviour

- poolmisfhymt10.cpp:
  - `laneiters=(laneiters*8)/5` with 3 lanes gives 250000 x 8/5 = 400000 iterations per lane, which agrees with the RESULT lines for 12800 and 12802 in original-run.log.
  - Lane i is seeded with seed0 + i, giving 12800, 12801 and 12802.
  - The lane file is written when best first exceeds M. Its first line is `# rebuild: src/poolmisfhymt10` followed by the program's arguments and `| lane seed S | iteration I M=N` (via write_code's `# %s`), which agrees with the object's first line `... | lane seed 12801 | iteration 101618 M=3425`.
  - The file is rewritten at each later new best and once more at the end of every lane (`best>=M`).
  - The description of the perturbation, the undo rule, the lane-1 maxlen of 12 and the fill weights (100, 50, 20, 8; 8 for code words) agrees with the code.
- plowscan.cpp keeps every weight-12 word that is not a code word and has at most maxc code words sharing 9 or more ones with it, together with their indices.
  - scanned 17383860 = C(27,12), as I computed.
  - kept 64973 = 1131 + 5804 + 17358 + 40680, and 4555 - 3424 = 1131.
- Graph V 68397 = 3424 + 64973.
- Each of the 14 search-lane lines of rebuild-run.log also appears in original-run.log.
- lineage.tsv has 185 data rows.
  - A program that follows every file named in each row's `#` header and fifth column finds every named file as a row of the table.
  - It finds exactly three rows without parents: the 3399, 3400 and 3401 start files. Their sha256 equal those of the hosted 3399H and the objects of #1347 and #1449.
  - The start code's header names six input codes, as stated.
  - The two reconstructed union lists hold 26 and 29 files, which agrees with `files=26` and `files=29`.

### (d) Runs outside the package, and promises

- Descriptions of earlier rounds, file times and later searches are labelled as the contributor's record (COMMANDS.md "what follows is the contributor's record"; HOW_WE_FOUND_IT.md headed "contributor text, unverified"), or are backed by lineage.tsv in the package.
- No sentence promises a later addition or a later action.

### (e) Names, hosts and paths

A grep of every file for AI system, model and company names, local absolute paths (home-directory, temporary-directory and tilde prefixes) and host names found none. The only hits for host-like strings were substrings of the words "improved"/"Improved".

## Problems found

Minor, not material to the claim:

- HOW_WE_FOUND_IT.md says "every file of this ancestry with its command line is in how-we-built-it/logs/lineage.tsv". COMMANDS.md and README qualify this: "as far as the search folder still held them". The first 3424-word lane file and cells/cw-27-8-12.txt were later overwritten, so lineage.tsv shows them in their current state. The sentence is in a file marked unverified contributor text and is corrected in COMMANDS.md.
- I did not check the Last-Modified header of Andw.html. My fetch did not capture headers, and one request per URL was allowed. The page bytes are identical to the claimant's fetch (same sha256).

## Reasoning

Every element of the bank's success criterion holds for this object and cell:

- explicit list;
- M = 3425 distinct words of length 27 and weight 12, checked by my own script;
- all pairwise distances >= 8, with d even;
- M strictly greater than the live table's lower bound 3399 for A(27,8,12), whose mirror A(27,8,15) is the same cell;
- M strictly greater than Echols' 3337 and than any value in Lysenstøen or in the newer arXiv papers I found (none for this cell);
- M not above the upper bound 10460.

M also exceeds every claim on the cell in the repository (3387, 3393, 3400, 3401). The bank text matches the brief exactly. Every statement I could check against the object, logs, source code and live pages is true. The scope sentence claims no more than is established. The rebuild's scope and the code's ancestry are stated plainly, and everyone in the ancestry is credited with correct share counts. The one inconsistency I found is minor and corrected within the package.

pass: true
