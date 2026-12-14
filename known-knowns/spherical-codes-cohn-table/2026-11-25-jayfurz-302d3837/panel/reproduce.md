# Panel verdict, role REPRODUCE: polynomial for row (3,33) of the table of spherical codes

context: subagent (fresh context; given only the claim folder and this role's instruction)

Scope: I checked the claim of `CLAIM.md` with programs of my own, then ran the authors' commands of
`REPRODUCE.md` in copies of the folder. All file names below are relative to the claim folder; my own programs
and their outputs are in my scratch folder (named `mine/` below). Every number below is pasted from the output of
a command I ran. Interpreter used for everything: Python 3.14.7 with mpmath 1.3.0 (gmpy backend), python-flint
0.9.0, numpy 2.5.4 (printed by my first command; equal to `out/versions.txt`).

## 0. Order of work and the definition I coded from

Before opening any file of `code/` I read `CLAIM.md`, `REPRODUCE.md`, `TABLE_RECORD.md`, looked at the first
characters of the files in `result/` and `data/` to learn their formats, and wrote four programs:
`mine/check_mine.py` (checker of the saved files), `mine/refine_mine.py` (my own refinement of the posted
coordinates), `mine/compare_mine.py` (comparison of my refinement with the saved files) and
`mine/search_mine.py` (my own integer-relation search). Only after these had been written (the first three had run
and the fourth had been started) did I read `code/*.sh` and `code/*.py`. A fifth program, `mine/search_mine_y.py`, was written after reading
the authors' code, on purpose: it repeats the authors' choice of variable and of 2800 decimals with a lattice that I
set up myself.

Definition quoted (role instruction and `CLAIM.md`):

> N unit vectors in R^d; the cosine of the minimal angle is the largest inner product of two different vectors; a
> contact pair is a pair that attains it.

> a rattler is a point in no contact pair; the contact system is the set of equations <x_i,x_i> = 1 (every point)
> and <x_i,x_j> = c (every contact pair) in the unknowns (x_1, ..., x_33, c); "full rank" means that its Jacobian
> has rank 97 = 3 * 33 - 3 + 1

## 1. My checker on the saved files (`mine/check_mine.py`, mpmath at 7300 digits, `real 0m3.961s`)

Command: `python mine/check_mine.py <claim folder>`. Output (all lines):

```
C1 config lines 33 fields per line [3]
C2 decimals per coordinate: min 1 max 7017 ; over the coordinates that are not exactly 0: min 7014
C3 coordinates that are exactly 0: [(0, 1), (0, 2), (1, 2)]
C4 largest | |x_i|^2 - 1 | = 10^-7014.91
C5 number of pairs within 1e-8 of the largest inner product: 66
C6 spread of the inner products over those pairs: 10^-7014.93
C7 largest inner product of any other pair = cmax - 0.0021041716679
C8 contacts.txt: pairs 66 distinct 66 equal to my set of pairs within 1e-8 of the maximum: True
C9 contact degrees: min 3 max 5 histogram {3: 12, 4: 9, 5: 12} rattlers: []
K1 cosine.txt decimals: 7000
K2 largest | <x_i,x_j> - c* | over the contact pairs = 10^-7000.67
K3 largest inner product of a non-contact pair = c* - 0.0021041716679
K4 floor(10^7000 * cmax) == digits of cosine.txt: True ; same with the smallest contact inner product: True
K5 cmax - c* = 10^-7000.67 (must be in [0, 1e-7000))  sign ok: True
T1 rows of data/plain.txt starting with "3,33,": ['3,33,0.806397613648']
T2 fields in that row: 3 (3 means no polynomial listed)
T3 t - c* = 4.37206e-13 ; |t - c*| < 1e-12: True
R1 Jacobian shape (99, 100) numpy singular values: largest 8.4763
R2 singular values number 95..99 (1-based): ['1.041e-01', '9.239e-02', '9.239e-02', '1.698e-16', '7.163e-17']
R3 number of singular values above 1e-12 * largest: 97
R4 largest |J * rotation generator| entry (60 digits): 9.72e-62
R5 dropped columns [1, 2, 5] ; det(Js^T Js) ball = [5.62930822489e-6 +/- 4.42e-18] ; contains 0: False
P1 degree 97 ; nonzero coefficients 98 ; leading 600943707809825894724619744721 ; constant -729
P2 height 2671726050718414594222755525582739790 digits 37 ; content 1
P3 FLINT factorisation over Z: content 1 factors (degree, multiplicity): [(97, 1)]
P4 primes below 4000 modulo which p stays in one piece of degree 97 (FLINT): [461, 661, 1381, 2357, 3083, 3299, 3637, 3853, 3929]
P5 possible factor degrees after intersecting subset sums over primes: [0, 97]  (first primes that cut: [5, 7, 19])
P6 own check modulo 461: gcd(x^(q^k) - x, p) = 1 for every k = 1..48: True
P6 own check modulo 661: gcd(x^(q^k) - x, p) = 1 for every k = 1..48: True
S1 at c* of cosine.txt (7000 decimals): log10|p| = -6972.40, log10|p'| = 28.27, log10(|p|/|p'|) = -7000.67
S1 at largest inner product of config.txt: log10|p| = -6986.91, log10|p'| = 28.27, log10(|p|/|p'|) = -7015.18
S1 at smallest contact inner product of config.txt: log10|p| = -6987.04, log10|p'| = 28.27, log10(|p|/|p'|) = -7015.30
E1 (D+1) log10(2H+1) = 3599.33 ; E = 3366.39
Y1 in y = 2c/(1+c): degree 97 ; height digits 16 ; content removed 39614081257132168796771975168
```

How the steps are argued (re-derived by me, not taken from the authors):

- Configuration, contacts, rattlers, cosine (C1 to K5): direct from the definition. The 66 pairs of
  `result/contacts.txt` are exactly the pairs within 1e-8 of the largest inner product; the next pair is
  0.0021041716679 lower; every point is in 3 to 5 contact pairs, so there is no rattler; `result/cosine.txt` is the
  largest inner product of `result/config.txt` cut (not rounded) to 7000 decimals.
- Table (T1 to T3): the row of `data/plain.txt` is `3,33,0.806397613648` with no fourth field; t - c* = 4.37206e-13.
- Rank (R1 to R5): the equations do not change under a rotation, so the three rotation generators are in the kernel
  of the Jacobian at any point (R4 confirms it at this point), hence rank <= 100 - 3 = 97. For rank >= 97 I removed
  the three columns of the coordinates that are exactly 0 and computed det(Js^T Js) in ball arithmetic (python-flint
  arb, 400 bits, inputs read from the decimal strings): the ball [5.62930822489e-6 +/- 4.42e-18] excludes 0. So
  the rank at the saved point is exactly 97. The double precision singular values agree: 97 above 1e-12 of the
  largest, the next two at 1.7e-16 and 7.2e-17.
- No proper factor over Q (P1 to P6): p is primitive with leading coefficient not divisible by 461. My own
  distinct-degree test in plain Python (no FLINT) finds gcd(x^(461^k) - x, p) = 1 modulo 461 for every k = 1..48,
  so p has no factor of degree <= 48 modulo 461; a proper factor over Q would give one. Same result modulo 661.
  FLINT agrees (one factor of degree 97 over Z; one piece of degree 97 modulo 461). Sanity test of my own
  test on primes where there are small factors:

```
prime 5: FLINT factor degrees [5, 5, 5, 21, 61] ; my check says "no factor of degree <= 48": False (stopped at k = 5)
prime 7: FLINT factor degrees [1, 1, 1, 2, 3, 28, 61] ; my check says "no factor of degree <= 48": False (stopped at k = 1)
prime 19: FLINT factor degrees [1, 10, 86] ; my check says "no factor of degree <= 48": False (stopped at k = 1)
prime 101: FLINT factor degrees [1, 2, 5, 7, 7, 7, 8, 60] ; my check says "no factor of degree <= 48": False (stopped at k = 1)
prime 461: FLINT factor degrees [97] ; my check says "no factor of degree <= 48": True (stopped at k = 48)
```

- Sizes (S1), excess (E1) and the y form (Y1) match items 6, 7 and 8 of `CLAIM.md`: 10^-6972.4, 10^28.3,
  10^-7000.7, 3599.3, 3366.4, degree 97 and 16 digits.

## 2. Behind the saved files: my own refinement of `data/coordinates_3_33.txt`

`mine/refine_mine.py`: Gauss-Newton on the 99 equations in all 100 unknowns, with the three rotation generators
added as extra rows (so no choice of axes; this differs from the authors' gauge), normal equations solved by my
own Cholesky in mpmath, working precision raised step by step to 12160 digits. Run time 55.8 s on one core.
Decisive lines of `mine/refine_mine.out`:

```
posted coordinates: largest inner product 0.80639761364756304
posted coordinates: pairs above the first gap > 1e-6: 66 ; spread among them 2.96e-16 ; gap below them 0.0021041717
iteration 17  dps   9029  log10 max|F| before the step =   -6359.51  log10 max|step| =   -6359.15  (22.7 s)
iteration 18  dps  12102  log10 max|F| before the step =   -9029.78  log10 max|step| =   -9029.14  (33.9 s)
iteration 19  dps  12160  log10 max|F| before the step =  -12102.72  log10 max|step| =  -12102.27  (45.1 s)
iteration 20  dps  12160  log10 max|F| before the step =  -12160.71  log10 max|step| =  -12160.37  (55.7 s)
final: log10 max|F| = -12160.71 at dps 12160 ; target digits 12100
final: pairs within 1e-8 of the largest inner product: 66 ; equal to the contact set used: True
final: largest non-contact inner product = c - 0.0021041716679
```

All 99 equations (two more than the 97 free unknowns) go to 10^-12160.71 together, so the over-determined system
is consistent numerically to that precision. Comparison with the saved files (`mine/compare_mine.py`, output
`mine/compare_mine.out`):

```
my cosine: 12100 decimals ; cosine.txt: 7000 decimals
digit by digit: first 7002 characters equal out of 7002 of cosine.txt -> 7000 equal decimals ; cosine.txt is a prefix of my cosine: True
my decimals 6991..7000: 0120129970 ; cosine.txt decimals 6991..7000: 0120129970
my decimals 7001..7030: 213913497824757007989003860184
first 40 decimals of my cosine: 8063976136475627943355147608605454620557
largest | <a_i,a_j> - <b_i,b_j> | over all 561 pairs i <= j (my config a, config.txt b): 10^-7014.91
contact pairs from the posted coordinates (mine): 66 ; contacts.txt: 66 ; equal sets: True
my cosine cut to  2800 decimals: log10|p| =   -2772.00  log10|p'| = 28.27  log10(|p|/|p'|) =   -2800.26
my cosine cut to  7000 decimals: log10|p| =   -6972.40  log10|p'| = 28.27  log10(|p|/|p'|) =   -7000.67
my cosine cut to  7014 decimals: log10|p| =   -6985.89  log10|p'| = 28.27  log10(|p|/|p'|) =   -7014.15
my cosine cut to  9000 decimals: log10|p| =   -8971.95  log10|p'| = 28.27  log10(|p|/|p'|) =   -9000.22
my cosine cut to 10505 decimals: log10|p| =  -10476.74  log10|p'| = 28.27  log10(|p|/|p'|) =  -10505.01
my cosine cut to 11000 decimals: log10|p| =  -10972.70  log10|p'| = 28.27  log10(|p|/|p'|) =  -11000.97
my cosine cut to 12000 decimals: log10|p| =  -11972.56  log10|p'| = 28.27  log10(|p|/|p'|) =  -12000.82
my cosine cut to 12100 decimals: log10|p| =  -12073.50  log10|p'| = 28.27  log10(|p|/|p'|) =  -12101.76
root of p next to my cosine (Newton on p at 12300 digits): |root - my cosine| = 10^-12101.76
|root - c* of cosine.txt| = 10^-7000.67
sign of p at c* - 1e-7000 and c* + 1e-7000 (c* of cosine.txt): -1 1
```

So: all 7000 decimals of `result/cosine.txt` are equal to mine, digit by digit; the Gram matrix of
`result/config.txt` equals mine to 10^-7014.91 (the precision of that file); and the polynomial of
`result/polynomial.txt` keeps vanishing at my cosine at every length I tried, up to 12100 decimals, which is
5100 decimals beyond `result/cosine.txt` and beyond the 10505 decimals named in `out/first_sighting_3_33.json`.
The saved configuration is the posted code: largest difference of Gram entries, posted coordinates (normalised)
against `result/config.txt`, 3.2064e-16 (my own computation; equal to the authors' line T2c).

Determinism of my refinement: a second run to 12100 digits gave files with the same sha256
(`22f5509034b274a9c1cca9f126f506566309e26292172c308ce1f30322bb7b5c` for the cosine file both times), and a run with
target 7100 digits gave a cosine that is a prefix of the 12100-decimal one (`7100-decimal run is a prefix of the
12100-decimal run: True 7100 12100`).

## 3. My own integer-relation searches (full size, not a spot check)

Lattices set up by me, exact integer arithmetic for the last column, one call of python-flint's LLL with its
default parameters, decimals taken from MY refinement (not from `result/cosine.txt`).

(a) Variable c itself, first 5000 decimals, degree bound 100 (`mine/search_mine.py`, `mine/search_mine_5000_100.out`):

```
lattice: 101 rows, 102 columns, 5000 decimals of c fed, variable c, degree bound 100 ; LLL seconds 182.9
log10 of the row norms, sorted, first 8: ['36.0', '36.0', '36.5', '36.5', '50.5', '50.5', '50.5', '50.5']
shortest row: content 1 ; factors (degree, multiplicity): [(1, 1), (2, 1), (97, 1)]
   small factor: x  (multiplicity 1)
   small factor: x^2 + (-1)*x + 1  (multiplicity 1)
factor of largest degree: degree 97 ; equal (up to sign) to result/polynomial.txt, coefficient by coefficient: True
rows among the 8 shortest that are polynomial multiples of result/polynomial.txt: 4
sha256 of the reduced basis (decimal entries, comma separated): e4b2714bd70f7897c09704bcea30149876c8e5c009a2a76b870fea4a56ade0f5
```

A second run of the same command gave the same sha256 of the reduced basis (LLL seconds 162.9).

(b) Variable c, first 4200 decimals, degree bound 97 (`mine/search_mine_4200_97.out`):

```
lattice: 98 rows, 99 columns, 4200 decimals of c fed, variable c, degree bound 97 ; LLL seconds 124.7
log10 of the row norms, sorted, first 8: ['36.5', '43.5', '43.5', '43.5', '43.5', '43.5', '43.5', '43.5']
shortest row: content -1 ; factors (degree, multiplicity): [(97, 1)]
factor of largest degree: degree 97 ; equal (up to sign) to result/polynomial.txt, coefficient by coefficient: True
```

(c) The authors' variable y = 2c/(1+c), nothing but the first 2800 decimals of c, degree bound 104
(`mine/search_mine_y.py`, `mine/search_mine_y_2800_104.out`):

```
lattice: 105 rows, 2800 decimals of c used (nothing else), variable y = 2c/(1+c), degree bound 104 ; LLL seconds 96.5
log10 of the row norms, sorted, first 10: ['15.0', '15.0', '15.5', '15.5', '15.5', '15.5', '16.0', '16.0', '28.0', '28.0']
shortest row as a polynomial in c: degree 104 ; factors (degree, multiplicity): [(1, 1), (2, 1), (2, 2), (97, 1)]
factor of largest degree: degree 97 ; equal (up to sign) to result/polynomial.txt, coefficient by coefficient: True
```

Three lattices of my own (two variables, three lengths of input, three degree bounds) return the polynomial of
`result/polynomial.txt`, coefficient by coefficient. In (c) the degree 104 and the factor degrees 1, 2, 97 and 2
(twice) of item 7 of `CLAIM.md` come out of my own lattice as well; the count of short rows is 8 = 104 - 97 + 1, as
it must be for the multiples of p of degree at most 104.

## 4. The authors' commands

Run in two copies of the claim folder that I made (`cp -r`), because the scripts rewrite files. A list of
sha256 values of all 61 files of the claim folder, taken before any of the authors' scripts ran, was compared
again at the end: `claim folder: all 61 files unchanged since I started`.

Step A, `sh code/run_checks.sh` (with PYTHON set), `real 1m58.858s`:

```
ok 1: sha256 of result/ files
ok 2: independent check: CHECK_P3: PASS
ok 3: one digit changed: CHECK_P3: FAIL
ok 4: refinement from the posted coordinates reproduces result/config.txt, contacts.txt and cosine.txt byte for byte, rank_ok True
ok 5: FLINT_CHECK: PASS
ok 6: calibration on (3,19), (3,25), (3,26): 3 of 3 identical to the table
RUN_CHECKS: PASS
```

The printed output is identical to `out/run_checks_default.txt` (diff empty). `diff -rq` of the copy against the
claim folder afterwards lists 7 files; in each the only differing lines are the timing fields ("seconds",
"lll_seconds", "sec"), for example `"lll_seconds": 33.4` against `"lll_seconds": 60.9` in `out/calib_3_26.json`
and `sec 4.3` against `sec 4.7` in `out/run_checks/step4.txt`. The step files `step2.txt`, `step3.txt`, `step5.txt`,
`step6.txt` came out byte for byte as saved, with the lines `CHECK_P3: PASS`, `FAIL T5b: |p(c*)| = 10^-4.2 ...`
(one digit changed), `FLINT_CHECK: PASS`, and three lines `identical to the polynomial in data/plain.txt: True`
(returned degrees 75, 89, 101).

Step B, `sh code/build_claim.sh . 3 33 104 2800 7000 eq` in the second copy, `real 1m3.196s`:

```
refined ./data/coordinates_3_33.txt digits 7000 residual_bits 23358.7 rank_ok True c = 0.806397613647562794335514760861 min gap 0.0021041716678727251505 sec 6.3
degree 97; height has 37 digits; decimals fed 2799; log10 of an upper bound of |p(c*)| with c* cut to 7005 decimals: -6977.2
CHECK_P3: PASS
check_p3 exit status 0
result/polynomial.txt: OK
result/cosine.txt: OK
result/config.txt: OK
result/contacts.txt: OK
```

(the last four lines are `sha256sum -c result/SHA256SUMS` after the rebuild). `diff -rq` against the claim folder
lists 4 files of `out/`: `refine_3_33.json` (`"seconds": 4.3` against `6.3`), `search_3_33.json`
(`"lll_seconds": 41.2` against `49.5`), `step1_refine.txt` (the path prefix `claim/data/` against `./data/`, as
`REPRODUCE.md` explains, and the seconds) and `step2_search.txt` (the same lll_seconds). Everything else,
including `out/step3_check_p3.txt` and `out/refine_3_33.cfg.txt`, is byte for byte the same. So the whole chain
posted coordinates -> configuration -> cosine -> lattice search on 2800 decimals -> polynomial gives the same
bytes again on this machine.

Step C, the two control commands of `REPRODUCE.md` (in the first copy; LLL 39.1 s and 38.0 s):

```
... "control_seed": 1, ... "factor_degrees": [[104, 1]], "degree": 104, "height_digits": 58, "log10_at_holdout": -2746.595789779013, "info_digits": 6076.3}
... "control_seed": 2, ... "factor_degrees": [[104, 1]], "degree": 104, "height_digits": 58, "log10_at_holdout": -2745.9613142556477, "info_digits": 6053.0}
```

Both numbers are those of item 10 of `CLAIM.md`, to the last digit; the two JSON files differ from the saved
`out/control_1.json` and `out/control_2.json` only in `lll_seconds` (33.1 against 39.1, 33.0 against 38.0).

Step D, `python code/table_record.py 3 33`: output identical to `out/table_record.txt` (diff empty); the two
code blocks of `TABLE_RECORD.md` are equal to `data/fetch_record.txt` and to `out/table_record.txt`
(`block 1 equal to data/fetch_record.txt: True ; block 2 equal to out/table_record.txt: True`). The seven sha256
values I recomputed for the files of `data/` are the recorded ones (for example
`95ea63224ad6583b6d67c46ee66a7239313649ee5ba48ecbd87445aed0e0c5fc  data/plain.txt`, 370526 bytes). My own look at
the saved index row: `index row 3-33: length 336 ; contains "&ast;": False ; "*": False ; "<math": False ;
"polynomial" (any case): False ; cosine text 0.806397613648 present: True`, and
`index.html: count of "needs more optimization" (any case): 0`.

## 5. Sentence by sentence against the folder

- One-sentence claim: each part reproduced by me (sections 1 to 4): 33 unit vectors, 66 contact pairs, no
  rattler, rank 97, t - c* = 4.3721e-13, degree 97, |p|/|p'| = 10^-7000.7 at the 7000-decimal c*, no proper factor
  over Q, factor of degree 97 of a polynomial of degree 104 from a search on 2800 decimals (authors' tool rerun with
  equal bytes, and my own lattice (c) with the same degrees).
- Item 4: `out/step1_refine.txt` has `rank_ok True`; `out/refine_3_33.json` has
  `'log10_lower_bound_abs_det_JtJ': -5.2495449715021545`, consistent with my ball 5.62930822489e-6.
- Item 7: `out/search_3_33.json` shows `'deg_bound': 104, 'p1_digits': 2800, 'digits_fed': 2799, 'transform': 'eq',
  'strict': True, ... 'early_stop': False, ... 'factor_degrees': [[1, 1], [2, 1], [97, 1], [2, 2]], ... 'degree': 97,
  'height_digits': 37, 'log10_at_holdout': -6977.190117904226, 'info_digits': 3599.3`, and its "poly" is equal to
  `result/polynomial.txt` (`search_3_33 poly equal to result/polynomial.txt: True`). In `code/algdep.py` the strict
  mode does `cstr = cstr[:2 + a.p1]` before the transform, feeds 9301 bits (below 2800 decimals, hence
  "digits_fed": 2799) and chooses the factor with `best_factor(first, cstr, a.p1 ...)`: the sentence "saw only the
  first 2800 decimals" and "the factor was chosen with the same decimals" is what the code does.
- Item 11: `out/first_sighting_3_33.json` shows `'deg_bound': 200, ... 'digits_fed': 8999, ... 'early_stop': False,
  ... 'holdout_digits': 10505`, has no "strict" field, and `poly equal to result/polynomial.txt: True`.
- Item 12: the saved copies show `v4: status 'LOCALMIN' ; number of attempts 1`,
  `v4 attempt: krawczyk True ; contacts 66 ; rattlers 0 ; c_interval_30 ['806397613647562794335514760860',
  '806397613647562794335514760861']`, `first 30 decimals of result/cosine.txt: 806397613647562794335514760860 ;
  equal to c_interval_30[0]: True`, `strict: status 'no polynomial for the cosine'`. I also opened the public
  files (plain GET, no login):

```
2026-11-25T12:21:25Z https://raw.githubusercontent.com/arhancanli/quantavane-spherical-codes/HEAD/certify/census/results_v4/d3_n33.json 200 3066 9e606b0ee4dae8619259e4fdd2889f7a2c70400b587f6286ee006cc9793caced
2026-11-25T12:21:25Z https://raw.githubusercontent.com/arhancanli/quantavane-spherical-codes/HEAD/certify/census/strict_v4/d3_n33.json 200 547 f9bfa51fa35eed477917ca1dafa6d94e3abf8066a4c3785edddb94e5f3580cd0
2026-11-25T12:21:25Z https://api.github.com/repos/arhancanli/quantavane-spherical-codes/commits?path=certify/census/results_v4/d3_n33.json 200 4686
2026-11-25T12:21:26Z https://api.github.com/repos/arhancanli/quantavane-spherical-codes/commits?path=certify/census/strict_v4/d3_n33.json 200 4686
```

  Both files are byte for byte the saved copies in `data/` (`v4 identical`, `strict identical`). In each of the
  two commit lists every date field (2 per list, author and committer, so one commit) reads
  `"date":"2026-11-07T16:13:48Z"`, the date given in `CLAIM.md`. I deleted the two commit-list responses after
  reading them, because they carry a third party's mail address; the two JSON copies and the plain file are kept
  in my scratch folder.
- `REPRODUCE.md`: versions, the 6 "ok" lines and `RUN_CHECKS: PASS`, `"seconds": 4.3`, `"lll_seconds": 41.2`,
  the list of files rewritten by step B (no other file changed in my copy apart from the four with timings), the
  sha256 check after step B, the control values and the table record: all as stated.

## 6. Problems and remarks

No mismatch between `CLAIM.md` / `REPRODUCE.md` and the folder was found, no object is missing, and every rerun
gave the same results (same bytes apart from timing fields and one path prefix). Remarks that do not change this:

1. The live table moved after the authors' fetch. My GET of the plain file:
   `2026-11-25T12:21:25Z https://spherical-codes.org/plain 200 370504 0e509a68b84b04568de7a9417cc78e223ece9be962cd547604ec632c99264b88`;
   it differs from `data/plain.txt` (370526 bytes): diff marks 761 lines, both sides counted, all in other rows
   (the first is row 4,127), while the
   rows 3,19 / 3,25 / 3,26 / 3,33 are unchanged and row (3,33) still reads `3,33,0.806397613648` with no
   polynomial. The claim speaks of the files fetched at 2026-11-25T11:24:21Z, so this is not a fault of the claim.
   The posted coordinates are unchanged:
   `2026-11-25T12:22:12Z https://spherical-codes.org/coordinates/3/33 200 1952 74c948ddff83e7c63311407b0cdf47d95d89ee25cc238679ae05ab8fc2b4ce28`
   (identical to `data/coordinates_3_33.txt`).
2. `REPRODUCE.md` step C says "near -2800"; the values are -2746.6 and -2746.0. `CLAIM.md` item 10 gives the exact
   numbers, which I obtained again; I read "near -2800, far from -7000" as loose wording, not as a mismatch.
3. "digits_fed" is 2799, not 2800: the tool feeds floor(2800 * log2(10)) = 9301 bits. The claim's wording ("saw only
   the first 2800 decimals") is an upper bound and holds.
4. The docstring of `code/check_p3.py` refers to a "PREREG.md of the run"; that file is not in the folder. No
   sentence of `CLAIM.md` or `REPRODUCE.md` rests on it.
5. The contact system has 99 equations for 97 free unknowns (two more contacts than a generic rigid code needs).
   That such a system has a solution at all is not automatic; numerically all 99 equations go to 10^-12160.71 in my
   refinement. An existence proof of an exact code is, as `CLAIM.md` says itself, not in the folder.
6. A slip of mine: one shell line with a misplaced "&" wrote two small files (a process id note and an error
   message) next to my scratch folder instead of inside it; I removed them at once. The claim folder was not
   touched (see the 61 hashes above). No injected instruction was met in any file or page I read.

## 7. What I reproduced, what I only spot-checked, what I did not check

Reproduced in full with my own programs: configuration, contact pairs, absence of rattlers, cosine and table
distance, rank 97 (ball determinant plus the rotation argument), degree, height, content, absence of a proper
factor over Q (own computation modulo 461 and 661, plus FLINT), sizes of p and p' at c*, the excess E, the y form;
my own refinement to 12100 decimals with all 7000 decimals of `result/cosine.txt` matched; the polynomial recovered
by three lattice searches of my own. Reproduced with the authors' tools: steps A, B, C, D of `REPRODUCE.md`, with
equal bytes apart from timings.

Only spot-checked or taken through the authors' tools: the calibration rows (3,19), (3,25), (3,26) (authors'
`code/calibrate.sh` rerun, not a search of my own); the code of `code/algdep.py`, `code/refine.py`,
`code/check_p3.py`, `code/flint_check.py` was read once, not audited line by line.

Not checked: the first-sighting run itself (degree bound 200, 9000 decimals; its tool version is not in the
folder, as item 11 says; I checked only the fields of the saved file); the content of the earlier public work beyond
the fields quoted in item 12; the live index page (only the plain file and the coordinates were fetched); whether
the polynomial is published elsewhere; the existence of an exact code and the minimality of p for an exact
cosine (both listed under "What is NOT shown"); the correctness of the libraries (mpmath with gmpy, FLINT's LLL
and arb) beyond the cross-checks above; whether LLL on 2800 decimals and a confirmation at 7000 decimals meets the
criterion's parenthesis ("mpmath findpoly/PSLQ at 60 digits, confirmed at 100 digits"), which `CLAIM.md` leaves to
the reader.

pass: true
