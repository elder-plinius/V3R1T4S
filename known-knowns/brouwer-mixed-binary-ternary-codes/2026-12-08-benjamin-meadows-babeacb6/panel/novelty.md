# NOVELTY verdict: brouwer-mixed-binary-ternary-codes, cell N(2,10,7)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T16:07:59Z

## Claim under review

object/N-2-10-7-38words.txt, M = 38 words in {0,1}^2 x {0,1,2}^10, minimum distance 7.

My own check, written from the definition before looking at anything in verify-it-yourself/ (which I did not open, since the NOVELTY role does not need it), a short standard-library script in my scratch folder:

```
babeacb6397fae4c581dccc1d1f5efeb897b63aa30ad5a4cb64ac2407dccc160  object/N-2-10-7-38words.txt
words 38 min distance 7
```

It also asserts word length 12, alphabets {0,1} in places 1-2 and {0,1,2} in places 3-12, and that all words are distinct. All held.

## 1. Live table

One plain curl request, started at 2026-12-08T16:05:50Z (from `date -u`):

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/23codes.html |
| HTTP status | 200 |
| Date | Tue, 08 Dec 2026 16:05:50 GMT |
| Last-Modified | Tue, 08 Dec 2026 13:14:42 GMT |
| ETag | "cb61-6621f2015b144" |
| Content-Length | 52065 (52065 bytes downloaded) |
| sha256 | 846761159fcca6e798ad80433cdccf757497382644f0513c2a53f4538e6af8e7 |

This is byte-identical to the copy recorded in the-record-we-beat/RECORD.md (same sha256, same Last-Modified, same ETag).

The cell: in the "d = 7" section, the live page has a single table whose header row runs over columns 0 to 14 (the brief expected the columns to be split over more than one table; on this version of the page they are not). I read the column number from that header row. Row m = 2, column n = 10 holds `<td>36-<font color="red">56</font></td>`: lower bound 36, upper bound 56. My parser (my scratch folder, parse_cells.py, which reads every table's header row) gives the same: `2,10,7 [36, 56, '36-56']`. The lower bound 36 is in black, so it comes from the 1998 paper or from a derived value, not from a listed improvement.

Notes and comments: no note in the d = 7 notes names N(2,10,7). The HTML comments in the d = 7 section are `<!--Pucho-->` (on N(10,4,7)), `<!--aeb-->` (on N(12,2,7)) and a commented-out note on N(0,12,7) >= 54. None touches this cell. The introduction says the tables cover m > 0, n > 0 with m + n <= 14, that d <= 2 or d >= m+n-1 are settled, and states only the upper-bound relations N(m+1,n,d) <= 2N(m,n,d) and N(m,n+1,d) <= 3N(m,n,d). Relations in comments elsewhere on the page are "N(b+2,t-1,d) >= N(b,t,d)", "2/3 of N(...)", "via (u,u+v)" and "from ternary table". All but (u,u+v) are among the steps below. The (u,u+v) construction builds a length-doubled code from two codes of half the length, so it is not a one-step bound from neighbouring cells of (2,10,7).

## 2. Derived bounds (one standard step from printed lower bounds)

Output of derive.py in my scratch folder:

```
lengthening N(m-1,n,d): N(1, 10, 7) lower=24 -> 24
lengthening N(m,n-1,d): N(2, 9, 7) lower=19 -> 19
shortening ceil N(m+1,n,d)/2: N(3, 10, 7) lower=57 -> 29
shortening ceil N(m,n+1,d)/3: N(2, 11, 7) lower=77 -> 26
puncturing N(m+1,n,d+1): N(3, 10, 8) lower=26 -> 26
puncturing N(m,n+1,d+1): N(2, 11, 8) lower=36 -> 36
ternary place as two binary N(m-2,n+1,d): N(0, 11, 7) lower=36 -> 36
binary place to ternary N(m+1,n-1,d): N(3, 9, 7) lower=30 -> 30
ternary restricted, ceil 2/3 N(m-1,n+1,d): N(1, 11, 7) lower=48 -> 32
max derived = 36 ; table cell N(2,10,7) = [36, 56, '36-56']
```

All neighbouring cells are inside the page's tables. I checked the d = 8 cells N(3,10,8) = 26-36 and N(2,11,8) = 36-48 against the raw page source. The largest derived value is 36, which matches the table's lower bound and probably explains it: N(0,11,7) = 36 with one ternary place written as two binary places. M = 38 is above every derived value.

## 3. Literature

- Forum posts: no note on the page names N(2,10,7), so there was no forum post to open for this cell.
- arXiv search sorted newest first (one request each, all HTTP 200):
  - "mixed binary ternary codes": 10 results. The only coding-theory hit is arXiv:1606.06930 (Litjens, semidefinite upper bounds, 2016/2018; the page already cites it). Nothing from 2025-2026 on mixed binary/ternary packings.
  - "football pool": 13 results. Relevant ones are arXiv:2504.01932, "Semidefinite lower bounds for covering codes" (covering codes, not packings, so it says nothing about N), and arXiv:2210.00531 (generalized covering, 2022). Nothing gives a value for N(2,10,7).
  - "quiniela": no results.
- arXiv:2310.01883 (Naszvadi and Koniorczyk, submitted 3 Oct 2023, v1 only): abstract page and PDF fetched (HTTP 200 each). The paper improves upper bounds only, and its tables (Tables 3 and 4) cover d = 3 and d = 4. It gives nothing for d = 7.
- Recent preprints named by the page: the page names only arXiv:1606.06930 (upper bounds, 2016).

No source gives a lower bound above 36 for N(2,10,7), and none gives an upper bound below 38.

## 4. Claims repository (main branch, pull requests)

- TROPHY_CASE.md on main (raw, HTTP 200, 100 lines): no row on mixed binary/ternary codes and no N(m,n,d) entry.
- known-knowns/brouwer-mixed-binary-ternary-codes/ on main: HTTP 404 (the folder does not exist). The known-knowns/ listing (HTTP 200, 89 entries) has no mixed-code folder.
- All pull requests, state=all, 14 API pages (all HTTP 200, 1324 PRs, numbers 1 to 1384). Four PRs name the target: N(4,10,7) >= 89, N(10,4,5) >= 244, N(5,9,7) >= 78 and N(3,11,3) >= 40824, all open. None names N(2,10,7). The closest, N(4,10,7) >= 89, gives only N(2,10,7) >= ceil(89/4) = 23 after two shortenings.
- GitHub issue search for "N(2,10,7)" in the repository: total_count 0. Search for "brouwer-mixed": 6 hits, the four PRs above plus two on other targets.

No existing or pending claim on this cell in that repository.

## Problems found

None. One observation that is not a problem: the brief expected the d = 7 columns to be split over more than one table, but the live page has a single d = 7 table with columns 0 to 14. I read the cell from that table's own header row.

## Reasoning

M = 38 is strictly greater than:
- the live table's lower bound, 36;
- every one-step derived value (largest 36);
- every value in the literature I searched (none for this cell above 36);
- every claim in the repository (none for this cell).

It is also below the table's upper bound of 56, and no source I found gives a lower upper bound. The size is new as far as these checks reach.

pass: true
