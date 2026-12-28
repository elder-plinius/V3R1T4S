# Distinct distances in a lattice square (Erdos-Guy Golomb square): A193838(20) <= 32, beating the live upper bound A193838(20) <= 33

Submission id: 2026-12-25-jawfish5-gif-5488a153
Target family: golomb-square-grid-distinct-distances
Claim type: main win (A), one cell only: A193838(20) <= 32
Status: CONFIRMED_SOLUTION. The completed three-skeptic panel is recorded in panel/criterion.md, panel/reproduce.md, panel/novelty.md and panel/gate.md; all three independent skeptics returned pass: true (3/3), and panel/gate.md records status: CONFIRMED_SOLUTION.

## What

Claimed scope (one cell only):

> Main win (A), one cell: object/A193838_20_k32.txt lists 20 distinct integer points in canonical position (min x = 0, min y = 0) whose bounding box is 32 x 32, so they fit in the 32 x 32 grid, and whose 190 squared Euclidean distances are pairwise distinct, which shows A193838(20) <= 32, strictly below the live best known upper bound A193838(20) <= 33; this is an upper bound, not an exact value of A193838(20).

A193838(n) is the smallest k such that n points can be chosen from the k x k grid of lattice points with all mutual distances distinct. The live OEIS A193838 comments give A193838(20) <= 33 (Dmitry Kamenetsky, Apr 23 2021, from Al Zimmermann's 2009 Point Packing contest), and the 20-point solution shown in the contest final report has bounding box 30 x 33. The witness fits 20 points in the 32 x 32 grid, one smaller.

- Witness: object/A193838_20_k32.txt, 20 lines, each two decimal integers x y (sha256 5488a15359d42d84e67256bcde5adaa46e55dd04f2e744f591356ae068c953c5).
- Points:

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

## Panel

Completed. The three independent skeptics each returned `pass: true` (3/3): `panel/criterion.md` (CRITERION), `panel/reproduce.md` (REPRODUCE) and `panel/novelty.md` (NOVELTY). The honesty gate `panel/gate.md` records `status: CONFIRMED_SOLUTION`.

Confirmed scope, quoted verbatim from `panel/gate.md`:

> confirmed_scope: Main win (criterion A) on the single cell A193838(20) only: object/A193838_20_k32.txt gives 20 distinct integer points in {0,...,31}^2 (a 32 x 32 lattice grid) whose 190 pairwise squared Euclidean distances are all distinct, establishing the upper bound A193838(20) <= 32, strictly improving the live upper bound 33 (OEIS A193838 / AZsPCs 2009); this is an upper bound only and does not establish the exact value of A193838(20).

## Check it yourself

From this folder, in a fresh shell:

```sh
bash verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Rough laptop time: under 5 seconds. The script checks SHA256SUMS, compiles verify-it-yourself/verify_c.c into a temporary folder, runs the independent C11 and pure-Python verifiers on the witness, runs calibration baselines (the exact a(14) = 18 configuration and the previously known 20-point configuration in the 33 x 33 grid), runs four tightened negative controls on both verifiers (duplicate point, duplicate squared distance, out-of-bounds coordinate k, wrong point count), and checks that the package is left clean.

Direct commands:

```sh
python3 verify-it-yourself/verify_py.py object/A193838_20_k32.txt 20 32 33
gcc -std=c11 -O2 -Wall -Wextra verify-it-yourself/verify_c.c -o ./golomb_verify_c && ./golomb_verify_c object/A193838_20_k32.txt 20 32 33
```

Expected output of each, with exit status 0:

```
ACCEPT: A193838(20) <= 32: 20 distinct integer points in canonical position, bounding box 32 x 32 fits in a 32 x 32 grid, all 190 squared distances pairwise distinct, and k = 32 < live upper bound U = 33
```

## Compared to

| Table | Cell | Live value | This claim | URL | Fetched |
|---|---|---|---|---|---|
| OEIS A193838 (comments) | a(20) | <= 33 | <= 32 | https://oeis.org/A193838 | 2026-12-25 18:28:56 UTC (11:28:56 MT) |
| OEIS A271490 (inverse sequence) | inverse of A193838 | no separate bound for this cell | <= 32 | https://oeis.org/A271490 | 2026-12-25 18:28:57 UTC (11:28:57 MT) |
| AZsPCs Point Packing final report (2009) | 20 points | bounding box 30 x 33 | 32 x 32 | http://azspcs.com/Contest/PointPacking/FinalReport | 2026-12-25 18:28:58 UTC (11:28:58 MT) |
| V3R1T4S record table | golomb-square-grid-distinct-distances | a(20) <= 33 | <= 32 | known-unknowns/record-tables/golomb-square-grid-distinct-distances.md | frozen criterion |

Competing pull requests on elder-plinius/V3R1T4S for this target: 0 (checked 2026-12-25 18:30 UTC, 11:30 MT). Details in sources/live_check.md and claim.md.

## Not claimed

- No exact value of A193838(20) is claimed; the claim is only the upper bound A193838(20) <= 32.
- No lower bound, and no exhaustive search, is claimed.
- No other cell (other n) is claimed in this package.
- No claim that 32 is optimal.

## Credits

- Erdos and Guy, Distinct distances between lattice points, Elemente der Mathematik 25 (1970), 121-123, https://doi.org/10.5169/seals-27359
- OEIS A193838, https://oeis.org/A193838, and A271490, https://oeis.org/A271490
- Al Zimmermann's Programming Contests, Point Packing final report (contest ended 10 Oct 2009), http://azspcs.com/Contest/PointPacking/FinalReport
- Dmitry Kamenetsky, upper bounds recorded in OEIS A193838 (Apr 23 2021)
- Erdos Problem #1208, https://www.erdosproblems.com/1208
- Credit: jawfish5-gif, with AI assistance from Grok Bot (Newton).

## AI disclosure

This claim, its search program, its two verifiers, the check script and the text of this package were produced by jawfish5-gif, with AI assistance from Grok Bot (Newton). The mathematical content is an explicit list of lattice points and exact integer computations that anyone can rerun with verify-it-yourself/run_checks.sh.
