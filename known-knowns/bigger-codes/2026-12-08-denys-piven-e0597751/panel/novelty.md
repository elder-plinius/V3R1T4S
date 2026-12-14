# NOVELTY verdict: constant-weight-codes, cell A(28,6,8)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim packages and public pages; no access to other reviewers' files)
verdict_utc: Tue Dec  8 07:07:07 UTC 2026

## 1. Live table re-fetch (time, headers, sha256, extracted cell)
- Re-fetched once with plain curl on 2026-12-08 at 07:01:53Z (date -u before, 07:01:54Z after): https://aeb.win.tue.nl/codes/Andw.html
- HTTP/2 200; Last-Modified: Mon, 07 Dec 2026 21:39:50 GMT; content-length: 131793; etag "202d1-6621210caa598"
- sha256 828a85820d3c189f3ee2bf498342bbb10e1746cc04a1e4331ba56fb33cac7596
- RECORD.md (fetched 2026-12-08T06:52:24Z) gives the same Last-Modified, Content-Length and sha256: same page, byte for byte.
- Cell A(28,6,8) (section d=6, row n=28, column w=8), extracted by my own parser: lower bound 6359 (label Car); upper bound 12285. This matches RECORD.md.
- M = 6360 > live lower bound (6359), margin +1. M <= upper bound 12285.
- Mirror cell A(28,6,20): not listed separately in the table (w <= n/2), so there is no separate value.
- Mirror table copy TheBenMeadows/brouwer-cwc-mirror INDEX.tsv shows the same table value for this cell.

## 2. Papers
- arXiv:2608.13906 (abstract page and HTML table of 124+ new constructions) and arXiv:2607.19550 (abstract and HTML) checked: they list nothing for this cell. 
- Newer arXiv papers checked via the export.arxiv.org API (30 most recent results for "constant weight codes", sorted by submission date, latest 2612.10234 of 2026-12-07): 2610.24025 (eight d=6 cells in n=27..29, none is this cell), 2611.24958 (13 codes, d=4 w=5 and (25,4,6) 7800, (29,6,5) etc.), 2603.00174 (Rosin, d >= 6, 24 cells), 2611.00173 (upper bound A(19,6,8)), 2609.35051 (kissing numbers). None lists this cell or its mirror with a value >= M.
- Web search (two queries on the cell families) found nothing beyond these papers. Not checked: full PDF text of every arXiv paper (I parsed HTML tables only), and any paper after 2026-12-07.

## 3. V3R1T4S
- gh pr list --state all --search "constant-weight-codes" --limit 200 returned 82 PRs; per-cell searches for A(28,6,8) and the mirror A(28,6,20) done.
- Matching PRs: no PR found for this cell or its mirror.
- Highest public value in a PR for this cell: 6359 (live table). M=6360 is strictly larger. No PR claims a value >= M for the cell or its mirror.
- TROPHY_CASE.md read (100 lines): it does not list this cell.
- Merged package INDEX.csv in known-knowns/bigger-codes read: nothing at or above M for this cell.

## 4. Other sources
- gh search code for the file-name stem a28.6.8: only table copies and the claimant's own site (DenysPiven/constant-weight-codes, not independent) and V3R1T4S itself; no independent code at or above M. Note: GitHub code search was rate limited once during my run; I re-ran the affected queries afterwards.
- M=6360 is +1 over the table 6359.
- Not checked: private mailing lists, Brouwer's e-mail archive, other unindexed repositories.

## 5. Derived codes
A(27,6,8)=4831; A(27,6,7)=3510; shortening A(29,6,8)=8151 gives about 5902; fixing a coordinate in A(29,6,9) (14781) gives about 4587. Largest 5902. All derived values are below M (and below the live table value).

## Conclusion
M = 6360 is strictly above the live table lower bound, above every public PR value, paper value and derived value I found for A(28,6,8) and its mirror. The live page is identical to the claimant's RECORD.md fetch.

pass: true
