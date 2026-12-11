# NOVELTY verdict: constant-weight-codes, cell A(49,6,6)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: Fri Dec 11 09:14:15 UTC 2026

## 1. Live table re-fetch (time, headers, sha256, extracted cell)
Fetched once with plain curl at 2026-12-11 09:10:29 UTC (date -u output: Fri Dec 11 09:10:29 UTC 2026).
- HTTP status 200 (HTTP/2); Date header Fri, 11 Dec 2026 09:10:29 GMT
- Last-Modified: Fri, 11 Dec 2026 00:39:47 GMT; ETag "20575-66250edd796ac"; content-length 132469 (file size 132469 bytes)
- sha256: a75d6da83edb3414cc4324ebcb54abb49e5365339a0d6f48234ca7c5e08c948d
- Compared with RECORD.md: Last-Modified, ETag, content-length and sha256 are identical; the live page has not changed since the package's fetch (2026-12-11T08:50:00Z).
- Extracted cell (page line 1396, list "Values of A(n,6,6)"), my own extraction by grep of the fetched page: `<td><a href="cwc/d6/a49.6.6.10135H">10135</a><sup>Piv</sup>-13793</td>`
- Live lower bound 10135 (label Piv); upper bound 13793 as printed in the cell. M = 10137 is strictly above the live lower bound (10137 > 10135) and not above the printed upper bound.
- The mirror cell A(49,6,43) is not listed on the page; checked, so nothing to compare.
- The text of the page (outside the lists) contains no occurrence of 10137; no list or sentence on the page gives a value for this cell above 10135.

## 2. Papers
Downloaded and text-searched (pypdf) for the cell and its mirror: arXiv:2608.13906 (Echols), arXiv:2607.19550 (Lysenstoen), plus the other recent items from the arXiv API listing (export.arxiv.org, sorted by submission date, 30 results, newest 2026-12-07): 2610.24025, 2611.24958, 2611.03682, 2611.00173, 2612.10234, 2603.00174. No newer arXiv constant-weight-code paper than 2612.10234 (2026-12-07) appeared in the listing. Web search (two queries, with the four-value query and a general one) returned no page giving a value for this cell. Could not check: papers not matching the phrase "constant weight codes" in the arXiv listing, and non-arXiv sources not indexed by the search tool.
- No paper mentions A(49,6,6) or A(49,6,43) (text search over all downloaded papers, spaces removed).

## 3. V3R1T4S
Run 2026-12-11 09:11 UTC with gh. `gh pr list --repo elder-plinius/V3R1T4S --state all --search "A(49,6,6)" --limit 50`: 2 results: #1421 (open, A(49,6,6) >= 10136, table 10135) and #1406 (open, A(49,6,6) >= 10135, table 10134), both by the claimant. Also searched "49,6,6" and the mirror spelling: the same two PRs again for "49,6,6"; none for "49,6,43".
General list (`--search constant-weight-codes --limit 300 --json number,title,state,author`): 119 PRs returned (fewer than the limit, so complete for that search; highest number 1425). Authors: TheBenMeadows 46, DenysPiven 32, calgulbenkian 28, masoud-al 4, rstevens70 4, DrZuzzjen 2, CannibalKush 1, rfreel 1. Apart from those two, no PR in the list names A(49,6,6) or its mirror. #1406 and #1421 are the claimant's own earlier, smaller values for this cell (10135 equals the live table value, label Piv; 10136 < 10137), stated in the package as to be closed as superseded. No PR by anyone else claims a value >= 10137.
TROPHY_CASE.md read (31306 bytes): it mentions constant-weight codes only in aggregate rows (30 codes, none for this cell). known-knowns/bigger-codes/INDEX.csv read (30 data rows): no row for this cell or its mirror.


## 4. Other sources
- gh search code "a49.6.6": hits are mirrors/copies of the Brouwer page, the claimant's own docs/data (table.json, records.json) and one targets file; no code file above the table value.
- TheBenMeadows/brouwer-cwc-mirror INDEX.tsv: archive codes for this cell are a49.6.6.10094H, 10134H, 10135H (table value 10135); nothing larger.
- DenysPiven/constant-weight-codes docs/data/records.json (claimant's own site, not independent): holds A(49,6,6) = 10135, 10136 and 10137 (2026-12-10 and 2026-12-11), the same line of work as this package.
- The live lower bound 10135 is the claimant's own earlier code (label Piv); the best independent value on the page is the older group code A(49,6,6) >= 9947 (label g, text list).

## 5. Derived codes
- n-1: A(48,6,6) = 9729 (list, label g).
- Shortening A(50,6,6) = 11158 (list, label Ha): ceil(11158*44/50) = 9820.
- A(50,6,7) with a coordinate fixed to 1: not on the page (main d=6 table ends at n=29; no w=7 list). Could not derive.
- Largest derived value: 9820, below 10135 and below M = 10137.

## Conclusion
M = 10137 is strictly above the live lower bound 10135 (which is the claimant's own earlier work) and below the printed upper bound 13793. No independent public value >= 10137 found for the cell or its mirror; the claimant's own PRs 1406 (10135) and 1421 (10136) are smaller. Trivial derivations reach at most 9820. The claim is new on the evidence I could reach.

pass: true
