# NOVELTY verdict: constant-weight-codes, cell A(31,10,14)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-11-28T18:20:42Z

## Claim under review

A(31,10,14) >= 1771, object file object/A-31-10-14-1771words.txt. My scratch check: `shasum -a 256` gives 692e5a2e405f25ebafdc6df0f360e4febff9d0228a7fa5639694f87f49252003, which matches the claim. I wrote my own size and distance check from the definition (stdlib Python, all pairs) and did not open verify-it-yourself/ at any point. Output: `M 1771 distinct 1771 weights [14]`, `mindist 10`.

## 1. Brouwer's live table

One plain curl request at 2026-11-28T17:55:13Z (`date -u`):

- HTTP status 200
- Date: Sat, 28 Nov 2026 17:55:14 GMT
- Last-Modified: Fri, 27 Nov 2026 22:15:29 GMT
- Content-Length: 130606 (the body is 130606 bytes)
- sha256 of body: c0e0f9ad0bcfa49d9626eaa4ae6f0669a5a60a023674a825232f74050b6dd189

This is the same page (same Last-Modified, ETag and sha256) as the one in the-record-we-beat/RECORD.md.

The cell is in the section "Bounds on A(n,10,w)", row 31, column 14:

```
<td><a href="cwc/d10/a31.10.14.1539H">1539</a><sup>E</sup>-13519<sup>Po</sup></td>
```

The lower bound is 1539 and the upper bound is 13519. The table lists only w <= 16 for d=10, so the mirror cell A(31,10,17) is that same cell. Label E refers to "William Echols, arXiv:2608.13906 (with 126 new codes) and email 2026-08-08 (with 6 new codes ...)". I grepped for `31,10,14`, `31,10,17` and `a31.10.14`. The only hit is the cell itself, so no note on the page names this cell, and the lost-codes and errata sections do not mention it. 1771 > 1539 and 1771 <= 13519.

## 2. arXiv papers

- arXiv:2608.13906 (Echols): the PDF (HTTP 200) has Table 1 row `31 10 14 1538 1539 +1`. Its data repository (github.com/williamechols/cwc-seeded-tabu-search, tree fetched with one API request, 140 entries, not truncated) holds only `codes/31_10_14_1539.txt` for this cell. Value: 1539.
- arXiv:2607.19550 (Lysenstoen): the PDF (HTTP 200) has no entry for (31,10,14) or (31,10,17). The paper is about d=6 cells.
- Newer papers: I ran an arXiv API search over abstracts for "constant weight codes" and "constant-weight code", sorted by date (HTTP 200 for both). I opened the relevant 2025-2026 hits:
  - arXiv:2611.24958 (thirteen improved codes, cyclic orbits): d=4 and d=6 cells only, nothing for this cell.
  - arXiv:2610.24025 (Dzoba): A(n,6,w) cells only.
  - arXiv:2603.00174 (Rosin): its n=31 rows are d=16 only.
  - arXiv:2610.10973: no value for this cell.
- Citations of Echols: the Semantic Scholar citations API answered 429. Per the rules I stopped there and did not retry. The arXiv date-sorted search above covers the period after Echols.
- The sources the live table names as recent (for example Bo, Dz, Di, Du, all by email up to 2026-11-26) are already in the page, which was last modified 2026-11-27. They do not appear in this cell.

## 3. V3R1T4S repository

- TROPHY_CASE.md (raw, main, HTTP 200): it has no line for A(31,10,14) or A(31,10,17). Its only A(31,...) lines are the d=12 upper-bound certificates.
- known-knowns/bigger-codes/INDEX.csv (raw, main, HTTP 200): no row for this cell.
- Pulls API, state=all, first page (HTTP 200): 100 PRs, numbers 1165 to 1271, and no title names this cell.
- GitHub issue search (HTTP 200 each):
  - `"A(31,10"` restricted to PRs in the repo: total_count 0.
  - `"31-10-14"`: 4 unrelated results (#4, #465, #972, #823; none is a constant-weight claim for this cell).
  - `"31,10,14"`: the query was sent, but my scratch file name for it collided with the `"31-10-14"` query's file and was overwritten. I did not re-request it. The `"A(31,10"` query covers titles written in the cell-name form.

I found no existing or pending claim of 1771 or more words for this cell in the repository.

## 4. Derived codes from hosted neighbouring codes

I downloaded each file once (all HTTP 200) and checked each one myself. Orbit-format files were expanded under their generators, with string position j read as point n-1-j. The other reading gives minimum distance 6, so it is wrong.

| hosted file | n | size | weight | min distance |
|---|---|---|---|---|
| a30.10.14.1467H | 30 | 1467 | 14 | 10 |
| a30.10.13.941H | 30 | 941 | 13 | 10 |
| a31.10.14.1539H | 31 | 1539 | 14 | 10 |
| a31.10.15.1922H | 31 | 1922 | 15 | 10 |
| i31.13 | 31 | 1395 | 13 | 10 |
| i32.14 | 32 | 2325 | 14 | 10 |
| i32.15 | 32 | 2635 | 15 | 10 |

Results for this cell:

- Lengthen A(30,10,14) by appending 0: 1467.
- Lengthen A(30,10,13) by appending 1: 941.
- Shorten A(32,10,14), keeping the words with 0 at the best coordinate: 1395 (at the fixed point of the group).
- Shorten A(32,10,15), keeping the words with 1 at the best coordinate: 1395.
- Complements: the mirror cells (30,10,16), (32,10,17) and (32,10,18) are complements of the cells above, so they give the same numbers.

The largest derived value is 1467, which is less than 1771.

## 5. Extra scrutiny (margin 232)

- (a) Published constructions. Label g codes in the neighbouring cells (i31.13, i32.14, i32.15) were expanded and derived above. The page's comment on polished group codes lists A(31,10,15) >= 1860 and others, but none for (31,10,14). The page has no note on any construction for this cell beyond the E code.
- (b) Recent arXiv papers: see section 2. Echols' Table 1 gives 1539, and so does his repository.
- (c) Other online tables: none that I opened covers n=31, d=10. I did not fetch other tables.
- (d) Two-step closure with table values as limits:
  - From (29,10,14) by appending 0 twice, at most 1458.
  - From (29,10,13) by appending 0 and 1, at most 760.
  - From (29,10,12) by appending 1 twice, at most 543.
  - The d=10 table stops at n=32, so no n=33 sources are listed.
  - One-step shortening from row 32 is bounded by the cell values 2325 and 2635. Those exceed 1771, but the actual hosted codes give only 1395, as computed.

No source or derivation gave 1771 or more.

## Problems found

There are no problems with the claim. Two limits on this review:

- The Semantic Scholar citation lookup answered 429 and was not retried.
- The result of one GitHub search (`"31,10,14"`) was overwritten in my scratch folder. The other two searches and the repository files cover this cell.

## Reasoning

M = 1771 is strictly greater than:

- the live table's lower bound, 1539 (page Last-Modified 2026-11-27);
- the value in Echols (arXiv:2608.13906), 1539;
- every newer arXiv source I checked, none of which lists this cell;
- every code derived in one or two steps from the hosted neighbouring codes, at most 1467.

It is not above the upper bound of 13519. The V3R1T4S repository holds no equal or larger claim for the cell.

pass: true
