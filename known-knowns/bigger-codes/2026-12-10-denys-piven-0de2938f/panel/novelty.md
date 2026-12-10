# NOVELTY verdict: constant-weight-codes, cell A(31,8,6)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: Thu Dec 10 21:46:50 UTC 2026

## 1. Live table re-fetch (time, headers, sha256, extracted cell)
- Fetched once with plain curl at Thu Dec 10 21:42:25 UTC 2026 (Date header; `date -u` before the fetch: Thu Dec 10 21:42:25 UTC 2026).
- HTTP/2 200; Last-Modified: Thu, 10 Dec 2026 20:15:31 GMT; ETag "204f0-6624d3cc1f161"; content-length 132336 (wc -c: 132336).
- sha256: 8897f688fed959b653bf565e7fa7c394aef6e9705cc77224d1993ceee261c5ed
- Compared with RECORD.md: status, Last-Modified, ETag, content-length and sha256 are identical to the values recorded there, so the page is byte-identical to the one the package describes.
- Cell, section "Values of A(n,8,6)" (rows of n alternating with rows of lower-upper values), n = 31, page line 1820: `<td><a href="cwc/d8/a31.8.6.161">161</a><sup>Šim</sup>-217</td>`: lower bound 161 (label Šim, hosted code a31.8.6.161), upper bound 217.
- Neighbours: n=30 157 (Lia), n=32 192 (SHP), n=33 196, n=34 238.
- M = 165 > 161 (+4) and M <= 217. The mirror cell A(31,8,25) is not listed in the page; checked, absent.
- Live lower bound 161 < M = 165: yes.

## 2. Papers
- arXiv:2608.13906 (seeded bit-swap tabu search) and arXiv:2607.19550 (A(23,6,10), A(24,6,10)): PDFs read as text; no occurrence of the cell, of its mirror, or of the value M (text search on "A(31,8,6)" patterns and on "165").
- Newer constant-weight/related arXiv papers from the arXiv API listing (export.arxiv.org, 30 most recent by submission date, newest 2612.10234 of 2026-12-07): read as text 2612.10234, 2611.24958, 2610.24025, 2611.03682, 2610.10973, 2611.18156; none contains the cell or M. Not read: the remaining listed titles that are not about binary constant weight lower bounds (2611.26226, 2611.18228, quaternary/Subfield/insertion-deletion, etc.) and older papers.
- Web search for the cell and for M: no source found. Could not check: paywalled journal papers and email-only submissions to the table maintainer that are not yet on the page.

## 3. V3R1T4S
- `gh pr list --repo elder-plinius/V3R1T4S --state all --search "A(n,d,w)" --limit 50`: no result about constant weight codes for this cell; searches for "31,8,6" and the mirror "A(31,8,25)" returned no pull request.
- General list `--search constant-weight-codes --limit 300`: 111 pull requests; none has this cell or its mirror in its title (titles scanned programmatically for the cell and for neighbouring A(n-1..n+1,d,w) strings). No PR by another author claims a value >= M for this cell.
- TROPHY_CASE.md (31306 bytes) and known-knowns/bigger-codes/INDEX.csv (7579 bytes): read; neither contains this cell or its mirror. The code folder known-knowns/bigger-codes/codes has no file for this cell.
- Could not check: pull request bodies and comments (only titles were searched).

## 4. Other sources
- `gh search code` for the table file name pattern of this cell and for M (several query forms): no repository holds a code of this cell with a value >= M. Searches for a31.8.6 returned only the hosted file 161 and older copies (159, 157) in mirrors and archives of the table; nothing above 161.
- DenysPiven/constant-weight-codes (claimant's own site): its file tree has no code file for this cell. TheBenMeadows/brouwer-cwc-mirror is a table mirror (last commit 2026-12-10T12:57:33Z); not independent of the table and shows nothing above the live table.
- Limits: GitHub code search is rate limited and not exhaustive; denyspiven.github.io not separately fetched.

## 5. Derived codes
Computed from the live page (table lists and running text; ceil of A*C(n,w)/C(n',w')):
- A(n-1): A(30,8,6) = 157 gives 157.
- Shortening A(32,8,6) = 192: ceil(192*26/32) = 156. From A(33,8,6) = 196: 131; from A(34,8,6) = 238: 131.
- Coordinate fixed to 1 in A(32,8,7) = 515: ceil(515*7/32) = 113 (A(33,8,7) = 562 gives 98 at n=31).
- Systematic pass over all table cells (w=5,6,7 lists and the n-w mirror) and text statements with d=8, including A(42,8,6) = 574, A(46,8,6) >= 603, Goethals-code values: maximum 157 (the n-1 monotone value); the best averaging value is 156.
- Largest derived value: 157 < 165, also < live lower bound 161.

## Conclusion
M = 165 is strictly above the live public lower bound 161 for A(31,8,6), within the upper bound, the live page is identical to RECORD.md, no independent public value >= M was found for the cell or its mirror (mirror not listed), and no trivial derivation from neighbouring values reaches M. Limits: pull request bodies, e-mails to the maintainer and non-indexed sources could not be checked.

pass: true
