# NOVELTY verdict: brouwer-mixed-binary-ternary-codes, cell N(5,9,7)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-07T20:56:05Z

## Claim under review

N(5,9,7) >= 78, object object/N-5-9-7-78words.txt. My own check (a short standard-library script in my scratch folder, written from the definition; I did not open verify-it-yourself/):

```
words 78 distinct 78 alphabets_ok True pairs 3003 min_distance 7
6bb32b0eb3d0abcf60985fb02e1703eb860b6143345baf6aeb20da6d8bee506b  object/N-5-9-7-78words.txt
```

So M = 78 and the hash matches the claim.

## 1. Live table

One plain curl request, started 2026-12-07T20:52:38Z:

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/23codes.html |
| HTTP status | 200 |
| Date | Mon, 07 Dec 2026 20:52:39 GMT |
| Last-Modified | Tue, 01 Dec 2026 17:15:54 GMT |
| Content-Length | 51986 (51986 bytes received) |
| sha256 | c3cf993df260096b9e5babe9615460b6b58dbc8b82f66f24eaebe13a3518cdb1 |

This is the same page version as the claimant's fetch (same Last-Modified, ETag "cb12-66195adca8180", length and sha256 as the-record-we-beat/RECORD.md).

Axes: the d = 7 table header is `m\n`, rows m = binary places, columns n = ternary places. Row m = 5, column n = 9 (counted by a parser in my scratch folder and by eye): `<td>73-<font color="purple">174</font></td>`, lower bound 73, upper bound 174 (purple = semidefinite upper bound per the page's introduction).

Notes on the page naming this cell:
- "The bound N(5,9,7) ≥ 69 follows by explicit construction ... 2011-06-11" (forum link, start=685).
- "The bounds N(7,6,7) ≥ 27, N(5,8,7) ≥ 39, N(2,9,7) ≥ 19, N(3,9,7) ≥ 30, N(5,9,7) ≥ 73, N(2,11,7) ≥ 77 are due to Oscar Sanchez." (no link, no date, no construction).

Introduction: the tables cover m > 0, n > 0 with m + n <= 14 (13 from the 1998 paper, 14 added for the Quiniela). Relations stated: upper bounds from N(m+1,n,d) <= 2N(m,n,d) and N(m,n+1,d) <= 3N(m,n,d); HTML comments in the d = 3 table use "2/3 of N(...)" and "N(b+2,t-1,d) >= N(b,t,d)". HTML comments near the d = 7 table: a contributor credit on N(10,4,7), an author credit on N(12,2,7), and a commented-out note on N(0,12,7) >= 54 (superseded by 60). None concerns N(5,9,7). The only commented-out literature reference (arXiv:2310.01883) sits in the d = 3 section.

## 2. Derived bounds

Computed by a script in my scratch folder from the lower bounds printed in the d = 7 and d = 8 tables:

```
lengthen from N(4,9,7)                                  source lower bound 48 -> 48
lengthen from N(5,8,7)                                  source lower bound 39 -> 39
shorten from N(6,9,7)/2                                 source outside the page's tables (m+n=15)
shorten from N(5,10,7)/3                                source outside the page's tables (m+n=15)
puncture from N(6,9,8)                                  source outside the page's tables (m+n=15)
puncture from N(5,10,8)                                 source outside the page's tables (m+n=15)
N(m+2,n-1,d)>=N(m,n,d) from N(3,10,7)                   source lower bound 57 -> 57
2/3 restriction from N(4,10,7)                          source lower bound 86 -> 58
same lengths, d=8 cell N(5,9,8) (N(m,n,d)>=N(m,n,d+1))  source lower bound 32 -> 32
chain a=1 b=1 from N(2,11,7)=77 -> 52
chain a=2 b=0 from N(3,11,7)=108 -> 48
chain a=3 b=1 from N(0,13,7)=162 -> 48
chain a=5 b=0 from N(0,14,7)=243 -> 32
max over sub-cells (repeated lengthening): 48
largest derived: 58
```

(The chain lines combine a uses of the 2/3 restriction and b uses of the two-binary-for-one-ternary relation; only some lines are shown, all are in my scratch folder.) The four shortening and puncturing sources have m + n = 15 and are outside the page's tables. Largest derived value: 58, from N(4,10,7) >= 86 by restricting one ternary place. 78 > 58.

## 3. Literature

- Forum post linked for N(5,9,7) >= 69 (free1x2.com, start=685): one curl request with a 30 s limit at 2026-12-07T20:53:18Z returned no response (curl exit 28, timeout, HTTP code 000). Not retried. The page itself gives its value as 69. The note crediting 73 has no link to open.
- Blog pages: the page links quinielandia blog pages only from the d = 3 and d = 5 sections; none for d = 7, so none opened.
- arXiv:2310.01883 (abstract 200, PDF 200): MILP upper bounds; its tables cover d = 3 and d = 4 only. Nothing for N(5,9,7).
- arXiv searches (each one request, sorted newest first, all HTTP 200, run 2026-12-07T20:54:02Z and 20:54:22Z): "mixed binary ternary codes" (10 results), "football pool" (13), "quiniela" (no results), "mixed binary/ternary" (74), "binary/ternary codes" (163, first 50 read), "mixed Hamming packing" (2), "\"mixed codes\"" (32). Papers from 2025-2026 on topic that I opened:
  - arXiv:2611.27637 (20 Nov 2026), QUBO benchmark problems from mixed Hamming packings (Naszvadi, Tukora, Kužel, Koniorczyk): 133 small instances with certified optima; the PDF text has no N(5,9,7) and no d = 7 length-14 instance.
  - arXiv:2504.01932, semidefinite lower bounds for covering codes: covering, not packing; nothing for this cell.
  - arXiv:2506.23860, mixed-alphabet Steiner systems: perfect/Steiner structures, no value for N(5,9,7).
  - arXiv:2611.19255 and arXiv:2604.03784: abstracts only; integer SDP and length-maximal codes, no mixed binary/ternary table values.
- No preprint found giving N(5,9,7) >= 74 or more.

## 4. V3R1T4S repository

- TROPHY_CASE.md on main (raw, HTTP 200, 31306 bytes): no row mentions mixed, ternary or 23codes.
- known-knowns/brouwer-mixed-binary-ternary-codes on main (contents API): HTTP 404; the known-knowns listing (89 entries) has no folder with mixed, ternary, brouwer or 23 in its name.
- Pull requests: all pages of open (532) and closed (772) via the API, 1304 PRs numbered 1 to 1364. Titles and bodies matching brouwer-mixed / 23codes / binary-ternary / N(5,9,7): only #1312 (open, N(3,11,3) >= 40824, another cell) and #1202 (closed, a q-ary cell). No PR claims N(5,9,7).
- Issue/PR search "N(5,9,7)": total_count 0; "brouwer-mixed": 1 (#1312). Code search returned 401 (requires authentication), not retried; the contents and PR checks above cover the main branch and all PRs.

## Problems found

None that affect novelty. Two sources could not be read: the 2011 forum post (timeout; its value, 69, is stated on the page and superseded by 73) and GitHub code search (401; covered by the contents and PR listings).

## Reasoning

M = 78 is strictly greater than the live table's lower bound 73, the older 69, every one-step derived value (largest 58), every value found in the 2025-2026 arXiv literature (none for this cell) and every claim in the V3R1T4S repository (none for this cell), and does not exceed the upper bound 174.

pass: true
