# NOVELTY verdict: constant-weight-codes, cell A(41,4,5)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-12T10:57:46Z

## 1. Live table re-fetch (time, headers, sha256, extracted cell)
- Fetched once with plain curl, `date -u` before and after: 2026-12-12T10:53:26Z (both).
- HTTP status 200; Date header Sat, 12 Dec 2026 10:53:26 GMT; Last-Modified Fri, 11 Dec 2026 12:42:13 GMT; ETag "20654-6625b0571a7a5"; Content-Length 132692 (downloaded file also 132692 bytes).
- sha256 17f9c7963cb0e72980c3357e61589d09456f2d328555558adfadce1c7f18a8fb.
- Compared with RECORD.md: Last-Modified, ETag, Content-Length and sha256 are identical to RECORD.md (fetched 2026-12-11T21:11:47Z). The live page is unchanged.
- Extracted cell (page source line 875):
```
<td>19258<sup>p</sup></td>
```
- The cell is in the list for longer codes under h3 "Bounds on A(n,4,5)" (n = 41, page source line 875, unlinked, label p); this list prints lower bounds only.
- Live lower bound 19258 (label p); claimed M = 19583 is above it by 325. No upper bound printed. The package derives the Johnson bound 20254 in RECORD.md: floor(41/5 * A(40,4,4)) with A(40,4,4) = 2470 (Steiner quadruple system on 40 points exists, 40*39*38/24 = 2470); recomputed 41*2470/5 = 20254. M = 19583 is above the lower bound 19258 and below 20254.
- The mirror cell A(41,4,36) is not listed.

## 2. Papers
- arXiv:2608.13906 (seeded bit-swap tabu search, 2026-08-14) and arXiv:2607.19550 (A(23,6,10), A(24,6,10), 2026-07-21): abs pages fetched; full text read through the arXiv HTML versions and searched for the cell (as "A(n,d,w)" formulas and as table rows "n d w ..."). Neither paper has an entry for this cell.
- Newer papers from the arXiv API listing (export.arxiv.org, query all:"constant weight codes", sorted by submission date, 30 results, newest 2026-12-07): the HTML versions of arXiv:2611.24958, 2610.24025, 2612.10234, 2611.00173 and 2603.00174 were searched for the cell the same way (formula and table-row patterns, including the mirror cell); no entry for this cell.
- Web search for the cell with its value: no hit other than Brouwer's table and the claimant's own pages.
- Limits: the HTML searches look for the parameter tuples; the papers were not read line by line. The Chalmers bounds tables (n up to 28 only) could not be read in machine-readable form, so they were not compared.

## 3. V3R1T4S
- Searches `A(41,4,5)` and the general list `constant-weight-codes` (128 PRs, all states, limit 300) run on 2026-12-12.
- PRs for this cell: #1417 (19568, closed) and #1434 (19570, open), both by the claimant (DenysPiven), earlier packages of the same line. No PR by anyone else for this cell or the mirror A(41,4,36). No value >= 19583 by anyone else.
- TROPHY_CASE.md and known-knowns/bigger-codes/INDEX.csv: no row for this cell.

## 4. Other sources
- Claimant's site (records.json): lists 19583 for this cell (previous 19258), the claimant's own copy of this work. Not independent.
- TheBenMeadows/brouwer-cwc-mirror Andw.html: same sha256 prefix as the live page, 19258 for this cell.
- `gh search code "a41.4.5"`: only unrelated archives and the claimant's records.json; nothing independent.
- Page running text: A(42,4,5) >= 21320 (g), A(43,4,5) >= 23478 (g); no larger value for n = 41.
- Shared-word and lineage check against the public start code(s): Start code: the claimant's A(40,4,5) code of 17513 hex words (raw.githubusercontent.com link, no $BASE line), read as words of length 41 with coordinate 40 equal to zero. Recomputed: 19583 object words, 17030 shared with that start code, matching the claimed 17030. Also recomputed against the table's a39.4.5.15618H (15618 words, coordinates 39 and 40 read as zero): 15258 shared, matching the claimed 15258. The claimed lineage (the object descends from the claimant's own A(40,4,5) code via an extension; an earlier line of codes up to 19570 is not the object's line) is described in the package's README and COMMANDS.md; the shared counts agree with that description.

## 5. Derived codes
- Neighbouring values from the list: A(40,4,5) = 17504 (Piv), A(42,4,5) = 21320 (g), A(43,4,5) = 23478. A(42,4,6) is not listed or mentioned in the text (only A(35,4,6), A(36,4,6), A(47,4,6), A(48,4,6) are), so the fix-a-coordinate route could not be evaluated.
- A(n-1) route: 17504 (the claimant's own hosted A(40,4,5) code has 17513 words, also below). Shortening A(42,4,5): ceil(21320*37/42) = 18782.
- Largest derived value 18782 < 19583.

## Conclusion
M = 19583 for A(41,4,5) is strictly above the live table lower bound 19258 and above every other public value found (see sections 2 to 5); the only public copies of 19583 are the claimant's own pages. The live page is identical to RECORD.md, so the comparison stands.

pass: true
