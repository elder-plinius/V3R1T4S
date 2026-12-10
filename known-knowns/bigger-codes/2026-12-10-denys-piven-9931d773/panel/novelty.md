# NOVELTY verdict: constant-weight-codes, cell A(41,4,5)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: Thu Dec 10 21:46:50 UTC 2026

## 1. Live table re-fetch (time, headers, sha256, extracted cell)
- Fetched once with plain curl at Thu Dec 10 21:42:25 UTC 2026 (Date header; `date -u` before the fetch: Thu Dec 10 21:42:25 UTC 2026).
- HTTP/2 200; Last-Modified: Thu, 10 Dec 2026 20:15:31 GMT; ETag "204f0-6624d3cc1f161"; content-length 132336 (wc -c: 132336).
- sha256: 8897f688fed959b653bf565e7fa7c394aef6e9705cc77224d1993ceee261c5ed
- Compared with RECORD.md: status, Last-Modified, ETag, content-length and sha256 are identical to the values recorded there, so the page is byte-identical to the one the package describes.
- Cell, section "Bounds on A(n,4,5)" (list "Lower bounds only", rows of n alternating with rows of values), n = 41, page line 867: `<td>19258<sup>p</sup></td>`: lower bound 19258 (label p, no hosted code). No upper bound printed; Johnson bound derived in RECORD.md is 20254.
- Neighbours in the same list: n=40 17504 (Piv, hosted a40.4.5.17504H), n=42 21320 (g), n=43 23478 (g).
- M = 19568 > 19258 (+310) and M <= 20254. The mirror cell A(41,4,36) is not listed in the page; checked, absent.
- Live lower bound 19258 < M = 19568: yes.

## 2. Papers
- arXiv:2608.13906 (seeded bit-swap tabu search) and arXiv:2607.19550 (A(23,6,10), A(24,6,10)): PDFs read as text; no occurrence of the cell, of its mirror, or of the value M (text search on "A(41,4,5)" patterns and on "19568").
- Newer constant-weight/related arXiv papers from the arXiv API listing (export.arxiv.org, 30 most recent by submission date, newest 2612.10234 of 2026-12-07): read as text 2612.10234, 2611.24958, 2610.24025, 2611.03682, 2610.10973, 2611.18156; none contains the cell or M. Not read: the remaining listed titles that are not about binary constant weight lower bounds (2611.26226, 2611.18228, quaternary/Subfield/insertion-deletion, etc.) and older papers.
- Web search for the cell and for M: no source found. Could not check: paywalled journal papers and email-only submissions to the table maintainer that are not yet on the page.

## 3. V3R1T4S
- `gh pr list --repo elder-plinius/V3R1T4S --state all --search "A(n,d,w)" --limit 50`: no result about constant weight codes for this cell; searches for "41,4,5" and the mirror "A(41,4,36)" returned no pull request.
- General list `--search constant-weight-codes --limit 300`: 111 pull requests; none has this cell or its mirror in its title (titles scanned programmatically for the cell and for neighbouring A(n-1..n+1,d,w) strings). No PR by another author claims a value >= M for this cell.
- TROPHY_CASE.md (31306 bytes) and known-knowns/bigger-codes/INDEX.csv (7579 bytes): read; neither contains this cell or its mirror. The code folder known-knowns/bigger-codes/codes has no file for this cell.
- Could not check: pull request bodies and comments (only titles were searched).

## 4. Other sources
- `gh search code` for the table file name pattern of this cell and for M (several query forms): no repository holds a code of this cell with a value >= M. Searches for a41.4.5 and 19568 found only unrelated hits.
- DenysPiven/constant-weight-codes (claimant's own site): its file tree has no code file for this cell. TheBenMeadows/brouwer-cwc-mirror is a table mirror (last commit 2026-12-10T12:57:33Z); not independent of the table and shows nothing above the live table.
- Limits: GitHub code search is rate limited and not exhaustive; denyspiven.github.io not separately fetched.

## 5. Derived codes
Computed from the live page (table lists and running text; every value below from my own computation, ceil of A*C(n,w)/C(n',w') which covers shortening and fixing coordinates to 1):
- A(n-1): A(40,4,5) = 17504 (Piv) gives 17504.
- Shortening A(42,4,5) = 21320: ceil(21320*37/42) = 18782. Shortening A(43,4,5) = 23478 to n=41: 18278. A(44,4,5) = 25585: 17655.
- A(42,4,6) (coordinate fixed to 1) is not listed. Running-text values A(48,4,6) = 285384, A(47,4,6) = 249711, A(47,4,5) = 35673 each give 17428 at n=41. A(64,4,6) >= 1171552 (text) gives 109833 for A(63,4,5) and 11711 for A(41,4,5).
- A systematic pass over all table cells and all "A(n,d,w) >= v" statements in the page text with d=4 gives a maximum of 18782.
- Largest derived value: 18782 < 19568, and also < the live lower bound 19258. Not reached by trivial derivation.

## Conclusion
M = 19568 is strictly above the live public lower bound 19258 for A(41,4,5), within the upper bound, the live page is identical to RECORD.md, no independent public value >= M was found for the cell or its mirror (mirror not listed), and no trivial derivation from neighbouring values reaches M. Limits: pull request bodies, e-mails to the maintainer and non-indexed sources could not be checked.

pass: true
