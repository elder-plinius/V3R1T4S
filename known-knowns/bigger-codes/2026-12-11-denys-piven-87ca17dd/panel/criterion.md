# CRITERION verdict: constant-weight-codes, cell A(40,4,5)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package, the bank's success criterion and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-11T09:34:58Z

## 1. Criterion clauses
C1 explicit list; C2 distinct; C3 length n = 40; C4 weight w = 5; C5 pairwise distance >= d = 4 (d even); C6 M > live lower bound of A(40,4,5) and of the mirror cell A(40,4,35); C7 M > any value for the cell in arXiv:2608.13906, arXiv:2607.19550 or newer arXiv papers; C8 M <= tabulated upper bound (this list prints none: Johnson bound derived below, not a tabulated value).

## 2. Own checker output
Own checker in C (uint64_t, __builtin_popcountll, cc -O3), all pairs, no sampling, run on object/A-40-4-5-17513words.txt (0/1 format, 40 characters per line, character i = coordinate i, one comment line starting with #):
```
sha256 87ca17dd278f75b305d7715d17bd87c54c619fd768f7674119a09039265f4960
comment lines 1, malformed lines 0, words 17513
words with wrong weight or bit >= n: 0
duplicates: 0, distinct: 17513
histogram: 4:1467264 6:15181659 8:61054338 10:75640567
pairs 153343828 (expected 153343828), min distance 4
```
Pair count equals 17513*17512/2. The histogram equals the one printed in the package's RECEIPTS.md.
Start code (hosted 17504 words, hex, bit i = coordinate i): 17504 distinct words, all weight 5, all bits below 40. Words shared with the object: 11752 (README claims 11752: correct).
Smoke test: `hunt3 40 4 5 start.txt out.txt 30 1` (hunt3.c from the package, cc -O3 -march=native, run under taskpolicy -b): "start 17504 best 17504 iters 195776"; no gain in 30 s, no out file written (expected: the program writes only on growth; consistent with "most slices gain nothing"). It runs and reads the start code correctly.
The package's own Python checker and planted-bug script were read (not run): they match the README description (alphabet, length, weight, distinctness, all pairs with histogram up to 2e8 pairs, second route by shared 4-subsets, lo/hi test).

## 3. Live table
Fetched once with plain curl (HTTP/2 200) at 2026-12-11T09:28:42Z (Date header Fri, 11 Dec 2026 09:28:42 GMT).
Last-Modified: Fri, 11 Dec 2026 00:39:47 GMT; ETag "20575-66250edd796ac"; Content-Length 132469 (file is 132469 bytes).
sha256 of the page: a75d6da83edb3414cc4324ebcb54abb49e5365339a0d6f48234ca7c5e08c948d. Same sha256, size, Last-Modified and ETag as in RECORD.md (RECORD.md's own fetch time 08:50:00Z I cannot confirm; the page content is identical).
Cell extracted by me (page line 863, list under h3 "Bounds on A(n,4,5)", header row n = 40): `<td><a href="cwc/d4/a40.4.5.17504H">17504</a><sup>Piv</sup></td>`. Live lower bound 17504, label Piv. This list is headed "Lower bounds only"; no upper bound printed.
Mirror cell A(40,4,35): not on the page (no occurrence of A(40,4,35) or a code file for it). So the mirror gives no larger value.
Upper bound (not a tabulated value): Johnson, A(n,4,5) <= floor(n/5 * A(n-1,4,4)); the page's own table of A(n,4,4) gives A(39,4,4) = 2223 and A(40,4,4) = 2470, so A(40,4,5) <= floor(40*2223/5) = 17784. I recomputed the chain from A(m,4,2): 18, 228, 2223, 17784, the same as RECORD.md. 17513 <= 17784.
Hosted start code fetched (172902 bytes, 17505 lines, first line `$BASE=16`), see section 2.
Compared with RECORD.md: cell string, label Piv, value 17504, header data, labels text (Piv: "Denys Piven, email 2026-12-10 with 28 codes."; Ad: "Peter Adel, email 2026-11-09 with 13 new codes.") all agree with the live page. The claim "Di" (Kerem Dilker, earlier 17495) is consistent with the title of the claimant's earlier pull request (table 17495 at that time); I could not check the table's past state itself.

## 4. arXiv values
- arXiv:2608.13906 (Echols, 124 improved cells, v1 14 Aug 2026): abstract page and full HTML text read. Table 1 has d in {6,8,10,12,14} only; no row with d = 4, hence no value for this cell or its mirror.
- arXiv:2607.19550 (Lysenstoen): abstract page and full HTML read; it concerns d = 6 (A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8)); no value for this cell.
- Newer papers: one arXiv API query (constant weight codes, sorted by date, newest listed 2026-12-07) and the Brouwer-related titles. Opened abstract + HTML of 2611.24958 (Adel, thirteen cells; d = 4, w = 5 rows at n = 20, 29, 36, 38, 39, 44, 54, 55, 60, 62; none at the length of this cell), 2610.24025 (prescribed-automorphism, d = 6 and 8), 2612.10234 and 2611.26226 (theory, no tables for this cell). The strings of the claimed value, the table value and the cell notation did not occur in any of them.
- Coverage: abstracts and HTML text of the named papers and of the four newest related titles from one keyword query; PDFs and papers outside that query were not searched, so a paper not found by the keyword query could not be excluded.

## 5. Statements in the package
- README "## What": every factual part checked: 17513 distinct words, length 40, weight 5, min distance 4 (exactly 4: 1467264 pairs at distance 4), exceeds 17504, below 17784, complement remark correct, margin 9 correct, sha256 prefix 87ca17dd correct, one object only. The sentence is exactly as strong as the evidence. It does not claim lineage from the table's code, and it says the bound is the Johnson bound (not tabulated).
- Construction paragraph: opens with "the table's record code (label Piv) ... was the start code of an iterated local search" and lists sizes 17504 -> ... -> 17513. The next sentence says "The first gain started from a code derived from a neighbouring cell instead (HOW_WE_FOUND_IT.md)". The log confirms it: first gain line has `seed ext0` (A(39,4,5) code, zero coordinate appended, per COMMANDS.md), later gains `seed best`. So the object descends from the neighbouring-cell seed, not directly from the table's code; shared words with the table's code 11752 of 17513 (67 percent). The package discloses this in README, HOW_WE_FOUND_IT.md, COMMANDS.md and the log, but the first sentence alone could be read as direct descent. Minor wording risk, not an overstatement of the criterion result.
- "Not a new construction method: a standard local search ..., started from the code credited below": slightly loose (the seed of the lineage is the Ad A(39,4,5) code with a zero coordinate, credited under "Label Ad"), but credited.
- Counts: COMMANDS.md "23 slices ..., 6927 seconds in total" matches the log (23 data lines, sum 6927 s). Sizes in the log match the README chain. Log slices end before the 08:50:00Z fetch time (last slice 10:35 local = 08:35 UTC with UTC+2).
- Compared to table: table value 17504, Johnson 17784, Last-Modified agree with my fetch. The pull request #1405 page exists, title "A(40,4,5) >= 17504 (table 17495)", the value 17504 agrees. The project-site row ("this same code", 17513): the site is a script-driven page and I could not check that it lists 17513.
- Not claimed list: accurate (not optimal, only this cell and its complement, not yet in the table: the live table still shows 17504).
- INDEX.csv: cell A(40;4;5), value 17513, table_value 17504, table_fetched_utc 2026-12-11T08:50:00Z, file path exists, sha256 equals my sha256 of the object. Consistent with RECORD.md (fetch time as stated there).
- Claim that the 17504 code is the claimant's own earlier code: consistent with the table label Piv and with the earlier pull request; the table's start code is therefore not an independent record, and the package says so ("That code is our own earlier one").

## Clause-by-clause result
| clause | met? | evidence |
|---|---|---|
| C1 explicit list | yes | 17513 explicit words in the object, all parsed |
| C2 distinct | yes | 0 duplicates, 17513 distinct |
| C3 length 40 | yes | every line 40 characters of 0/1, no malformed line |
| C4 weight 5 | yes | 0 words of other weight |
| C5 distance >= 4, d even | yes | all 153343828 pairs, min distance 4, histogram 4/6/8/10 only |
| C6 M > live lower bound and mirror | yes | 17513 > 17504 (live fetch 2026-12-11T09:28:42Z); mirror cell A(40,4,35) not listed |
| C7 M > arXiv values | yes (coverage limited, see section 4) | no d = 4 value for this cell in the named papers or the newer related papers found |
| C8 M <= upper bound | yes | no tabulated upper bound in this list; Johnson 17784 derived and recomputed; 17513 <= 17784 |

pass: true
