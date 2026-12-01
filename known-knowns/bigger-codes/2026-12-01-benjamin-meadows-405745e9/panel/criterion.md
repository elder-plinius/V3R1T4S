# CRITERION verdict: constant-weight-codes, cell A(21,6,7)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T05:11:29Z

## 1. Bank entry, compared by program

- Fetched https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json once at 2026-12-01T05:09:05Z: HTTP 200, sha256 7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2.
- One entry with id constant-weight-codes. A script in my scratch folder compared its fields with the two quoted texts in my brief:
  - success_criterion identical: True (582 characters both)
  - verification_method identical: True (413 characters both)

## 2. Own all-pairs check (written from the verification method before I read verify-it-yourself/)

My script stores each word as a Python int, asserts popcount == 7 for each, asserts all are distinct, and computes popcount(x ^ y) for every pair. Output on object/A-21-6-7-571words.txt:

```
sha256 405745e9256ffb24d9660c3a50529c1b4775f96b671c349d13a27e42aa66d43c
header lines 1 trailing newline True
M 571
pairs 162735 min distance 6 hist [(6, 27734), (8, 36766), (10, 69192), (12, 23654), (14, 5389)]
all weights 7 distinct True mind>=d True
complement weight 14 distances preserved 6
```

Mutation check of my checker: a copy in my scratch folder with word 2 set to distance 2 from word 1 gave `min distance 2` and `mind>=d False`, so the checker does go red. Only after my own check did I read verify-it-yourself/. I ran check_cw.py read-only. It printed the same sha256, the same distance distribution, minimum distance 6, and `PASS`. I did not run planted_bugs.py because it writes outside my scratch folder.

## 3. The table cell, its mirror, and the upper bound

- Fetched https://aeb.win.tue.nl/codes/Andw.html once at 2026-12-01T05:09:06Z: HTTP 200, Last-Modified Mon, 30 Nov 2026 16:59:23 GMT, ETag "1feb5-6618154ef9d4e", Content-Length 130741, sha256 eec97e7cc0cbdca4359f3cd4a1ff7134e5b1db053826167b2622ecb3fdfcb4ef. These values match the-record-we-beat/RECORD.md exactly, so the table was unchanged between the claimant's fetch and mine.
- Section "Bounds on A(n,6,w)", row n = 21, fourth cell (w = 7): `<td><a href="cwc/d6/i21.7">570</a><sup>sb</sup>-828</td>`. Lower bound 570, upper bound 828.
- Mirror cell A(21,6,14): row 21 has exactly seven cells, for w = 4..10 (w <= n/2), so the mirror is not printed separately and A(21,6,14) = A(21,6,7) applies. My check confirms that the complemented code has weight 14 and minimum distance 6.
- d = 6 is even. 571 > 570 (strict, margin 1), and 571 <= 828.
- The table prints the upper bound 828 for d = 6. I also computed the Johnson recursion A(n,d,w) <= floor(n/w * A(n-1,d,w-1)) myself and got 828, the same value.
- Legend text on the page: "sb: shortened code (from code of length n+1 and weight w), using explicit inspection." and "Unmarked upper bounds (for n ≤ 28) are taken from AVZ: Erik Agrell, Alexander Vardy & Kenneth Zeger, ... IEEE Trans. Inform. Theory 46 (2000) 2373-2395." The README's description of both labels is accurate.

## 3b. arXiv papers named in the criterion, and newer ones

- arXiv:2608.13906 (Echols), HTML full text, HTTP 200. I parsed Table 1 by program and got 124 (n,d,w) rows, matching "124 improved cells". The only n = 21 row is (21,6,5) 108 to 109. There is no (21,6,7) or (21,6,14) row.
- arXiv:2607.19550 (Lysenstoeen), abstract and HTML full text, HTTP 200. Its cells are A(23,6,10), A(24,6,10), A(23,6,11) and A(24,6,8). Neither the math alt-texts nor the text mention any A(21,...) cell.
- Newer papers: I ran one arXiv API query (https export endpoint, HTTP 200, 2026-12-01T05:10:24Z) for "constant weight codes" / "constant-weight code" in abstract or title, sorted by date. It returned these candidates after 2608.13906:
  - 2610.24025: cells A(27..29,6,w) only.
  - 2611.24958: thirteen cells. I parsed the table from its HTML: (16,4,7), (20,4,5), (25,4,6), (29,4,5), (29,6,5), (36,4,5), (38,4,5), (39,4,5), (44,4,5), (54,4,5), (55,4,5), (60,4,5), (62,4,5). None is (21,6,7).
  - 2611.03682: kissing numbers via A(n,8,8).
  - 2611.00173: an upper bound for A(19,6,8).
  None gives a value for A(21,6,7) or A(21,6,14). Limitation: this was one keyword query, not a full-text search of all of arXiv.

## 4. Package statements checked

- Scope sentence (first paragraph under "## What"): 571 distinct words, length 21, weight 7, minimum distance 6, complement cell A(21,6,14), exceeds 570, does not exceed 828, against the table as recorded in RECORD.md. Every part is confirmed above, and the sentence claims nothing beyond it.
- "162735 pairs": confirmed.
- Start code: fetched https://aeb.win.tue.nl/codes/cwc/d6/a22.6.7.759 once, HTTP 200, sha256 eaaf418526f3cf15c71347e1fd51c28efefb5f04ccf18531b4ebc4384effcf1a (matches RECORD.md and RUN_IT_YOURSELF.md), Last-Modified Wed, 24 Feb 2010 20:54:26 GMT. It has 759 words of length 22 and weight 7. Shortened at position 2 (0-indexed, words with 0 there) it gives 570 words, as stated. 395 of them are in the object, matching "shares 395 of its 571 words with the start code". The table lists this code under A(22,6,7) with label G, as stated.
- The table's 570 lower bound links to cwc/d6/i21.7. That file is an orbit/group description (HTTP 200), as the credits and HOW_WE_FOUND_IT.md say. I did not expand it, and the criterion does not require it.
- Credits:
  - Table: A. E. Brouwer.
  - Start code: named by URL and label G. The table names no individual author for it.
  - Table entry 570: label sb, no author named on the page, credited as such.
  - Method: Rosin, arXiv:2603.00174 ("Automated Discovery of Improved Constant Weight Binary Codes", Christopher D. Rosin, HTTP 200, abstract describes the bit-swap tabu search). how-we-built-it/LICENSE-CWBC is an MIT licence, copyright Christopher Rosin. Echols, arXiv:2608.13906, credited for the seeded variant.
  - Lysenstoen is spelled "Lysenstøen" in the credits and "Lysenstoen" in the body, a transliteration of the arXiv spelling; not material.
- "Not claimed" excludes optimality, maximality, a new method and a symmetry group, and states that the code is not yet in the table. At my fetch the table was byte-identical and still showed 570.
- I grepped the package for "solved", "first ever", "breakthrough", "world record", "unprecedented" and "first to". There are no hits; the only match for the wider pattern was "novelty" in HOW_WE_FOUND_IT.md, in a reference to a review.
- Not checked by me (outside this role): byte-for-byte reproduction by how-we-built-it/rebuild.sh, and the run counts and CPU times in HOW_WE_FOUND_IT.md (labelled "contributor text, unverified"). These are records of process, not part of the criterion.

## Problems found

None material. One minor point: HOW_WE_FOUND_IT.md refers to "The novelty review in panel/", and no panel/ folder is in the package at review time. This does not affect the claim.

## Reasoning

The object is an explicit list of M = 571 distinct binary vectors of length 21 and weight 7, with all 162735 pairwise distances >= 6 (d even). I verified this with an independent popcount script that a mutation check shows can fail. 571 is strictly greater than the lower bound 570 in the live (n,d,w) = (21,6,7) cell of Andw.html. The mirror A(21,6,14) is the same cell. 571 does not exceed the tabulated upper bound 828, which equals the Johnson recursion value. Neither Echols, nor Lysenstoen, nor any newer arXiv paper I found lists a value for this cell. The bank's criterion and verification text match my brief character for character. The package's scope sentence and stated facts match the object and the live pages, the required authors are credited, and no overstated wording is used.

pass: true
