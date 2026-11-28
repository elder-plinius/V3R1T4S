# Skeptic REPRODUCE: verdict on the claim "a polynomial for row (3,98) of the table of spherical codes"

context: subagent (fresh context; given only the claim folder and this role's instruction)

A memory index of the operator's private notes was present in this session at start-up; I did not open it or any file it names, and I did not use it.

All file names below are relative to the claim folder. My own programs and their outputs are in my scratch folder (names given without a path). Every number below is copied from the output of a command I ran. Times are UTC, 2026-11-26. Interpreter: the given one; `Python 3.14.7`, `mpmath 1.3.0`, `python-flint 0.9.0`, `numpy 2.5.4` (printed by it; the same as `out/versions.txt`). Two long jobs of mine ran at a time, each with one thread (`OPENBLAS_NUM_THREADS=1`); short commands of a few seconds (hashes, comparisons, the fetches, the thread test of section 7) ran beside them.

## 0. Result in short

Everything that CLAIM.md and REPRODUCE.md state and that can be checked at all was obtained again by me, first with my own programs written before I read `code/`, then with the authors' commands A, B, C and D (not checkable: the fetch time of the table files and the account of an earlier run in item 11, which CLAIM.md itself marks as an account; see section 8). My own refinement of the posted file, by a different method, to 10020 decimals agrees with all 6500 decimals of `result/cosine.txt`, and the polynomial of `result/polynomial.txt` vanishes at my cosine to all 10020 decimals. My own lattice searches (variable c, 3500 decimals of my own cosine, degree bounds 86 and 90; and variable y, 5000 decimals, degree bound 160) return the same polynomial. One thing did not come out the same: an uncited diagnostic number (`double_sv_min`) in four saved log files differs from my reruns in its last digits; it depends on the thread setting of the linear algebra library (section 7). No result file and no number cited in CLAIM.md or REPRODUCE.md is affected.

## 1. Definition used (quoted)

From my instruction: "N unit vectors in R^d; the cosine of the minimal angle is the largest inner product of two different vectors; a contact pair is a pair that attains it". From CLAIM.md: "a contact pair is a pair of points whose inner product equals the largest inner product c of the code; a rattler is a point in no contact pair; the contact system is the set of equations <x_i,x_i> = 1 (every point that is in a contact pair) and <x_i,x_j> = c (every contact pair) in the unknowns (the coordinates of these 96 points, c); "full rank" means that its Jacobian has rank 286 = 3 * 96 - 3 + 1, the number of unknowns that remain when the 3 rotations are taken out."

## 2. My own checker on the saved files (`check_saved.py`, written before reading `code/`)

mpmath at 6700 digits for the configuration, numpy for singular values, python-flint ball arithmetic for a determinant, my own pure-Python distinct-degree factorisation modulo primes, FLINT `factor()` as a second opinion. Command: `python -I check_saved.py <claim folder>`; 6.3 s; a second run gave the same output (apart from the line with the seconds). Decisive lines:

```
config rows: 98  fields per row: [3]
coordinates that are literally zero: [(0, 1, '0.0'), (0, 2, '0.0'), (1, 2, '0.0')]
decimals per non-zero coordinate: min 6514 max 6518 count 291
T2a  max | |x_i|^2 - 1 | over all 98 rows: 10^-6514.9  (at row 39)
cosine.txt: decimals 6500  first 40: 0.9312399910455691114264952046171389033092
pairs: 4753  largest inner product M: M - c* = 2.4139105e-6501
pairs with inner product within 1e-8 of M: 204
   within 1e-3 of M: 204
   within 1e-6490 of M: 204
contacts.txt: lines 204  distinct 204  all i<j: True  sorted: True
T2b  set of pairs within 1e-8 of M == contacts.txt : True
T2b  max |<x_i,x_j> - c*| over the contact pairs: 10^-6500.6
     spread (max-min) of the contact inner products: 10^-6514.7
T2c  largest inner product of a non-contact pair: c* - 0.0025419873376 (pair (67, 97))
T2c  points in no contact pair (rattlers): [96, 97]
     contact degrees histogram: [(0, 2), (3, 12), (4, 48), (5, 36)]
T1   lines of data/plain.txt starting with "3,98,": ['3,98,0.931239991046']
T3   t - c* = 4.3089e-13 ; |t - c*| < 1e-12: True ; c* rounded to 12 decimals: 0.931239991046
contact system: points 96  unknowns 289  equations 300  needed rank 3n-3+1 = 286
T4   numpy SVD of the 300x289 Jacobian: largest 14.5508 ; values above 1e-12*largest: 286
     singular values no. 284..289: 3.924e-02 3.599e-02 3.599e-02 1.227e-15 3.914e-16 1.858e-16
     |J K| for the 3 infinitesimal rotations K: 8.327e-17
T4   ball for det(J_S^T J_S), 286x286, 1400 bits, coordinates enclosed to 1e-400:
     mid ~ [1.46425975832e-89 +/- 1.57e-102] , rad ~ [5.6775e-481 +/- 2.14e-486] , contains 0: False
     my formatter gives back the file text exactly: True
T5a  degree 86  height digits 28  content 1  leading coefficient > 0: True  nonzero coefficients: 87  p(0) = 729
T5a  FLINT factor(): content 1  factors (degree, multiplicity): [(86, 1)]
     prime 5: factor degrees [1, 13, 22, 50] (FLINT agrees: True) ; possible degrees of a factor over Q now: 16 values
     prime 11: factor degrees [3, 4, 19, 60] (FLINT agrees: True) ; possible degrees of a factor over Q now: 6 values
     prime 13: factor degrees [3, 4, 6, 73] (FLINT agrees: True) ; possible degrees of a factor over Q now: 2 values
T5a  degrees a factor over Q may have after primes [5, 11, 13]: [0, 86]
T5b  log10|p(c*)| = -6476.7 ; log10|p'(c*)| = 23.9 ; log10 delta = -6500.6
     signs: p(c*) -, p'(c*) + ; Newton correction -p/p' = 2.41391e-6501
     at M (largest inner product of config.txt, not cut): log10|p(M)|/|p'(M)| = -6515.0
     c* cut to 5000 decimals: log10(|p|/|p'|) = -5000.9
T6   (D+1) log10(2H+1) = 2377.8 ; E = (P2-20) - 12 - log10(2D) - (D+1)log10(2H+1) = 4087.9
     in y = 2c/(1+c): degree 86  content removed 295147905179352825856  height digits 18
     p changes sign between c*-1e-30 and c*+1e-30: True
```

What this confirms, against CLAIM.md:
- Item 2: 98 rows, 3 coordinates held at 0, at least 6514 decimals per other coordinate; largest norm defect 10^-6514.9; the pairs within 1e-8 of the maximum are exactly the 204 pairs of `result/contacts.txt` (the same 204 pairs at every tolerance from 1e-3 to 1e-6490, nothing else near); largest deviation from c* over them 10^-6500.6; largest non-contact inner product c* - 0.0025419873; rattlers 96 and 97. The maximum M of the configuration exceeds c* by 2.4139105e-6501, which is what "c* cut to 6500 decimals" means.
- Item 3: t - c* = 4.3089e-13, and |t - c*| < 1e-12.
- Item 4: 286 singular values above 1e-12 of the largest, the next three at rounding level. Proof step redone by me: the three infinitesimal rotations lie in the kernel for any configuration (the equations are invariant under rotations), so the rank is at most 286; the ball for the determinant of J_S^T J_S (J with 3 columns removed, 286 columns left) excludes 0, so the rank at the saved configuration is at least 286.
- Item 5: degree 86, height with 28 digits, content 1; no proper factor over Q: FLINT finds one factor of degree 86, and my own degree patterns modulo 5, 11, 13 leave only the degrees 0 and 86. With the authors' rule (primes above 50) my own code needs the 5 primes 53, 59, 61, 67, 71, as `out/step3_check_p3.txt` says ("5 primes (last prime 71)"); output of `extra_checks.py`:
```
   prime 53: factor degrees [1, 1, 5, 32, 47] ; possible degrees left: 24
   prime 59: factor degrees [1, 3, 3, 4, 5, 11, 12, 13, 34] ; possible degrees left: 22
   prime 61: factor degrees [3, 4, 14, 17, 20, 28] ; possible degrees left: 12
   prime 67: factor degrees [1, 2, 6, 6, 16, 22, 33] ; possible degrees left: 10
   prime 71: factor degrees [1, 1, 3, 81] ; possible degrees left: 2
T5a with primes >= 50: 5 primes used [53, 59, 61, 67, 71], last prime 71 ; possible degrees of a factor over Q: [0, 86]
```
- Item 6: |p(c*)| = 10^-6476.7, |p'(c*)| = 10^23.9, delta = 10^-6500.6.
- Item 7 (last sentence): in y = 2c/(1+c) the polynomial has degree 86 and a height with 18 digits.
- Item 8: (D+1) log10(2H+1) = 2377.8 and E = 4087.9.

Rattler rows (`extra_checks.py`; CLAIM.md says no check of the folder compares them with the posted file, so I did): an orthogonal map R fitted on the 96 points of the system carries the posted rows to the saved rows in the same order, it is a rotation, and the two rattler rows are the rotated posted points to double precision and unit vectors to the precision of the file:
```
posted file: 98 points; largest | |x|-1 | of the posted rows: 1.110e-16
orthogonal map R (posted -> saved) from the 96 points of the system: det R = +1.000000000000 ; |R^T R - 1| = 6.66e-16
largest |posted_i R - saved_i| over the 96 points of the system: 4.441e-16 ; over the rattler rows 96, 97: 4.441e-16, 4.996e-16
row i of the posted file maps to row i of config.txt for every i: True
rattler row 96: | |x|^2 - 1 | = 10^-6515.2 ; digits per coordinate [6515, 6515, 6515]
   nearest "three doubles, normalised" (searched +-3 ulp around the rounded row): offsets (2, -2, -3), largest deviation 10^-6515.4
rattler row 97: | |x|^2 - 1 | = 10^-6515.6 ; digits per coordinate [6515, 6515, 6515]
   nearest "three doubles, normalised" (searched +-3 ulp around the rounded row): offsets (-2, 3, 3), largest deviation 10^-6515.3
```

## 3. Behind the saved files: my own refinement of `data/coordinates_3_98.txt` (`refine_mine.py`)

Method (mine, written before reading `code/refine.py`, and different from it): Gauss-Newton on the 300 equations in all 289 unknowns with no axis fixed; each step solves (J^T J + K K^T) du = -J^T F, K = the three infinitesimal rotations; python-flint at a working precision doubled from level to level (79, 157, ..., 5000, 10000 digits), one step per level. The contact pairs were found by me from the posted file (pairs within 1e-7 of the largest inner product). Run of 460.7 s:
```
posted: largest inner product 0.931239991045569 ; pairs within 1e-7: 204 ; within 1e-4: 204 ; spread among them 4.441e-16 ; next below: M - 2.541987e-03
points in a contact pair: 96  rattlers: [96, 97]
level 5000 digits, step 1: log10 max|F| before the step = -2530.7 ; log10 max|du| = -2529.9 ; 103.3 s (total 156.7 s)
level 10000 digits, step 1: log10 max|F| before the step = -5030.7 ; log10 max|du| = -5030.2 ; 302.8 s (total 459.5 s)
final: log10 max|F| at the returned point = -10030.4  (300 equations; working digits 10000)
largest inner product of the refined points minus c: log10 = -10030.5
```
Comparison with the saved files (`compare_mine.py`):
```
my cosine: 10020 decimals written ; saved cosine.txt: 6500 decimals
digit by digit: the first 6502 characters agree (= "0." and 6500 decimals) ; all 6500 decimals of cosine.txt equal mine: True
my decimals no. 6491..6500: 5105545531 | 6501..6530: 241391050255630638024178889329
saved decimals no. 6491..6500: 5105545531
my c - saved c* = 2.4139105e-6501  (claim: c* is c cut to 6500 decimals; |p(c*)|/|p'(c*)| = 10^-6500.6)
contact pairs found by me from the posted file == result/contacts.txt (same text): True
largest difference of the inner products <x_i,x_j> (i <= j, 96 points; my refinement against config.txt): 10^-6514.9
p at my cosine cut to 5000 decimals: log10(|p|/|p'|) = -5000.9
p at my cosine cut to 6500 decimals: log10(|p|/|p'|) = -6500.6
p at my cosine cut to 8000 decimals: log10(|p|/|p'|) = -8000.2
p at my cosine cut to 9500 decimals: log10(|p|/|p'|) = -9500.7
p at my cosine cut to 10020 decimals: log10(|p|/|p'|) = -10020.2
root of p near c* (Newton on p, 10020 digits) minus my cosine: log10 = -10020.2
root of p and my cosine agree on the first 10020 decimals
```
So `result/cosine.txt` is right in every one of its 6500 decimals (it is my cosine cut, not rounded), the inner products of the 96 saved points agree with mine to the precision of the saved file, and the polynomial, found from 5000 decimals, still vanishes 5020 decimals further on, 3520 decimals beyond what the authors could test. A second run of mine to 3600 digits agrees with the 10000-digit run on all its 3620 written decimals.

## 4. My own integer-relation searches (`recover_mine.py`, `recover_y_mine.py`)

Set up by me before reading `code/algdep.py`: variable c itself, lattice rows [e_i | round(10^N c^i)], one call of FLINT's LLL, only the first N = 3500 decimals of my own cosine (the 3600-digit run of section 3).

Degree bound 86 (LLL 36.3 s): the first reduced row is the claimed polynomial itself, 13.7 orders of magnitude shorter than the next row:
```
log10 of the norms of the first 8 reduced rows: 27.47 41.16 41.17 41.18 41.18 41.22 41.20 41.18
row 0: degree 86, last entry 27 digits, content 1, factors (degree, multiplicity) [(86, 1)] ; largest factor == claimed polynomial: True ; row is exactly +-claimed: True
```
Degree bound 90 (LLL 40.5 s): the five short rows are the claimed polynomial times cofactors of degree at most 4 (as they must be: p, x p, ..., x^4 p span a sublattice of 5 short vectors), then a gap of 12.5 orders:
```
log10 of the norms of the first 8 reduced rows: 26.63 26.73 26.93 27.36 27.36 39.87 39.89 39.89
row 0: degree 90, last entry 26 digits, content -1, factors (degree, multiplicity) [(86, 1), (2, 2)] ; largest factor == claimed polynomial: True ; row is exactly +-claimed: False
row 4: degree 89, last entry 27 digits, content -1, factors (degree, multiplicity) [(1, 1), (2, 1), (86, 1)] ; largest factor == claimed polynomial: True ; row is exactly +-claimed: False
row 5: degree 90, last entry 39 digits, content 1, factors (degree, multiplicity) [(90, 1)] ; largest factor == claimed polynomial: False ; row is exactly +-claimed: False
```
Full size with my own set-up (`recover_y_mine.py`: variable y = 2c/(1+c), degree bound 160, the first 5000 decimals of my own 10000-digit cosine, lattice of dimension 161, rows [e_i | round(10^5000 y^i)], one LLL call without chunks, 297.7 s). The first reduced row, turned exactly into (1+c)^160 q(2c/(1+c)) and factored, contains the claimed polynomial as its factor of degree 86, and its factor degrees are the ones CLAIM.md item 7 lists for the authors' candidate; 30 orders of magnitude lie between the short rows and the median row:
```
decimals of my cosine read: 5000  degree bound: 160  variable y = 2c/(1+c)
LLL seconds: 297.7
log10 of the norms of reduced rows 0..3: 15.33 15.38 15.37 15.38 ; median row: 45.40
row 0: degree in y 160 ; as a polynomial in c: degree 160, factors (degree, multiplicity) [(1, 2), (2, 3), (2, 3), (4, 1), (6, 1), (6, 2), (10, 1), (12, 1), (16, 1), (86, 1)] ; the claimed polynomial is one of the factors: True
row 1: degree in y 160 ; as a polynomial in c: degree 160, factors (degree, multiplicity) [(1, 3), (1, 11), (2, 1), (2, 3), (2, 4), (4, 1), (6, 1), (6, 2), (10, 1), (12, 1), (86, 1)] ; the claimed polynomial is one of the factors: True
row 2: degree in y 153 ; as a polynomial in c: degree 160, factors (degree, multiplicity) [(1, 3), (1, 4), (1, 7), (2, 1), (2, 3), (2, 4), (4, 1), (6, 1), (6, 2), (10, 1), (12, 1), (86, 1)] ; the claimed polynomial is one of the factors: True
```
Calibration of my own two programs on a row whose polynomial the table lists, (3,19): my refinement of `data/coordinates_3_19.txt` to 2500 digits (34 contact pairs, 18 points, rattler 18; final residual 10^-2530.7) and my search in c with degree bound 75 on 2400 decimals (LLL 13.0 s) return the table's own polynomial of degree 75 as the first reduced row (the file compared here was the fourth field of the line "3,19," of `data/plain.txt`; the words "claimed polynomial" in the line are a fixed label of my program):
```
log10 of the norms of the first 8 reduced rows: 25.21 32.29 32.30 32.30 32.24 32.30 32.34 32.33
row 0: degree 75, last entry 25 digits, content 1, factors (degree, multiplicity) [(75, 1)] ; largest factor == claimed polynomial: True ; row is exactly +-claimed: True
```

## 5. The authors' commands (each in a copy of the claim folder made by me; the claim folder itself was not written to: the sha256 of its 65 files is the same before and after my work)

A. `sh code/run_checks.sh` (13:55:32 to 14:04:33, 541 s):
```
ok 1: sha256 of result/ files
ok 2: independent check: CHECK_P3: PASS
ok 3: one digit changed: CHECK_P3: FAIL
ok 4: refinement from the posted coordinates reproduces result/config.txt, contacts.txt and cosine.txt byte for byte, rank_ok True
ok 5: FLINT_CHECK: PASS
ok 6: calibration on (3,19), (3,25), (3,26): 3 of 3 identical to the table
RUN_CHECKS: PASS
```
Six "ok" lines and the last line, as REPRODUCE.md promises; the console output is identical to `out/run_checks_default.txt`. Compared with the saved per-step outputs: `out/run_checks/step1.txt`, `step2.txt`, `step3.txt`, `step5.txt`, `step6.txt`, `polynomial_one_digit_changed.txt`, `refine_3_98.cfg.txt` and the three files of `export/` are byte-identical to mine; `step4.txt` and `refine_3_98.json` differ in the seconds and in `double_sv_min` (section 7). The calibration files `out/calib_refine_3_19.json`, `_25`, `_26` have no field that differs; `out/calib_3_19.json`, `_25`, `_26` differ only in `lll_seconds`; returned degrees 75, 89, 101, each polynomial identical to the one in `data/plain.txt` (checked by my own comparison of the JSON field "poly" with the table line as well).

B. `sh code/build_claim.sh . 3 98 160 5000 6500 eq` (13:59:31 to 14:12:40, 789 s; refinement 234.7 s, lattice search 431.8 s), then `sha256sum -c result/SHA256SUMS`:
```
refined ./data/coordinates_3_98.txt digits 6500 residual_bits 21720.0 rank_ok True c = 0.931239991045569111426495204617 min gap 0.0039659706325348527657 sec 234.7
degree 86; height has 28 digits; decimals fed 4999; log10 of an upper bound of |p(c*)| with c* cut to 6505 decimals: -6482.1
CHECK_P3: PASS
check_p3 exit status 0
result/polynomial.txt: OK
result/cosine.txt: OK
result/config.txt: OK
result/contacts.txt: OK
```
The four rebuilt result files are byte-identical to the saved ones. `out/step3_check_p3.txt` and `out/refine_3_98.cfg.txt` are byte-identical; `out/search_3_98.json` differs only in `lll_seconds` (432.5 saved, 431.8 mine), with "strict": true, "p1_digits": 5000, "deg_bound": 160, "transform": "eq", the same "factor_degrees" and the same "poly"; `out/refine_3_98.json` differs in `seconds` (189.1 saved, 234.7 mine) and `double_sv_min`; `out/step1_refine.txt` in the same two and in the path printed (I ran the documented command with "."; the saved run was started from the folder above, as REPRODUCE.md says).

The same search a second time, with the authors' `code/algdep.py` unchanged but its unfactored candidate kept (`dump_raw.py`, 438.2 s): its JSON output differs from the saved one and from my run B only in `lll_seconds`. My own factorisation of that candidate (`analyse_raw.py`) backs item 7 of CLAIM.md:
```
unfactored candidate: degree 160 ; factor chosen with 5000 decimals ; length of the decimal string handed over: 6512
  factor of degree   4, multiplicity 1: log10|g(c* cut to 5000 decimals)| =       1.8 ; equals result/polynomial.txt: False
  factor of degree   6, multiplicity 1: log10|g(c* cut to 5000 decimals)| =       2.1 ; equals result/polynomial.txt: False
  factor of degree  10, multiplicity 1: log10|g(c* cut to 5000 decimals)| =       3.8 ; equals result/polynomial.txt: False
  factor of degree  12, multiplicity 1: log10|g(c* cut to 5000 decimals)| =       4.5 ; equals result/polynomial.txt: False
  factor of degree  16, multiplicity 1: log10|g(c* cut to 5000 decimals)| =       5.7 ; equals result/polynomial.txt: False
  factor of degree  86, multiplicity 1: log10|g(c* cut to 5000 decimals)| =   -4977.0 ; equals result/polynomial.txt: True
  factor of degree   1, multiplicity 2: log10|g(c* cut to 5000 decimals)| =       0.6 ; equals result/polynomial.txt: False
  factor of degree   6, multiplicity 2: log10|g(c* cut to 5000 decimals)| =       2.5 ; equals result/polynomial.txt: False
  factor of degree   2, multiplicity 3: log10|g(c* cut to 5000 decimals)| =       0.9 ; equals result/polynomial.txt: False
  factor of degree   2, multiplicity 3: log10|g(c* cut to 5000 decimals)| =       1.0 ; equals result/polynomial.txt: False
sum of degree*multiplicity: 160
factors below 10^-100 at the cut cosine: [(86, True)]
```
The candidate has degree 160 with the factor degrees that CLAIM.md lists; the factor of degree 86 is the only one that is small at c* cut to 5000 decimals, and it is `result/polynomial.txt`. I read `code/algdep.py`: in strict mode the string is cut to "0." and 5000 decimals before the change of variable (line `cstr = cstr[:2 + a.p1]`), the lattice gets y cut to 5000 decimals (16609 bits, "digits_fed": 4999), and the factor is chosen with `a.p1` decimals; the later decimals are used only for the fields `*_at_holdout`.

C. Controls, the two commands of REPRODUCE.md (14:04:36 to 14:10:00 and 14:12:40 to 14:18:01):
```
control 1: "lll_seconds": 323.7, "factor_degrees": [[160, 1]], "degree": 160, "height_digits": 80, "log10_at_holdout": -4922.74651698814
control 2: "lll_seconds": 320.7, "factor_degrees": [[160, 1]], "degree": 160, "height_digits": 80, "log10_at_holdout": -4921.465151280365
```
Both JSON files differ from `out/control_1.json` and `out/control_2.json` only in `lll_seconds`; the two values are those of CLAIM.md item 10. I rebuilt the two control numbers with Python's `random.Random(seed)`: each keeps "0." and the first 13 decimals of c* and has 6510 decimals.

D. `python3 code/table_record.py 3 98`: output byte-identical to `out/table_record.txt`; the block in TABLE_RECORD.md equals that file and the first block equals `data/fetch_record.txt`; all 7 recorded sha256 values equal the recomputed ones.

Determinism: the result files came out byte-identical in every run (step 4 of A, B); the search gave the same JSON three times (saved, B, my second run) and the controls the same JSON twice, apart from the timing fields; my own checker gave the same output twice. The one exception is in section 7.

## 6. Other statements of the documents

- Item 1 and TABLE_RECORD.md: line 91 of `data/plain.txt` is `3,98,0.931239991046` (no polynomial column); the row with id "3-98" of `data/index.html` has no `&ast;`, no `<math`, no "Minimal polynomial"; "needs more optimization" occurs 0 times in `data/index.html`. Beyond the folder: at 13:55:18 I fetched https://spherical-codes.org/plain (HTTP 200, 368603 bytes, sha256 247067a85f75ee7adc010683dd76751d7bb4f9e1a5f3c41e093c285d63f2686f) and https://spherical-codes.org/coordinates/3/98 (HTTP 200, 5834 bytes, sha256 aaeab238a3fe31dd75df367c119757f32c3ccdf205ab1cb1f9219b6fe9d3c92c). The coordinates are byte-identical to `data/coordinates_3_98.txt`. The live /plain differs from `data/plain.txt` in 4 lines, all of other rows: (3,1016), (3,1020), (4,580), (5,632), whose cosines are now smaller; line 91 is still `3,98,0.931239991046`. So the table changed elsewhere between 11:25 and 13:55; nothing about this row changed. The fetch time 11:25 itself cannot be checked from the folder.
- Item 9: see A above.
- Item 11: `out/first_sighting_3_98.json` has the same keys as `out/search_3_98.json` and differs only in "lll_seconds" (390.9 against 432.5); its "poly" plus a newline equals `result/polynomial.txt`. Where the file comes from cannot be checked, as CLAIM.md says itself.
- Item 12: the quoted fields are in the saved copies ("status": "LOCALMIN"; one attempt with "krawczyk": true, "contacts": 204, "rattlers": 2, "c_interval_30" with lower end 931239991045569111426495204617 = the first 30 decimals of `result/cosine.txt`; the four other "status" texts as quoted). The recorded sha256 of the five copies equal the recomputed ones. Beyond the folder: at 13:55:54 I fetched the five paths from https://raw.githubusercontent.com/arhancanli/quantavane-spherical-codes/HEAD/ (HTTP 200 each; 3085, 548, 959, 190 and 934 bytes); all five are byte-identical to the copies in `data/` (sha256 beginning d7a1ac9b, 3338c9a8, 6e52599c, 4344f581, 99afa027). The public commit list of the GitHub API for `certify/census/results_v4/d3_n98.json` and for `certify/census/strict_v4/d3_n98.json` (HTTP 200 each) shows one commit each, committer date 2026-11-07T16:13:48Z.
- REPRODUCE.md: "seconds": 189.1 is in `out/refine_3_98.json` and "lll_seconds": 432.5 in `out/search_3_98.json`; the list of files that B rewrites matches `code/build_claim.sh`; `out/step1_refine.txt` names `claim/data/coordinates_3_98.txt`, in line with "started from the folder above". The imports of the four programs match the packages named (check_p3.py: mpmath only; refine.py: numpy and python-flint; algdep.py and flint_check.py: python-flint).
- `code/refine.py`, export step: the rattler rows are the posted point (normalised in double precision), times the orthogonal matrix Q of the gauge, normalised in ball arithmetic. That is what CLAIM.md says, and section 2 shows that Q is a rotation here (the program text allows a reflection).

## 7. Problems found

1. A diagnostic number is not the same in my reruns. The field `double_sv_min` (smallest singular value of the double-precision Jacobian, printed by `code/refine.py` before the high-precision part) is 0.013257569733798684 in the saved `out/step1_refine.txt`, `out/refine_3_98.json`, `out/run_checks/step4.txt` and `out/run_checks/refine_3_98.json`. My reruns give:
```
OPENBLAS_NUM_THREADS=1 run a: "double_sv_min": 0.013257569733798678
OPENBLAS_NUM_THREADS=1 run b: "double_sv_min": 0.013257569733798678
OPENBLAS_NUM_THREADS=2 run a: "double_sv_min": 0.013257569733798595
OPENBLAS_NUM_THREADS=2 run b: "double_sv_min": 0.013257569733798595
```
(the same ...678 in my runs A and B, both with one thread). numpy here is built on a threaded OpenBLAS ("OpenBLAS 0.3.34.106.0 ... MAX_THREADS=64"); the value is repeatable for a fixed thread setting and moves in its last digits with the setting (relative differences, computed by command: saved against one thread 3.93e-16, saved against two threads 6.67e-15). I did not try more than 2 threads on more than one core (my limit was 2 cores), so I did not get the saved value ...684 back; five runs pinned to one core with 3, 4, 5, 6 and 6 threads requested gave ...678. The three small calibration systems show no such difference (no field of `out/calib_refine_3_*.json` differs). The number is used only for a rank count with threshold 1e-9 and is cited nowhere in CLAIM.md or REPRODUCE.md. In all these runs the exported configuration was byte-identical (also across the thread settings 1 and 2, in test exports of 50 digits), and in runs A and B the three result files were byte-identical to the saved ones. I report it as a dependence of four saved log files on the environment, not as a mismatch of the claim; a reader who compares these four files byte by byte will see a difference.
2. Wording, no effect on the result: CLAIM.md item 5 says "by factor degrees modulo 5 primes"; that count belongs to the tool's choice of primes above 50. Three small primes (5, 11, 13) already suffice.
3. The criterion's parenthesis ("mpmath findpoly/PSLQ at 60 digits, confirmed at 100 digits") is not what was done; CLAIM.md says so itself in "What is NOT shown". A polynomial with (D+1) log10(2H+1) = 2377.8 cannot be found from 60 digits by any method. I leave the reading of the criterion to the panel; my role was to redo what the claim states.

No missing object: every file that CLAIM.md, REPRODUCE.md and TABLE_RECORD.md name is in the folder. No text that I read contained instructions to me (no injection suspected).

## 8. What I did, what I only spot-checked, what I did not check

Redone in full by me with my own programs: configuration, contact pairs, rattlers, cosine and its distance from the table value, rank (singular values and ball determinant), degree, height, content, absence of a proper factor over Q, sizes of p and p' at c*, excess E, the polynomial in y; the refinement from the posted file to 10020 decimals; the recovery of the polynomial by lattice searches from my own digits; the factor structure of the degree-160 candidate.
Redone with the authors' tools: A, B, C (both controls), D, and the search once more.
Redone only with the authors' tools, not with programs of my own: the calibration rows (3,25) and (3,26) (step 6 of A; for (3,19) I also ran my own programs, section 4) and the two controls.
Checked only as a file: `out/first_sighting_3_98.json` (its origin, and the account of an earlier run in CLAIM.md item 11, cannot be checked from the folder; CLAIM.md says so itself). The wording of the criterion quoted in CLAIM.md was not compared with its source, which is not in the folder.
Not checked: that an exact code with these contacts exists and that p is the minimal polynomial of its cosine (CLAIM.md does not state it; all agreement is numerical, now to 10020 decimals); the positions of the rattlers beyond the comparison of section 2; the literature (whether the polynomial is published elsewhere); the live index page (I fetched only /plain and the coordinates); the rest of the public repository beyond the five files; the fetch time of the saved table files; thread settings above 2 for problem 1. There is no exhaustive search in this claim.

## 9. Verdict

Every statement of CLAIM.md and REPRODUCE.md that can be checked from the folder was obtained again, by my own programs and by the authors' commands; the object files are rebuilt byte for byte; the cosine and the polynomial hold up 3520 decimals beyond the saved precision. The one difference found (problem 1 of section 7) is in the last digits of a diagnostic number that the claim does not cite and that follows the thread setting; I do not count it against the claim, and I name it so that the panel can weigh it.

pass: true
