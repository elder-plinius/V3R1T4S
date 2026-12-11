# NOVELTY verdict: constant-weight-codes, cell A(37,4,5)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: Fri Dec 11 09:14:15 UTC 2026

## 1. Live table re-fetch (time, headers, sha256, extracted cell)
Fetched once with plain curl at 2026-12-11 09:10:29 UTC (date -u output: Fri Dec 11 09:10:29 UTC 2026).
- HTTP status 200 (HTTP/2); Date header Fri, 11 Dec 2026 09:10:29 GMT
- Last-Modified: Fri, 11 Dec 2026 00:39:47 GMT; ETag "20575-66250edd796ac"; content-length 132469 (file size 132469 bytes)
- sha256: a75d6da83edb3414cc4324ebcb54abb49e5365339a0d6f48234ca7c5e08c948d
- Compared with RECORD.md: Last-Modified, ETag, content-length and sha256 are identical; the live page has not changed since the package's fetch (2026-12-11T08:50:00Z).
- Extracted cell (page line 860, list "Bounds on A(n,4,5)"), my own extraction by grep of the fetched page: `<td><a href="cwc/d4/a37.4.5.12516H">12516<sup>Di</sup></td>`
- Live lower bound 12516 (label Di); the list prints no upper bound; Johnson bound 13186 (I recomputed: A(34,4,2)=17, 198, 1782, 13186, matching RECORD.md). M = 12518 is strictly above the live lower bound (12518 > 12516) and not above the Johnson upper bound.
- The mirror cell A(37,4,32) is not listed on the page; checked, so nothing to compare.
- The text of the page (outside the lists) contains no occurrence of 12518; no list or sentence on the page gives a value for this cell above 12516.

## 2. Papers
Downloaded and text-searched (pypdf) for the cell and its mirror: arXiv:2608.13906 (Echols), arXiv:2607.19550 (Lysenstoen), plus the other recent items from the arXiv API listing (export.arxiv.org, sorted by submission date, 30 results, newest 2026-12-07): 2610.24025, 2611.24958, 2611.03682, 2611.00173, 2612.10234, 2603.00174. No newer arXiv constant-weight-code paper than 2612.10234 (2026-12-07) appeared in the listing. Web search (two queries, with the four-value query and a general one) returned no page giving a value for this cell. Could not check: papers not matching the phrase "constant weight codes" in the arXiv listing, and non-arXiv sources not indexed by the search tool.
- 2611.24958 (Iskandar, thirteen codes): rows for the neighbouring lengths A(36,4,5) 11032 -> 11207 and A(38,4,5) 13566 -> 13737; no row for n = 37. Both values are below the live list values (11247, 13737).
- 2608.13906 and the other papers: no mention of A(37,4,5) or A(37,4,32).

## 3. V3R1T4S
Run 2026-12-11 09:11 UTC with gh. `gh pr list --repo elder-plinius/V3R1T4S --state all --search "A(37,4,5)" --limit 50`: 0 results. Also searched "37,4,5" and the mirror spelling: 0 results for "37,4,5" and "37,4,32".
General list (`--search constant-weight-codes --limit 300 --json number,title,state,author`): 119 PRs returned (fewer than the limit, so complete for that search; highest number 1425). Authors: TheBenMeadows 46, DenysPiven 32, calgulbenkian 28, masoud-al 4, rstevens70 4, DrZuzzjen 2, CannibalKush 1, rfreel 1. No PR in the list has a title naming A(37,4,5) or A(37,4,32); no PR by anyone else claims a value >= 12518 for this cell or its mirror.
TROPHY_CASE.md read (31306 bytes): it mentions constant-weight codes only in aggregate rows (30 codes, none for this cell). known-knowns/bigger-codes/INDEX.csv read (30 data rows): no row for this cell or its mirror.


## 4. Other sources
- gh search code "a37.4.5": hits are mirrors/copies of the Brouwer page, the claimant's own docs/data/table.json and two unrelated Lean files; no code file above the table value.
- TheBenMeadows/brouwer-cwc-mirror INDEX.tsv: only a37.4.5.12516H for this cell (table value 12516).
- DenysPiven/constant-weight-codes docs/data/records.json (claimant's own site, not independent): holds A(37,4,5) = 12518, dated 2026-12-11, the same work as this package.

## 5. Derived codes
- n-1: A(36,4,5) = 11247 (list, label Pan).
- Shortening A(38,4,5) = 13737 (list, label Ad): ceil(13737*33/38) = 11930.
- A(38,4,6) with a coordinate fixed to 1: not on the page (text gives only A(35,4,6) = 52360, A(36,4,6) = 62832, A(47,4,6), A(48,4,6); main d=4 table ends at n=32). Could not derive.
- Largest derived value: 11930, below 12516 and below M = 12518.

## Conclusion
M = 12518 is strictly above the live lower bound 12516 (margin 2) and far below the Johnson bound 13186. No independent public value >= 12518 found for the cell or its mirror; the only other copy is the claimant's own site. Trivial derivations reach at most 11930. The claim is new on the evidence I could reach.

pass: true
