# Distinct distances in a lattice square (Erdos-Guy Golomb square): A193838(21) <= 35, beating the live upper bound A193838(21) <= 36

Submission id: 2026-12-25-jawfish5-gif-9ef4ec30
Target family: golomb-square-grid-distinct-distances
Claim type: main win (A), one cell only: A193838(21) <= 35
Status: CONFIRMED_SOLUTION. The completed three-skeptic panel is recorded in panel/criterion.md, panel/reproduce.md, panel/novelty.md and panel/gate.md; all three independent skeptics returned pass: true (3/3), and panel/gate.md records status: CONFIRMED_SOLUTION.

## What

Claimed scope (one cell only):

> Main win (A), one cell: object/A193838_21_k35.txt lists 21 distinct integer points in canonical position (min x = 0, min y = 0) whose bounding box is 35 x 35, so they fit in the 35 x 35 grid, and whose 210 squared Euclidean distances are pairwise distinct, which shows A193838(21) <= 35, strictly below the live best known upper bound A193838(21) <= 36; this is an upper bound, not an exact value of A193838(21).

A193838(n) is the smallest k such that n points can be chosen from the k x k grid of lattice points with all mutual distances distinct. The live OEIS A193838 comments give A193838(21) <= 36 (Dmitry Kamenetsky, Apr 23 2021, from Al Zimmermann's 2009 Point Packing contest), and the 21-point solution shown in the contest final report has bounding box 35 x 36. The witness fits 21 points in the 35 x 35 grid, one smaller.

- Witness: object/A193838_21_k35.txt, 21 lines, each two decimal integers x y (sha256 9ef4ec30dfe0ba456e1b14823672d55acd338bdc29b50d774f6d19e1c7f7a6d4).
- Points:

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

## Panel

Completed. The three independent skeptics each returned `pass: true` (3/3): `panel/criterion.md` (CRITERION), `panel/reproduce.md` (REPRODUCE) and `panel/novelty.md` (NOVELTY). The honesty gate `panel/gate.md` records `status: CONFIRMED_SOLUTION`.

Confirmed scope, quoted verbatim from `panel/gate.md`:

> confirmed_scope: Main win (criterion A) on the single cell A193838(21) only: object/A193838_21_k35.txt gives 21 distinct integer points in {0,...,34}^2 (a 35 x 35 lattice grid) whose 210 pairwise squared Euclidean distances are all distinct, establishing the upper bound A193838(21) <= 35, strictly improving the live upper bound 36 (OEIS A193838 / AZsPCs 2009); this is an upper bound only and does not establish the exact value of A193838(21).

## Check it yourself

From this folder, in a fresh shell:

```sh
bash verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Rough laptop time: under 5 seconds. The script checks SHA256SUMS, compiles verify-it-yourself/verify_c.c into a temporary folder, runs the independent C11 and pure-Python verifiers on the witness, runs calibration baselines (the exact a(14) = 18 configuration and the previously known 21-point configuration in the 36 x 36 grid), runs four tightened negative controls on both verifiers (duplicate point, duplicate squared distance, out-of-bounds coordinate k, wrong point count), and checks that the package is left clean.

Direct commands:

```sh
python3 verify-it-yourself/verify_py.py object/A193838_21_k35.txt 21 35 36
gcc -std=c11 -O2 -Wall -Wextra verify-it-yourself/verify_c.c -o ./golomb_verify_c && ./golomb_verify_c object/A193838_21_k35.txt 21 35 36
```

Expected output of each, with exit status 0:

```
ACCEPT: A193838(21) <= 35: 21 distinct integer points in canonical position, bounding box 35 x 35 fits in a 35 x 35 grid, all 210 squared distances pairwise distinct, and k = 35 < live upper bound U = 36
```

## Compared to

| Table | Cell | Live value | This claim | URL | Fetched |
|---|---|---|---|---|---|
| OEIS A193838 (comments) | a(21) | <= 36 | <= 35 | https://oeis.org/A193838 | 2026-12-25 18:28:56 UTC (11:28:56 MT) |
| OEIS A271490 (inverse sequence) | inverse of A193838 | no separate bound for this cell | <= 35 | https://oeis.org/A271490 | 2026-12-25 18:28:57 UTC (11:28:57 MT) |
| AZsPCs Point Packing final report (2009) | 21 points | bounding box 35 x 36 | 35 x 35 | http://azspcs.com/Contest/PointPacking/FinalReport | 2026-12-25 18:28:58 UTC (11:28:58 MT) |
| V3R1T4S record table | golomb-square-grid-distinct-distances | a(21) <= 36 | <= 35 | known-unknowns/record-tables/golomb-square-grid-distinct-distances.md | frozen criterion |

Competing pull requests on elder-plinius/V3R1T4S for this target: 0 (checked 2026-12-25 18:30 UTC, 11:30 MT). Details in sources/live_check.md and claim.md.

## Not claimed

- No exact value of A193838(21) is claimed; the claim is only the upper bound A193838(21) <= 35.
- No lower bound, and no exhaustive search, is claimed.
- No other cell (other n) is claimed in this package.
- No claim that 35 is optimal.

## Credits

- Erdos and Guy, Distinct distances between lattice points, Elemente der Mathematik 25 (1970), 121-123, https://doi.org/10.5169/seals-27359
- OEIS A193838, https://oeis.org/A193838, and A271490, https://oeis.org/A271490
- Al Zimmermann's Programming Contests, Point Packing final report (contest ended 10 Oct 2009), http://azspcs.com/Contest/PointPacking/FinalReport
- Dmitry Kamenetsky, upper bounds recorded in OEIS A193838 (Apr 23 2021)
- Erdos Problem #1208, https://www.erdosproblems.com/1208
- Credit: jawfish5-gif, with AI assistance from Grok Bot (Newton).

## AI disclosure

This claim, its search program, its two verifiers, the check script and the text of this package were produced by jawfish5-gif, with AI assistance from Grok Bot (Newton). The mathematical content is an explicit list of lattice points and exact integer computations that anyone can rerun with verify-it-yourself/run_checks.sh.
