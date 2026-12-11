# NOVELTY verdict: constant-weight-codes, cell A(40,4,5)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: Fri Dec 11 09:30:52 UTC 2026

## 1. Live table re-fetch (time, headers, sha256, extracted cell)
Plain curl, one fetch, 2026-12-11 09:28:25 UTC (date -u before and after). Status 200. Last-Modified: Fri, 11 Dec 2026 00:39:47 GMT. ETag "20575-66250edd796ac". Content-Length 132469 (file size on disk 132469). sha256 a75d6da83edb3414cc4324ebcb54abb49e5365339a0d6f48234ca7c5e08c948d.
Compared with RECORD.md of this package: Last-Modified, ETag, Content-Length and sha256 are identical; the page has not changed since the package's fetch.
Extracted cell: section h3 "Bounds on A(n,4,5)" (list for longer codes, lower bounds only), under n = 40, line 863 of the page: `<td><a href="cwc/d4/a40.4.5.17504H">17504</a><sup>Piv</sup></td>`. Live lower bound 17504, label Piv (Denys Piven, email 2026-12-10), the claimant. No upper bound is printed; Johnson bound 17784 (as derived in RECORD.md, recursion from A(m,4,2) = floor(m/2)). Check: 17504 < M = 17513 <= 17784: holds.
The mirror cell A(40,4,35) is not listed in the page (checked: no such list for these lengths).

## 2. Papers
Checked via the arXiv API: abstracts of arXiv:2608.13906 (seeded bit-swap tabu search, 124 new constructions) and arXiv:2607.19550 (A(23,6,10), A(24,6,10)); neither abstract names this cell. The recent-papers query (export.arxiv.org, constant weight codes, newest 30, newest dated 2026-12-07) lists, among others, arXiv:2611.24958 (thirteen codes; abstract names A(29,6,5) >= 333, A(55,4,5) >= 66144, A(62,4,5) >= 107360), arXiv:2610.24025 (d = 6 cells) and arXiv:2612.10234 (asymptotic); none names length 40 with d = 4, w = 5. Targeted arXiv queries for "A(40,4,5)" returned no entries. Web search for the cell returned only the Brouwer table. Could not check: the full text and tables of arXiv:2608.13906 (the PDF could not be text-extracted here), and full texts of the other papers; the live table already credits that line of work in its labels.

## 3. V3R1T4S
`gh pr list --state all --search "A(40,4,5)"` and the mirror search, and the general list for constant-weight-codes (123 PRs, authors TheBenMeadows, DenysPiven, calgulbenkian, masoud-al, rstevens70 and others): #1405 (A(40,4,5) >= 17504, open) is by the claimant; it is the code behind the table value 17504 and the earlier package of this cell, to be closed as superseded. The V3R1T4S PR search for the mirror A(40,4,35) returns only #1405. No PR by anyone else names n = 40 with d = 4 (checked every title in the general list for length 40). TROPHY_CASE.md and known-knowns/bigger-codes/INDEX.csv (30 rows): no row for this cell or its mirror.

## 4. Other sources
`gh search code "a40.4.5"`: hits are the table mirror (TheBenMeadows/brouwer-cwc-mirror, same values as the live table), older table copies, and the claimant's own site. The claimant's own site holds records 17500, 17504 and 17513 for this cell (same work, not independent). The mirror repository lists 17504 as the cell value. No independent code or value above the live lower bound was found.

## 5. Derived codes
A(n-1): A(39,4,5) = 15618. Shortening A(41,4,5) = 19258 (list, label p): ceil(19258*36/41) = 16910. The w+1 derivation needs A(41,4,6), which is neither in the lists nor in the running text (the text gives A(35,4,6), A(36,4,6), A(47,4,6), A(48,4,6), A(64,4,6) only), so it could not be computed. Largest derivation: 16910, below M = 17513 and below the live 17504.

## Conclusion
Strongest other public value for the cell: 17504 (own table entry, label Piv). M = 17513 is strictly above it, above every derivation I computed, and within the Johnson bound 17784. No independent value >= M for the cell (the mirror is not listed) was found. Not checkable: full text of arXiv:2608.13906.

pass: true
