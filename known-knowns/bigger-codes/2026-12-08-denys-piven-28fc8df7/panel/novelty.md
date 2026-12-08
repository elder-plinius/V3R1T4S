# NOVELTY verdict: constant-weight-codes, cell A(25,4,6)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim packages and public pages; no access to other reviewers' files)
verdict_utc: Tue Dec  8 07:07:07 UTC 2026

## 1. Live table re-fetch (time, headers, sha256, extracted cell)
- Re-fetched once with plain curl on 2026-12-08 at 07:01:53Z (date -u before, 07:01:54Z after): https://aeb.win.tue.nl/codes/Andw.html
- HTTP/2 200; Last-Modified: Mon, 07 Dec 2026 21:39:50 GMT; content-length: 131793; etag "202d1-6621210caa598"
- sha256 828a85820d3c189f3ee2bf498342bbb10e1746cc04a1e4331ba56fb33cac7596
- RECORD.md (fetched 2026-12-08T06:52:24Z) gives the same Last-Modified, Content-Length and sha256: same page, byte for byte.
- Cell A(25,4,6) (section d=4, row n=25, column w=6), extracted by my own parser: lower bound 7800 (label Ad); upper bound not printed (d=4 section lower bounds only; claimant states Johnson 8379). This matches RECORD.md.
- M = 7951 > live lower bound (7800), margin +151. No upper bound is printed in the d=4 section; M is below the Johnson-type bound quoted in RECORD.md (not independently re-derived rigorously).
- Mirror cell A(25,4,19): not listed separately in the table (w <= n/2), so there is no separate value.
- Mirror table copy TheBenMeadows/brouwer-cwc-mirror INDEX.tsv shows the same table value for this cell.

## 2. Papers
- arXiv:2608.13906 (abstract page and HTML table of 124+ new constructions) and arXiv:2607.19550 (abstract and HTML) checked: they list nothing for this cell. 
- Newer arXiv papers checked via the export.arxiv.org API (30 most recent results for "constant weight codes", sorted by submission date, latest 2612.10234 of 2026-12-07): 2610.24025 (eight d=6 cells in n=27..29, none is this cell), 2611.24958 (13 codes, d=4 w=5 and (25,4,6) 7800, (29,6,5) etc.), 2603.00174 (Rosin, d >= 6, 24 cells), 2611.00173 (upper bound A(19,6,8)), 2609.35051 (kissing numbers). 2611.24958 lists A(25,4,6) 7800, equal to the table value, below M.
- Web search (two queries on the cell families) found nothing beyond these papers. Not checked: full PDF text of every arXiv paper (I parsed HTML tables only), and any paper after 2026-12-07.

## 3. V3R1T4S
- gh pr list --state all --search "constant-weight-codes" --limit 200 returned 82 PRs; per-cell searches for A(25,4,6) and the mirror A(25,4,19) done.
- Matching PRs: #1348 MERGED (TheBenMeadows) A(25,4,6) >= 7891 (table then 7800).
- Highest public value in a PR for this cell: 7891 (merged in V3R1T4S, package 2026-12-04-benjamin-meadows-644da944). M=7951 is strictly larger. No PR claims a value >= M for the cell or its mirror.
- TROPHY_CASE.md read (100 lines): it does not list this cell.
- Merged package INDEX.csv in known-knowns/bigger-codes read: nothing at or above M for this cell.

## 4. Other sources
- gh search code for the file-name stem a25.4.6: only table copies and the claimant's own site (DenysPiven/constant-weight-codes, not independent) and V3R1T4S itself; no independent code at or above M. Note: GitHub code search was rate limited once during my run; I re-ran the affected queries afterwards.
- arXiv:2611.24958 (Thirteen Improved Binary Constant-Weight Codes) lists A(25,4,6): 7787 -> 7800, which is the live table value. Claimant site records.json lists 7891 as previous, 7951 as new. M=7951 exceeds the merged 7891.
- Not checked: private mailing lists, Brouwer's e-mail archive, other unindexed repositories.

## 5. Derived codes
A(24,4,6)=7084; A(24,4,5)=1926; shortening A(26,4,6)=10010 gives about 7700; fixing a coordinate in A(26,4,7) (27050) gives about 7282. Largest 7700. All derived values are below M (and below the live table value).

## Conclusion
M = 7951 is strictly above the live table lower bound, above every public PR value, paper value and derived value I found for A(25,4,6) and its mirror. The live page is identical to the claimant's RECORD.md fetch.

pass: true
