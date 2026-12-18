# CRITERION verdict: constant-weight-codes, cell A(28,8,11)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-18T11:06:54Z

## 1. Bank entry

`curl` of https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json at 2026-12-18T11:02:04Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2. A script in my scratch folder loaded the JSON, took the entry with id `constant-weight-codes` and compared its fields with the brief's quotes as Python string equality:

```
success_criterion equal: True
verification_method equal: True
```

## 2. My own all-pairs check (written from the verification method before I opened verify-it-yourself/)

My script reads each 0/1 line (skipping `#` lines) into a Python int, asserts popcount 11 for every word and that all are distinct, and computes popcount(x ^ y) over every pair. Output on object/A-28-8-11-3888words.txt:

```
sha256 9bd072ac4a010d77f40c20f711b132f465bc325166d0ca70303c9c9cf743a0bb
M 3888
pairs 7556328
min_distance 8
OK
```

`shasum -a 256` gives the same hash, which equals INDEX.csv. d = 8 is even. After that I read and ran the claimant's verify-it-yourself/run_checks.sh: its last line is `PASS`, and it reports the same pair count and minimum distance.

## 3. Table cell, other claims and the largest public code

The table at https://aeb.win.tue.nl/codes/Andw.html, 2026-12-18T11:02:06Z: HTTP 200, sha256 f008e756501e139ec2053876a3982811dc96ed840f9e9e69646e90023fc2d325, Last-Modified Thu, 17 Dec 2026 22:40:03 GMT. This is the same sha256 and Last-Modified that the-record-we-beat/RECORD.md gives. In section "Bounds on A(n,8,w)", row 28, the columns run from w = 5 to w = 14, and the w = 11 cell reads:

```
<td><a href="cwc/d8/a28.8.11.3842H">3842</a><sup>Fra</sup>-11896<sup>KT</sup></td>
```

The legend reads "Fra: Thibaud Francony, email 2026-12-07, with 4 new codes." and "KT: Hyun Kwang Kim & Phan Thanh Toan, Improved Semidefinite Programming Bound on Sizes of Codes, arXiv:1212.3467v1". The table lists only w <= n/2, so the mirror cell A(28,8,17) is this same cell. 3842 < 3888 <= 11896. The package treats the mirror cell correctly in README.md and RECORD.md.

arXiv papers:
- Echols, arXiv:2608.13906: I downloaded the PDF (HTTP 200) and parsed Table 1. It has 124 rows. The n = 28, d = 8 rows are w = 6, 7, 9 and 10. There is no (28,8,11) or (28,8,17) row.
- Lysenstoen, arXiv:2607.19550: I downloaded the PDF (HTTP 200). It covers only d = 6 cells (A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8)) and has no (28,8,11) value.
- The package's statement that neither paper lists a value for this cell is true.
- Newer arXiv papers (the criterion's "any newer arXiv paper"): I listed them with an arXiv API query sorted by date (HTTP 200).
  - 2610.24025 gives d = 6 cells only (abstract).
  - 2611.24958: its table has 13 rows with d = 4 or 6 only.
  - 2611.03682 gives weight-8, distance-8 codes for kissing numbers.
  - 2612.10234 and 2612.26472 are not tables of binary constant-weight lower bounds.
  - None gives a value for A(28,8,11).

Pull requests and the trophy case, read through the GitHub API on 2026-12-18 (HTTP 200 each):
- #1369: "[claim] constant-weight-codes: A(28,8,11) >= 3838 (table 3832)". Opened 2026-12-08T03:54:48Z from the contributor's own account (the same account as merged claim #1460). State open, draft, not merged. Its object has 3838 words: I downloaded it, sha256 f3528973d2e49c282f46d156845a0e1b320606410b26b8652f20790e8afe49a7.
- #440: "[claim] constant-weight-codes: A(28,8,11) >= 3802 (table 3791)". Author calgulbenkian, opened 2026-10-18T18:18:55Z, closed 2026-11-15T21:25:21Z, not merged.
- A search of the repository's pull requests for "28,8,11" returned total_count 2: #1369 and #440.
- TROPHY_CASE.md (main) row 18: "A(28,8,11) ≥ 3785 (explicit code)". The earliest commit that touches the file is "V3R1T4S: first release of verified results", dated 2026-10-12T04:22:00Z, so "first release, 2026-10-12" is accurate.
- 3888 is larger than 3838, 3802 and 3785.

VerifyHash's release 185 (README.md, LICENSE, SHA256SUMS, CITATION.cff, plus .zenodo.json, PRIOR_ART_PROOF.json and codes/a28_8_11_3879.txt; HTTP 200 each):
- The title is "New Record Constant-Weight Binary Code: A(28, 8, 11) >= 3879". CITATION.cff gives author "VerifyHash", version 1.2.0, date 2026-12-13, licence MIT.
- The Zenodo API record 25165278 says created 2026-12-13T19:47:51, concept DOI 10.5281/zenodo.25155890, creator VerifyHash. This matches RECORD.md.
- 3888 > 3879.
- The releases folder of that repository has no other release for this cell. A Zenodo search for "A(28, 8, 11)" returned 1 hit, this record.

## 4. Package statements

**Scope sentence** (README.md, first paragraph under "## What"):
- It states that 3888 exceeds the table's 3842 and every claim on the cell in the repository (3838 in #1369, open; 3802 in #440, closed; 3785 in TROPHY_CASE.md row 18).
- It states that 3888 exceeds the largest public code the contributor knows of (VerifyHash's 3879) and does not exceed 11896.
- Every one of these numbers and states checks out above. It claims nothing beyond them. "Not claimed" excludes optimality, maximality, a new method and a construction from scratch.

**Words:** a search of every text file for "solved", "first ever", "breakthrough", "world record", "unprecedented" and similar words found nothing. "Record breaking" appears only in the cited title of the Schrimpf et al. paper.

**Credits:**
- Brouwer's table is credited with its URL.
- Francony (Fra), with the hosted 3842-word code, and Kim and Toan (KT, arXiv:1212.3467) are named as the page names them.
- #1364 is by Denys Piven. Its description is a ruin-and-recreate search that removes words matching a random coordinate pattern and re-solves the region as a maximum-independent-set problem with an iterated local search. That is the method credited.
- #1460 is merged (2026-12-16T13:06:03Z). The rr.cpp and cwlib.hpp files I downloaded from its folder on main have sha256 dcfb8fcc...e215 and fb12f3d5...5b5b, identical to the package's copies, as COMMANDS.md states.
- Schrimpf et al. and Andrade, Resende and Werneck are credited for the ruin-and-recreate principle and for the swap and perturbation moves. The code matches the description: (1,2)-swaps, forced insertion of the oldest of four random non-solution vertices, and undo when the walk falls 2 below the best, or 1 below with probability 1/2.

**Ancestry and shared-word counts** (my script; downloads of a28.8.11.3842H, a28.8.11.3832H, i28.11, the #1369 code and A28_8_11_3785.txt; the sha256 of the first three equal those in RECORD.md):

| pair | as written | one file reversed | package says |
|---|---|---|---|
| object / stage1-3887words | 3811 | 0 | 3811 |
| object / start-3879words | 3702 | 0 | 3702 |
| object / 3842H | 1 | 2 | 1 (2) |
| object / 3832H (hex rows, 28-bit binary) | 2 | 1 | 2 (1) |
| object / #1369 code | 2 | 2 | 2 (2) |
| object / trophy 3785 code | 1 | 2 | 1 (2) |
| object / i28.11 (2688 words) | 2 | 1 | 1 (2) |
| start / 3842H | 1 | 2 | 1 (2) |
| start / 3832H | 2 | 1 | 2 (1) |
| start / i28.11 | 2 | 1 | 1 (2) |

- i28.11 is an orbit file. Which way its representative is read against the permutation labels decides which count is "as written". Read one way, the representative's orbit has 5376 words with minimum distance 4. Read the other way, it has 2688 words with minimum distance 8, and those 2688 words lie inside 3832H. With that reading I get 2 (1 reversed). The package's 1 (2 reversed) is the same pair of numbers under the opposite reading, and it matches the package's own convention in #1369, where 3832H reversed contains i28.11. The "at most 2 words" statement holds either way.
- VerifyHash's README, .zenodo.json and PRIOR_ART_PROOF.json name no source code for the 3879-word code. The README describes it as invariant under an order-192 group with 44 orbits. It shares at most 2 words with the table's 3842-word code. So the object descends from VerifyHash's code (credited), and there is no traceable descent from Francony's code. The package says this, and adds that the counts do not test equivalence under coordinate permutations.

**(a) VerifyHash's code included in the package:**
- how-we-built-it/start-3879words.txt is byte for byte the downloaded codes/a28_8_11_3879.txt (`cmp` equal; sha256 360fc647...943a, as listed in SHA256SUMS).
- The MIT licence permits copying and redistribution if the copyright and permission notice are included. how-we-built-it/LICENSE-VERIFYHASH is byte for byte the release's LICENSE.
- Authorship is credited as "VerifyHash", the name the release and Zenodo record use.
- how-we-built-it/stage1-3887words.txt is the contributor's own intermediate code. rebuild.sh reproduces it, and the log confirms the match.

**(b) Run times:**
- logs/rebuild-run.log shows the start 2026-12-17T07:36:55Z, the end 2026-12-18T10:50:56Z (about 27.2 h of wall time) and the `times` line `1609m6.540000s 24m49.850000s`.
- 96546.54 + 1489.85 = 98036.39 s = 27.23 h. This matches "98036.4 CPU seconds, about 27.2 hours" in README.md, RUN_IT_YOURSELF.md and COMMANDS.md.
- The 1.19 s checker time is attributed to verify-it-yourself/RECEIPTS.md, which states it.

**(c) Counts and rounds:**
- The IMPROVE rounds in README.md, HOW_WE_FOUND_IT.md and COMMANDS.md (3202, 3940, 11624, 13381, 16069, 17749, 18056, 18086 for stage 1; 180 for stage 2) equal the logs.
- Every IMPROVE and progress line of the rebuild's stage 1 and stage 2 equals the first lines of the matching original log (`cmp` equal).
- `ball 119868` agrees with ball_size in cwlib.hpp: C(11,8)C(17,3) + C(11,9)C(17,2) + C(11,10)C(17,1) + 1 = 119868, the word itself included.
- The cap of 166 is floor(2e7 / 119868), and it is binding because 12% of 3879 is 465.
- "1 to 8 coordinates" matches `1 + rng() % min(8, n)`.
- The program does what the package says: it sorts the code after reading, ignores text after `#`, writes `--rounds` only into the header and the loop bound, uses std::mt19937_64 seeded by `--seed`, and reads no clock.
- In the logged rounds, the region size R lies between 116 (= floor(0.03 x 3879)) and 166.

**(d)** HOW_WE_FOUND_IT.md describes runs that are not part of the claim (seeds 2 and 6), and it marks them as not used. No sentence promises a later addition. RECORD.md's two earlier readings of the table are past states of a public page. I could not check them, and nothing in the claim depends on them.

**(e)** A search of every text file in the package for AI system, model and company names, local absolute paths and host names found nothing.

## Problems found

None material. Minor, for the record only:
- README.md says each ruin removes "at least 3% of its words". In rr.cpp the pattern ruin falls back to the closest draw when none of its 400 draws lands in the target range, so 3% is a target rather than a guarantee. Every logged round (sampled every 100 rounds) was at least 116, which is 3%.
- The "as written" and "reversed" labels for i28.11 depend on how the orbit file is read (see the table above). The bound of at most 2 shared words holds under both readings.

Process notes:
- I also sent one `curl -I` (HEAD) to Andw.html to read Last-Modified, in addition to the single GET.
- The first arXiv API request went to an http URL and got 301. I then made one request to the https URL.

## Reasoning

- The object is a valid A(28,8,11) code of 3888 words: my own exhaustive check found minimum distance 8, and d is even.
- 3888 is strictly greater than the live table lower bound 3842 in the cell and its mirror, and at most the upper bound 11896.
- Echols, Lysenstoen and the newer arXiv papers give no value for the cell.
- 3888 exceeds both pull-request claims, the trophy-case row and the largest public code (3879).
- The package's numbers, times, shared-word counts, credits and licence handling check out against the object, the logs, the sources and the live pages.
- The scope sentence claims no more than this.

pass: true
