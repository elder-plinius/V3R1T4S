# CRITERION verdict: constant-weight-codes, cell A(58,4,5)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package, the bank's success criterion and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-11T09:34:58Z

## 1. Criterion clauses
C1 explicit list; C2 distinct; C3 length n = 58; C4 weight w = 5; C5 pairwise distance >= d = 4 (d even); C6 M > live lower bound of A(58,4,5) and of the mirror cell A(58,4,53); C7 M > any value for the cell in arXiv:2608.13906, arXiv:2607.19550 or newer arXiv papers; C8 M <= tabulated upper bound (this list prints none: Johnson bound derived below, not a tabulated value).

## 2. Own checker output
Own checker in C (uint64_t, __builtin_popcountll, cc -O3), all pairs, no sampling, run on object/A-58-4-5-80989words.txt (positions format: 5 characters per line, alphabet 0-9, A-Z, a-z, +, /; one comment line starting with #; decoded as bit p = coordinate p):
```
sha256 2039e7548cd9109704f3a888d805b56fea9f629b9c8396e751cd9bd1b6b19007
comment lines 1, malformed lines 0, words 80989
words with wrong weight or bit >= n: 0
duplicates: 0, distinct: 80989
histogram: 4:10239878 6:167374072 8:1048211075 10:2053743541
pairs 3279568566 (expected 3279568566), min distance 4
```
Pair count equals 80989*80988/2. Weight 5 is checked by popcount after decoding, so a repeated position in a line would have been caught (none), and positions are all below 58.
Start code (hosted 80981 words, hex, bit i = coordinate i): 80981 distinct words, all weight 5, all bits below 58. Words shared with the object: 80082 (README claims 80082: correct).
Smoke test: `hunt3 58 4 5 start.txt out.txt 30 1` (hunt3.c from the package, cc -O3 -march=native, run under taskpolicy -b): "start 80981 best 80981 iters 101760"; no gain in 30 s, no out file written (expected: the program writes only on growth; the log shows most slices gain nothing). It runs and reads the start code correctly.
The package's own Python checker and planted-bug script were read (not run): they match the README description. For this size (more than 2e8 pairs) the checker uses the neighbourhood-lookup route (all weight-5 words at distance 2 from each word) instead of all pairs and reports only "minimum distance >= 4", which the README says openly; my all-pairs run gives the exact minimum 4 and the full histogram.

## 3. Live table
Fetched once with plain curl (HTTP/2 200) at 2026-12-11T09:28:42Z (Date header Fri, 11 Dec 2026 09:28:42 GMT).
Last-Modified: Fri, 11 Dec 2026 00:39:47 GMT; ETag "20575-66250edd796ac"; Content-Length 132469 (file is 132469 bytes).
sha256 of the page: a75d6da83edb3414cc4324ebcb54abb49e5365339a0d6f48234ca7c5e08c948d. Same sha256, size, Last-Modified and ETag as in RECORD.md (RECORD.md's own fetch time 08:50:00Z I cannot confirm; the page content is identical).
Cell extracted by me (page line 895, list under h3 "Bounds on A(n,4,5)", header row n = 58): `<td><a href="cwc/d4/a58.4.5.80981H">80981</a><sup>Piv</sup></td>`. Live lower bound 80981, label Piv. This list is headed "Lower bounds only"; no upper bound printed.
Mirror cell A(58,4,53): not on the page (no occurrence of A(58,4,53) or a code file for it). So the mirror gives no larger value.
Upper bound (not a tabulated value): Johnson, A(n,4,5) <= floor(n/5 * A(n-1,4,4)); the page's own table of A(n,4,4) gives A(57,4,4) = 7182, so A(58,4,5) <= floor(58*7182/5) = 83311. I recomputed the chain from A(m,4,2): 27, 504, 7182, 83311, the same as RECORD.md. 80989 <= 83311.
Hosted start code fetched (1107418 bytes, 80982 lines, first line `$BASE=16`), see section 2.
Compared with RECORD.md: cell string, label Piv, value 80981, header data and label text all agree with the live page.

## 4. arXiv values
- arXiv:2608.13906 (Echols, 124 improved cells, v1 14 Aug 2026): abstract page and full HTML text read. Table 1 has d in {6,8,10,12,14} only; no row with d = 4, hence no value for this cell or its mirror.
- arXiv:2607.19550 (Lysenstoen): abstract page and full HTML read; it concerns d = 6 (A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8)); no value for this cell.
- Newer papers: one arXiv API query (constant weight codes, sorted by date, newest listed 2026-12-07) and the Brouwer-related titles. Opened abstract + HTML of 2611.24958 (Adel, thirteen cells; d = 4, w = 5 rows at n = 20, 29, 36, 38, 39, 44, 54, 55, 60, 62; none at the length of this cell), 2610.24025 (prescribed-automorphism, d = 6 and 8), 2612.10234 and 2611.26226 (theory, no tables for this cell). The strings of the claimed value, the table value and the cell notation did not occur in any of them.
- Coverage: abstracts and HTML text of the named papers and of the four newest related titles from one keyword query; PDFs and papers outside that query were not searched, so a paper not found by the keyword query could not be excluded.


## 5. Statements in the package
- README "## What": every factual part checked: 80989 distinct words, length 58, weight 5, min distance 4 (exactly 4: 10239878 pairs at distance 4), exceeds 80981, below 83311, complement remark correct, margin 8 correct, sha256 prefix 2039e754 correct, one object only, the positions format description matches the file (5 characters per line, alphabet as stated). The sentence is exactly as strong as the evidence. The statement that the 0/1 form would be 4.8 MB is right in size (80989 lines of 59 bytes = 4.78 MB); the repository's 1 MB limit I could not check.
- Construction paragraph: start code = hosted 80981-word code; object shares 80082 of 80989 words (98.9 percent), consistent with every gain in the log having `seed best` (the first gain at the 7th slice, from the best held). Sizes chain 80981 -> 80982 -> 80983 -> 80985 -> 80986 -> 80987 -> 80989 matches the log.
- Counts: COMMANDS.md "29 slices ..., 8873 seconds in total" matches the log (29 data lines, sum 8873 s). The last slice (09:27 local, UTC+2, i.e. 07:27 UTC) is before the fetch time in RECORD.md.
- Margin framing: the 80981 start code is the claimant's own earlier code (label Piv, an earlier pull request), so the margin 8 is over the claimant's own table entry, not over an independent record; README says so under "Not claimed" and "Credits". The grown-from claim (Kerem Dilker's 80980-word code, label Di) matches the title of the claimant's earlier pull request #1411 ("A(58,4,5) >= 80981 (table 80980)"); I could not check the table's past state itself.
- Compared to table: table value 80981, Johnson 83311, Last-Modified agree with my fetch. Pull request #1423 exists with title "A(58,4,5) >= 80982 (table 80981)", value 80982 agrees. The project-site row ("this same code", 80989): the site is a script-driven page and I could not check that it lists 80989.
- Not claimed list: accurate (not optimal, only this cell and its complement, not yet in the table: the live table still shows 80981).
- INDEX.csv: cell A(58;4;5), value 80989, table_value 80981, table_fetched_utc 2026-12-11T08:50:00Z, file path exists, sha256 equals my sha256 of the object. Consistent with RECORD.md.
- README description of the checker ("instead of all pairs it generates, for every word, every weight-5 word at distance below 4 from it and looks it up") matches the code (j = 1 only, i.e. distance 2).

## Clause-by-clause result
| clause | met? | evidence |
|---|---|---|
| C1 explicit list | yes | 80989 explicit words in the object, all parsed |
| C2 distinct | yes | 0 duplicates, 80989 distinct |
| C3 length 58 | yes | positions all below 58, 5 characters per line, no malformed line |
| C4 weight 5 | yes | 0 words of other weight after decoding |
| C5 distance >= 4, d even | yes | all 3279568566 pairs, min distance 4, histogram 4/6/8/10 only |
| C6 M > live lower bound and mirror | yes | 80989 > 80981 (live fetch 2026-12-11T09:28:42Z); mirror cell A(58,4,53) not listed |
| C7 M > arXiv values | yes (coverage limited, see section 4) | no d = 4 value for this cell in the named papers or the newer related papers found |
| C8 M <= upper bound | yes | no tabulated upper bound in this list; Johnson 83311 derived and recomputed; 80989 <= 83311 |

pass: true
