# NOVELTY verdict: constant-weight-codes, cell A(57,4,5)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: Thu Dec 10 22:11:40 UTC 2026

## 1. Live table re-fetch (time, headers, sha256, extracted cell)
Plain curl of https://aeb.win.tue.nl/codes/Andw.html, started 2026-12-10 22:08:50 UTC (date -u before; 22:08:51 after).
- HTTP status 200; Date: Thu, 10 Dec 2026 22:08:50 GMT; Last-Modified: Thu, 10 Dec 2026 20:15:31 GMT; ETag "204f0-6624d3cc1f161"; Content-Length 132336 (wc -c of the file: 132336).
- sha256: 8897f688fed959b653bf565e7fa7c394aef6e9705cc77224d1993ceee261c5ed.
- Compared with this package's RECORD.md: Last-Modified, Content-Length, ETag and sha256 are identical, so the live page is byte-identical to the page recorded there.
- Extracted cell (section "Bounds on A(n,4,5)", length list, row n = 57, line 890 of the page):
  `<td><a href="cwc/d4/a57.4.5.75727H">75727</a><sup>Piv</sup></td>`
  Live lower bound 75727 (label Piv, the claimant's own). This list is marked "Lower bounds only" and prints no upper bound; the Johnson bound recomputed here by the recursion floor(n/w*A(n-1,4,w-1)) from A(54,4,2) = 27 gives 495, 6930, 79002 for A(57,4,5), matching RECORD.md; M <= 79002 holds.
- M = 75729 > 75727: strictly above the live lower bound (margin 2).
- The mirror cell A(57,4,52) is not listed for these lengths (checked: no entry for the mirror weight in the page).

## 2. Papers
- arXiv:2608.13906 (seeded bit-swap tabu search): full text read; its tables contain no entry for length 57, d = 4, w = 5, nor the mirror.
- arXiv:2607.19550 (A(23,6,10) >= 2979 and A(24,6,10)): full text searched; no entry for this cell.
- Further papers from the arXiv listing (export.arxiv.org, 30 newest results for "constant weight codes", newest 2026-12-07): full text searched for this cell in 2611.24958, 2610.24025, 2612.10234 and 2603.00174 (automated discovery of constant weight codes); no value for this cell or mirror. The remaining listed papers are about other topics (upper bounds, designs, other code families) and were judged by title only; could not read each in full.
- Web search for the cell: no public value found beyond Brouwer's table.
- Could not check: papers not indexed by that arXiv query, and non-arXiv sources.

## 3. V3R1T4S
- `gh pr list --search "A(57,4,5)"`: only PR #1410 (claimant's own, open, value 75726, smaller than M).
- General list (constant-weight-codes, 114 PRs returned, authors TheBenMeadows 45, DenysPiven 28, calgulbenkian 28, masoud-al 4, rstevens70 4, others 1-2): no PR by anyone else with the cell or its mirror (A(57,4,52)); searches for the mirror parameters return only the claimant's own PR.
- TROPHY_CASE.md (read in full, 31306 bytes) and known-knowns/bigger-codes/INDEX.csv (30 rows): no entry for this cell.

## 4. Other sources
- `gh search code` for the cell's file stem: the table's own cell (75727, Piv), table-copy snapshots with the older 75700 (label Di). All below M.
- DenysPiven/constant-weight-codes (claimant's own site data, not independent): docs/data/records.json lists 75726, 75727 and 75728 for this cell (all below M; 75729 not listed there yet).
- TheBenMeadows/brouwer-cwc-mirror is a table mirror of the older table (value before the claimant's update), not an independent value.

## 5. Derived codes
- Trivial A(n-1): A(56,4,5) >= 70248 (Piv) gives 70248.
- Shortening A(58,4,5) >= 80981 (Piv, the claimant's own): ceil(80981*53/58) = 74000.
- Shortening A(59,4,5) >= 87261 twice: 72981; A(60,4,5) >= 94105 three times: 72147.
- A(58,4,6) with a coordinate fixed to 1: A(n,4,6) is not listed for these lengths (the running text gives A(64,4,6) >= 1171552 and A(47,4,6), A(48,4,6) only); could not derive.
Largest derived value: 74000, which is below M = 75729. 

## Conclusion
No independent public value >= 75729 exists for A(57,4,5) or its mirror in the sources checked. The live lower bound is 75727 (claimant's own earlier code), so M = 75729 is new; the only same-work copy found is the claimant's own site, as the README states.

pass: true
