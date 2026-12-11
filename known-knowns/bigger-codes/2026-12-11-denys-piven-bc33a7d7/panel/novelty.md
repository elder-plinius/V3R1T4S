# NOVELTY verdict: constant-weight-codes, cell A(41,4,5)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: Fri Dec 11 09:30:52 UTC 2026

## 1. Live table re-fetch (time, headers, sha256, extracted cell)
Plain curl, one fetch, 2026-12-11 09:28:25 UTC (date -u before and after). Status 200. Last-Modified: Fri, 11 Dec 2026 00:39:47 GMT. ETag "20575-66250edd796ac". Content-Length 132469 (file size on disk 132469). sha256 a75d6da83edb3414cc4324ebcb54abb49e5365339a0d6f48234ca7c5e08c948d.
Compared with RECORD.md of this package: Last-Modified, ETag, Content-Length and sha256 are identical; the page has not changed since the package's fetch.
Extracted cell: section h3 "Bounds on A(n,4,5)" (list for longer codes, lower bounds only), under n = 41, line 871 of the page: `<td>19258<sup>p</sup></td>`. Live lower bound 19258, label p (using partitions); no hosted code. No upper bound is printed; Johnson bound 20254 (as derived in RECORD.md, recursion from A(m,4,2) = floor(m/2)). Check: 19258 < M = 19570 <= 20254: holds.
The mirror cell A(41,4,36) is not listed in the page (checked: no such list for these lengths).

## 2. Papers
Checked via the arXiv API: abstracts of arXiv:2608.13906 (seeded bit-swap tabu search, 124 new constructions) and arXiv:2607.19550 (A(23,6,10), A(24,6,10)); neither abstract names this cell. The recent-papers query (export.arxiv.org, constant weight codes, newest 30, newest dated 2026-12-07) lists, among others, arXiv:2611.24958 (thirteen codes; abstract names A(29,6,5) >= 333, A(55,4,5) >= 66144, A(62,4,5) >= 107360), arXiv:2610.24025 (d = 6 cells) and arXiv:2612.10234 (asymptotic); none names length 41 with d = 4, w = 5. Targeted arXiv queries for "A(41,4,5)" returned no entries. Web search for the cell returned only the Brouwer table. Could not check: the full text and tables of arXiv:2608.13906 (the PDF could not be text-extracted here), and full texts of the other papers; the live table already credits that line of work in its labels.

## 3. V3R1T4S
`gh pr list --state all --search "A(41,4,5)"` and the mirror search, and the general list for constant-weight-codes (123 PRs, authors TheBenMeadows, DenysPiven, calgulbenkian, masoud-al, rstevens70 and others): #1417 (A(41,4,5) >= 19568, open) is by the claimant (earlier package of this cell, to be closed as superseded). The PR search for the mirror A(41,4,36) returns only #1417. No other author has a PR for this cell. No PR by anyone else names n = 41 with d = 4 (checked every title in the general list for length 41). TROPHY_CASE.md and known-knowns/bigger-codes/INDEX.csv (30 rows): no row for this cell or its mirror.

## 4. Other sources
`gh search code "a41.4.5"`: hits are the table mirror (TheBenMeadows/brouwer-cwc-mirror, same values as the live table), older table copies, and the claimant's own site. The claimant's own site holds records 19568 and 19570 for this cell (same work, not independent). The mirror repository does not list a larger value than the live table. No independent code or value above the live lower bound was found.

## 5. Derived codes
A(n-1): A(40,4,5) = 17504 (Piv). Shortening A(42,4,5) = 21320 (list, label g): ceil(21320*37/42) = 18782. The w+1 derivation needs A(42,4,6), which is not in the lists or the running text, so it could not be computed. Largest derivation: 18782, below the live 19258 and below M = 19570.

## Conclusion
Strongest other public value for the cell: 19258 (table, label p). M = 19570 is strictly above it, above every derivation I computed, and within the Johnson bound 20254. No independent value >= M for the cell (the mirror is not listed) was found. Not checkable: full text of arXiv:2608.13906.

pass: true
