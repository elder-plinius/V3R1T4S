# NOVELTY verdict: constant-weight-codes, cell A(38,6,5)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-12T10:57:46Z

## 1. Live table re-fetch (time, headers, sha256, extracted cell)
- Fetched once with plain curl, `date -u` before and after: 2026-12-12T10:53:26Z (both).
- HTTP status 200; Date header Sat, 12 Dec 2026 10:53:26 GMT; Last-Modified Fri, 11 Dec 2026 12:42:13 GMT; ETag "20654-6625b0571a7a5"; Content-Length 132692 (downloaded file also 132692 bytes).
- sha256 17f9c7963cb0e72980c3357e61589d09456f2d328555558adfadce1c7f18a8fb.
- Compared with RECORD.md: Last-Modified, ETag, Content-Length and sha256 are identical to RECORD.md (fetched 2026-12-11T21:11:47Z). The live page is unchanged.
- Extracted cell (page source line 1294):
```
<td>714<sup>s</sup>-842</td>
```
- The cell is in the list for longer codes under h3 "Values of A(n,6,5)" (n = 38, page source line 1294, unlinked, label s = shortened code).
- Live lower bound 714 (label s); claimed M = 736 is above it by 22. Upper bound 842 printed in the cell (no label); M = 736 is above the lower bound 714 and below 842.
- The mirror cell A(38,6,33) is not listed.

## 2. Papers
- arXiv:2608.13906 (seeded bit-swap tabu search, 2026-08-14) and arXiv:2607.19550 (A(23,6,10), A(24,6,10), 2026-07-21): abs pages fetched; full text read through the arXiv HTML versions and searched for the cell (as "A(n,d,w)" formulas and as table rows "n d w ..."). Neither paper has an entry for this cell.
- Newer papers from the arXiv API listing (export.arxiv.org, query all:"constant weight codes", sorted by submission date, 30 results, newest 2026-12-07): the HTML versions of arXiv:2611.24958, 2610.24025, 2612.10234, 2611.00173 and 2603.00174 were searched for the cell the same way (formula and table-row patterns, including the mirror cell); no entry for this cell.
- Web search for the cell with its value: no hit other than Brouwer's table and the claimant's own pages.
- Limits: the HTML searches look for the parameter tuples; the papers were not read line by line. The Chalmers bounds tables (n up to 28 only) could not be read in machine-readable form, so they were not compared.

## 3. V3R1T4S
- Searches `A(38,6,5)` and the general list `constant-weight-codes` (128 PRs, all states, limit 300) run on 2026-12-12.
- No PR (any state, any author) for this cell or the mirror A(38,6,33). No value >= 736 by anyone.
- TROPHY_CASE.md and known-knowns/bigger-codes/INDEX.csv: no row for this cell.

## 4. Other sources
- Claimant's site (records.json): lists 736 for this cell (previous 714), the claimant's own copy of this work. Not independent.
- TheBenMeadows/brouwer-cwc-mirror Andw.html: same sha256 prefix as the live page, 714 for this cell.
- `gh search code "a38.6.5"`: only unrelated legal-text repositories and the claimant's records.json; nothing independent.
- Shared-word and lineage check against the public start code(s): Start code: the hosted a37.6.5.676H (676 hex words), read as words of length 38 with coordinate 37 equal to zero. Recomputed: 736 object words, 592 shared with the start code, matching the claimed 592. The claimed seed derived from a neighbouring cell (`seed ext0`) is described in the package's HOW_WE_FOUND_IT.md and COMMANDS.md; the shared count agrees with an extension of the table's A(37,6,5) code.

## 5. Derived codes
- Neighbouring values from the list: A(37,6,5) = 676 (Di), A(39,6,5) = 819 (g), A(39,6,6) = 3822 (g). Running text has no larger neighbour for this cell.
- A(n-1) route: 676. Shortening A(39,6,5): ceil(819*34/39) = 714 (this is exactly the table's label s value). Fixing a coordinate to 1 in A(39,6,6): ceil(3822*6/39) = 588.
- Largest derived value 714 < 736.

## Conclusion
M = 736 for A(38,6,5) is strictly above the live table lower bound 714 and above every other public value found (see sections 2 to 5); the only public copies of 736 are the claimant's own pages. The live page is identical to RECORD.md, so the comparison stands.

pass: true
