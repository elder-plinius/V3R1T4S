# Claim: A193838(21) <= 35

Submission id: 2026-12-25-jawfish5-gif-9ef4ec30
Target family: golomb-square-grid-distinct-distances
Cell: A193838(21) (one cell only)

## Exact claim

There exist 21 distinct points of Z^2 that lie in some 35 x 35 grid of lattice points and whose C(21,2) = 210 mutual Euclidean distances are pairwise distinct. Therefore A193838(21) <= 35.

Witness: object/A193838_21_k35.txt (sha256 9ef4ec30dfe0ba456e1b14823672d55acd338bdc29b50d774f6d19e1c7f7a6d4), 21 points in canonical position (min x = 0, min y = 0):

```
    0 4
    1 0
    5 0
    5 34
    7 34
    8 28
    11 9
    12 31
    13 4
    14 34
    22 19
    23 12
    26 32
    27 32
    28 34
    29 0
    30 1
    32 24
    33 15
    34 18
    34 34
```

The bounding box is x in 0..34 and y in 0..34, so max(x) - min(x) + 1 = 35 and max(y) - min(y) + 1 = 35: the grid side is 35, not 34 (the off-by-one trap named in the record table).

## Criterion (frozen from the record table)

From known-unknowns/record-tables/golomb-square-grid-distinct-distances.md, "What counts as a win":

> (A) n distinct integer points (15 <= n <= 26) with coordinates in {0,...,k-1}^2 whose C(n,2) squared distances are pairwise distinct (exact integers), where k is STRICTLY LESS (direction: min) than the best known upper bound for a(n) at verification time. That bound is the minimum over the live OEIS A193838 and A271490 pages (comments, links and history), the bounding boxes of the solutions in the AZsPCs Point Packing final report, and a fresh check.

And "How a win is checked":

> Translate the points so the minimum coordinates are 0; the grid size is max(coordinate range) + 1. Compute all squared distances with integers and check that there are no duplicates. [...] Re-fetch the OEIS pages.

Checklist against the criterion:

| Requirement | Witness |
|---|---|
| 15 <= n <= 26 | n = 21 |
| exactly n distinct integer points | 21 points, all distinct (checked by both verifiers) |
| canonical translation, min x = min y = 0 | yes |
| grid size max(range) + 1 = k | 35 |
| all C(n,2) squared distances pairwise distinct, exact integers | 210 pairs, 210 distinct values |
| k strictly less than live best known upper bound | 35 < 36 |

## Baseline comparison (live, Dec 25, 2026)

- OEIS A193838 comments: "Upper bounds for a(14) to a(26): 18, 21, 24, 26, 28, 29, 33, 36, 37, 40, 43, 46, 49. These have been obtained from the results of the Al Zimmermann competition. - Dmitry Kamenetsky, Apr 23 2021". The position for a(21) in that list is 36. The later comment "Upper bounds for a(15) to a(18): 20, 22, 24, 27. - Fausto A. C. Cariboni, Jul 16 2022" covers only n = 15..18.
- OEIS A193838 data lists exact terms only for n = 1..14 (1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 13, 15, 16, 18). Latest revision #87 (Sean A. Irvine, Sat May 30 16:40:35 EDT 2026) changes only a link.
- OEIS A271490 is the inverse sequence ("Size of largest subset of points of n X n grid such that no two points are at the same distance"), data for n = 1..17 only, and gives no separate bound for this cell. Latest revision #59 (Michael De Vlieger, Mon Jul 13 15:53:19 EDT 2026) is a status change.
- AZsPCs Point Packing final report: the best 21-point solution has bounding box 35 x 36, grid side 36, with all distances distinct.
- V3R1T4S record table: a(21) <= 36 (Kamenetsky 2021, from the 2009 contest).
- elder-plinius/V3R1T4S pull requests: 0 competing claims on this target.

Live best known upper bound U_live(21) = 36. The witness gives k = 35 < 36, an improvement of 1.

## Verification

verify-it-yourself/verify_py.py (pure Python, standard library only) and verify-it-yourself/verify_c.c (standalone C11) independently parse the file, check the point count, distinctness, canonical position, coordinate range, bounding box, pairwise distinct squared distances with exact integers, and k < U. Run both through verify-it-yourself/run_checks.sh.

## Status

CONFIRMED_SOLUTION by the completed three-skeptic panel (panel/criterion.md, panel/reproduce.md, panel/novelty.md, panel/gate.md; 3/3 pass: true).
