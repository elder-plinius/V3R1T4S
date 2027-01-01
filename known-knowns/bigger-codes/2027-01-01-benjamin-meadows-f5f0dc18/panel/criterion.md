# CRITERION verdict: constant-weight-codes, cell A(25,6,11)

context: fresh subagent started for the CRITERION role only; saw only the claim sheet, the package and public pages

verdict_utc: Fri Jan  1 12:20:53 UTC 2027

## Conditions in the success criterion

Read word by word from CLAIM.md, the criterion has these conditions:

1. An explicit list of M binary vectors.
2. The vectors are distinct.
3. Each has length n = 25.
4. Each has Hamming weight exactly w = 11.
5. All pairwise distances >= d, with d = 6 (even).
6. M strictly greater than the lower bound shown at verification time in the (25,6,11) cell of https://aeb.win.tue.nl/codes/Andw.html.
7. The mirror cell A(25,6,14) is also checked.
8. M strictly greater than any value for this cell in arXiv:2608.13906, arXiv:2607.19550 or any newer arXiv paper.
9. M not above the tabulated upper bound.

## Checks

### Conditions 1 to 5: independent all-pairs checker

My own script criterion_check.py (Python standard library, written in this folder without reading the package's checker) reads the file, skips `#` comment lines, requires 25 characters from {0,1} per line, converts each to an int, asserts popcount 11, asserts distinctness, then computes popcount(x ^ y) for every one of the M(M-1)/2 pairs (no sampling) and counts pairs below 6.

```
$ /opt/homebrew/bin/python3 -I criterion_check.py pkg/object/A-25-6-11-8905words.txt
sha256 f5f0dc18d4403cd36770d6e7ca41b495edb0fb9dda6dd04636020aa39284d747
comment_lines 1 word_lines 8905
M 8905 pairs 39645060 expected 39645060 min_distance 6 pairs_below_d 0
RESULT OK
3.75s user 0.01s system 98% cpu 3.815 total
```

The one comment line is `# lineage: MEA-25-6-11-8882`. Conditions 1 to 5 hold: 8905 distinct words, length 25, weight 11, minimum distance exactly 6.

### Conditions 6 and 9: Brouwer's table, one plain curl

```
$ date -u +%Y-%m-%dT%H:%M:%SZ
2027-01-01T12:20:06Z
$ curl -sS -D fetched/andw.headers -o fetched/Andw.html -w 'http=%{http_code}\n' https://aeb.win.tue.nl/codes/Andw.html
http=200
date: Fri, 01 Jan 2027 12:20:07 GMT
content-length: 134617
last-modified: Tue, 29 Dec 2026 18:43:25 GMT
etag: "20dd9-663ca2a60bd9b"
cef981d8ded2d2444e625c9f0a1cbc010db4782a8d43f75e1d7debe6ba07cd55  fetched/Andw.html
<td><a href="cwc/d6/a25.6.11.8867H">8867</a><sup>Mea</sup>-24630</td>
```

Row position, parsed from the "Bounds on A(n,6,w)" table (header n\w 4 ... 14; row 25 has cells for w = 4 to 12):

```
['25', '50s', '210s', '700s-800', '1900s-2428', '2656Kr-5581', '4317Kr-12620', '6600BHLO-19037', '8867Mea-24630', '9915Piv-30587']
```

The eighth value cell is w = 11: lower bound 8867 (label Mea), upper bound 24630. My fetch has the same sha256, ETag and Last-Modified as the fetch recorded in pkg/the-record-we-beat/RECORD.md, so the cell did not change between the package's fetch and mine. 8905 > 8867 (margin 38) and 8905 <= 24630. Conditions 6 and 9 hold.

### Condition 7: mirror cell A(25,6,14)

The table lists only w <= n/2 (row 25 stops at w = 12), so A(25,6,14) has no separate cell; it equals A(25,6,11) by complementing every word (complement preserves pairwise distance and maps weight 11 to 14). No larger value exists for the mirror cell on the page. Condition 7 holds.

### Condition 8: arXiv papers

Each abstract page fetched once:

```
2607.19550 http=200
2608.13906 http=200
== 2607.19550
title: New lower bounds for binary constant-weight codes: $A(23,6,10)\geq 2979$ and $A(24,6,10)\geq 4214$
authors: ['Lysenstoeen, Christian']
abstract: ... We construct explicit codes proving A(23,6,10)>=2979 and A(24,6,10)>=4214 ... We also obtain A(23,6,11)>=3539 and A(24,6,8)>=1855. All four bounds are now listed in Brouwer's online table. ...
== 2608.13906
title: New lower bounds for constant-weight codes via seeded bit-swap tabu search
authors: ['Echols, William']
abstract: ... we found 124 new constructions that improve existing lower bounds for A(n,d,w). As a corollary of stronger bounds on A(n,8,8) for n in {32,33,34,37} ...
mentions 25,6,11 / 8905 / 8867 in page: []  (both pages)
```

- arXiv:2607.19550: confirmed from the abstract that its cells are n = 23 and 24 only; it has no A(25,6,11) value.
- arXiv:2608.13906: the abstract does not list its 124 cells, so I could not confirm from the paper itself whether A(25,6,11) is among them. Indirect evidence: the table's reference list credits "E: William Echols, arXiv:2608.13906 (with 126 new codes)" and "L: Christian Lysenstoen ... arXiv:2607.19550", and the cell now reads 8867 (Mea). The table keeps the best known lower bound, so any value from either paper for this cell is at most 8867, below 8905.
- Newer arXiv papers: one arXiv API query (title/abstract search "constant weight" AND codes, newest first, 25 results) listed papers up to 2026-12-30. Two are lower-bound papers (2611.24958, "Thirteen Improved Binary Constant-Weight Codes ..."; 2610.24025, "New lower bounds ... from prescribed-automorphism search ..."); neither abstract mentions (25,6,11). I did not read their full texts. Both predate the table's Last-Modified date of 2026-12-29. The only listed paper newer than that date is 2612.48149 (2026-12-30), a classification of diameter-perfect codes, not a lower-bound paper.

Condition 8: holds for 2607.19550 directly; for 2608.13906 and newer papers it holds on the evidence above (table incorporation plus abstracts), not on a full-text read.

### README scope

- "## What" states the object, sha256 prefix, size, length, weight, distance 6, complement cell, lower bound 8867, upper bound 24630 and the fetch time; all of that I verified. Its further sentence about pull requests #1624/#1612 (8894, 8892) in the venue repository is outside the success criterion and I did not verify it, so it is left out of my confirmed_scope.
- "## Not claimed" disclaims optimality, a second cell beyond the complement, method novelty, an end-to-end replay of the search, and maximality. It does not overclaim. It states plainly that no replay was run.
- One object (object/A-25-6-11-8905words.txt, the only file under object/) and one cell (A(25,6,11) with its complement). INDEX.csv has one row matching the sha256 I computed.
- Null model: the comparison point is the table's current lower bound, itself a recent search result (8867, up from Smith's 8817 before 2026-12-28); the object exceeds it by 38 and sits far below the upper bound 24630, so no sign of a checker bug or an upper-bound violation.

confirmed_scope: The file object/A-25-6-11-8905words.txt (sha256 f5f0dc18...) is a list of 8905 distinct binary words of length 25, each of weight 11, with minimum Hamming distance 6 (so A(25,6,14) >= 8905 by complement), which exceeds the lower bound 8867 and does not exceed the upper bound 24630 of the A(25,6,11) cell as recorded in https://aeb.win.tue.nl/codes/Andw.html fetched at 2027-01-01T12:20:06Z (Last-Modified 29 Dec 2026 18:43:25 GMT).

## Reasoning

Every literal condition of the success criterion checks out on my own run and my own fetch: all 39645060 pairs were computed and none is below distance 6, the weight and distinctness asserts passed, and the live table cell reads 8867-24630, the same page bytes the package recorded. The one condition I cannot close completely is "strictly greater than any value in arXiv:2608.13906 or any newer arXiv paper", because the Echols abstract does not list its cells and I did not read full texts. The table explicitly incorporates that paper and Lysenstoen's, and the cell's current value (8867) is below the claim, so a larger value from those papers would have to have been dropped by the table, which is not its practice. I judge this sufficient for the criterion as written. The win is not subsumed: no source I could read shows a value of 8905 or more for this cell. The improvement is over the same contributor's own 8867-word code, which does not change whether the criterion is met. My confirmed_scope narrows the README's "What" by dropping the pull-request comparison, which I did not check.

pass: true
