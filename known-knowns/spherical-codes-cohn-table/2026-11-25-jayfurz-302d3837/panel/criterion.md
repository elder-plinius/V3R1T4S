# Panel verdict, role CRITERION: row (3,33) of the table of spherical codes, partial win p3

context: subagent (fresh context; given only the claim folder and this role's instruction)

Disclosure: besides the role instruction, my start-up context carried a short automatic index of the operator's
workflow notes. It holds nothing about row (3,33); I opened none of those notes and nothing from it is used here.

Work done on 2026-11-25, started at 12:12:38 UTC (output of `date -u`). Interpreter as given; its packages, printed
by my first command: `3.14.7 1.3.0 2.5.4 0.9.0` (Python, mpmath, numpy, python-flint), `gmpy2 2.3.2`, `scipy 1.18.1`.
No text that I read (files of data/, program output, web pages) asked me to do anything.

## 1. Decision in brief

Every clause of p3 is met by the evidence under a literal reading, except the parenthesis "(mpmath findpoly/PSLQ at
60 digits, confirmed at 100 digits)", which is not met as worded (the search was LLL with python-flint on 2800
decimals) and is met, with a wide margin, when read as the standard of evidence it describes (section 4). That
clause admits two readings; I take the second and say why. The row qualifies, the polynomial is new to the table,
the configuration is a code with a clear contact structure, the rank test holds, and the polynomial is a relation
and not a fit: my own lattice search, with my own program, another variable, another degree bound and another
number of decimals, returns the same polynomial, and my own control number shows no agreement beyond the decimals
fed.

## 2. What I ran

All programs named `my_*.py` are mine, written in my scratch space (not in the claim folder); they import nothing
from the claim's code.

a. `sha256sum -c result/SHA256SUMS` in the claim folder: 4 lines `OK`.
b. `sh code/run_checks.sh` in a second copy of the folder that I made (85 seconds here):

```
ok 1: sha256 of result/ files
ok 2: independent check: CHECK_P3: PASS
ok 3: one digit changed: CHECK_P3: FAIL
ok 4: refinement from the posted coordinates reproduces result/config.txt, contacts.txt and cosine.txt byte for byte, rank_ok True
ok 5: FLINT_CHECK: PASS
ok 6: calibration on (3,19), (3,25), (3,26): 3 of 3 identical to the table
RUN_CHECKS: PASS
```

   The per-step files of my rerun are identical (`cmp`) to out/run_checks/step1.txt, step2.txt, step3.txt, step5.txt
   and step6.txt; step4.txt differs only in the seconds (4.5 against 4.3).
c. `my_check_config.py` (exact integer arithmetic on the decimal strings, all 528 pairs):

```
points 33 dimension 3 decimals per coordinate: min 1 max 7017
coordinates written as exactly zero: [(0, 1), (0, 2), (1, 2)]
largest | |x_i|^2 - 1 | : 10^-7014.91
largest inner product over ALL pairs minus c*: sign +, 10^-7000.67
pairs within 1e-6 of the maximum: 66; pairs in contacts.txt: 66; equal sets: True
spread (max - min) of the inner products of the listed pairs: 10^-7014.93
largest inner product of a non-listed pair: pair (26, 30), c* minus it = 0.0021041716678727
degree histogram: {3: 12, 4: 9, 5: 12}
table value minus c*: 4.372057e-13
c* < table value: True ; c* rounded UP to 12 decimals equals the table value: True
posted coordinates: 33 points; largest Gram difference against the saved configuration: 2.220e-16; largest posted inner product 0.8063976136475630
```

   The line of contact degrees of the same output ends with `rattlers: []  sum/2 = 66`.
d. `my_check_poly.py` (own parser, exact rational evaluation, FLINT factorisation called by me, factor degrees
   modulo primes above 100 with FLINT nmod_poly, roots):

```
terms: 98, degree 97, zero coefficients: 0
height H = 2671726050718414594222755525582739790 (37 digits); content (gcd of coefficients) = 1; leading coefficient 600943707809825894724619744721; constant term -729
exact rational evaluation at c* (the 7000-decimal string): log10|p(c*)| = -6972.40, log10|p'(c*)| = 28.27, log10 delta = -7000.67; sign p(c*) -, sign p'(c*) +
  c* cut to   60 decimals: log10 delta = -60.44
  c* cut to  100 decimals: log10 delta = -100.20
  c* cut to 2800 decimals: log10 delta = -2800.26
  c* cut to 5000 decimals: log10 delta = -5000.80
  c* cut to 7000 decimals: log10 delta = -7000.67
FLINT factor(): content 1, factors (degree, multiplicity): [(97, 1)]
possible degrees of a factor over Q common to all 7 primes tried: [0, 97]
gcd(p, p') has degree 0
complex roots: 97; real roots: 9; real roots in (0,1): [0.2225986316441377, 0.2821884258527291, 0.28947966615807835, 0.3611156422954006, 0.8063976136475628]
distances from c* to the nearest three roots (complex included): ['0', '0.192', '0.192']
in y = 2c/(1+c): degree 97, content removed 39614081257132168796771975168, height 8307245603598518 (16 digits)
(D+1) log10(2H+1): in c 3599.3, in y 1589.6
```

e. `my_lll.py`: my own lattice search. It keeps only the first 4200 decimals of c*, works in the variable c itself
   (no change of variable), degree bound 97, exact rational powers, FLINT LLL in pieces of 500 bits. Then the same
   on a control number (decimals 14 and later replaced by digits from `random.Random(4711)`):

```
VAR c, degree bound 97, decimals seen 4200 (P = 13952 bits), control seed None, seconds 85.8
shortest row: 122.5 bits; median row: 145.5 bits; (random expectation about P/(DEG+1) = 142.4 bits)
candidate in c: degree 97, content -1, factor (degree, multiplicity): [(97, 1)]
  factor of degree  97 (multiplicity 1): log10|g| at the number cut to 4200 decimals: -4172.1; at all 7000 decimals: -6972.4; equal to result/polynomial.txt: True
VAR c, degree bound 97, decimals seen 4200 (P = 13952 bits), control seed 4711, seconds 84.3
shortest row: 145.5 bits; median row: 145.5 bits; (random expectation about P/(DEG+1) = 142.4 bits)
  factor of degree  97 (multiplicity 1): log10|g| at the number cut to 4200 decimals: -4156.9; at all 7000 decimals: -4156.7; equal to result/polynomial.txt: False
```

f. Blind run of the folder's own search tool: I wrote a file whose "c" keeps the first 2800 decimals of the "c" of
   out/refine_3_33.json and replaces the 4210 later ones by pseudo-random digits, and ran
   `code/algdep.py <that file> --deg 104 --p1 2800 --transform eq --strict --quiet`:

```
"factor_degrees": [[1, 1], [2, 1], [97, 1], [2, 2]], "degree": 97, "height_digits": 37, "log10_at_holdout": -2772.288253856046
blind rerun (input: 2800 true decimals, then pseudo-random digits): poly equal to result/polynomial.txt: True
```

   So the returned polynomial depends on nothing beyond the first 2800 decimals, as CLAIM.md item 7 says; I also
   read code/algdep.py and the cut `cstr = cstr[:2 + a.p1]` comes before the change of variable.
g. `my_rigidity.py` (section 5), `my_extra.py` (sign change, further digits, symmetry, mpmath at 60 and 100 digits),
   `my_krawczyk.py` (interval test, section 5), `my_null.py` (section 6).
h. Table and earlier work, read by me with `curl` (one request per file):

```
2026-11-25T12:16:52Z  https://spherical-codes.org/plain  200 370504  sha256 b19e23cf22c8ea434c4917fa10a82682683011df4f8c187c222dd0654ba3a2d6
26:3,33,0.806397613648
2026-11-25T12:17:28Z  https://spherical-codes.org/  200 2896285  sha256 c579f7b3bde143b179ff88df7b27da2f010996cdbb14091dcfb16b19c1bfa5a8
row 3-33 identical in live and saved index: True
live index: "needs more optimization" occurs 0 times; "&ast;" 33 times; "Minimal polynomial" 96 times
```

## 3. The criterion, clause by clause (literal reading)

1. "An exact-angle certificate". The words after the colon say what the certificate consists of: a configuration, a
   cosine shown algebraic by a numerical search with a confirmation at higher precision, a table match, a rigidity
   check, a polynomial. The standard the criterion itself sets for "shown" is numerical (a search at 60 digits can
   never be a proof), so I do not read "certificate" as "proof". The folder supplies all five parts. MET, as a
   numerical certificate; CLAIM.md labels it NUMERICAL and lists what is not shown.
2. "for an unstarred, unlabeled row that has no minimal polynomial listed". My own reading of the saved files:
   `row(s) 3,33 raw repr: ["'3,33,0.806397613648'"]` (no fourth field); the index row has the cells 3, the link 33
   with no `&ast;` after it, the cosine, and the reference to Kottwitz 1991, with no `<math` and no label text;
   `starred rows with d=3: ['7', '8', '9', '10', '11', '12', '13', '14', '15', '24']`;
   `claimed polynomial occurs verbatim in plain.txt: False ; its leading coefficient string occurs in plain.txt: False`;
   `rows with cosine 0.806397613648: [['3', '33', '0.806397613648']]`. My own fetch (2h above) shows the same row,
   still without a polynomial. The index page says that a star marks cases known to be optimal and that a listed
   minimal polynomial means "a code with this exact angle has been proved to exist". MET.
3. "a configuration whose minimal-angle cosine is shown (mpmath findpoly/PSLQ at 60 digits, confirmed at 100
   digits) to be an algebraic number". The configuration is a code: 33 points, unit to 10^-7014.91, and the largest
   inner product over all 528 pairs is c* to 10^-7000.67 (c* is the cosine of this configuration cut to 7000
   decimals; no pair lies above it). The cosine is the cosine of the configuration and of the posted code (Gram
   difference 2.220e-16). "Shown to be an algebraic number": see section 4. MET under the reading of section 4;
   NOT met as worded.
4. "matching the table value to 1e-12". `table value minus c*: 4.372057e-13`, and c* rounded up to 12 decimals is
   the table value (the table gives upper bounds rounded up). MET.
5. "with the contact structure verified rigid". See section 5. MET in the sense tested by the folder (rank of the
   contact system), at the numerical point.
6. "adds a polynomial the table lacks". result/polynomial.txt is in the notation of the table's plain file, is
   primitive, has a positive leading coefficient like all 671 polynomials of the saved plain file
   (`table polynomials starting with a minus sign: 0`), has no proper factor over Q (FLINT factorisation and,
   separately, factor degrees modulo 7 primes), and is not in the table. The same tools return the table's own
   polynomials for (3,19), (3,25), (3,26) character for character (step 6 of my rerun). MET.

## 4. The parenthesis: two readings, and the one I take

Reading A (as worded): the tool is mpmath findpoly/PSLQ, the search is at 60 digits, the confirmation at 100.
Reading B (by purpose): the parenthesis describes the standard of evidence for "shown": an integer-relation search
finds the polynomial from a limited number of digits, and digits the search did not see confirm it; 60 and 100 are
the base case of that scheme.

Facts, from my own runs:
- "confirmed at 100 digits" holds as worded, with mpmath alone:
  `mpmath, mp.dps = 110, c* cut to 100 decimals: |p| = 1.1728e-72, |p'| = 1.8454e+28, |p/p'| = 6.3551e-101`.
- "mpmath findpoly/PSLQ at 60 digits" cannot hold for this number, whoever tries: a polynomial of degree 97 with
  98 coefficients needs `(D+1) log10(2H+1)` = 1589.6 digits in the best variable known here (3599.3 in c), and 97
  is prime, so if c is a root of p its field holds no number of lower degree other than the rationals. What the
  literal recipe gives on c*:
  `mpmath.findpoly(c* to 60 decimals, n=4, maxcoeff=10^6) at mp.dps = 60 returns: None`,
  `mpmath.findpoly(c* to 60 decimals, n=8, maxcoeff=10^6) at mp.dps = 60 returns: [532081, 383364, -156685, -424628, 221126, -725525, 107494, -45319, 261322]`,
  and that polynomial of degree 8 is a fit, not a relation:
  `|q(c*)| with c* cut to 100 decimals = 1.578e-46`. With the default maxcoeff the call returns `None`.
- The folder's evidence, in the terms of the recipe: search on 2800 decimals (LLL, python-flint), confirmation on
  7000 decimals, so 4200 decimals the search did not see, against 40 in the recipe. Verified by my blind run (2f).
  The final check of the folder (code/check_p3.py) uses mpmath only.
- My own search (2e) used 4200 decimals in another variable and gives the same polynomial, with 2800 unseen decimals.

I take reading B, for three reasons. (i) Under reading A no polynomial of this size could ever qualify, however
correct; the table's own listed polynomials of degree 75, 89 and 101 for (3,19), (3,25), (3,26) could not be found
at 60 digits either, so reading A would make p3 empty for rows of this kind, which is not a sensible meaning for
a named partial win about "a polynomial the table lacks". (ii) The parenthesis is a sketch, not a full procedure
(no degree bound, no coefficient bound, no tolerance; my runs above show the outcome at 60 digits depends on those
unstated settings), so it cannot be applied as worded without filling it in. (iii) Its purpose, to keep a fit to
the digits from passing as a relation, is served here far beyond the base case, and nothing in the departure makes
the test easier: more digits, a larger unseen part, the same kind of algorithm. CLAIM.md states the departure
openly and leaves the decision to the reader; this is my decision.

What "shown to be an algebraic number" amounts to here. Proved (exact arithmetic): p is primitive, of degree 97,
with no proper factor over Q; p changes sign between c* and c* + 10^-7000
(`sign of p at c*: -; sign of p at c* + 10^-7000: +; sign change (exact arithmetic): True`), so p has a real root
within 10^-7000 of c*. Numerical: that the cosine of the configuration is that root. The Newton correction of p at
c* and the further digits of the refinement agree as far as the folder holds digits:
`Newton correction -p(c*)/p'(c*) times 10^7012, integer part: 213913497824` against
`digits of "c" in out/refine_3_33.json after the 7000 decimals of cosine.txt: 2139134978`.
Not shown by anyone: that the cosine of an exact code equals a root of p.

## 5. "Rigid": what is verified, and at which point

What the folder verifies: the Jacobian of the contact system (33 norm equations and 66 contact equations in the
unknowns x_1..x_33 and c) has rank 97 = 3*33 - 3 + 1 at the saved numerical point; check T4 is a 30-digit singular
value count, and code/refine.py reports that its ball for det(J^T J) excludes 0 at the refined point (rerun by me
in 2b: `rank_ok True`). This is first-order rigidity of the contact structure as a system of equalities, with c
free: near the point, the solutions are the rotations of the point only. It is tested at a numerical point, not
at an exact solution, and it is not a test of the one-sided (packing) kind. The claim sentence says "full rank"
and does not use a wider word. I accept this as "the contact structure verified rigid": it is the property that
ties the cosine to the contact structure.

My own checks (`my_rigidity.py`):

```
(a) Jacobian 99 x 100: singular values: largest 8.4763, 97th 0.092386, 98th 1.698e-16, 99th 7.163e-17
(b) exact Jacobian at the coordinates cut to 40 decimals: rank modulo 2305843009213693951 = 97 (3N - 2 = 97)
(c) the same without the column of c: rank modulo that prime = 96 (3N - 3 = 96)
    the three rotations are exactly in the kernel of that integer matrix: True
(d) dimension of the space of self-stresses of the bar framework (left kernel, 99 rows): 3
    linear programme: status 0 (Optimization terminated successfully); largest possible smallest stress, with the stresses summing to 1: 1.174281e-04 (mean stress 1.515152e-02)
    that stress: min 1.174281e-04, max 2.834878e-02, all positive: True; equilibrium residual |Jb^T y|_max: 7.63e-17
(e) rotations that map the configuration to itself (found from images of the pair (0,3)): 3
    order 3, angle 120.000000 degrees, fixed points 0, largest coordinate error 2.22e-16
```

(b) with the rotations gives rank exactly 97 for that rational matrix. (d) is beyond what the folder tests: a
self-stress that is positive on all 66 pairs exists numerically (double precision), which with (c) is the one-sided
first-order rigidity of the code as a packing. The contact pairs are not a choice: they are the 66 pairs at the
maximum, and the next pair is 0.0021 lower.

The contact system has 99 equations for 97 free unknowns, so a small residual at a numerical point does not by
itself give an exact solution. The symmetry (e) explains the two extra equations: `my_extra.py` finds
`largest |G[s(i),s(j)] - G[i,j]| over all pairs, exact: 10^-7014.7`, `contact pairs mapped to contact pairs: True`,
`orbits of points: 11; orbits of contact pairs: 22`. On the symmetric system (34 unknowns, 34 equations) I ran an
interval test of my own (`my_krawczyk.py`, python-flint arb):

```
log10 of the largest |F_i| at the midpoint (upper bound): -7014.9
Krawczyk test with r = 10^-7005: largest (|Y F(m)|_i + sum_j |I - Y DF(X)|_ij r) / r = 4.9504e-11 (must be < 1): PASS
on the whole box: smallest (c - <x_i,x_j>) over the 462 non-listed pairs: lower bound 0.00210417166787273; pairs not proved below c: 0
midpoint of c minus c* (cosine.txt), times 10^7012: 213913497824.76
p at (midpoint of c) -/+ 10^-7005: signs - +; proved sign change: True
KRAWCZYK: PASS
```

If my program is right, an exact code with exactly these 66 contact pairs exists, its cosine lies within 10^-7005
of the midpoint, and p has a root within 10^-7005 of the same midpoint. This is my own computation, read by nobody
else, and it is not part of the folder; the folder holds no existence proof, as CLAIM.md says. It does not show
that the two numbers are equal.

## 6. Null models

A null model applies to this kind of claim: "c* has no integer relation of this size and the polynomial is a fit
to the decimals the search saw". Under it the polynomial should agree with c* on about as many decimals as the
search saw and no more.

- The folder's controls (out/control_1.json, out/control_2.json, read by me): `"first_bits": 91.5, "median_bits": 92.0`,
  `"log10_at_holdout": -2746.595789779013` and `-2745.9613142556477`, against `"first_bits": 51.0, "median_bits": 95.0`
  and `"log10_at_holdout": -6977.190117904226` for c*. I did not rerun these two; my own control (2e) behaves the
  same way: -4156.7 at all 7000 decimals for a search that saw 4200, against -6972.4 for c*.
- Positive controls: the calibration rows (step 6 of my rerun), three of three identical to the table.
- My own count (`my_null.py`), a union bound over every polynomial a search of this size could return:

```
degree <= 97, |coefficients| <= height of p (variable c): log10(number of polynomials) <= 3599.3; log10(measure of numbers within 10^-7000 of one of their roots) <= -3398.4
degree <= 104, |coefficients| <= 2^51 (size of the row the folder search returned, variable y): log10(number of polynomials) <= 1643.6; log10(measure of numbers within 10^-7000 of one of their roots) <= -5354.1
degree <= 97, |coefficients| <= 2^122.5 (size of the row my own search returned, variable c): log10(number of polynomials) <= 3643.4; log10(measure of numbers within 10^-7000 of one of their roots) <= -3354.3
decimals of c* beyond those a search saw: folder search 7000 - 2800 = 4200; my search 7000 - 4200 = 2800
```

  The folder's E = 3366.4 is the first line with further margins taken off; it is on the cautious side (it uses
  the height in c, 37 digits, where the search variable has 16).
- Shape: the constant term is -729 next to coefficients of up to 37 digits, and the candidate of degree 104 splits
  with a factor of degree 97; a fit has neither feature (both controls of the folder return `"factor_degrees": [[104, 1]]`).
- The search parameters of the folder were chosen knowing the polynomial (CLAIM.md item 11 says so). That freedom
  is a few choices against thousands of unseen decimals, and my search with other parameters and another program
  gives the same polynomial.

The null model is rejected. This is strong numerical evidence and not a proof.

## 7. Problems found

1. The parenthesis of the criterion is not followed as worded (section 4). Disclosed in CLAIM.md.
2. No proof that the cosine of an exact code is a root of p, and no existence proof in the folder. Disclosed in
   CLAIM.md. By the table's own rule for listing a polynomial ("proved to exist") the folder alone would fall short.
3. The saved data/plain.txt (recorded fetch time 2026-11-25T11:24:21Z) is not what the table served to me at
   2026-11-25T12:16:52Z:
   `rows live 14681, saved 14682`, `only in saved: [('13', '509')]`, `rows present in both that differ: 354`,
   `of these, live cosine lower than saved: 354; higher: 0`, `rows whose polynomial field differs: []`,
   `rows with d = 3 that differ: []`, and rows (3,33), (3,19), (3,25), (3,26) are identical in both. I cannot tell
   whether the table changed in between or the saved copy is older than its record says; a header request of mine
   gave `date: Wed, 25 Nov 2026 12:29:33 GMT`, `last-modified: Wed, 25 Nov 2026 12:29:07 GMT`,
   `content-length: 370504`, so the header does not date the change. It does not touch the row or the calibration
   rows.
4. CLAIM.md item 12 names two files of the public repository https://github.com/arhancanli/quantavane-spherical-codes.
   Its file list (read by me at 2026-11-25T12:17:43Z, HTTP 200, 45993 entries) has eight paths that mention this
   row. The two named ones have the sha256 recorded in data/prior_work_record.txt (9e606b0e... and f9bfa51f...,
   recomputed by me on my own copies). The others, opened by me: certify/census/exact_v4/strict/d3_n33.json
   ("status": "coordinates not recognised as exact"); certify/paper_v6/phase2/out_open/d3_n33.json ("status":
   "no symmetry"; same sha256 as the paper_v8 copy); certify/paper_v7/verify/out_exact/d3_n33_LOCALMIN_1e-10.json
   ("status": "LOCALMIN", the same "c_interval_30"; same sha256 as the paper_v8 copy);
   certify/paper_v9/recog/out_all/d3_n33.json ("maxdeg": 30, "status": "no polynomial of degree <= 30", with 60
   digits of c that equal the first 60 decimals of result/cosine.txt). The item 3_33 is not in
   certify/paper_v9/recog/recognised_pass1.txt. None of them holds a polynomial for this row, so the result is not
   contained in that work as far as I read it; the credit in item 12 is fair but its list is not complete.
   (That repository reports "no symmetry" where I find a rotation of order 3; this does not bear on the claim.)
5. "Rigid" is tested by the folder as a rank at a numerical point only (section 5). Acceptable for the clause; the
   one-sided test and the interval test are mine.
6. Small: REPRODUCE.md does not say that step A leaves the lattice search of the claim itself out (the script
   header does); the search is rerun only by step B. My blind run (2f) covers that step.

None of these changes a clause from met to not met, apart from the reading question of point 1.

## 8. What I did not check

- The text of the bank entry: I have only the quotation in CLAIM.md, which agrees with the clauses quoted in my
  instruction.
- The literature beyond the table and the one repository (a web search was not available to me). CLAIM.md says the
  same about itself.
- The inside of FLINT, arb, mpmath, numpy and scipy; the first-sighting run of item 11 (I only read its output
  file: `'deg_bound': 200, 'p1_digits': 9000`, no "strict" field, poly equal to result/polynomial.txt: True);
  the two control runs of the folder (read, not rerun); step B of REPRODUCE.md as one command.
- Optimality of the code: not claimed, not needed for p3, not tested.
- My own programs have had no second reader.

Note on my own conduct: one of my commands wrote and at once removed a one-line temporary file in the system's
temporary folder (to look up the machine name for the scan of this file); everything else I wrote is in my scratch
space or is this file.

## 9. Scope

confirmed_scope: For row (3,33) of the table at https://spherical-codes.org/ (cosine 0.806397613648, with no star, no label and no polynomial both in the saved files and in my own fetch at 12:16 to 12:17 UTC on 2026-11-25), the integer polynomial p of degree 97 in result/polynomial.txt (sha256 302d38379ec9c2222e3164996875a41ce0f5cfb42f99b5a42744531a4888d921), which is primitive and has no proper factor over Q, satisfies |p(c*)| / |p'(c*)| = 10^-7000.7 at the 7000-decimal number c* of result/cosine.txt, where c* is, to 10^-7000, the largest inner product of the 33 vectors of result/config.txt, which are unit to 10^-7014.9, have the Gram matrix of the posted code to 3.2064e-16, have exactly 66 contact pairs, no rattler and every other pair at least 0.0021 lower, give a contact system whose Jacobian has rank 97 at that numerical point, and give t - c* = 4.3721e-13 for the table value t, and p is returned unchanged by a lattice search that saw only the first 2800 decimals of c* (the folder's tool, variable y = 2c/(1+c), degree bound 104) and by my own lattice search that saw only the first 4200 decimals (variable c, degree bound 97), while control numbers give no agreement beyond the decimals fed; it is NOT shown that the cosine of an exact code is exactly a root of p (the agreement is numerical, to about 7000 decimals), the folder holds no proof that an exact code with these contact pairs exists, the search was LLL with python-flint on 2800 decimals and not mpmath findpoly/PSLQ at 60 digits, and nothing is shown about optimality of the code or about the literature beyond the table and one public repository.

Result for the role: a genuine instance of p3 for the single row (3,33), not contained in the table or in the earlier
public work that I opened, under reading B of the parenthesis; under reading A it would fail on that clause alone.

pass: true
