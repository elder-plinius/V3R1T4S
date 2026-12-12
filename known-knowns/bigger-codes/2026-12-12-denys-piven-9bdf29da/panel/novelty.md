# NOVELTY verdict: constant-weight-codes, cell A(26,6,11)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-12T10:57:46Z

## 1. Live table re-fetch (time, headers, sha256, extracted cell)
- Fetched once with plain curl, `date -u` before and after: 2026-12-12T10:53:26Z (both).
- HTTP status 200; Date header Sat, 12 Dec 2026 10:53:26 GMT; Last-Modified Fri, 11 Dec 2026 12:42:13 GMT; ETag "20654-6625b0571a7a5"; Content-Length 132692 (downloaded file also 132692 bytes).
- sha256 17f9c7963cb0e72980c3357e61589d09456f2d328555558adfadce1c7f18a8fb.
- Compared with RECORD.md: Last-Modified, ETag, Content-Length and sha256 are identical to RECORD.md (fetched 2026-12-11T21:11:47Z). The live page is unchanged.
- Extracted cell (page source line 1115):
```
<td><a href="cwc/d6/a26.6.11.12724H">12724</a><sup>Ali</sup>-42017<sup>Mo</sup></td>
```
- The cell is in the MAIN table of the d=6 section (row n=26, column w=11, table header n\w with w = 4..14), page source line 1115. Note: RECORD.md describes it as a list for longer codes headed "Bounds on A(n,6,w)"; the live page has it in the main table, which does not change the value.
- Live lower bound 12724 (label Ali); claimed M = 12727 is above it by 3. Upper bound 42017 printed in the cell (label Mo); M = 12727 is above the lower bound 12724 and below 42017.
- The mirror cell A(26,6,15) is not listed (the main table header ends at w = 14).

## 2. Papers
- arXiv:2608.13906 (seeded bit-swap tabu search, 2026-08-14) and arXiv:2607.19550 (A(23,6,10), A(24,6,10), 2026-07-21): abs pages fetched; full text read through the arXiv HTML versions and searched for the cell (as "A(n,d,w)" formulas and as table rows "n d w ..."). Neither paper has an entry for A(26,6,11) (2607.19550 contains an A(26,6,8) mention only).
- Newer papers from the arXiv API listing (export.arxiv.org, query all:"constant weight codes", sorted by submission date, 30 results, newest 2026-12-07): the HTML versions of arXiv:2611.24958, 2610.24025, 2612.10234, 2611.00173 and 2603.00174 were searched for the cell the same way (formula and table-row patterns, including the mirror cell); no entry for this cell.
- Web search for the cell with its value: no hit other than Brouwer's table and the claimant's own pages.
- Limits: the HTML searches look for the parameter tuples; the papers were not read line by line. The Chalmers bounds tables (n up to 28 only) could not be read in machine-readable form, so they were not compared.

## 3. V3R1T4S
- Searches `A(26,6,11)` and the general list `constant-weight-codes` (128 PRs, all states, limit 300) run on 2026-12-12.
- PRs for this cell: #1276 (12335, closed), #1316 (12504, closed), #1364 (12544, closed), #1384 (12723, closed), #1396 (masoud-al, 12724, open; equals the table's lower bound), #1425 (TheBenMeadows, 12726, open, created 2026-12-11).
- The highest value by someone else is 12726 in the open PR #1425; 12727 is above it by 1 word. No PR for the mirror cell A(26,6,15). No PR by anyone claims a value >= 12727.
- Its PR body says its code shares 9112 words with the table's 12724 code (the package's code shares 12448), so the two codes are distinct lines of work; the package lists its own sizes 12724 -> 12726 -> 12727 as intermediate steps of its own run.
- TROPHY_CASE.md: row for A(26,6,11) >= 12222 only (older). known-knowns/bigger-codes/INDEX.csv: A(26,6,11) M = 12222 only.

## 4. Other sources
- Claimant's site (DenysPiven/constant-weight-codes, docs/data/records.json): lists this cell 12723 (own), 12724 (masoud-al), and 12727 (the claimant's own copy of this work). Not independent.
- TheBenMeadows/brouwer-cwc-mirror Andw.html: byte-for-byte same size and sha256 prefix as the live page (17f9c796...), still 12724 for this cell.
- `gh search code "a26.6.11"`: only table copies, the claimant's pages and V3R1T4S files; no independent code above 12724 found.
- Shared-word and lineage check against the public start code(s): Start code: the table's hosted a26.6.11.12724H (12724 words). Recomputed from the downloaded file and the object: 12727 object words, 12448 shared with the start code, matching the claimed 12448.

## 5. Derived codes
- Neighbouring values from the main table: A(25,6,11) = 8761, A(27,6,11) = 19344, A(27,6,12) = 24921. Running text on the page mentions A(26,6,11) >= 11660 (g, old), A(26,6,12) >= 14852+2, nothing larger for neighbours.
- A(n-1) route: 8761. Shortening A(27,6,11): ceil(19344*16/27) = 11464. Fixing a coordinate to 1 in A(27,6,12): ceil(24921*12/27) = 11076.
- Largest derived value 11464 < 12727.

## Conclusion
M = 12727 for A(26,6,11) is strictly above the live table lower bound 12724 and above every other public value found (see sections 2 to 5); the only public copies of 12727 are the claimant's own pages. The live page is identical to RECORD.md, so the comparison stands.

pass: true
