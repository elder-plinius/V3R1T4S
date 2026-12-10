# NOVELTY verdict: constant-weight-codes, cell A(45,8,8)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: Thu Dec 10 21:46:50 UTC 2026

## 1. Live table re-fetch (time, headers, sha256, extracted cell)
- Fetched once with plain curl at Thu Dec 10 21:42:25 UTC 2026 (Date header; `date -u` before the fetch: Thu Dec 10 21:42:25 UTC 2026).
- HTTP/2 200; Last-Modified: Thu, 10 Dec 2026 20:15:31 GMT; ETag "204f0-6624d3cc1f161"; content-length 132336 (wc -c: 132336).
- sha256: 8897f688fed959b653bf565e7fa7c394aef6e9705cc77224d1993ceee261c5ed
- Compared with RECORD.md: status, Last-Modified, ETag, content-length and sha256 are identical to the values recorded there, so the page is byte-identical to the one the package describes.
- Cell, section "Lower bounds for A(n,8,8) and kissing numbers" (list, rows of n alternating with rows of values), n = 45, page line 2033: `<td><a href="cwc/d8/a45.8.8.8258H">8258</a><sup>Hu</sup></td>`: lower bound 8258 (label Hu, hosted code a45.8.8.8258H). No upper bound printed; Johnson bound in RECORD.md is 21285.
- Neighbours: n=44 7752 (Hu), n=46 10002 (Hu, hosted a46.8.8.10002H), n=47 10750, n=48 12662.
- M = 8271 > 8258 (+13) and M <= 21285. The mirror cell A(45,8,37) is not listed in the page; checked, absent.
- Live lower bound 8258 < M = 8271: yes.

## 2. Papers
- arXiv:2608.13906 (seeded bit-swap tabu search) and arXiv:2607.19550 (A(23,6,10), A(24,6,10)): PDFs read as text; no occurrence of the cell, of its mirror, or of the value M (text search on "A(45,8,8)" patterns and on "8271").
- Newer constant-weight/related arXiv papers from the arXiv API listing (export.arxiv.org, 30 most recent by submission date, newest 2612.10234 of 2026-12-07): read as text 2612.10234, 2611.24958, 2610.24025, 2611.03682, 2610.10973, 2611.18156; none contains the cell or M. Not read: the remaining listed titles that are not about binary constant weight lower bounds (2611.26226, 2611.18228, quaternary/Subfield/insertion-deletion, etc.) and older papers.
- Web search for the cell and for M: no source found. Could not check: paywalled journal papers and email-only submissions to the table maintainer that are not yet on the page.

## 3. V3R1T4S
- `gh pr list --repo elder-plinius/V3R1T4S --state all --search "A(n,d,w)" --limit 50`: no result about constant weight codes for this cell; searches for "45,8,8" and the mirror "A(45,8,37)" returned no pull request.
- General list `--search constant-weight-codes --limit 300`: 111 pull requests; none has this cell or its mirror in its title (titles scanned programmatically for the cell and for neighbouring A(n-1..n+1,d,w) strings). No PR by another author claims a value >= M for this cell.
- TROPHY_CASE.md (31306 bytes) and known-knowns/bigger-codes/INDEX.csv (7579 bytes): read; neither contains this cell or its mirror. The code folder known-knowns/bigger-codes/codes has no file for this cell.
- Could not check: pull request bodies and comments (only titles were searched).

## 4. Other sources
- `gh search code` for the table file name pattern of this cell and for M (several query forms): no repository holds a code of this cell with a value >= M. Searches for a45.8.8 returned only the hosted 8258 file and older copies (7391, 8137, 8140, 8192) in mirrors and archives of the table.
- DenysPiven/constant-weight-codes (claimant's own site): its file tree has no code file for this cell. TheBenMeadows/brouwer-cwc-mirror is a table mirror (last commit 2026-12-10T12:57:33Z); not independent of the table and shows nothing above the live table.
- Limits: GitHub code search is rate limited and not exhaustive; denyspiven.github.io not separately fetched.

## 5. Derived codes
Computed from the live page (table lists and running text; ceil of A*C(n,w)/C(n',w')):
- A(n-1): A(44,8,8) = 7752 gives 7752.
- Shortening A(46,8,8) = 10002 on one coordinate: ceil(10002*38/46) = 8263 (this is the averaging value; the package's shortening on the coordinate with fewest ones is claimed to beat it: 8271 > 8263; stated in its README, not a failure). Shortening A(47,8,8) = 10750 twice: 7369; A(48,8,8) = 12662 three times: 7233.
- A(46,8,9) (coordinate fixed to 1) is not listed in the page. Text statements for n=63, 64 (Goethals codes, A(64,8,8) >= 67538, A(64,8,9) >= 420236) and A(56,8,8) > 16807 give far smaller values at n=45 (A(56,8,8): 2551; best text-derived 3290).
- Largest derived value: 8263 < 8271. It is above the live lower bound 8258 only by the averaging of a neighbour already in the table; no independent public value reaches M.

## Conclusion
M = 8271 is strictly above the live public lower bound 8258 for A(45,8,8), within the upper bound, the live page is identical to RECORD.md, no independent public value >= M was found for the cell or its mirror (mirror not listed), and no trivial derivation from neighbouring values reaches M. Limits: pull request bodies, e-mails to the maintainer and non-indexed sources could not be checked.

pass: true
