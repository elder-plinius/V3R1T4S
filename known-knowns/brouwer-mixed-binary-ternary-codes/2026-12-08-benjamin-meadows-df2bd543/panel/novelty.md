# NOVELTY verdict: brouwer-mixed-binary-ternary-codes, cell N(2,12,8)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T16:09:10Z

## Summary

The claimed size M = 76 is strictly greater than the live table's lower bound (75), than every value derivable in one standard step from the neighbouring cells printed on the page (largest: 58), and than anything found in the arXiv searches and in the V3R1T4S repository. It does not exceed the table's upper bound 134. One source could not be read: the forum post linked from the cell's note timed out (one request, no retry). That post is the source of the 75 that is already in the table, so it bears on the provenance of the old bound, not on whether 76 is new.

## 1. Live table

I fetched the page once with a plain curl request at 2026-12-08T16:05:50Z (from `date -u`, run just before the fetch). The raw headers and body are in my scratch folder.

| item | value |
|---|---|
| HTTP status | 200 |
| Date header | Tue, 08 Dec 2026 16:05:51 GMT |
| Last-Modified header | Tue, 08 Dec 2026 13:14:42 GMT |
| ETag header | "cb61-6621f2015b144" |
| Content-Length header | 52065 (body on disk: 52065 bytes) |
| sha256 of body | 846761159fcca6e798ad80433cdccf757497382644f0513c2a53f4538e6af8e7 |

These match the-record-we-beat/RECORD.md exactly: same Last-Modified, ETag, length and sha256, so the page has not changed since the claimant's fetch.

**Cell.** In the live page the d = 8 section has a single table whose header row runs `m\n`, 0 … 14. My own parser counts 1 table in the section, so the columns are not split over several tables here. Row m = 2 reads, for n = 0..12: 1, 1, 1, 1, 1, 1, 2, 3, 4, 7, 18, 36-48, 75-134. The cell is `<td>75-<font color="purple">134</font></td>`: **lower bound 75, upper bound 134**.

**Notes that name this cell:**
- d = 8: "N(2,12,8) ≥ 75 follows by explicit construction due to spaik, 2011-06-26." (link: free1x2.com forum, t=27028&start=713)
- d = 7: "The bound N(2,11,7) ≥ 75 follows from N(2,12,8) ≥ 75." This is puncturing in the outward direction. The same d = 7 notes also give "N(2,11,7) ≥ 77 … due to Oscar Sanchez" (table cell 77-144).

**Introduction.** The page defines N(m,n,d) and covers the truly mixed case m > 0, n > 0. It says d ≤ 2 and d ≥ m+n−1 are settled. The tables are copied from [BHÖS] (m+n ≤ 13) and extended to m+n ≤ 14. The only relations stated between cells are the upper-bound rules N(m+1,n,d) ≤ 2N(m,n,d) and N(m,n+1,d) ≤ 3N(m,n,d). No lower-bound relation beyond those listed below is stated.

**HTML comments.** The page has 36 comments. Inside the d = 8 section they are `LP` (on N(1,13,8)), `aeb, exhaustive search`, `lower bound Joan …; ub aeb, exhau` and `this bound was announced already earlier` (on N(6,8,8)). None names N(2,12,8) or a value of 76 or more for it. A regex search of all 36 comments for this cell gave one hit, a false positive: a d = 3 comment citing arXiv:2310.01883.

## 2. Derived bounds

These were computed by my own script (parse_cells.py in my scratch folder), which reads the lower bounds from the live page. Output:

| step | source cell | source lower bound | gives N(2,12,8) ≥ |
|---|---|---|---|
| lengthening (drop a binary place) | N(1,12,8) | 39 | 39 |
| lengthening (drop a ternary place) | N(2,11,8) | 36 | 36 |
| shortening, binary: N(3,12,8)/2 | N(3,12,8) | outside the page tables (m+n = 15) | none |
| shortening, ternary: N(2,13,8)/3 | N(2,13,8) | outside the page tables (m+n = 15) | none |
| puncturing, binary | N(3,12,9) | outside the page tables (m+n = 15) | none |
| puncturing, ternary | N(2,13,9) | outside the page tables (m+n = 15) | none |
| ternary place as two binary places, N(2,12,8) ≥ N(0,13,8) | N(0,13,8) | 54 | 54 |
| binary place replaced by ternary, N(2,12,8) ≥ N(3,11,8) | N(3,11,8) | 54 | 54 |
| restrict a ternary place to two symbols, ⌈2/3 · N(1,13,8)⌉ | N(1,13,8) | 86 | 58 |

The script's output line: `max derived: 58`.

The page states no other lower-bound relations. I also considered d = 7 to d = 8. The listed N(2,11,7) ≥ 77 does not give a bound on N(2,12,8) by any standard step: puncturing runs from d = 8 down to d = 7, and adding a parity place does not extend a code with ternary places in general. So 77 there is not a value for this cell.

Largest derived value: 58. Live table value: 75. Both are below M = 76.

## 3. Literature

- **Forum post** http://www.free1x2.com/foros/viewtopic.php?t=27028&start=713 (the only post linked from a note on this cell). I sent one plain curl request with a 40-second limit at 2026-12-08T16:06:38Z. Result: `000 0`, curl exit 28 (timeout), no bytes received. Per the review rules I did not retry. **Not read.** This post is the source of the table's existing 75; the page credits nothing larger to it.
- **arXiv search**, all four sorted newest first (`order=-announced_date_first`), each answering HTTP 200:
  - "mixed binary ternary codes": 10 results. The only coding-theory hit is 1606.06930 (Litjens, semidefinite upper bounds; already cited by the page). None from 2025-2026 concerns mixed codes.
  - "football pool": 13 results. From 2025-2026, only 2504.01932, "Semidefinite lower bounds for covering codes" (v. 19 June 2026). It is about covering codes K_q(n,r), not packings, so it gives nothing for N(2,12,8).
  - "quiniela": no results ("Sorry, your query for … no results").
  - "mixed binary/ternary": 75 results, none of the 2025-2026 ones about mixed packing codes. The closest is 2611.19255, "Many faces of integer semidefinite programming", which is about reformulating integer programs and gives no code bounds.
  - Added query "mixed Hamming packings": 2 results. One is 2310.01883. The other is 2611.27637, "Quadratic unconstrained binary optimization benchmark problems from mixed Hamming packings" (20 November 2026), by the same group as 2310.01883. I read its abstract and fetched its PDF once (HTTP 200). Its 133 instances have at most 1035 variables, while {0,1}^2 x {0,1,2}^12 has 2 125 764 words. A text search of the PDF found no N(2,12,8) and no lower-bound table. It gives nothing for this cell.
- **arXiv:2310.01883** (Naszvadi and Koniorczyk), abstract page HTTP 200, only version v1 (3 Oct 2023). It improves upper bounds through MILP; the page credits it with d = 3 upper bounds only. Nothing for N(2,12,8).
- The page names two arXiv preprints, 1606.06930 and 2310.01883, both covered above. Neither gives a lower bound for this cell.

## 4. V3R1T4S repository (main branch, unauthenticated reads, one request per page)

- `TROPHY_CASE.md` (raw.githubusercontent.com, HTTP 200, 31306 bytes). It has no entry for brouwer-mixed-binary-ternary-codes or for any N(m,n,d). The only "Brouwer" matches are constant-weight-code rows.
- `known-knowns/brouwer-mixed-binary-ternary-codes/` (contents API): HTTP 404, Not Found. No folder for this target exists on main.
- Pull requests, read via the API at 100 per page: open pages 1-6 and closed pages 1-8, 1324 PRs in all, each page HTTP 200. None mentions N(2,12,8). The mixed binary/ternary claims present are #1312 N(3,11,3) ≥ 40824, #1365 N(5,9,7) ≥ 78, #1366 N(10,4,5) ≥ 244 and #1367 N(4,10,7) ≥ 89, all open. None of these is this cell, and none is a one-step neighbour of N(2,12,8).
- GitHub issue search, scoped to the repo: `"N(2,12,8)"` gave total_count 0. `"brouwer-mixed"` gave total_count 4, the four PRs above.

No existing or pending claim on N(2,12,8) with a value of 76 or more was found in the repository.

## Own check of the object (written before and without reading verify-it-yourself/)

I wrote my own check, mycheck.py in my scratch folder, from the definition; I never opened the claimant's checker. Results:
- sha256 of object/N-2-12-8-76words.txt: `df2bd543fa1baf68bda84a2b558c02260a4e0e082ab9219bb2122c55b95892f8`, matching the claim.
- 76 words, 76 distinct, every word of length 14. The first 2 places are in {0,1} and the last 12 in {0,1,2}.
- 2850 pairs, minimum distance 8. Distance distribution: 8: 1556, 9: 384, 10: 342, 11: 384, 12: 69, 14: 115.

## Problems found

- One source was unreadable: the linked forum post (start=713) timed out on its single permitted request. It documents the existing 75, so its absence does not affect whether 76 is new. No source gives a value of 76 or more for this cell.
- Not a problem, but recorded: the brief expected the d = 8 columns to be split over more than one table. The live page has a single d = 8 table with columns 0-14, and the cell was read from its header row.

## Reasoning

M = 76 is greater than the live lower bound 75 (page unchanged since the claimant's fetch), greater than the largest one-step derived value 58, and greater than every value found in the literature searched and in the repository. It does not exceed the upper bound 134. The novelty criterion holds.

pass: true
