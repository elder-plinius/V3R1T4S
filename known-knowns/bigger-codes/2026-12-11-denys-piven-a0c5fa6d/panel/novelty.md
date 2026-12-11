# NOVELTY verdict: constant-weight-codes, cell A(30,6,6)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: Fri Dec 11 09:14:15 UTC 2026

## 1. Live table re-fetch (time, headers, sha256, extracted cell)
Fetched once with plain curl at 2026-12-11 09:10:29 UTC (date -u output: Fri Dec 11 09:10:29 UTC 2026).
- HTTP status 200 (HTTP/2); Date header Fri, 11 Dec 2026 09:10:29 GMT
- Last-Modified: Fri, 11 Dec 2026 00:39:47 GMT; ETag "20575-66250edd796ac"; content-length 132469 (file size 132469 bytes)
- sha256: a75d6da83edb3414cc4324ebcb54abb49e5365339a0d6f48234ca7c5e08c948d
- Compared with RECORD.md: Last-Modified, ETag, content-length and sha256 are identical; the live page has not changed since the package's fetch (2026-12-11T08:50:00Z).
- Extracted cell (page line 1363, list "Values of A(n,6,6)"), my own extraction by grep of the fetched page: `<td><a href="cwc/d6/a30.6.6.1319H">1319</a><sup>Car</sup>-1820</td>`
- Live lower bound 1319 (label Car); upper bound 1820 as printed in the cell. M = 1321 is strictly above the live lower bound (1321 > 1319) and not above the printed upper bound.
- The mirror cell A(30,6,24) is not listed on the page (searched for ",24)" patterns: none); checked, so nothing to compare.
- The text of the page (outside the lists) contains no occurrence of 1321; no list or sentence on the page gives a value for this cell above 1319.

## 2. Papers
Downloaded and text-searched (pypdf) for the cell and its mirror: arXiv:2608.13906 (Echols), arXiv:2607.19550 (Lysenstoen), plus the other recent items from the arXiv API listing (export.arxiv.org, sorted by submission date, 30 results, newest 2026-12-07): 2610.24025, 2611.24958, 2611.03682, 2611.00173, 2612.10234, 2603.00174. No newer arXiv constant-weight-code paper than 2612.10234 (2026-12-07) appeared in the listing. Web search (two queries, with the four-value query and a general one) returned no page giving a value for this cell. Could not check: papers not matching the phrase "constant weight codes" in the arXiv listing, and non-arXiv sources not indexed by the search tool.
- 2608.13906 Table: row "30 6 6": 1277 -> 1316 (+39) for this cell; 1316 < live 1319 < 1321. No other paper lists this cell.
- 2607.19550, 2610.24025, 2611.24958, 2611.03682, 2611.00173, 2612.10234, 2603.00174: no mention of A(30,6,6) or A(30,6,24).

## 3. V3R1T4S
Run 2026-12-11 09:11 UTC with gh. `gh pr list --repo elder-plinius/V3R1T4S --state all --search "A(30,6,6)" --limit 50`: 0 results. Also searched "30,6,6" and the mirror spelling: 0 results for "30,6,6" and "30,6,24".
General list (`--search constant-weight-codes --limit 300 --json number,title,state,author`): 119 PRs returned (fewer than the limit, so complete for that search; highest number 1425). Authors: TheBenMeadows 46, DenysPiven 32, calgulbenkian 28, masoud-al 4, rstevens70 4, DrZuzzjen 2, CannibalKush 1, rfreel 1. No PR in the list has a title naming A(30,6,6) or A(30,6,24); no PR by anyone else claims a value >= 1321 for this cell or its mirror.
TROPHY_CASE.md read (31306 bytes): it mentions constant-weight codes only in aggregate rows (30 codes, none for this cell). known-knowns/bigger-codes/INDEX.csv read (30 data rows): no row for this cell or its mirror.


## 4. Other sources
- gh search code "a30.6.6": hits are mirrors/copies of the Brouwer page (TheBenMeadows/brouwer-cwc-mirror, and several repositories holding saved copies of Andw.html) and the claimant's own docs/data/table.json; none is a code file larger than the table.
- TheBenMeadows/brouwer-cwc-mirror INDEX.tsv: archive codes for this cell are a30.6.6.1277H, 1316H, 1319H (table value 1319); nothing larger.
- DenysPiven/constant-weight-codes docs/data/records.json (claimant's own site, not independent): holds A(30,6,6) = 1321, dated 2026-12-11, the same work as this package.

## 5. Derived codes
- n-1: A(29,6,6): list cell 1205 (label Pil); the main d=6 table row n=29 prints 1207-1459 (a small difference inside the page). Best 1207.
- Shortening A(31,6,6) = 1457 (list, label g): ceil(1457*25/31) = 1175.
- A(31,6,7) with a coordinate fixed to 1: the page lists no A(31,6,7) (main d=6 table ends at n=29; no list for w=7 at n=31; none in the running text). Could not derive.
- Largest derived value: 1207, below 1319 and below M = 1321.

## Conclusion
M = 1321 is strictly above the live lower bound 1319 and the upper bound 1820 is not exceeded. No independent public value >= 1321 found for the cell or its mirror; the only other copy of 1321 is the claimant's own site. Trivial derivations reach at most 1207. The claim is new on the evidence I could reach.

pass: true
