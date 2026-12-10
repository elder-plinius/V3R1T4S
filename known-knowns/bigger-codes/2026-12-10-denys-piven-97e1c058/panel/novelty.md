# NOVELTY verdict: constant-weight-codes, cell A(58,4,5)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: Thu Dec 10 22:11:40 UTC 2026

## 1. Live table re-fetch (time, headers, sha256, extracted cell)
Plain curl of https://aeb.win.tue.nl/codes/Andw.html, started 2026-12-10 22:08:50 UTC (date -u before; 22:08:51 after).
- HTTP status 200; Date: Thu, 10 Dec 2026 22:08:50 GMT; Last-Modified: Thu, 10 Dec 2026 20:15:31 GMT; ETag "204f0-6624d3cc1f161"; Content-Length 132336 (wc -c of the file: 132336).
- sha256: 8897f688fed959b653bf565e7fa7c394aef6e9705cc77224d1993ceee261c5ed.
- Compared with this package's RECORD.md: Last-Modified, Content-Length, ETag and sha256 are identical, so the live page is byte-identical to the page recorded there.
- Extracted cell (section "Bounds on A(n,4,5)", length list, row n = 58, line 891 of the page):
  `<td><a href="cwc/d4/a58.4.5.80981H">80981</a><sup>Piv</sup></td>`
  Live lower bound 80981 (label Piv, the claimant's own). This list is marked "Lower bounds only" and prints no upper bound; the Johnson bound recomputed here (A(55,4,2) = 27, then 504, 7182, 83311) matches RECORD.md; M <= 83311 holds.
- M = 80982 > 80981: strictly above the live lower bound (margin 1).
- The mirror cell A(58,4,53) is not listed for these lengths (checked: no entry for the mirror weight in the page).

## 2. Papers
- arXiv:2608.13906 (seeded bit-swap tabu search): full text read; its tables contain no entry for length 58, d = 4, w = 5, nor the mirror.
- arXiv:2607.19550 (A(23,6,10) >= 2979 and A(24,6,10)): full text searched; no entry for this cell.
- Further papers from the arXiv listing (export.arxiv.org, 30 newest results for "constant weight codes", newest 2026-12-07): full text searched for this cell in 2611.24958, 2610.24025, 2612.10234 and 2603.00174 (automated discovery of constant weight codes); no value for this cell or mirror. The remaining listed papers are about other topics (upper bounds, designs, other code families) and were judged by title only; could not read each in full.
- Web search for the cell: no public value found beyond Brouwer's table.
- Could not check: papers not indexed by that arXiv query, and non-arXiv sources.

## 3. V3R1T4S
- `gh pr list --search "A(58,4,5)"`: only PR #1411 (claimant's own, open, value 80981, smaller than M).
- General list (constant-weight-codes, 114 PRs returned, authors TheBenMeadows 45, DenysPiven 28, calgulbenkian 28, masoud-al 4, rstevens70 4, others 1-2): no PR by anyone else with the cell or its mirror (A(58,4,53)); searches for the mirror parameters return only the claimant's own PR.
- TROPHY_CASE.md (read in full, 31306 bytes) and known-knowns/bigger-codes/INDEX.csv (30 rows): no entry for this cell.

## 4. Other sources
- `gh search code` for the cell's file stem: the table's own cell (80981, Piv), table-copy snapshots with the older 80980 (label Di). All below M.
- DenysPiven/constant-weight-codes (claimant's own site data, not independent): docs/data/records.json lists 80981 for this cell (80982 not listed there yet).
- TheBenMeadows/brouwer-cwc-mirror is a table mirror of the older table (value before the claimant's update), not an independent value.

## 5. Derived codes
- Trivial A(n-1): A(57,4,5) >= 75727 gives 75727.
- Shortening A(59,4,5) >= 87261 (label MS2): ceil(87261*54/59) = 79866.
- Shortening A(60,4,5) >= 94105 twice: 78953; A(61,4,5) >= 100968 three times: 77768.
- A(59,4,6) with a coordinate fixed to 1: A(n,4,6) is not listed for these lengths; could not derive.
Largest derived value: 79866, which is below M = 80982. 

## Conclusion
No independent public value >= 80982 exists for A(58,4,5) or its mirror in the sources checked. The live lower bound is 80981 (claimant's own earlier code), so M = 80982 is new; the only same-work copy found is the claimant's own site, as the README states. The nearest independent neighbour, A(59,4,5) >= 87261 (label MS2), shortens to 79866, 1116 below M.

pass: true
