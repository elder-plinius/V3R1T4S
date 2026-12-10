# NOVELTY verdict: constant-weight-codes, cell A(49,6,6)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: Thu Dec 10 22:11:40 UTC 2026

## 1. Live table re-fetch (time, headers, sha256, extracted cell)
Plain curl of https://aeb.win.tue.nl/codes/Andw.html, started 2026-12-10 22:08:50 UTC (date -u before; 22:08:51 after).
- HTTP status 200; Date: Thu, 10 Dec 2026 22:08:50 GMT; Last-Modified: Thu, 10 Dec 2026 20:15:31 GMT; ETag "204f0-6624d3cc1f161"; Content-Length 132336 (wc -c of the file: 132336).
- sha256: 8897f688fed959b653bf565e7fa7c394aef6e9705cc77224d1993ceee261c5ed.
- Compared with this package's RECORD.md: Last-Modified, Content-Length, ETag and sha256 are identical, so the live page is byte-identical to the page recorded there.
- Extracted cell (section "Values of A(n,6,6)", length list, row n = 49, line 1392 of the page):
  `<td><a href="cwc/d6/a49.6.6.10135H">10135</a><sup>Piv</sup>-13793</td>`
  Live lower bound 10135 (label Piv, the claimant's own). Upper bound 13793 printed in the cell (no label); M <= 13793 holds.
- M = 10136 > 10135: strictly above the live lower bound (margin 1).
- The mirror cell A(49,6,43) is not listed for these lengths (checked: no entry for the mirror weight in the page).

## 2. Papers
- arXiv:2608.13906 (seeded bit-swap tabu search): full text read; its tables contain no entry for length 49, d = 6, w = 6, nor the mirror.
- arXiv:2607.19550 (A(23,6,10) >= 2979 and A(24,6,10)): full text searched; no entry for this cell.
- Further papers from the arXiv listing (export.arxiv.org, 30 newest results for "constant weight codes", newest 2026-12-07): full text searched for this cell in 2611.24958, 2610.24025, 2612.10234 and 2603.00174 (automated discovery of constant weight codes); no value for this cell or mirror. The remaining listed papers are about other topics (upper bounds, designs, other code families) and were judged by title only; could not read each in full.
- Web search for the cell: no public value found beyond Brouwer's table.
- Could not check: papers not indexed by that arXiv query, and non-arXiv sources.

## 3. V3R1T4S
- `gh pr list --search "A(49,6,6)"`: only PR #1406 (claimant's own, open, value 10135, smaller than M).
- General list (constant-weight-codes, 114 PRs returned, authors TheBenMeadows 45, DenysPiven 28, calgulbenkian 28, masoud-al 4, rstevens70 4, others 1-2): no PR by anyone else with the cell or its mirror (A(49,6,43)); searches for the mirror parameters return only the claimant's own PR.
- TROPHY_CASE.md (read in full, 31306 bytes) and known-knowns/bigger-codes/INDEX.csv (30 rows): no entry for this cell.

## 4. Other sources
- `gh search code` for the cell's file stem: the table's own cell (10135, Piv), table-copy snapshots (TheBenMeadows mirror, Develata/AI-Barking, omega-principia) with the older 10134 (label Di), and older baselines with 10094. All below M.
- DenysPiven/constant-weight-codes (claimant's own site data, not independent): docs/data/records.json lists 10135 and 10136 for this cell (the 10136 is this same work).
- TheBenMeadows/brouwer-cwc-mirror is a table mirror of the older table (value before the claimant's update), not an independent value.

## 5. Derived codes
- Trivial A(n-1): A(48,6,6) >= 9729 (list, label g) gives 9729.
- Shortening A(50,6,6) >= 11158 (label Ha): ceil(11158*44/50) = 9820.
- Two-step shortening of A(51,6,6) >= 11865: 9214.
- A(50,6,7) with a coordinate fixed to 1: A(n,6,7) is not listed on this page (only w = 4, 5, 6 for d = 6) and the running text gives A(n,6,7) only for n = 63, 64; could not derive.
Largest derived value: 9820, which is below M = 10136. The running text also repeats older values for this cell (line 1428: A(49,6,6) >= 9947), also below M.

## Conclusion
No independent public value >= 10136 exists for A(49,6,6) or its mirror in the sources checked. The live lower bound is 10135 (claimant's own earlier code), so M = 10136 is new; the only same-work copy found is the claimant's own site, as the README states.

pass: true
