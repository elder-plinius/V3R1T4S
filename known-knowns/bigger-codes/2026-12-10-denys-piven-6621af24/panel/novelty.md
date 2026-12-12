# NOVELTY verdict: constant-weight-codes, cell A(63,4,5)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: Thu Dec 10 22:11:40 UTC 2026

## 1. Live table re-fetch (time, headers, sha256, extracted cell)
Plain curl of https://aeb.win.tue.nl/codes/Andw.html, started 2026-12-10 22:08:50 UTC (date -u before; 22:08:51 after).
- HTTP status 200; Date: Thu, 10 Dec 2026 22:08:50 GMT; Last-Modified: Thu, 10 Dec 2026 20:15:31 GMT; ETag "204f0-6624d3cc1f161"; Content-Length 132336 (wc -c of the file: 132336).
- sha256: 8897f688fed959b653bf565e7fa7c394aef6e9705cc77224d1993ceee261c5ed.
- Compared with this package's RECORD.md: Last-Modified, Content-Length, ETag and sha256 are identical, so the live page is byte-identical to the page recorded there.
- Extracted cell (section "Bounds on A(n,4,5)", length list, row n = 63, line 896 of the page):
  `<td><a href="cwc/d4/a63.4.5.115337H">115337</a><sup>Piv</sup></td>`
  Live lower bound 115337 (label Piv, the claimant's own). This list is marked "Lower bounds only" and prints no upper bound; the Johnson bound recomputed here (A(60,4,2) = 30, then 610, 9455, 119133) matches RECORD.md; M <= 119133 holds.
- M = 115339 > 115337: strictly above the live lower bound (margin 2).
- The mirror cell A(63,4,58) is not listed for these lengths (checked: no entry for the mirror weight in the page).

## 2. Papers
- arXiv:2608.13906 (seeded bit-swap tabu search): full text read; its tables contain no entry for length 63, d = 4, w = 5, nor the mirror.
- arXiv:2607.19550 (A(23,6,10) >= 2979 and A(24,6,10)): full text searched; no entry for this cell.
- Further papers from the arXiv listing (export.arxiv.org, 30 newest results for "constant weight codes", newest 2026-12-07): full text searched for this cell in 2611.24958, 2610.24025, 2612.10234 and 2603.00174 (automated discovery of constant weight codes); no value for this cell or mirror. The remaining listed papers are about other topics (upper bounds, designs, other code families) and were judged by title only; could not read each in full.
- Web search for the cell: no public value found beyond Brouwer's table.
- Could not check: papers not indexed by that arXiv query, and non-arXiv sources.

## 3. V3R1T4S
- `gh pr list --search "A(63,4,5)"`: only PR #1412 (claimant's own, open, value 115336, smaller than M).
- General list (constant-weight-codes, 114 PRs returned, authors TheBenMeadows 45, DenysPiven 28, calgulbenkian 28, masoud-al 4, rstevens70 4, others 1-2): no PR by anyone else with the cell or its mirror (A(63,4,58)); searches for the mirror parameters return only the claimant's own PR.
- TROPHY_CASE.md (read in full, 31306 bytes) and known-knowns/bigger-codes/INDEX.csv (30 rows): no entry for this cell.

## 4. Other sources
- `gh search code` for the cell's file stem: the table's own cell (115337, Piv), table-copy snapshots with the older 115322 (label Di), baselines with 113553. All below M.
- DenysPiven/constant-weight-codes (claimant's own site data, not independent): docs/data/records.json lists 115336, 115337 and 115339 for this cell (115339 is this same work).
- TheBenMeadows/brouwer-cwc-mirror is a table mirror of the older table (value before the claimant's update), not an independent value.

## 5. Derived codes
- Trivial A(n-1): A(62,4,5) >= 107360 (Ad) gives 107360.
- Shortening A(64,4,5) >= 122078 (Ra2): ceil(122078*59/64) = 112541.
- A(64,4,6) >= 1171552 (running text, line 949) with a coordinate fixed to 1: ceil(1171552*6/64) = 109833.
- The running text also gives A(63,4,5) >= 113337 (label g, older value, line 913).
Largest derived value: 112541, which is below M = 115339. 

## Conclusion
No independent public value >= 115339 exists for A(63,4,5) or its mirror in the sources checked. The live lower bound is 115337 (claimant's own earlier code), so M = 115339 is new; the only same-work copy found is the claimant's own site, as the README states.

pass: true
