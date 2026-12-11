# NOVELTY verdict: brouwer-mixed-binary-ternary-codes, cell N(5,8,7)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T16:10:03Z

## 1. Live table

One plain curl request, body and headers saved in my scratch folder.

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/23codes.html |
| request time (`date -u`) | 2026-12-08T16:05:48Z |
| HTTP status | 200 |
| Date | Tue, 08 Dec 2026 16:05:48 GMT |
| Last-Modified | Tue, 08 Dec 2026 13:14:42 GMT |
| ETag | "cb61-6621f2015b144" |
| Content-Length | 52065 (file on disk: 52065 bytes) |
| sha256 | 846761159fcca6e798ad80433cdccf757497382644f0513c2a53f4538e6af8e7 |

The sha256 matches the one recorded in the-record-we-beat/RECORD.md, so the claimant compared against the same page version I fetched.

Cell reading: in this version of the page, the d = 7 section is one table with header row `m\n | 0 1 ... 14` (it is not split over several tables in this version). Row m = 5 reads `1 1 2 2 3 6 12 21-28 39-72 73-174`, so the table cell at column n = 8 holds `39-72`. My parser (derive.py in my scratch folder, which reads the column number from the header row of the table holding the cell, with HTML comments stripped) printed `cell N(5,8,7): (39, 72)`. Lower bound 39, upper bound 72.

Notes on the page that name this cell (grep for `5,8,7` hit lines 1167 and 1219 only):
- "The bounds N(4,8,7) ≥ 24, N(5,8,7) ≥ 36 follow by explicit construction due to Pucho, 2011-03-13." (forum link t=27028&start=453)
- "The bounds N(7,6,7) ≥ 27, N(5,8,7) ≥ 39, N(2,9,7) ≥ 19, N(3,9,7) ≥ 30, N(5,9,7) ≥ 73, N(2,11,7) ≥ 77 are due to Oscar Sanchez." (no link, no date)

Introduction: N(m,n,d) is the maximum number of words with m binary and n ternary places at mutual distance at least d; the tables cover m > 0, n > 0, m + n ≤ 14 (13 from the 1998 paper, 14 added). The only relations it states are the upper-bound relations N(m+1,n,d) ≤ 2N(m,n,d) and N(m,n+1,d) ≤ 3N(m,n,d). HTML comments in the d = 7 section: `<!--Pucho-->` on N(10,4,7), `<!--aeb-->` on N(12,2,7), and a commented-out note on N(0,12,7) ≥ 54 (Valinen, 2002). None names N(5,8,7). The d = 7 notes also state N(2,11,7) ≥ 75 "follows from N(2,12,8) ≥ 75" (puncturing), which is covered below.

## 2. Derived bounds

Output of derive.py (lower bounds read from the live page):

```
lengthening N(m-1,n,d): N(4, 8, 7) lower 24 -> 24
lengthening N(m,n-1,d): N(5, 7, 7) lower 21 -> 21
shortening N(m+1,n,d)/2: N(6, 8, 7) lower 61 -> 31
shortening N(m,n+1,d)/3: N(5, 9, 7) lower 73 -> 25
puncturing N(m+1,n,d+1): N(6, 8, 8) lower 32 -> 32
puncturing N(m,n+1,d+1): N(5, 9, 8) lower 32 -> 32
ternary->two binary N(m-2,n+1,d): N(3, 9, 7) lower 30 -> 30
binary->ternary N(m+1,n-1,d): N(6, 7, 7) lower 33 -> 33
restrict ternary 2/3 N(m-1,n+1,d): N(4, 9, 7) lower 48 -> 32
largest derived: 33
```

All neighbouring cells are inside the page's tables (all have m + n ≤ 14). The largest value derived in one step is 33, from N(6,7,7) ≥ 33. Two-step chains do not reach 40 either (for example N(7,7,7) ≥ 58 gives at most 58/4, and a pending claim of N(5,9,7) ≥ 78, see section 4, gives ceil(78/3) = 26). Upper-bound check: the page's 72 matches 2·N(4,8,7) ≤ 2·36; 40 ≤ 72.

M itself: before reading verify-it-yourself/ (which I did not open at all), I wrote mycheck.py from the definition. Output on object/N-5-8-7-40words.txt (sha256 9682bd8342ad1bd6cd15700e3263e9c380f9f8a5785715fd25935b003a701863, matching the claim): `words 40 pairs 780 min distance 7`, with length 13, binary alphabet in places 1-5, ternary in places 6-13 and distinctness asserted. So M = 40.

## 3. Literature

- Forum post linked from the Pucho note (http://www.free1x2.com/foros/viewtopic.php?t=27028&start=453), request at 2026-12-08T16:06:26Z: no response, curl status `000`, 0 bytes (connection timed out). Not retried. The note itself gives 36 for this cell. The Oscar Sanchez note carries no link.
- arXiv:2310.01883 (Naszvadi, Koniorczyk), abs page HTTP 200, PDF HTTP 200: v1 of 3 Oct 2023; it improves upper bounds for d = 3 only (sections "Finding N(7,1;3)=26", "Finding N(4,3;3)=28"). Nothing on N(5,8,7).
- arXiv API queries (export.arxiv.org): four of five queries answered HTTP 429 and were not retried; the query `all:quiniela` returned 200 with 0 results.
- arXiv listing search (arxiv.org/search, sorted by announcement date, newest first), all HTTP 200:
  - "mixed binary ternary codes": 10 results; the only coding-theory hit is arXiv:1606.06930 (Litjens, semidefinite upper bounds, already used by the page). The 2025-2026 hits are on quantum states, hardware and quantization.
  - "football pool codes": 2 results: arXiv:2504.01932 (covering codes, 2026 revision) and arXiv:2210.00531 (2022, covering codes). Neither gives a packing bound for this cell.
  - "mixed Hamming packings": 2 results: arXiv:2611.27637 (Naszvadi, Tukora, Kužel, Koniorczyk, 20 Nov 2026), opened (abs 200, PDF 200): a QUBO benchmark set of 133 instances with at most 1035 variables, far below the 209952 points of {0,1}^5 x {0,1,2}^8; it reports no new lower bound for N(5,8,7). The other hit is arXiv:2310.01883 above.
  - "binary/ternary": 1,221 results; the newest 50 (to 1 Dec 2026) contain no paper on mixed binary/ternary codes.
- The page names no recent preprint for this cell.

No source gives a value above 39 for N(5,8,7).

## 4. Target repository

- TROPHY_CASE.md on main (raw.githubusercontent.com): HTTP 200, 100 lines; no line mentions ternary, 23codes or any N(m,n,d) cell.
- known-knowns/brouwer-mixed-binary-ternary-codes on main (GitHub contents API): HTTP 404 "Not Found". The known-knowns listing (HTTP 200) has no folder for this target.
- GitHub issue/PR search (each HTTP 200): `"brouwer-mixed" type:pr` gives 4 open PRs, #1312 N(3,11,3), #1365 N(5,9,7) ≥ 78, #1366 N(10,4,5), #1367 N(4,10,7) ≥ 89; `"N(5,8,7)" type:pr` gives 0; `"binary/ternary"`, `23codes`, `mixed ternary` give the same claims plus unrelated closed items (#1202 A3(15,10), #663 covering codes); `"N-5-8-7"` gives 3 unrelated closed PRs (packomania, kit, dna-codes). None of the 4 claim bodies contains `5,8,7` or `5;8;7`. The pending N(5,9,7) ≥ 78 claim gives only ceil(78/3) = 26 here, and N(4,10,7) ≥ 89 is not a one-step neighbour.

No existing or pending claim on N(5,8,7) with a value of 40 or more.

## Problems found

None that affect the verdict. Notes: the free1x2 forum post timed out, so I could not see its text, but the page's note puts that construction at 36; four arXiv API queries were rate-limited (429), and the arxiv.org listing search covered the same topics. In this page version the d = 7 columns sit in one table, not several.

## Reasoning

M = 40 is strictly greater than the live table's lower bound 39 (page sha256 identical to the claimant's fetch), greater than every one-step derived value (largest 33), greater than every value in the sources I opened (largest 39) and every claim in the target repository (none on this cell), and not above the upper bound 72.

pass: true
