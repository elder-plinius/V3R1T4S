# NOVELTY verdict: constant-weight-codes, cell A(31,8,8)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: Fri Dec 11 09:14:15 UTC 2026

## 1. Live table re-fetch (time, headers, sha256, extracted cell)
Fetched once with plain curl at 2026-12-11 09:10:29 UTC (date -u output: Fri Dec 11 09:10:29 UTC 2026).
- HTTP status 200 (HTTP/2); Date header Fri, 11 Dec 2026 09:10:29 GMT
- Last-Modified: Fri, 11 Dec 2026 00:39:47 GMT; ETag "20575-66250edd796ac"; content-length 132469 (file size 132469 bytes)
- sha256: a75d6da83edb3414cc4324ebcb54abb49e5365339a0d6f48234ca7c5e08c948d
- Compared with RECORD.md: Last-Modified, ETag, content-length and sha256 are identical; the live page has not changed since the package's fetch (2026-12-11T08:50:00Z).
- Extracted cell (page line 2016, list "Lower bounds for A(n,8,8) and kissing numbers"), my own extraction by grep of the fetched page: `<td><a href="cwc/d8/a31.8.8.1366H">1366</a><sup>Car</sup></td>`
- Live lower bound 1366 (label Car); the list prints no upper bound; Johnson bound 2638 (I recomputed floor-recursion from A(27,8,4)=6: 33, 159, 681, 2638, matching RECORD.md). M = 1374 is strictly above the live lower bound (1374 > 1366) and not above the Johnson upper bound.
- The mirror cell A(31,8,23) is not listed on the page; checked, so nothing to compare.
- The text of the page (outside the lists) contains no occurrence of 1374; no list or sentence on the page gives a value for this cell above 1366.

## 2. Papers
Downloaded and text-searched (pypdf) for the cell and its mirror: arXiv:2608.13906 (Echols), arXiv:2607.19550 (Lysenstoen), plus the other recent items from the arXiv API listing (export.arxiv.org, sorted by submission date, 30 results, newest 2026-12-07): 2610.24025, 2611.24958, 2611.03682, 2611.00173, 2612.10234, 2603.00174. No newer arXiv constant-weight-code paper than 2612.10234 (2026-12-07) appeared in the listing. Web search (two queries, with the four-value query and a general one) returned no page giving a value for this cell. Could not check: papers not matching the phrase "constant weight codes" in the arXiv listing, and non-arXiv sources not indexed by the search tool.
- 2608.13906 Table: row "31 8 8": 1330 -> 1352 (+22); both below live 1366. Same table gives A(30,8,8) 1145 -> 1162 and A(32,8,8) 1659 -> 1667.
- 2611.03682 (kissing numbers 32-39) quotes A(32,8,8) >= 1713 and n >= 32 values only, not n = 31.
- Remaining papers: no mention of A(31,8,8) or A(31,8,23).

## 3. V3R1T4S
Run 2026-12-11 09:11 UTC with gh. `gh pr list --repo elder-plinius/V3R1T4S --state all --search "A(31,8,8)" --limit 50`: 0 results. Also searched "31,8,8" and the mirror spelling: 0 results for "31,8,8" and "31,8,23".
General list (`--search constant-weight-codes --limit 300 --json number,title,state,author`): 119 PRs returned (fewer than the limit, so complete for that search; highest number 1425). Authors: TheBenMeadows 46, DenysPiven 32, calgulbenkian 28, masoud-al 4, rstevens70 4, DrZuzzjen 2, CannibalKush 1, rfreel 1. No PR in the list has a title naming A(31,8,8) or A(31,8,23); no PR by anyone else claims a value >= 1374 for this cell or its mirror.
TROPHY_CASE.md read (31306 bytes): it mentions constant-weight codes only in aggregate rows (30 codes, none for this cell). known-knowns/bigger-codes/INDEX.csv read (30 data rows): no row for this cell or its mirror.


## 4. Other sources
- gh search code "a31.8.8": hits are mirrors/copies of the Brouwer page and the claimant's own docs/data/table.json; no code file above the table value.
- TheBenMeadows/brouwer-cwc-mirror INDEX.tsv: archive codes for this cell are a31.8.8.1330H, 1352H, 1353H, 1366H (table value 1366); nothing larger.
- DenysPiven/constant-weight-codes docs/data/records.json (claimant's own site, not independent): holds A(31,8,8) = 1374, dated 2026-12-11, the same work as this package.
- Page text: "A further code shows A(32,8,8) >= 1671" (older than the list value 1713); no sentence names A(31,8,8).

## 5. Derived codes
- n-1: A(30,8,8) = 1178 (list, label Car).
- Shortening A(32,8,8) = 1713 (list, label Lin): ceil(1713*24/32) = 1285. (The text value 1671 would give 1253.)
- A(32,8,9) with a coordinate fixed to 1: not on the page (main d=8 table ends at n=28; no w=9 list at n=32). Could not derive.
- Largest derived value: 1285, below 1366 and below M = 1374.

## Conclusion
M = 1374 is strictly above the live lower bound 1366 and far below the Johnson bound 2638. No independent public value >= 1374 found for the cell or its mirror; the only other copy is the claimant's own site. Trivial derivations reach at most 1285. The lineage question (a seed from a neighbouring cell instead of the table's code) concerns provenance, not novelty; I did not review it here. The claim is new on the evidence I could reach.

pass: true
