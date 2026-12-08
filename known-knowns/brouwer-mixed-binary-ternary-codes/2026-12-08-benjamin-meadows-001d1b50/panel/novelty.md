# NOVELTY verdict: brouwer-mixed-binary-ternary-codes, cell N(2,12,7)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T18:58:48Z

## Claim under review

object/N-2-12-7-171words.txt, M = 171, claimed N(2,12,7) >= 171.

My own size check (written from the definition before and without reading verify-it-yourself/; I did not open the claimant's checker at all, since the size and validity checks belong to other roles and I only needed M). Script mycheck.py in my scratch folder, run with Python 3.15.2 (standard library) on this machine:

```
$ shasum -a 256 object/N-2-12-7-171words.txt
001d1b50dafb9733d7a34e4ce1bea2a7c2d4019b0a20b0908171b947fff9c249
words: 171
distinct: 171
pairs: 14535 min distance: 7
OK
```

The sha256 matches the one in the brief; first 2 places are 0/1, last 12 are 0/1/2 (asserted per word). The Linux x86-64 machine was not needed for this role and was not used.

## 1. Live table

One curl request, started 2026-12-08T18:55:00Z (from `date -u`):

```
HTTP status 200, 52065 bytes downloaded
date: Tue, 08 Dec 2026 18:55:01 GMT
last-modified: Tue, 08 Dec 2026 13:14:42 GMT
content-length: 52065
sha256 846761159fcca6e798ad80433cdccf757497382644f0513c2a53f4538e6af8e7
```

This is byte-identical to the snapshot in the-record-we-beat/RECORD.md (same sha256 and Last-Modified, fetched there at 2026-12-08T18:16:25Z).

The d = 7 section has one table, header row `m\n` with columns 0 to 14. Row m = 2, column n = 12 reads `<td>162-432</td>` (parsed by derive.py: `cell N(2,12,7) on page: 162-432`). Lower bound 162, upper bound 432, no colour markup, no comment on the cell.

Notes on the page naming this cell: only "The bounds N(1,12,7) ≥ 108 and N(2,12,7) ≥ 162 and N(3,11,7) ≥ 108 follow from N(0,13,7) ≥ 162." The bound N(0,13,7) ≥ 162 is the forum construction "18 cosets of <1011100011122,0100011122111>" of 2011-06-11. The HTML comment after the d = 7 table concerns only N(0,12,7) ≥ 54 (an older construction, superseded by 60). No other note or comment on the page names N(2,12,7). The introduction states that the tables cover m > 0, n > 0 with m + n ≤ 14 (extended from 13), that cases d ≤ 2 or d ≥ m+n−1 are settled, and states the upper-bound relations N(m+1,n,d) ≤ 2N(m,n,d) and N(m,n+1,d) ≤ 3N(m,n,d); it states no further lower-bound relation beyond those used in the notes (e.g. "2/3 of", "N(b+2,t-1,d) >= N(b,t,d)" in comments of the d = 3 table, both covered below).

## 2. Derived bounds (one standard step)

Output of derive.py (parses the d = 7 and d = 8 tables of the fetched page):

```
lengthening N(m-1,n,d)               N(1,12,7) lower 108 -> N(2,12,7) >= 108
lengthening N(m,n-1,d)               N(2,11,7) lower 77 -> N(2,12,7) >= 77
shortening N(m+1,n,d)/2              N(3,12,7): outside the page's tables (m+n=15)
shortening N(m,n+1,d)/3              N(2,13,7): outside the page's tables (m+n=15)
puncturing N(m+1,n,d+1)              N(3,12,8): outside the page's tables (m+n=15)
puncturing N(m,n+1,d+1)              N(2,13,8): outside the page's tables (m+n=15)
ternary->two binary N(m-2,n+1,d)     N(0,13,7) lower 162 -> N(2,12,7) >= 162
binary->ternary N(m+1,n-1,d)         N(3,11,7) lower 108 -> N(2,12,7) >= 108
restrict ternary 2/3 N(m-1,n+1,d)    N(1,13,7) lower 243 -> N(2,12,7) >= 162
larger distance N(m,n,d+1)           N(2,12,8) lower 75 -> N(2,12,7) >= 75
largest derived: 162
table lower/upper: 162 432
```

The four shortening and puncturing neighbours lie outside the page's tables (m + n = 15). To cover them anyway I bounded each from published values by one more standard step, using the page's cells and Brouwer's pure ternary table https://aeb.win.tue.nl/codes/ternary-1.html (one request: HTTP 200, 10352 bytes, Last-Modified Fri, 04 Dec 2026 09:52:01 GMT, sha256 2adc836d4f035bf700511747f039d2107d838148c123c19506a0ef99a7db67ef). Output of derive2.py:

```
A3(13,7) lb 162  A3(13,8) lb 54
A3(14,7) lb 243  A3(14,8) lb 123
A3(15,7) lb 729  A3(15,8) lb 243
N(2,13,7) via lengthening N(1,13,7)              >= 243 -> shortening /3 -> N(2,12,7) >= 81
N(2,13,7) via ternary->two binary N(0,14,7)      >= 243 -> shortening /3 -> N(2,12,7) >= 81
N(3,12,7) via ternary->two binary N(1,13,7)      >= 243 -> shortening /2 -> N(2,12,7) >= 122
N(2,13,8) via lengthening N(1,13,8)              >= 86 -> puncturing -> N(2,12,7) >= 86
N(2,13,8) via ternary->two binary N(0,14,8)      >= 123 -> puncturing -> N(2,12,7) >= 123
N(3,12,8) via ternary->two binary N(1,13,8)      >= 86 -> puncturing -> N(2,12,7) >= 86
largest two-step value: 123
```

The ternary table's A3(13,7) ≥ 162 agrees with the mixed page's N(0,13,7) ≥ 162, so it adds nothing. Its length-15 entries (A3(15,7) ≥ 729, A3(15,8) ≥ 243) reach N(2,12,7) only through three or more steps, each of which divides by 2 or 3 or keeps the count, and none of those routes can exceed the values above (for example A3(15,8) ≥ 243 gives N(2,13,7) ≥ 243 by two steps, and then 81 for this cell).

Largest value derived by any route: 162, equal to the table's lower bound. M = 171 exceeds it by 9.

## 3. Literature

- Forum post linked from the note behind this cell's bound, http://www.free1x2.com/foros/viewtopic.php?t=27028&start=692: one curl request with a 30-second limit returned no response (curl reported HTTP code 000, 0 bytes). Not retried, per the rules. The page itself states what that post gives: N(0,13,7) ≥ 162, which yields only 162 here.
- arXiv API searches (one request each, sorted by submission date, descending): `all:"mixed binary" AND all:ternary` (5 results), `all:"football pool"` (2), `all:quiniela` (0), `all:"mixed codes" AND all:hamming` (2), `all:"binary/ternary"` (90 results, first 40 listed). All HTTP 200. Results from 2025 and 2026 on these subjects: none on mixed binary/ternary packing codes. The only coding-theory hits in that period are 2504.01932 (semidefinite lower bounds on covering codes K_q(n,r), the covering "football pool problem", not packings), 2610.30561 and 2601.20600 (linear LCD codes), none of which gives a value for N(2,12,7).
- arXiv:2310.01883 (Naszvadi and Koniorczyk, submitted 3 Oct 2023), abstract page HTTP 200: MILP models giving improved upper bounds for mixed Hamming packings. No lower bound for N(2,12,7); the page's own HTML comment cites it for d = 3 upper bounds only.
- arXiv:1606.06930 (semidefinite bounds, cited by the page): upper bounds only.
- The page names one recent preprint (Jiang Chang, Nov. 2026, upper bound for two binary coordinates and minimum distance 3). An arXiv API search `au:Chang_J AND all:ternary` returned 0 results; its subject is d = 3, not this cell.

No source gives N(2,12,7) ≥ 163 or more.

## 4. V3R1T4S repository

One request per page:

- TROPHY_CASE.md on main (raw.githubusercontent.com): HTTP 200, 31306 bytes. `grep -c -i mixed` gives 0, `grep -c 23codes` gives 0: no mixed binary/ternary entry.
- known-knowns/brouwer-mixed-binary-ternary-codes on main (GitHub contents API): HTTP 404. The known-knowns directory listing (HTTP 200) has no folder for this target.
- Pull requests, state=all, 100 per page, pages 1 to 15 (all HTTP 200; page 15 empty): 1330 pull requests read. Those on this target are #1312, #1365, #1366, #1367, #1385, #1386, #1387, #1388, #1389, #1390, all open, claiming N(3,11,3) ≥ 40824, N(5,9,7) ≥ 78, N(10,4,5) ≥ 244, N(4,10,7) ≥ 89, N(3,10,5) ≥ 767, N(2,12,8) ≥ 76, N(3,11,7) ≥ 109, N(2,10,7) ≥ 38, N(5,8,7) ≥ 40, N(9,4,4) ≥ 576. The only pull request whose title or body contains "N(2,12,7)" is #1387, which only quotes the page's note "N(2,12,7) ≥ 162".
- GitHub issue search in the repository for "N(2,12,7)": 1 result (#1387); for "brouwer-mixed": 10 results, the same list.

Values these pending claims imply for N(2,12,7) by one step: N(2,12,8) ≥ 76 gives 76; N(3,11,7) ≥ 109 gives 109 (binary place replaced by ternary); N(4,10,7) ≥ 89 gives 89 by two such steps. The package README also mentions two companion claims filed at the same time, N(3,11,7) ≥ 126 and N(4,10,7) ≥ 108, which are derived from this code and imply at most 126 here. All are below 171.

## Problems found

None for novelty. One limit: the forum post behind the cell's bound did not answer; its content is restated on the live page, and the derived value from it (162) is covered above.

## Reasoning

M = 171 is strictly greater than the live table's lower bound 162 and not above its upper bound 432. Every one-step value from the page's neighbouring cells is at most 162, and the out-of-table neighbours, bounded from published mixed and ternary values, give at most 123. No 2025 or 2026 arXiv paper, no cited preprint and no claim in the V3R1T4S repository gives a value of 171 or more for this cell. The size is new.

pass: true
