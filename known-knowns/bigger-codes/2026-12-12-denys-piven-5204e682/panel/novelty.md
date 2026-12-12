# NOVELTY verdict: constant-weight-codes, cell A(49,6,6)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-12T10:57:46Z

## 1. Live table re-fetch (time, headers, sha256, extracted cell)
- Fetched once with plain curl, `date -u` before and after: 2026-12-12T10:53:26Z (both).
- HTTP status 200; Date header Sat, 12 Dec 2026 10:53:26 GMT; Last-Modified Fri, 11 Dec 2026 12:42:13 GMT; ETag "20654-6625b0571a7a5"; Content-Length 132692 (downloaded file also 132692 bytes).
- sha256 17f9c7963cb0e72980c3357e61589d09456f2d328555558adfadce1c7f18a8fb.
- Compared with RECORD.md: Last-Modified, ETag, Content-Length and sha256 are identical to RECORD.md (fetched 2026-12-11T21:11:47Z). The live page is unchanged.
- Extracted cell (page source line 1400):
```
<td><a href="cwc/d6/a49.6.6.10135H">10135</a><sup>Piv</sup>-13793</td>
```
- The cell is in the list for longer codes under h3 "Values of A(n,6,6)" (n = 49, page source line 1400).
- Live lower bound 10135 (label Piv); claimed M = 10138 is above it by 3. Upper bound 13793 printed in the cell (no label); M = 10138 is above the lower bound 10135 and below 13793. The table lower bound (label Piv) is the claimant's own earlier code, as the README states; it is not independent.
- The mirror cell A(49,6,43) is not listed.

## 2. Papers
- arXiv:2608.13906 (seeded bit-swap tabu search, 2026-08-14) and arXiv:2607.19550 (A(23,6,10), A(24,6,10), 2026-07-21): abs pages fetched; full text read through the arXiv HTML versions and searched for the cell (as "A(n,d,w)" formulas and as table rows "n d w ..."). Neither paper has an entry for this cell.
- Newer papers from the arXiv API listing (export.arxiv.org, query all:"constant weight codes", sorted by submission date, 30 results, newest 2026-12-07): the HTML versions of arXiv:2611.24958, 2610.24025, 2612.10234, 2611.00173 and 2603.00174 were searched for the cell the same way (formula and table-row patterns, including the mirror cell); no entry for this cell.
- Web search for the cell with its value: no hit other than Brouwer's table and the claimant's own pages.
- Limits: the HTML searches look for the parameter tuples; the papers were not read line by line. The Chalmers bounds tables (n up to 28 only) could not be read in machine-readable form, so they were not compared.

## 3. V3R1T4S
- Searches `A(49,6,6)` and the general list `constant-weight-codes` (128 PRs, all states, limit 300) run on 2026-12-12.
- PRs for this cell: #1406 (10135, closed), #1421 (10136, closed), #1432 (10137, open); all three are by the claimant (DenysPiven). #1432 is the claimant's own earlier package, to be closed once this one is filed.
- No PR by anyone else for this cell or the mirror A(49,6,43). No value >= 10138 by anyone else.
- TROPHY_CASE.md and known-knowns/bigger-codes/INDEX.csv: no row for this cell.

## 4. Other sources
- Claimant's site (records.json): lists 10138 for this cell (previous 10134), the claimant's own copy of this work. Not independent.
- TheBenMeadows/brouwer-cwc-mirror Andw.html: same sha256 prefix as the live page, 10135 for this cell.
- `gh search code "a49.6.6"`: only table copies and the claimant's pages; nothing independent above 10135.
- Running text of the page: A(49,6,6) >= 9947 (g, old), A(50,6,6) >= 10810, A(51,6,6) >= 11010; all below the table values.
- Shared-word and lineage check against the public start code(s): Start code: the table's hosted a49.6.6.10135H (10135 words). Recomputed: 10138 object words, 9841 shared with the start code, matching the claimed 9841.

## 5. Derived codes
- Neighbouring values from the list: A(48,6,6) = 9729, A(50,6,6) = 11158, A(51,6,6) = 11865. A(50,6,7) is not listed anywhere on the page (the d=6 main table stops at n = 29 and there is no w = 7 list), so the fix-a-coordinate route could not be evaluated.
- A(n-1) route: 9729. Shortening A(50,6,6): ceil(11158*44/50) = 9820. Two-step shortening from A(51,6,6): 9214.
- Largest derived value 9820 < 10138.

## Conclusion
M = 10138 for A(49,6,6) is strictly above the live table lower bound 10135 and above every other public value found (see sections 2 to 5); the only public copies of 10138 are the claimant's own pages. The live page is identical to RECORD.md, so the comparison stands.

pass: true
