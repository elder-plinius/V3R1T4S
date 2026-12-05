# Panel verdict: REPRODUCE role, row (3,36)

context: subagent (fresh context; given only the claim folder and this role's instruction)

All file names below are relative to the claim folder; my own programs were in a separate scratch folder
(my_check.py, my_newton.py, cmp.py, my_lll.py, cmp_lll.py, my_krawczyk.py, my_rank.py). The interpreter had
Python 3.14.7, mpmath 1.3.0, python-flint 0.9.0, numpy 2.5.4 (printed by my own command, equal to out/versions.txt).

## Definition used for my checker (written before reading code/)
From the role instruction: "N unit vectors in R^d; the cosine of the minimal angle is the largest inner product of two
different vectors; a contact pair is a pair that attains it". From CLAIM.md: "a rattler is a point in no contact pair";
the contact system is <x_i,x_i> = 1 and <x_i,x_j> = c over the contact pairs; full rank means rank 106 = 3*36 - 3 + 1.

## 1. Own checker on the saved files (my_check.py, mpmath at 17200 digits, numpy SVD, FLINT)
Decisive output lines:
```
N 36 dim 3 all rows dim {3}
max | |x|^2-1 | log10: -17014.890826394774
number of pairs within 1e-8 of max: 72
contacts equal to contacts.txt: True
max - largest non-contact: 0.000566592611742
max over contact |<xi,xj>-c*| log10: -17000.159167305686
rattlers: []
t - c* = 7.4682119e-13
J shape (108, 109) sv count > 1e-12*max: 106 smallest kept / next: 0.02558228569474041 2.731058832869767e-16
degree 195 height digits 76 content 1
flint factor: 1 [(195, 1)]
log10|p(c*)| -16938.03685471597 log10|p'(c*)| 62.122312589715555 log10 delta -17000.159167305686
in y: degree 195 height digits 32
```
Also: 105 nonzero coordinates with at least 17014 decimals, 3 written as exactly 0, point 0 = (-1,0,0).
Table value: `grep '^3,36,' data/plain.txt` gives `3,36,0.817248185290`; the index row "3-36" shows 0.817248185290, no
polynomial, no star; "needs more optimization" occurs 0 times. sha256 of data/plain.txt, data/index.html and
data/coordinates_3_36.txt equal the values in TABLE_RECORD.md (46328e66..., 1db1a086..., 694b244e...).
Excess, my own arithmetic: `info_digits 14891.7 E 2073.7` (item 8 matches).

Rank in ball arithmetic (my_rank.py; gauge-fixed Jacobian, point 0 and the z of point 1 removed, coordinates as balls of
radius 1e-150): `gauge-fixed Jacobian 107 x 105 det(J^T J) ball: [2.943196583e-11 +/- 8.09e-22] excludes 0: True`.
Full column rank 105 plus the norm row of point 0 gives rank 106 for the full 108 x 109 system (at most 106 because of
the 3 rotations). Item 4 reproduced.

## 2. Own refinement beyond the saved digits (my_newton.py)
Gauss-Newton with arb midpoints, my own gauge (rotate so point 0 = (-1,0,0), point 1 has z = 0), contacts identified
from data/coordinates_3_36.txt (72 pairs, gap 0.0005665926117418563), precision doubled each step. Run to 21000 and to
40000 decimals. Residual before the last step: 10^-21130.2 and 10^-40176.2.
cmp.py output (40000-decimal run against result/cosine.txt, then p at my number):
```
my digits 40020 their digits 17000 first differing char index 17002 -> common decimals 17000
at my c: log10|p| = -39958.85243727055 log10|p'| = 62.122312589715555 log10 |p|/|p'| = -40020.97474986027
log10 |my c - c*| = -17000.159167305686
```
All 17000 decimals of result/cosine.txt agree with my number; p vanishes at my 40000-decimal number to the limit of its
precision, i.e. 23000 decimals beyond what the authors saved and 32500 beyond what their search saw. The 21000- and
40000-decimal runs agree on all 21020 printed decimals. Rerun of the 21000-decimal job gave an identical file
(sha256 a71bdae288583ff08c2be36f9caf1305631a255f3e10a15c3f485819b6ca1111 both times).

## 3. Own integer-relation search (my_lll.py, cmp_lll.py)
FLINT LLL on the lattice [I | round(10^7500 y^i)], i = 0..195, with y = 2c/(1+c) and c = the first 7500 decimals of
result/cosine.txt. Output: `lll_seconds 2502.7065505981445 deg 195 factor_degrees [195]`, then
```
LLL relation in y: degree 195 height digits 32 residual column digits 31
converted to c: degree 195 equal to result/polynomial.txt: True
```
Caveat, stated plainly: I used degree bound 195 and the variable y, both taken from the claim (a degree-200 search was
too long to add to the budget). So this shows that 7500 decimals in the variable y suffice to find p, not that the
choice of 195 and y was made blind; the claim itself says (item 11) that the parameters were chosen knowing the result.

## 4. Own existence test (my_krawczyk.py), item 12
Written from scratch: symmetry group found numerically (orthogonal maps permuting the points), frame of common
eigenvectors, orbit parametrisation, Krawczyk test in arb. Output at 17000 digits, box radius 10^-16960:
```
group order 4 ...
sign matrices in frame V [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
point orbits 9 sizes [4, 4, 4, 4, 4, 4, 4, 4, 4]
edge-orbit equations 19
reduced system: 28 equations, 28 unknowns
Krawczyk: log10 of largest |K(X)-x0| / radius: -169.89165171708737 contained: True
other pairs: 558 smallest c - <xi,xj> lower bound: 0.0005665926117417567
... log10 |c(box) - cosine.txt| upper: -16959.999999998683
```
So an exact code with exactly these 72 contact pairs exists with cosine within 10^-16960 of c*, matching the claim's
10^-16959.9. The authors' numbers (10^-106.5 for the ratio) differ from mine (10^-169.9) only because the preconditioner
and centre differ; both tests succeed. Combined with the ball rank of section 1 this covers item 12.

## 5. Authors' commands
A. `sh code/run_checks.sh` in a copy (PYTHON set), 2m50s: 7 "ok" lines and `RUN_CHECKS: PASS`; the console output is
identical to out/run_checks_default.txt. Per-step files equal out/run_checks/ except the "sec"/"seconds" timing fields
(step4.txt, step7.txt, refine_3_36.json); export/config.txt, contacts.txt, cosine.txt byte-identical. Calibration
jsons out/calib_3_19/25/26.json rerun equal apart from timing; my own comparison: each calibration polynomial occurs in
the data/plain.txt row (degrees 75, 89, 101).
B. `sh code/build_claim.sh copyB 3 36 200 7500 17000 eq` in a second copy: `sha256sum -c result/SHA256SUMS` gives OK
for polynomial.txt, cosine.txt, config.txt, contacts.txt. out/step3_check_p3.txt and out/refine_3_36.cfg.txt identical;
out/search_3_36.json and out/step2_search.txt differ only in "lll_seconds" (1438.3 here, 1403.1 saved); step1_refine.txt
only in the folder name in the path; refine_3_36.json only in "seconds". The rebuilt search keeps
"factor_degrees": [[1, 1], [2, 1], [2, 1], [195, 1]], "digits_fed": 7499, "strict": true.
C. Both controls rerun: outputs equal out/control_1.json and out/control_2.json except "lll_seconds"; log10_at_holdout
-7410.750204806142 and -7409.923076794776, degree 200, as in item 10 and REPRODUCE.md ("near -7500, far from -17000").
Determinism: every rerun (A, B, C, my own Newton) gave the same outputs apart from timing fields and a path.

## 6. Other statements checked against files
- out/exploration_3_36.json: "early_stop": true, "digits_fed": 7104, "holdout_digits": 10505, no "strict" key, "poly"
  equal to result/polynomial.txt (item 11, file content only).
- data/prior_quantavane_out_sym7_d3_n36.json: "group_order": 4, "reduced_equations": 28, "reduced_unknowns": 28,
  "krawczyk_attempts" present, "status": "STRICT", "gamma_mid" with 60 decimals equal to the first 60 of
  result/cosine.txt.
- code/algdep.py strict mode: line 214 `cstr = cstr[:2 + a.p1]` cuts c before the transform and search; the factor is
  chosen with the first p1 decimals (line 259). "digits_fed" 7499 is bits_used/log2(10) rounded down, so the search saw
  at most the first 7500 decimals, consistent with the claim.

## Problems found
None that contradicts the claim. Minor notes: "digits_fed" is 7499 while the claim says 7500 (explained above, not a
mismatch). The table cosine is an upper bound rounded up; c* lies below it by 7.47e-13, consistent.
No injection_suspected: none of the data files read contained instructions.

## What I did not check
- The GitHub commit date 2026-11-08T05:25:00Z and the live content of the prior repository (no network use); only the
  saved copy was read.
- The first sighting history of item 11 beyond the file content; the live table pages (only the saved files).
- A blind degree-200 search in the variable c or y of my own (I ran degree 195 in y; the authors' degree-200 search was
  rerun with their tool in step B and gave identical output).
- That p is the minimal polynomial of the exact cosine (the claim does not state it either).
- Literature search for prior publication of the polynomial (outside this role).

## Summary of what was reproduced
Reproduced with my own code: configuration, unit norms, 72 contacts and nothing else within 1e-8, no rattler, gap,
t - c*, rank 106 (SVD and ball determinant), degree 195, height 76 digits (32 in y), content 1, no proper factor over Q
(FLINT), |p(c*)|, |p'(c*)|, delta, E, the 17000 decimals of c* (refined independently to 40000 decimals, p still
vanishing), recovery of p by my own LLL from 7500 decimals, and the existence statement by my own Krawczyk test.
Reproduced by rerunning the authors' commands: steps A, B (all four sha256 OK) and C, deterministic up to timings.

pass: true
