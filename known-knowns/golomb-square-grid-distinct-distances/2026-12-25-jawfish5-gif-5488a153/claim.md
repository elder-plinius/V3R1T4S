# Claim: A193838(20) <= 32

Submission id: 2026-12-25-jawfish5-gif-5488a153
Target family: golomb-square-grid-distinct-distances
Cell: A193838(20) (one cell only)

## Exact claim

There exist 20 distinct points of Z^2 that lie in some 32 x 32 grid of lattice points and whose C(20,2) = 190 mutual Euclidean distances are pairwise distinct. Therefore A193838(20) <= 32.

Witness: object/A193838_20_k32.txt (sha256 5488a15359d42d84e67256bcde5adaa46e55dd04f2e744f591356ae068c953c5), 20 points in canonical position (min x = 0, min y = 0):

```
    0 4
    0 15
    0 17
    0 21
    1 1
    1 10
    4 7
    9 0
    9 10
    11 28
    12 27
    14 6
    22 22
    25 10
    27 30
    29 4
    29 22
    29 25
    31 0
    31 31
```

The bounding box is x in 0..31 and y in 0..31, so max(x) - min(x) + 1 = 32 and max(y) - min(y) + 1 = 32: the grid side is 32, not 31 (the off-by-one trap named in the record table).

## Criterion (frozen from the record table)

From known-unknowns/record-tables/golomb-square-grid-distinct-distances.md, "What counts as a win":

> (A) n distinct integer points (15 <= n <= 26) with coordinates in {0,...,k-1}^2 whose C(n,2) squared distances are pairwise distinct (exact integers), where k is STRICTLY LESS (direction: min) than the best known upper bound for a(n) at verification time. That bound is the minimum over the live OEIS A193838 and A271490 pages (comments, links and history), the bounding boxes of the solutions in the AZsPCs Point Packing final report, and a fresh check.

And "How a win is checked":

> Translate the points so the minimum coordinates are 0; the grid size is max(coordinate range) + 1. Compute all squared distances with integers and check that there are no duplicates. [...] Re-fetch the OEIS pages.

Checklist against the criterion:

| Requirement | Witness |
|---|---|
| 15 <= n <= 26 | n = 20 |
| exactly n distinct integer points | 20 points, all distinct (checked by both verifiers) |
| canonical translation, min x = min y = 0 | yes |
| grid size max(range) + 1 = k | 32 |
| all C(n,2) squared distances pairwise distinct, exact integers | 190 pairs, 190 distinct values |
| k strictly less than live best known upper bound | 32 < 33 |

## Baseline comparison (live, Dec 25, 2026)

- OEIS A193838 comments: "Upper bounds for a(14) to a(26): 18, 21, 24, 26, 28, 29, 33, 36, 37, 40, 43, 46, 49. These have been obtained from the results of the Al Zimmermann competition. - Dmitry Kamenetsky, Apr 23 2021". The position for a(20) in that list is 33. The later comment "Upper bounds for a(15) to a(18): 20, 22, 24, 27. - Fausto A. C. Cariboni, Jul 16 2022" covers only n = 15..18.
- OEIS A193838 data lists exact terms only for n = 1..14 (1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 13, 15, 16, 18). Latest revision #87 (Sean A. Irvine, Sat May 30 16:40:35 EDT 2026) changes only a link.
- OEIS A271490 is the inverse sequence ("Size of largest subset of points of n X n grid such that no two points are at the same distance"), data for n = 1..17 only, and gives no separate bound for this cell. Latest revision #59 (Michael De Vlieger, Mon Jul 13 15:53:19 EDT 2026) is a status change.
- AZsPCs Point Packing final report: the best 20-point solution has bounding box 30 x 33, grid side 33, with all distances distinct.
- V3R1T4S record table: a(20) <= 33 (Kamenetsky 2021, from the 2009 contest).
- elder-plinius/V3R1T4S pull requests: 0 competing claims on this target.

Live best known upper bound U_live(20) = 33. The witness gives k = 32 < 33, an improvement of 1.

## Verification

verify-it-yourself/verify_py.py (pure Python, standard library only) and verify-it-yourself/verify_c.c (standalone C11) independently parse the file, check the point count, distinctness, canonical position, coordinate range, bounding box, pairwise distinct squared distances with exact integers, and k < U. Run both through verify-it-yourself/run_checks.sh.

## Status

CONFIRMED_SOLUTION by the completed three-skeptic panel (panel/criterion.md, panel/reproduce.md, panel/novelty.md, panel/gate.md; 3/3 pass: true).
