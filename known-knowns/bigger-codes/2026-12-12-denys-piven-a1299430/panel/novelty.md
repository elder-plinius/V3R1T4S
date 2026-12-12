# NOVELTY verdict: constant-weight-codes, cell A(31,8,8)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-12T10:57:46Z

## 1. Live table re-fetch (time, headers, sha256, extracted cell)
- Fetched once with plain curl, `date -u` before and after: 2026-12-12T10:53:26Z (both).
- HTTP status 200; Date header Sat, 12 Dec 2026 10:53:26 GMT; Last-Modified Fri, 11 Dec 2026 12:42:13 GMT; ETag "20654-6625b0571a7a5"; Content-Length 132692 (downloaded file also 132692 bytes).
- sha256 17f9c7963cb0e72980c3357e61589d09456f2d328555558adfadce1c7f18a8fb.
- Compared with RECORD.md: Last-Modified, ETag, Content-Length and sha256 are identical to RECORD.md (fetched 2026-12-11T21:11:47Z). The live page is unchanged.
- Extracted cell (page source line 2020):
```
<td><a href="cwc/d8/a31.8.8.1366H">1366</a><sup>Car</sup></td>
```
- The cell is in the list for longer codes under h3 "Lower bounds for A(n,8,8) and kissing numbers" (n = 31, page source line 2020); this list prints lower bounds only.
- Live lower bound 1366 (label Car); claimed M = 1375 is above it by 9. No upper bound printed. The package derives the Johnson bound 2638 in RECORD.md; checked against the page: A(30,8,7) <= 681 is printed in the A(n,8,7) list, and floor(31*681/8) = 2638. M = 1375 is above the lower bound 1366 and below 2638.
- The mirror cell A(31,8,23) is not listed.

## 2. Papers
- arXiv:2608.13906 (seeded bit-swap tabu search, 2026-08-14) and arXiv:2607.19550 (A(23,6,10), A(24,6,10), 2026-07-21): abs pages fetched; full text read through the arXiv HTML versions and searched for the cell (as "A(n,d,w)" formulas and as table rows "n d w ..."). 2608.13906 has a table row for this cell: 31 8 8, old value 1330, new value 1352 (both below the live table's 1366 and below M = 1375). 2607.19550 has no entry.
- Newer papers from the arXiv API listing (export.arxiv.org, query all:"constant weight codes", sorted by submission date, 30 results, newest 2026-12-07): the HTML versions of arXiv:2611.24958, 2610.24025, 2612.10234, 2611.00173 and 2603.00174 were searched for the cell the same way (formula and table-row patterns, including the mirror cell); no entry for this cell.
- Web search for the cell with its value: no hit other than Brouwer's table and the claimant's own pages.
- Limits: the HTML searches look for the parameter tuples; the papers were not read line by line. The Chalmers bounds tables (n up to 28 only) could not be read in machine-readable form, so they were not compared.

## 3. V3R1T4S
- Searches `A(31,8,8)` and the general list `constant-weight-codes` (128 PRs, all states, limit 300) run on 2026-12-12.
- PRs for this cell: #1430 (1374, open) by the claimant (DenysPiven), the claimant's own earlier package. No PR by anyone else for this cell or the mirror A(31,8,23). No value >= 1375 by anyone else.
- TROPHY_CASE.md: no row for this cell (a row for A(30,8,8) only). known-knowns/bigger-codes/INDEX.csv: no row for this cell.

## 4. Other sources
- Claimant's site (records.json): lists 1375 for this cell (previous 1366), the claimant's own copy of this work. Not independent.
- TheBenMeadows/brouwer-cwc-mirror Andw.html: same sha256 prefix as the live page, 1366 for this cell.
- `gh search code "a31.8.8"`: only table copies and the claimant's pages; nothing independent above 1366.
- Page running text: "A(32,8,8) >= 1671, email Sept. 2026" (older than the table's 1713 for n = 32).
- Shared-word and lineage check against the public start code(s): Start code: the table's hosted a31.8.8.1366H (1366 words). Recomputed: 1375 object words, 0 shared with that start code, matching the claimed 0. Lineage: the claimed seed is the table's a32.8.8.1713H (1713 words) shortened on the coordinate with the fewest ones. Recomputed: the minimum number of ones is 388, attained only at coordinate 27; shortening on coordinate 27 (keeping the words with 0 there and deleting the coordinate) gives 1325 words, and 1075 of them are words of the object, matching both claims (1325 and 1075). The lineage is plausible: the object descends from a shortening of the table's own length-32 code, whose 1325 words are below the table value 1366 before the search lifts it to 1374 and 1375.

## 5. Derived codes
- Neighbouring values from the list: A(30,8,8) = 1178, A(32,8,8) = 1713 (label Lin). A(32,8,9) is not listed (no w = 9 table for d = 8).
- A(n-1) route: 1178. Shortening A(32,8,8): ceil(1713*24/32) = 1285. The fix-a-coordinate route needs A(32,8,9), not available.
- Largest derived value 1285 < 1375 (the package's own seed was a shortening of A(32,8,8) with more than the averaging value, see lineage below).

## Conclusion
M = 1375 for A(31,8,8) is strictly above the live table lower bound 1366 and above every other public value found (see sections 2 to 5); the only public copies of 1375 are the claimant's own pages. The live page is identical to RECORD.md, so the comparison stands.

pass: true
