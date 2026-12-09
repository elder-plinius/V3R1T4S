# NOVELTY verdict: constant-weight-codes, cell A(75,14,8)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-09T04:55:57Z

## Claim under review

object/A-75-14-8-90words.txt, sha256 `9d56aa59979d93cae097e251afba0cebe318fb69c5db8c31bfda07ce25c522d1` (computed with `shasum -a 256`), claimed A(75,14,8) >= 90 (equivalently A(75,14,67) >= 90).

My own checker (my scratch folder, cwcheck.py, written from the definition before I looked at verify-it-yourself/; I did not use the claimant's checker for any number here) reports for the object: `{'n': 75, 'M': 90, 'distinct': 90, 'weights': [8], 'mindist': 14}`.

## 1. Brouwer's table

One plain curl request, 2026-12-09T04:48:03Z (my `date -u` just before the request):

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/Andw.html |
| HTTP status | 200 |
| Date | Wed, 09 Dec 2026 04:48:04 GMT |
| Last-Modified | Tue, 08 Dec 2026 21:24:43 GMT |
| Content-Length | 132066 (file on disk 132066 bytes) |
| sha256 | de1fe0c4a61df840f7c41df6d860253e4c6d3a2fefd785ebbdb7bf1f27382973 |

This matches the page snapshot recorded in the-record-we-beat/RECORD.md (same sha256 and Last-Modified).

"Values of A(n,14,8)", n = 61 to 76, read from the page source:

```
<td>57-61</td><td><a href="cwc/d14/a62.14.8.58">58</a><sup>Sa</sup>-62</td><td>63.</td><td>72.</td>
<td>-73</td><td>-74</td><td>-75</td><td>-76</td>
<td><a href="cwc/d14/a69.14.8.77">77</a>.<sup>Bo</sup></td>
<td>-78</td><td>80<sup>s</sup>-87</td><td>89-90</td>
<td>-91</td><td>-92</td><td>-93</td><td>-95</td>
```

So the cell n = 75 is `-93`: no lower bound of its own, upper bound 93. The mirror cell A(75,14,67) is not printed (the d = 14 overview table stops at n = 32 and w = 16). The page states nothing for A(n,14,7) or A(n,14,9) at n = 74 to 76 (the only weight-9 notes in this section are A(37,14,9) = 37, A(36,14,9) = 28 and A(65,14,9) = 520).

Notes in the d = 14 section relevant here: A(57,14,8) = 57 from PG(2,7); A(64,14,8) from AG(2,8) with points as coordinate positions; "We have 89 ≤ A(72,14,8) ≤ 90, where the lower bound follows by deleting the points of one line from AG(2,9), and removing a point from the eight lines parallel to it." In the d = 16 section: A(73,16,9) = 73 from PG(2,8), A(78,16,9) = 78 from PG(2,9) minus a Baer subplane, A(81,16,9) = 90 from AG(2,9), A(63,16,9) = 63, A(99,16,9) = 132 and A(135,22,12) = 135 from Mathon's elliptic semiplane.

Reference labels in the cells n = 61 to 76: Sa (Ankan Sadhu, email 2026-07-25), Bo (Jordan Boisclair, emails 2026-08-22, 2026-08-30, 2026-11-20), s (shortened code), SHP (D.H. Smith, L.A. Hughes, S. Perkins, Electronic J. Combin. 13 (2006) #A2), MS (R. Montemanni, D.H. Smith, IEEE Trans. Inform. Theory 55 (2009)). None of them gives a value at n = 75.

Largest value the page gives for A(75,14,8) by monotonicity in n: 89 (from A(72,14,8) >= 89; no larger lower bound is listed for n <= 75). Same for A(75,14,67).

## 2. arXiv

- arXiv:2608.13906 (Echols, abs page 200, v1 only, PDF 200): Table 1 lists 124 cells; the only d = 14 rows are (29,14,13), (30,14,13), (34,14,14), (38,14,14). No row for (75,14,8) or (75,14,67).
- arXiv:2607.19550 (Lysenstoen, abs page 200, v1 only, PDF 200): only d = 6 cells (A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8)). Nothing for this cell.
- arXiv API searches (all HTTP 200) for "constant weight code(s)" / "constant-weight code(s)" (93 results), "partial linear spaces" (18), "packing number" (168), "packing designs" (14), "elliptic semiplane" (4), "constant weight" AND "lower bound" (41), and three further phrase searches with 0 to 7 results. Papers from 2025 to 2026 that list constant-weight code values and that I read as text: arXiv:2603.00174 (Rosin), arXiv:2610.24025 (prescribed-automorphism search), arXiv:2611.24958 (thirteen improved codes with cyclic orbit certificates), arXiv:2610.10973 (G-invariant Erdős–Hanani). Searching their text for n = 72 to 76 with d = 14 or 16 found no value for this cell (the only hit on "75" is an unrelated quantum-code count in arXiv:2610.24025).

## 3. The V3R1T4S repository

- TROPHY_CASE.md on main (HTTP 200): no row for A(75,14,8) or any other d = 14 weight-8 cell.
- known-knowns/constant-weight-codes/ on main (API listing, 200): 10 folders, all dated 2026-10-18 by one other contributor; their README titles name A(33,14,14), A(29,6,11), A(29,6,13), A(29,6,14), A(35,14,14), A(35,12,12), A(45,8,7), A(29,6,12), A(27,8,10), A(36,12,12). None is this cell. known-knowns/bigger-codes/codes/ (30 files): only one d = 14 file, A28_8_14_6359.txt, unrelated.
- GitHub issue search in the repository for "A(75,14,8)" (pull requests) and for "75,14,8" (all issues and pull requests, open and closed): one result each, #1368 (open), "[claim] constant-weight-codes: A(76,14,8) >= 90 (table 89 by padding)". A search for "14,8)" with "constant-weight" returned 0.

The 90-word code of #1368 (raw file object/A-76-14-8-90words.txt on the pull request's head branch, HTTP 200, sha256 `402e8f63009c9fca24981af86feb8a318a1971841f386035bf914fbd66f644f6`) checks as `{'n': 76, 'M': 90, 'distinct': 90, 'weights': [8], 'mindist': 14}` with my checker. Shortened at each of its 76 coordinates (my scratch folder, derive.py):

```
#1368 code: n=76 M=90; shortening (keep 0s) max=87; words with a 1 there (weight 7 after deletion) max=10
#1368 coordinate degrees: min 3 max 10, zero-degree coords 0
```

So the #1368 code gives at most 87 at (75,14,8) by shortening (it has no all-zero coordinate, so it does not give 90 at length 75). The words with a 1 at a coordinate give weight 7, a different cell. This is an open claim by the same contributor, not a published value.

## 4. Derived codes

(a) Hosted codes. The d = 14 section links 11 weight-8 codes of length at most 75; each was downloaded once (all HTTP 200) and checked with my checker: 39-8-14-10.cod (10), 41-8-14-11.cod (11), 42-8-14-12.cod (12), 44-8-14-13.cod (13), 45-8-14-15.cod (15), 46-8-14-17.cod (17), 47-8-14-18.cod (18), 48-8-14-19.cod (19), a51.14.8.26 (26), a62.14.8.58 (58), a69.14.8.77 (77); every one has weight 8 and minimum distance 14 as listed. Appending zero coordinates to length 75 gives at most 77. The page hosts no code of weight 7 at length <= 74, of weight 9 at length 76, or of weight 8 at length 76. A weight-7 code with d = 14 is a set of disjoint 7-sets, so A(74,14,7) = 10, and lengthening with a 1 coordinate gives 10.

(b) The page's constructions, computed by my scratch-folder program derive.py (PG(2,9) and AG(2,9) built over GF(9) = GF(3)[i], incidence asserted: 91 lines of 10, any two meeting in one point; AG(2,9) = 81 points and 90 lines of 9).

- AG(2,9), A(81,16,9) = 90, at length 75. Delete a set D of 6 points (or more, then pad with zeros). A line keeps a weight-8 word (any 8 of its remaining points; pairwise intersections stay <= 1) exactly when it contains at most one point of D. Any two points of D lie on a common line, so at least one line is lost: at most 89 for every D. 89 is reached when D is 6 points of one line. Program output: 6 points of one line give 89; 5 collinear points plus one other give 84; the best of 20,000 random 6-sets gives 84.
- PG(2,9) at length 75 (delete 16 points; a line keeps a word when it loses at most 2 of its 10 points). Some line holds 3 or more points of D, since an arc in PG(2,9) has at most 10 points. If exactly one line l held 3 or more, let l hold t points of D and s = 16 - t lie off l. For one off point P, every other off point lies on a line through P meeting l outside D, with at most one off point per line, so s - 1 <= 10 - t, that is 16 <= 11, impossible. So at least two lines are lost: at most 89 (the program's local search, 30 restarts, also reaches 89 and no more; deleting a line plus 6 points of a second line gives 89). This covers AG(2,9) with any further point deletions.
- One-word extension of the 89-word AG(2,9) code at length 75, for all 84 choices of the 6 deleted points on one line, letting the dropped point on each of the 35 nine-point lines be chosen freely. Exhaustive backtracking found no compatible 90th word in any of the 84 cases. Mutation check: the same search with the constraint on the 54 fixed 8-point lines loosened from <= 1 to <= 2 finds a word in all 84 cases, so the search is not empty by construction.
- PG(2,8) (A(73,16,9) = 73): 73 lines of 9, truncated to 8 and padded with 2 zeros: 73. AG(2,8) (A(64,14,8) = 72), padded with 11 zeros: 72. PG(2,7) (A(57,14,8) = 57): 57. PG(2,9) minus a Baer subplane (A(78,16,9) = 78; subplane of 13 points built over GF(3), 78 lines of 9 asserted): deleting 3 points, best found 78 (achieved when no two deleted points share a 9-point line). A(65,14,9) = 520 from S(3,9,65): the 72 blocks through a point give A(64,14,8) >= 72, padded: 72.

(c) Other derivations. The Johnson-type bound floor(75/8 * floor(74/7)) printed by my program is 93, equal to the table's upper bound. Zeroing one 1 in each word of a (n,16,9) code gives a (n,14,8) code, so A(75,14,8) >= A(75,16,9); the page lists no value for A(75,16,9), and the nearest listed values at n <= 75 (A(73,16,9) = 73) give 73. Shortening the 89-word A(72,14,8) code is not needed, since padding already gives 89. Not examined: deleting about 24 or 60 points from Mathon's elliptic-semiplane codes (A(99,16,9) = 132, A(135,22,12) = 135). The page hosts neither code, and getting a length-75 code from them would be an optimization over point deletions rather than a trivial derivation. No published value comes from them for this cell.

Largest value found or derived from published values and hosted codes: 89. The open claim #1368 (length 76) gives at most 87 at this cell by shortening.

## Problems found

None. The README's statement that the table gives 89 for this cell matches the live page I fetched, which has the same sha256 as the claimant's fetch. The README's statement that Echols and Lysenstoen list no value for this cell is confirmed.

## Reasoning

M = 90 is strictly greater than 89, the largest value the table implies (by monotonicity from A(72,14,8) >= 89). It is greater than every value I derived from hosted codes and from the page's constructions (AG(2,9), PG(2,9), PG(2,8), AG(2,8), PG(2,7), PG(2,9) minus a Baer subplane, S(3,9,65)), all of which give at most 89. For AG(2,9) and PG(2,9) the bound 89 holds by proof, not only by search. It is greater than anything in arXiv:2608.13906, arXiv:2607.19550 and the newer arXiv papers I found. It does not exceed the upper bound 93. No earlier claim on this cell exists in the V3R1T4S repository. The open claim #1368 by the same contributor gives at most 87 at this cell by shortening, so the 90-word length-75 code is not a trivial consequence of it either.

pass: true
