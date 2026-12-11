# NOVELTY verdict: brouwer-mixed-binary-ternary-codes, cell N(9,4,4)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T16:08:19Z

## Claim under review

M = 576 words in {0,1}^9 x {0,1,2}^4, minimum distance 4, object/N-9-4-4-576words.txt.

My own check (written from the definition in my scratch folder before and without reading verify-it-yourself/, which I did not open at all):

```
5da07b29bb7ef9a34999c9d3b635f0a03474332c4636cf2602b39bb348e9a752  object/N-9-4-4-576words.txt
words 576 distinct 576 alphabets_ok True
min distance 4
```

So M = 576 as claimed (sha256 matches the brief). Full validity is the other reviewers' role; this check only fixes the M used below.

## 1. Live table

One plain curl request, started 2026-12-08T16:05:50Z (from `date -u`):

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/23codes.html |
| HTTP status | 200 |
| Date | Tue, 08 Dec 2026 16:05:50 GMT |
| Last-Modified | Tue, 08 Dec 2026 13:14:42 GMT |
| Content-Length | 52065 |
| sha256 of body | 846761159fcca6e798ad80433cdccf757497382644f0513c2a53f4538e6af8e7 |

The page is byte-identical to the one in the-record-we-beat/RECORD.md (same sha256, Last-Modified and length).

The cell: section "d = 4", first of two tables (header row `m\n` with columns 0..7), row 9, column 4 (fifth td of row 9): `<td>573-<font color="red">768</font></td>`. Lower bound 573, upper bound 768. My parser of both d = 4 tables (column numbers read from each table's header row) prints `cell N(9,4,4) as printed: 573-768`.

Notes naming this cell (the only two lines on the page containing "9,4,4"):
- "The bound N(9,4,4) ≥ 548 follows by explicit construction due to PFPGU, 2012-05-21" (forum link start=880).
- "The bounds N(9,4,4) ≥ 573, N(10,4,4) ≥ 1104, N(4,9,4) ≥ 2592, ... are due to Oscar Sanchez." (no link, no date).

Introduction: tables cover m > 0, n > 0 with m+n ≤ 14; d ≤ 2 and d ≥ m+n−1 are settled; red = improvements, purple = semidefinite upper bounds (Litjens 2018), blue = bounds lowered after the [BHÖS] error; upper bounds following from N(m+1,n,d) ≤ 2N(m,n,d) or N(m,n+1,d) ≤ 3N(m,n,d) carry no reference. The d = 4 text states only upper-bound relations (N(8,2,4) ≤ N(8,1,3), N(10,1,4) ≤ N(11,0,4) ≤ N(10,0,3), N(3,6,4) ≤ (3/2)N(4,5,4)). HTML comments near the d = 4 tables: "aeb et al, S5.1 (v)" on N(8,6,4), "PacoHH" on N(12,2,4), N(3,11,4), N(4,10,4), N(5,9,4), "via (u,u+v)" on N(2,12,4), and two commented-out notes for N(3,5,4) ≥ 36 and N(5,4,4) ≥ 50 ("also in PRJO"). None of them concerns N(9,4,4). Comments elsewhere name the relations N(b+2,t-1,d) ≥ N(b,t,d) and "2/3 of N(...)", which are covered below.

## 2. Derived bounds (one standard step, lower bounds from the same fetched page)

Output of my script (scratch folder, derive.py):

| relation | source cell (as printed) | value for N(9,4,4) |
|---|---|---|
| lengthening N(m-1,n,d) | N(8,4,4) = 384 | 384 |
| lengthening N(m,n-1,d) | N(9,3,4) = 256-272 | 256 |
| shortening ceil N(m+1,n,d)/2 | N(10,4,4) = 1104-1480 | 552 |
| shortening ceil N(m,n+1,d)/3 | N(9,5,4) = 1536-2048 | 512 |
| puncturing N(m+1,n,d+1) | N(10,4,5) = 235-390 | 235 |
| puncturing N(m,n+1,d+1) | N(9,5,5) = 318-534 | 318 |
| ternary place as two binary places, N(7,5,4) | N(7,5,4) = 408-512 | 408 |
| binary place replaced by ternary, N(10,3,4) | N(10,3,4) = 420-544 | 420 |
| restrict a ternary place, ceil 2/3 N(8,5,4) | N(8,5,4) = 768-1024 | 512 |
| larger distance N(9,4,5) | N(9,4,5) = 144-216 | 144 |

`max derived: 552` (from N(10,4,4) ≥ 1104 by shortening). All neighbouring cells used are inside the page's tables. The (u,u+v) construction named in a comment does not give this cell in one step from printed values. Largest derived value 552 < 576.

## 3. Literature

- Forum post linked from the 548 note, http://www.free1x2.com/foros/viewtopic.php?t=27028&start=880, requested once at 2026-12-08T16:06:31Z: curl exit 28 (timed out after 30 s), HTTP code 000, 0 bytes. Not retried. The 573 note has no link. The forum post would at most give the 548 code already credited on the page; it was not read.
- arXiv API, sorted by submission date descending (http requests answered 301 to https; the https URLs were then requested once each, all 200):
  - abs:"mixed binary" AND abs:ternary: 4 results, none on codes (2026-04-13 hardware paper, older unrelated).
  - all:"football pool": 2 results, 2504.01932 (2025-04-02, semidefinite lower bounds for covering codes, covering not packing) and 2210.00531 (2022). Neither gives N(9,4,4).
  - all:quiniela: 0 results.
  - abs:mixed AND binary AND ternary AND codes: 9 results, none on mixed binary/ternary error-correcting codes.
  - abs:"mixed Hamming": 4 results, including 2611.27637 (2026-11-20, Naszvadi, Tukora, Kužel, Koniorczyk, QUBO benchmarks from mixed Hamming packings) and 2310.01883.
- arXiv:2310.01883 (Naszvadi and Koniorczyk), PDF fetched once (200): improved UPPER bounds only; its d = 4 table covers b = 2..5 binary places; no value for N(9,4,4); no mention of 573, 576 or 548.
- arXiv:2611.27637v1, PDF fetched once (200): text search finds no N(9,4,4), 573 or 576; it studies benchmark instances, not new lower bounds for this cell.
- The table page names no recent preprint for this cell.

No source gives N(9,4,4) ≥ 576 or more.

## 4. V3R1T4S repository (github.com/elder-plinius/V3R1T4S), requests at 2026-12-08T16:07:48Z and 16:08:07Z

- TROPHY_CASE.md (raw, main): 200; no line matching "mixed", "ternary" or "23codes".
- known-knowns/brouwer-mixed-binary-ternary-codes on main: 404 (not present). The known-knowns/ listing (200, 89 entries) has no entry containing "brouwer" or "mixed".
- Pull requests, first page of 100 open and first page of 100 closed: brouwer-mixed claims found are #1367 N(4,10,7) ≥ 89, #1366 N(10,4,5) ≥ 244, #1365 N(5,9,7) ≥ 78, #1312 N(3,11,3) ≥ 40824 (all open); none for N(9,4,4).
- Issue/PR search over the whole repository: "N(9,4,4)" total_count 0; "brouwer-mixed" total_count 4; "23codes" total_count 4; "mixed binary" total_count 5 (the four above plus closed #1202 on a different table). No claim on N(9,4,4) at any value.
- The pending claim #1366 (N(10,4,5) ≥ 244), if accepted, would give N(9,4,4) ≥ 244 by puncturing, still below 576.

## Problems found

none for novelty. One gap noted: the forum page behind the 548 note timed out; it concerns an older, smaller bound already on the table, so it does not affect the comparison.

## Reasoning

M = 576 is strictly greater than the live lower bound 573, than every one-step derived value (largest 552), than every value in the arXiv sources opened (none gives this cell), and than any claim in the V3R1T4S repository (none for this cell). 576 does not exceed the upper bound 768.

pass: true
