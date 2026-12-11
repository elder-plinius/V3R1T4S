# CRITERION verdict: constant-weight-codes, cell A(41,4,5)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package, the bank's success criterion and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-11T09:34:58Z

## 1. Criterion clauses
C1 explicit list; C2 distinct; C3 length n = 41; C4 weight w = 5; C5 pairwise distance >= d = 4 (d even); C6 M > live lower bound of A(41,4,5) and of the mirror cell A(41,4,36); C7 M > any value for the cell in arXiv:2608.13906, arXiv:2607.19550 or newer arXiv papers; C8 M <= tabulated upper bound (this list prints none: Johnson bound derived below, not a tabulated value).

## 2. Own checker output
Own checker in C (uint64_t, __builtin_popcountll, cc -O3), all pairs, no sampling, run on object/A-41-4-5-19570words.txt (0/1 format, 41 characters per line, character i = coordinate i, one comment line starting with #):
```
sha256 bc33a7d77935616048484b9f077fdb3bae2710975e8c9f6c7dc9eee92c840c77
comment lines 1, malformed lines 0, words 19570
words with wrong weight or bit >= n: 0
duplicates: 0, distinct: 19570
histogram: 4:1704155 6:18171751 8:75318681 10:96288078
pairs 191482665 (expected 191482665), min distance 4
```
Pair count equals 19570*19569/2. The histogram equals the one printed in the package's RECEIPTS.md.
Start code: the hosted A(40,4,5) code (17504 distinct hex words, all weight 5, highest bit index 39, so coordinate 40 is zero when read as length 41). Words shared with the object: 17023 (README claims 17023: correct).
Smoke test: `hunt3 41 4 5 start.txt out.txt 30 1` from those hex words (hunt3.c from the package, cc -O3 -march=native, run under taskpolicy -b): the program printed "start 17504 best 19556 iters 176384" after 30 s and wrote an out file. So the search from the stated start code rises from 17504 to far above the table's 19258 within 30 s, which supports the described lineage (one slice 17504 -> 19568). I did not validate that 30-second out file.
The package's own Python checker and planted-bug script were read (not run): they match the README description (alphabet, length, weight, distinctness, all pairs with histogram up to 2e8 pairs, second route by shared 4-subsets, lo/hi test).

## 3. Live table
Fetched once with plain curl (HTTP/2 200) at 2026-12-11T09:28:42Z (Date header Fri, 11 Dec 2026 09:28:42 GMT).
Last-Modified: Fri, 11 Dec 2026 00:39:47 GMT; ETag "20575-66250edd796ac"; Content-Length 132469 (file is 132469 bytes).
sha256 of the page: a75d6da83edb3414cc4324ebcb54abb49e5365339a0d6f48234ca7c5e08c948d. Same sha256, size, Last-Modified and ETag as in RECORD.md (RECORD.md's own fetch time 08:50:00Z I cannot confirm; the page content is identical).
Cell extracted by me (page line 871, list under h3 "Bounds on A(n,4,5)", header row n = 41): `<td>19258<sup>p</sup></td>`. Live lower bound 19258, label p ("using partitions", page text), no hosted code for this cell. This list is headed "Lower bounds only"; no upper bound printed.
Mirror cell A(41,4,36): not on the page (no occurrence of A(41,4,36) or a code file for it). So the mirror gives no larger value.
Upper bound (not a tabulated value): Johnson, A(n,4,5) <= floor(n/5 * A(n-1,4,4)); the page's own table of A(n,4,4) gives A(40,4,4) = 2470, so A(41,4,5) <= floor(41*2470/5) = 20254. I recomputed the chain from A(m,4,2): 19, 247, 2470, 20254, the same as RECORD.md. 19570 <= 20254.
Compared with RECORD.md: cell string, label p, value 19258, header data and label text all agree with the live page.

## 4. arXiv values
- arXiv:2608.13906 (Echols, 124 improved cells, v1 14 Aug 2026): abstract page and full HTML text read. Table 1 has d in {6,8,10,12,14} only; no row with d = 4, hence no value for this cell or its mirror.
- arXiv:2607.19550 (Lysenstoen): abstract page and full HTML read; it concerns d = 6 (A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8)); no value for this cell.
- Newer papers: one arXiv API query (constant weight codes, sorted by date, newest listed 2026-12-07) and the Brouwer-related titles. Opened abstract + HTML of 2611.24958 (Adel, thirteen cells; d = 4, w = 5 rows at n = 20, 29, 36, 38, 39, 44, 54, 55, 60, 62; none at the length of this cell), 2610.24025 (prescribed-automorphism, d = 6 and 8), 2612.10234 and 2611.26226 (theory, no tables for this cell). The strings of the claimed value, the table value and the cell notation did not occur in any of them.
- Coverage: abstracts and HTML text of the named papers and of the four newest related titles from one keyword query; PDFs and papers outside that query were not searched, so a paper not found by the keyword query could not be excluded.


## 5. Statements in the package
- README "## What": every factual part checked: 19570 distinct words, length 41, weight 5, min distance 4 (exactly 4: 1704155 pairs at distance 4), exceeds 19258, below 20254, complement remark correct, margin 312 correct, sha256 prefix bc33a7d7 correct, one object only. The sentence is exactly as strong as the evidence. It states the Johnson bound as the upper limit, not as a tabulated value.
- Construction paragraph: the start code was the hosted A(40,4,5) code with a zero coordinate appended; README says the object shares 17023 of 19570 words with it, which I confirmed. Sizes chain 17504 -> 19568 -> 19569 -> 19570 matches the log and the smoke test supports the first jump. Note that the first log line reads "18860 -> 19568": 18860 is an older, smaller code of the claimant for this cell, which COMMANDS.md explains ("was not used by the slice"); HOW_WE_FOUND_IT.md says "went from 17504 to 19568" without that remark, which reads differently from the log line taken alone. Disclosed, minor.
- HOW_WE_FOUND_IT.md sentence "every added word has a one in it or repairs the rest" is vague (the added words are those with a one in the new coordinate, plus repairs); it is labelled "contributor text, unverified" and does not affect the claim.
- Counts: COMMANDS.md "9 slices in all (2711 seconds)" matches the log (9 data lines, sum 2711 s). The last slice in the log (10:58 local, UTC+2, i.e. 08:58 UTC) finished after the 08:50:00Z table fetch time given in RECORD.md; this does not matter for the comparison because the live page I fetched later is byte-identical (same sha256) to the one described.
- Compared to table: table value 19258, Johnson 20254, Last-Modified agree with my fetch. Pull request #1417 exists with title "A(41,4,5) >= 19568 (table 19258)", value 19568 agrees. The project-site row ("this same code", 19570): the site is a script-driven page and I could not check that it lists 19570.
- Not claimed list: accurate (not optimal, only this cell and its complement, not yet in the table: the live table still shows 19258). "Label p ... no author named" matches the page.
- INDEX.csv: cell A(41;4;5), value 19570, table_value 19258, table_fetched_utc 2026-12-11T08:50:00Z, file path exists, sha256 equals my sha256 of the object. Consistent with RECORD.md.
- Credits: the claim that the A(40,4,5) 17504 code is the claimant's own (label Piv, earlier pull request) is consistent with the page label. The start code is therefore the claimant's own work, and the margin 312 is over the independent table value 19258.

## Clause-by-clause result
| clause | met? | evidence |
|---|---|---|
| C1 explicit list | yes | 19570 explicit words in the object, all parsed |
| C2 distinct | yes | 0 duplicates, 19570 distinct |
| C3 length 41 | yes | every line 41 characters of 0/1, no malformed line |
| C4 weight 5 | yes | 0 words of other weight |
| C5 distance >= 4, d even | yes | all 191482665 pairs, min distance 4, histogram 4/6/8/10 only |
| C6 M > live lower bound and mirror | yes | 19570 > 19258 (live fetch 2026-12-11T09:28:42Z); mirror cell A(41,4,36) not listed |
| C7 M > arXiv values | yes (coverage limited, see section 4) | no d = 4 value for this cell in the named papers or the newer related papers found |
| C8 M <= upper bound | yes | no tabulated upper bound in this list; Johnson 20254 derived and recomputed; 19570 <= 20254 |

pass: true
