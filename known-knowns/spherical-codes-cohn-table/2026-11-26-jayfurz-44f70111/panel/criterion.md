# CRITERION skeptic: row (3,98), partial win p3

context: subagent (fresh context; given only the claim folder and this role's instruction)

A memory index of the operator's private notes was present in this session's start-up context; I did not open it or any file it names and did not use it.

No instruction-like text was met in the files I read (nothing to report under injection_suspected).

## Decision in short

- Every computed statement of the claim's one-sentence summary that I tested with my own programs held (section 1).
- The polynomial is not a fit to the digits: my own lattice search, given only the first 2600 decimals of c*, returned the same polynomial, and it keeps vanishing on the 3900 further decimals of result/cosine.txt (1.4).
- Two clauses of the criterion admit two readings: the parenthesis "(mpmath findpoly/PSLQ at 60 digits, confirmed at 100 digits)" and "the contact structure verified rigid" for a code with 2 rattlers. I say below which reading I take for each and why (section 2). Read to the letter as a recipe, the parenthesis is NOT met; read as the standard of evidence that the word "shown" must reach, it is met with a wide margin. I take the second reading.
- Nothing in the table subsumes the result (1.3, 1.6).
- Verdict: under the readings stated in section 2 the result is a genuine instance of the partial win p3, so I pass it. What the pass covers is the line confirmed_scope at the end, no more.

## 1. What I ran

Programs named my_*.py are my own, written for this check and kept in my scratch space; they import nothing from code/. Interpreter: the one provided; my command printed `3.14.7 1.3.0 2.5.4 0.9.0` for Python, mpmath, numpy, python-flint. The longer runs were started with `nice` and `timeout`, at most two at a time; their recorded process ids were 2869963, 2872855, 2882120 and 2897206, all four ended by themselves, and I stopped no process.

### 1.1 Object files

`sha256sum -c result/SHA256SUMS` in the claim folder:

```
result/polynomial.txt: OK
result/cosine.txt: OK
result/config.txt: OK
result/contacts.txt: OK
```

The sha256 of result/polynomial.txt listed there is 44f70111dfdd297e80b527aceabbf3a7760af1971394460663604188cf7d21d3.

### 1.2 Configuration, cosine, contact pairs, table value, rank (my_config.py; python-flint balls, numpy, exact rationals)

```
points 98, coordinates per point [3], decimals of c* 6500
largest | |x_i|^2 - 1 | : 10^-6514.9
largest inner product over all 4753 pairs: pair (0, 2), value minus c*: 10^-6500.6 (sign +)
pairs within 1e-6 of the largest: 204; pairs in contacts.txt: 204; same set: True
over the pairs of contacts.txt: largest |<x_i,x_j> - c*| = 10^-6500.6; number above c*: 204, below: 0
largest (pair - c*) over ALL pairs (a positive value is a pair above the cut c*): 10^-6500.6
largest inner product outside contacts.txt: pair (67, 97), c* minus it = 0.00254198733761
points in no contact pair: [96, 97]; contact degrees histogram: [(0, 2), (3, 12), (4, 48), (5, 36)]
  point 96: nearest other point 50, c* minus that inner product = 0.00254198733761
  point 97: nearest other point 67, c* minus that inner product = 0.00254198733761
contact graph on the 96 points of the system is connected: True
row of data/plain.txt: fields 3, cosine 0.931239991046, polynomial field ''
t - c* = 4.3088857e-13 ; |t - c*| <= 1e-12: True ; c* rounded up to 12 decimals equals t: True
posted file: 98 points
posted code (normalised): largest inner product 0.93123999104556917400 ; table minus it 4.30826e-13
largest |Gram(saved) - Gram(posted)| over ALL pairs (rattlers included): 6.17741e-16
largest |Gram(saved) - Gram(posted)| over pairs with a rattler: 6.17741e-16
pairs of the posted code within 1e-8 of its largest inner product: 204; same set as contacts.txt: True
Jacobian (no gauge) 300 x 289: singular values: largest 14.55, 286th 0.03599, 287th 1.27e-15, 288th 4.24e-16, 289th 3.05e-16
numerical rank (above 1e-9 of the largest): 286 ; unknowns minus 3 rotations: 286
same without the column of c (300 x 288): rank 285 (3*96 - 3 = 285); smallest non-zero singular value 0.03599
exact rank over Q of the Jacobian at the point cut to 40 decimals: 286 (needed 286)
equations 300, unknowns after removing rotations 286, surplus of equations 14
```

Reading of these lines:
- The configuration is a code whose largest inner product is c*: over all 4753 pairs (rattlers included) no pair exceeds the cut number c* by more than 10^-6500.6, and the pairs at the top are exactly the 204 of result/contacts.txt. All 204 lie just above c* and none below, as expected for a number cut (not rounded) to 6500 decimals.
- The contact pairs are not a choice: the next pair is 0.00254 below, and the same 204 pairs come out of the posted file with a tolerance of 1e-8.
- The saved configuration is the posted code: all Gram entries agree to 6.2e-16, the two rattler rows included (CLAIM.md says the folder has no check of the rattler rows against the posted file; this is one).
- Rank: 286 of 286, three ways (singular values in double precision with a gap from 0.036 to 1.3e-15; the same without the column of c; exact rank over Q of the Jacobian at the point cut to 40 decimals). The 3 missing dimensions are the rotations, which lie in the kernel for any point set.
- The system has 14 more equations than unknowns. A full-rank Jacobian therefore says the solution is isolated if it exists; it does not by itself give existence. CLAIM.md does not say otherwise.

### 1.3 Polynomial (my_poly.py; own parser, FLINT factorisation, factor degrees modulo primes, balls and mpmath)

```
characters 2417; only characters of the /plain notation: True
degree 86; height 1072490212013136375793790932 (28 digits); content 1; leading coefficient 65553285304132687104; constant term 729; zero coefficients 0
FLINT factor over Z: content 1; (degree, multiplicity): [(86, 1)]
factor degrees modulo primes: [(101, [1, 4, 20, 61]), (103, [2, 84])]
degrees possible for a factor over Q after 2 primes: [0, 86]
flint: log10|p(c*)| = -6476.74, log10|p'(c*)| = 23.88, log10 of the Newton step = -6500.62, ball for p'(c*) excludes 0: True
sign of the Newton step (c* is cut down, so a root just above c* gives +): +
  c* cut to   60 decimals: log10|p| =    -37.20, log10 of the Newton step =    -61.07
  c* cut to  100 decimals: log10|p| =    -78.00, log10 of the Newton step =   -101.88
  c* cut to 1000 decimals: log10|p| =   -976.14, log10 of the Newton step =  -1000.01
  c* cut to 2600 decimals: log10|p| =  -2576.70, log10 of the Newton step =  -2600.57
  c* cut to 5000 decimals: log10|p| =  -4977.01, log10 of the Newton step =  -5000.89
  c* cut to 6500 decimals: log10|p| =  -6476.74, log10 of the Newton step =  -6500.62
sign of p at c* - 1e-30 and at c* + 1e-30: - +
mpmath: log10|p(c*)| = -6476.7409, log10|p'(c*)| = 23.8763, log10 Newton step = -6500.6173
sign changes of p on a grid of step 5e-5 over [-1,1]: 8, at about [-0.7669, -0.5947, -0.5557, -0.5062, -0.5029, -0.5004, 0.7877, 0.9313]
data/plain.txt: rows 14603, rows with a polynomial 666, largest listed degree 101 at row ('3', '26')
rows listing this polynomial or one that vanishes at c* to 40 digits: []; other rows with cosine 0.931239991046: []
dimension 3: rows 1017 (N from 7 to 1024); with a polynomial: [7, 8, 9, 10, 12, 13, 14, 15, 16, 17, 18, 19, 20, 22, 24, 25, 26, 27, 30, 31, 32, 38, 42, 48, 50, 52, 120, 180, 270, 300]
null count: log10 #{integer polynomials, degree <= 86, height <= H} = 2377.8 ; with 2D roots-neighbourhoods of radius 10^-6500.6: log10 of the chance for a random number <= -4120.5
```

Reading: degree 86, content 1, positive leading coefficient, one factor of degree 86 over Z (so no proper factor over Q; the patterns modulo 101 and 103 alone leave only the degrees 0 and 86, an argument that does not rest on FLINT's factoring over Z). The Newton step from c* is 10^-6500.62 and p changes sign between c* - 1e-30 and c* + 1e-30, so p has a real root within 10^-6500.6 of c*. No row of data/plain.txt lists this polynomial or any polynomial that vanishes at c*, and no other row has this cosine.

### 1.4 My own lattice search on fewer decimals (my_lll.py)

One call of FLINT's LLL on the lattice (identity | floor(2^B y^i)), i = 0..90, with y = 2c/(1+c) computed as an exact rational from the first 2600 decimals of result/cosine.txt and nothing else; the factor is chosen at those 2600 decimals; the other decimals are read only afterwards. Command: `my_lll.py result/cosine.txt result/polynomial.txt y 90 2600`. Output:

```
var y, degree bound 90, decimals seen 2600, bits 8629, LLL seconds 26.3
row sizes in bits: shortest 58.0, second 58.0, median 100.0
candidate in c: degree 90; factors (degree, multiplicity): [(1, 1), (1, 1), (2, 1), (86, 1)]
kept factor: degree 86, height digits 28, log10|g| at the 2600 decimals seen: -2576.7
kept factor identical to result/polynomial.txt: True
  log10 |g(c* cut to 2600 decimals)| <= -2576.7
  log10 |g(c* cut to 3100 decimals)| <= -3076.1
  log10 |g(c* cut to 5000 decimals)| <= -4977.0
  log10 |g(c* cut to 6000 decimals)| <= -5976.2
  log10 |g(c* cut to 6500 decimals)| <= -6476.7
```

So a search that saw 2600 decimals returns the claimed polynomial, and its value at c* keeps falling by one order per decimal up to the 6500 decimals in hand: 3900 decimals of agreement that this search never saw.

A second run without any change of variable, in c itself, with degree bound 88 and the first 3300 decimals (`my_lll.py result/cosine.txt result/polynomial.txt c 88 3300`):

```
var c, degree bound 88, decimals seen 3300, bits 10954, LLL seconds 39.4
row sizes in bits: shortest 89.5, second 91.0, median 127.0
candidate in c: degree 88; factors (degree, multiplicity): [(2, 1), (86, 1)]
kept factor: degree 86, height digits 28, log10|g| at the 3300 decimals seen: -3276.3
kept factor identical to result/polynomial.txt: True
  log10 |g(c* cut to 3300 decimals)| <= -3276.3
  log10 |g(c* cut to 3800 decimals)| <= -3776.5
  log10 |g(c* cut to 5000 decimals)| <= -4977.0
  log10 |g(c* cut to 6000 decimals)| <= -5976.2
  log10 |g(c* cut to 6500 decimals)| <= -6476.7
```

The same polynomial again, so the variable y = 2c/(1+c) of the folder's search is not what makes the polynomial appear.

### 1.5 Side checks (my_extra.py)

```
a) polynomials listed in data/plain.txt: 666; with (D+1) log10(2H+1) > 60: 96; > 100: 73
   largest five (information digits, degree, d, N): [(3925.0, 101, '3', '26'), (2724.1, 64, '10', '31'), (2681.9, 68, '8', '23'), (2629.9, 89, '3', '25'), (2422.2, 52, '22', '110')]
   this claim: 2377.8 information digits, degree 86
b) posted code (3,19): 19 points, 34 pairs within 1e-8 of the largest inner product, points in no such pair: [18]
b) posted code (3,25): 25 points, 48 pairs within 1e-8 of the largest inner product, points in no such pair: []
b) posted code (3,26): 26 points, 46 pairs within 1e-8 of the largest inner product, points in no such pair: [24, 25]
b) posted code (3,98): 98 points, 204 pairs within 1e-8 of the largest inner product, points in no such pair: [96, 97]
c) rows on the saved index page: 14682
   rows whose text contains 'optimiz': 34 [('3', '77'), ('4', '9'), ('4', '13'), ('4', '14')]
   rows whose text contains 'needs': 0 []
   rows whose text contains 'not optimal': 0 []
   rows whose text contains 'approximat': 0 []
   rows whose text contains 'unverified': 0 []
   rows whose text contains 'conjectur': 4 [('3', '23'), ('3', '62'), ('3', '76'), ('3', '117')]
   rows whose text contains 'label': 0 []
   rows whose text contains 'non-rigid': 0 []
   rows whose text contains 'not rigid': 0 []
   rows whose text contains 'rigid': 4 [('3', '18'), ('3', '27'), ('6', '72'), ('7', '126')]
   rows whose text contains 'rattler': 5 [('22', '47'), ('22', '48'), ('22', '49'), ('22', '66')]
   row 3-98: star entity present: False; "<math" present: False; "Minimal polynomial" present: False
   rows with a star: 32; rows showing a polynomial on the index page: 739
d) mpmath.findpoly(c* at 60 digits, n=8, maxcoeff=10000): None
d) mpmath.findpoly(c* at 60 digits, n=12, maxcoeff=1000): None
e) equilibrium matrix 288 x 300, rank 285, dimension of the space of stresses 15
   linear programme (largest t with every stress >= t, stresses summing to 1): status 0 (Optimization terminated successfully), t = 0.000399294 (mean stress 0.00490196)
   smallest and largest stress in that solution: 0.000399199 0.0124654; equilibrium residual 1.67e-09
```

Reading:
- a) 96 of the 666 polynomials that the table lists carry more than 60 digits of information; a search over all polynomials of their degree and height cannot single them out from 60 digits.
- b) The posted codes of rows (3,19) and (3,26), for which the table lists a polynomial, have 1 and 2 points in no contact pair. The table lists polynomials for codes with rattlers.
- c) No row of the saved index page carries the word "needs"; row 3-98 has no star, no formula and no "Minimal polynomial" link.
- d) The parenthesis taken as a recipe: mpmath.findpoly on c* at 60 digits returns None (degree 8 with coefficients up to 10^4, degree 12 with coefficients up to 10^3).
- e) Beyond what the folder claims: in double precision the 204 contact pairs carry a strictly positive equilibrium stress (smallest value 0.000399 when the stresses sum to 1) and the framework without the column of c has rank 285 = 3*96 - 3. By the standard criterion for frameworks of struts (bar rank plus a strictly positive stress) the 96 points are then infinitesimally jammed, numerically, not only an isolated solution of the equalities. A linear programme in double precision is a test, not a proof.

### 1.6 The table, fetched again by me (one request)

`curl -sS -A "research-check/1.0" -o live/plain_live.txt -w '%{http_code} %{size_download}\n' --max-time 60 https://spherical-codes.org/plain`, then `date -u +%Y-%m-%dT%H:%M:%SZ`, `sha256sum` of the live file and of data/plain.txt, `grep -n '^3,98,'` on the live file and `diff` of the saved file against the live one (first 150 characters of each line). Output lines (the two words in brackets after the hashes are mine):

```
200 368603
2026-11-26T13:53:29Z
247067a85f75ee7adc010683dd76751d7bb4f9e1a5f3c41e093c285d63f2686f   (live)
ba7137dea4299e64ab25b28da78829f0085706dfb10e468458f8e39540fbd056   (data/plain.txt)
91:3,98,0.931239991046
1009c1009
< 3,1016,0.993203858070
---
> 3,1016,0.993203782683
1013c1013
< 3,1020,0.993233125952
---
> 3,1020,0.993233094450
1580c1580
< 4,580,0.938823945057
---
> 4,580,0.938823488172
2628c2628
< 5,632,0.874339664844
---
> 5,632,0.874338010358
```

The live file differs from the saved one in 4 rows, none of them row (3,98); line 91 is the same in both: cosine 0.931239991046 and no polynomial. So the row was still without a polynomial at the time printed above. The table changed between the two fetches; the saved copy is no longer the current table.

Also from the saved files (my own commands): `<tr id="3-98">` occurs 1 time in data/index.html and a line starting with `3,98,` 1 time in data/plain.txt; the row reads

```
<tr id="3-98"><td>3</td><td><a href="/coordinates/3/98">98</a></td><td><a href="/code/3/98">0.931239991046</a></td><td>N. J. A. Sloane, with the collaboration of R. H. Hardin, W. D. Smith, and others, <cite>Tables of spherical codes</cite>, 1994–1996.</td></tr>
```

while a starred row with a polynomial looks like `<tr id="3-12"><td>3</td><td><a href="/coordinates/3/12">12</a>&ast;</td>...<math>...` and a long polynomial like `<a href="/code/3/19">Minimal polynomial of degree 75</a>`. The page's own introduction says (text of data/index.html): "in some cases the table lists the minimal polynomial of the cosine of the minimal angle, in which case a code with this exact angle has been proved to exist."

### 1.7 The folder's own check script, rerun in a copy of the folder

`PYTHON=<the interpreter> sh code/run_checks.sh` in my copy (out/run_checks removed first):

```
ok 1: sha256 of result/ files
ok 2: independent check: CHECK_P3: PASS
ok 3: one digit changed: CHECK_P3: FAIL
ok 4: refinement from the posted coordinates reproduces result/config.txt, contacts.txt and cosine.txt byte for byte, rank_ok True
ok 5: FLINT_CHECK: PASS
ok 6: calibration on (3,19), (3,25), (3,26): 3 of 3 identical to the table
RUN_CHECKS: PASS
```

All six steps passed in my copy. Step 4 (the refinement started again from the posted coordinates, with the three exported files compared byte for byte by `cmp` inside the script) printed as its last line

```
refined data/coordinates_3_98.txt digits 6500 residual_bits 21720.0 rank_ok True c = 0.931239991045569111426495204617 min gap 0.0039659706325348527657 sec 205.7
```

and step 6 (calibration) printed

```
calibration (3,19): degree bound 78, search saw 1500 decimals; returned degree 75; identical to the polynomial in data/plain.txt: True
calibration (3,25): degree bound 92, search saw 2200 decimals; returned degree 89; identical to the polynomial in data/plain.txt: True
calibration (3,26): degree bound 104, search saw 2600 decimals; returned degree 101; identical to the polynomial in data/plain.txt: True
```

Step 2 is code/check_p3.py (mpmath only); its lines in my copy:

```
ok   T1: plain polynomial column empty: True; star: False; polynomial on index: False; label "needs more optimization": False; index cosine 0.931239991046, plain cosine 0.931239991046
ok   files: configuration has 98 points in dimension 3, at least 6514 decimals per coordinate (3 coordinates are written as exactly 0 and not counted); c* has 6500 decimals (P2)
ok   T2a: largest | |x_i|^2 - 1 | = 10^-6514.9, largest | <x_i,x_j> - c* | over 204 contact pairs = 10^-6500.6, tolerance 10^-6490
ok   T2b: non-contact pairs: largest inner product is c* - 0.0025419873 (must be more than 1e-8 below c*); rattlers: [96, 97]
ok   T2c: largest difference of Gram entries, saved configuration against posted coordinates (non-rattlers): 2.3967e-16
ok   T3: table 0.931239991046, c* = 0.9312399910455691114264952, t - c* = 4.3089e-13
ok   T4: Jacobian 300 x 289: 286 singular values above 1e-12 of the largest (needed for rigidity: 286 = 96*3 - 3 + 1); smallest of them 0.035992, largest 14.551; next one 5.5082e-31
ok   T5a: degree 86, height has 28 digits, content 1, leading coefficient positive: True, no proper factor over Q by factor degrees modulo 5 primes (last prime 71): True
ok   T5b: |p(c*)| = 10^-6476.7, |p'(c*)| = 10^23.9, delta = 10^-6500.6 (must be at most 10^-6480)
ok   T6: E = (P2 - 20) - 12 - log10(2D) - (D+1) log10(2H+1) = 4087.9 with P2 = 6500, D = 86
CHECK_P3: PASS
```

These are the folder's own tools; my own programs of 1.2 to 1.5 do not use them.

### 1.8 The folder's strict search, rerun by me

`code/algdep.py out/refine_3_98.json --deg 160 --p1 5000 --transform eq --strict --quiet --out <my scratch>/search_rerun.json`:

```
{"deg_bound": 160, "p1_digits": 5000, "digits_fed": 4999, "transform": "eq", "strict": true, "chunk": 400, "delta": 0.99, "control_seed": null, "lll_seconds": 465.8, "bits_used": 16609, "first_bits": 51.0, "median_bits": 151.0, "stable": 20, "early_stop": false, "raw_log10_at_p1": -4941.818091360685, "raw_log10_at_holdout": -6446.9061136157015, "holdout_digits": 6505, "factor_degrees": [[4, 1], [6, 1], [10, 1], [12, 1], [16, 1], [86, 1], [1, 2], [6, 2], [2, 3], [2, 3]], "degree": 86, "height_digits": 28, "log10_at_holdout": -6482.102369339632, "info_digits": 2377.8}
```

Compared by my own lines with the saved output and the object:

```
fields of my rerun that differ from out/search_3_98.json: ['lll_seconds']
"poly" of my rerun identical to result/polynomial.txt: True
"strict": True, "p1_digits": 5000, "deg_bound": 160, "transform": "eq", "factor_degrees": [[4, 1], [6, 1], [10, 1], [12, 1], [16, 1], [86, 1], [1, 2], [6, 2], [2, 3], [2, 3]], "degree": 86, "lll_seconds": 465.8
```

So the sentence of the claim "p ... is the factor of degree 86 of the polynomial of degree 160 returned by a lattice search that saw only the first 5000 decimals of c*" holds for a run that I made.

Reading of code/algdep.py for the words "saw only the first 5000 decimals": with --strict the string is cut to "0." plus 5000 decimals before the change of variable; the lattice is built from that string; the early stop is off; the factor is chosen by its value at c cut to 5000 decimals; the later decimals enter only the fields named *_at_holdout. I found no path by which later decimals reach the search or the choice.

## 2. The criterion, clause by clause

Text (from CLAIM.md): "An exact-angle certificate for an unstarred, unlabeled row that has no minimal polynomial listed: a configuration whose minimal-angle cosine is shown (mpmath findpoly/PSLQ at 60 digits, confirmed at 100 digits) to be an algebraic number matching the table value to 1e-12, with the contact structure verified rigid; adds a polynomial the table lacks."

1. "An exact-angle certificate". The sentence defines the certificate after its colon; I judge it by those parts. What the folder holds is a numerical certificate: a configuration to 6500 decimals, its contact pairs, its cosine, a rank, and a polynomial. It is not a proof that an exact code exists, and CLAIM.md says so. Met in the sense the criterion itself defines.

2. "for an unstarred, unlabeled row that has no minimal polynomial listed". Met. No star entity, no formula, no "Minimal polynomial" link in the row of the saved index page; three fields in the saved /plain line and in my own fetch (1.6). "Unlabeled" is true but empty today: no row carries the old label (1.5 c), as CLAIM.md says.

3. "a configuration whose minimal-angle cosine is shown (mpmath findpoly/PSLQ at 60 digits, confirmed at 100 digits) to be an algebraic number".
   - The cosine is the cosine of the configuration (1.2).
   - What is proved: p is primitive and has no proper factor over Q. What is numerical: that the cosine is a root of p (agreement to 10^-6500.6), and that the configuration is an exact code at all.
   - To the letter, as a recipe (this program, 60 digits, then 100): NOT met. The search was LLL in python-flint on 5000 decimals; mpmath.findpoly at 60 digits returns None (1.5 d); a polynomial with 2377.8 digits of information cannot be found from 60 digits by any program. The half "confirmed at 100 digits" holds to the letter (Newton step 10^-101.88 at c* cut to 100 decimals, 1.3) but carries no weight for a polynomial of this size.
   - By purpose: met. The parenthesis sits on the word "shown" and says what kind of showing is asked: an integer-relation search at one precision, confirmed at a higher precision that the search did not see, with 60 and 100 digits as the level asked. The evidence here is of that kind and above that level in each number: LLL is an integer-relation search like PSLQ; the folder's search saw 5000 decimals and mine 2600; the confirmation runs to 6500 decimals; the agreement beyond what my search saw is 3900 decimals where the parenthesis asks for 40.
   - I take the reading by purpose. Reasons: (i) a parenthesis attached to "shown" sets a standard of evidence, and more digits with the same kind of method reach it; (ii) read as a fixed recipe the clause could not be met by any polynomial above about 60 digits of information, yet 96 of the 666 polynomials that the table itself lists are above that (1.5 a), three of them in dimension 3 with degree 75, 89 and 101, and the last clause, "adds a polynomial the table lacks", sets no limit on size; (iii) the recipe reading would refuse a stronger result of the same kind because it is stronger. On this reading the clause is met.

4. "matching the table value to 1e-12". Met: t - c* = 4.3088857e-13, and c* rounded up to 12 decimals is the table value (1.2). The match is expected, since the configuration is the row's own posted code refined (Gram entries equal to 6.2e-16).

5. "with the contact structure verified rigid". Two readings: the contact structure is the 204 contact pairs with the 96 points they join; or it is the whole code of 98 points. On the second reading no code with a rattler is ever rigid, because a rattler can move (here each rattler is 0.00254 below contact with its nearest point). I take the first reading: the clause says "contact structure", not "code"; a rattler is by definition in no contact; the purpose of the clause, that the cosine is pinned by the contact equations, does not involve the rattlers; and the table lists polynomials for rows whose posted codes have rattlers (1.5 b). What is verified, and where: at the numerical point of result/config.txt, the Jacobian of the 300 equations of the 96 points, in their coordinates and c, has rank 286 = 3*96 - 3 + 1 (mine, three ways, 1.2; the folder adds a ball for det(J^T J) that excludes 0). That is: no first-order motion of the 96 points other than a rotation keeps the 204 contact inner products equal to each other. My stress check (1.5 e) supports the stronger statement that none keeps them from rising. Not verified: anything at an exact code, since none is shown to exist. On the first reading the clause is met.

6. "adds a polynomial the table lacks". Met in the sense "supplies": the row lists none (saved files and my fetch), and no row of the table lists this polynomial or one vanishing at c* (1.3). Not shown: that the table's maintainer would list it. The table's page says that a listed polynomial means a code with that exact angle has been proved to exist; this folder has no such proof of its own.

Subsumed? Not by the table (1.3, 1.6). The five saved files of earlier public work in data/ carry the statuses that CLAIM.md item 12 quotes ("no polynomial for the cosine", "no polynomial of degree <= 30", "coordinates not recognised as exact", "reduced system not square (51 equations, 49 unknowns)", and "LOCALMIN" with "krawczyk": true, "contacts": 204, "rattlers": 2); none of them holds a polynomial for the row. I read the saved copies only.

## 3. Hunts

- A cosine that is not the cosine of the configuration: no (1.2).
- A configuration that is not a code, a pair above the claimed maximum: no; the largest excess over the cut c* among all 4753 pairs is 10^-6500.6.
- Contact pairs chosen to make things work: no; a gap of 0.00254 separates the 204 pairs from all others, and the posted file gives the same set.
- "Rigid" stretched: decided in clause 5; the claim states the rank for the 96 points and says the rattlers are outside it.
- "Shown to be an algebraic number" stretched: decided in clause 3; CLAIM.md labels the agreement numerical and lists what is not shown.
- A polynomial with a proper factor over Q, or not primitive: no (1.3).
- A fit to the digits used: no (1.4): found from 2600 decimals, holds on 3900 more.
- A row that is starred, labelled or already has a polynomial: no (1.5 c, 1.6).
- Subsumed by something in the table: no (1.3).
- A scope sentence wider than the evidence: the one-sentence claim of CLAIM.md states computed facts and each one I tested held; it does not say "minimal polynomial of an exact code". I found no hidden "for all".
- Tests presented as proof: none found. The label is NUMERICAL; the one place that says "proved" (no proper factor over Q by factor degrees modulo primes) is a valid proof and I repeated it with other primes.

## 4. Null models

A null model applies to the polynomial: "c* is a number with no small integer relation, and a search can still return some polynomial".
- Count (mine, 1.3): there are at most 10^2377.8 integer polynomials of degree at most 86 with coefficients at most H in absolute value; the chance that a number drawn at random lies within 10^-6500.6 of a root of one of them is at most 10^-4120.5. The folder's E = 4087.9 is the same count with 32 digits of slack taken off and 6500 in place of 6500.6; it does not depend on how p was found.
- Holdout (mine, 1.4): a polynomial fixed by the first 2600 decimals has a root that agrees with c* on 3900 further decimals. In the folder the same holds for 5000 decimals seen and 1500 further.
- The folder's two control numbers (out/control_1.json, out/control_2.json, read by me, not rerun): the same search returns polynomials of degree 160 with heights of 80 digits, "first_bits": 108.0 against "median_bits": 108.5 (no short row), and "log10_at_holdout" -4922.74651698814 and -4921.465151280365, that is no agreement beyond the decimals fed; for c* the shortest row has "first_bits": 51.0 against "median_bits": 151.0.
- My own control (1.4 program, same settings `y 90 2600`, on a number made of the first 13 decimals of c* followed by pseudo-random digits from Python random.Random(987654321)):

```
var y, degree bound 90, decimals seen 2600, bits 8629, LLL seconds 34.2
row sizes in bits: shortest 97.5, second 97.5, median 97.5
candidate in c: degree 90; factors (degree, multiplicity): [(90, 1)]
kept factor: degree 90, height digits 56, log10|g| at the 2600 decimals seen: -2543.4
kept factor identical to result/polynomial.txt: False
  log10 |g(c* cut to 2600 decimals)| <= -2543.4
  log10 |g(c* cut to 3100 decimals)| <= -2543.4
  log10 |g(c* cut to 5000 decimals)| <= -2543.4
  log10 |g(c* cut to 6000 decimals)| <= -2543.4
  log10 |g(c* cut to 6500 decimals)| <= -2543.4
```

  No short row (shortest equal to the median, 97.5 bits, against 58.0 and 100.0 for c*), a polynomial of full degree 90 with a height of 56 digits, and no agreement beyond the decimals seen.
- Calibration: the same tools return the table's own polynomials for (3,19), (3,25), (3,26) (step 6 in 1.7).
- Choice among factors: the candidate of degree 160 has 10 distinct factors and one is kept by its size at the decimals seen; a choice among 10 costs one digit at most.

For the rank, the table match and the row status no null model is needed: they are direct computations, and the match with the table is by construction (the configuration is the posted code).

## 5. Problems found

1. The parenthesis of the criterion is not met to the letter (clause 3). I decided this point by the purpose reading; a reader who holds to the recipe reading must fail the claim on this clause alone.
2. No proof that an exact code with these contact pairs exists; the system has 14 equations more than unknowns, so the rank alone cannot give one. CLAIM.md states this. The table's own rule for listing a polynomial asks for such a proof; p3 as worded does not.
3. The rank statement covers 96 of the 98 points (clause 5).
4. "Unlabeled" is empty today (clause 2).
5. The saved table copy is no longer identical to the live table (4 other rows changed, 1.6).
6. CLAIM.md item 11 (where the polynomial was first seen) rests on the authors' account; the criterion does not need it.


## 6. Not checked

- Existence of an exact code, local or global optimality of the code as a statement with proof.
- Whether the polynomial is already public somewhere outside the table. I tried one public code search for the leading coefficient; the tool was refused by this session's permission settings and I did not look for another route. I did not open the repository named in CLAIM.md item 12, only the five saved copies in data/.
- Whether the row carried a label in earlier versions of the table.
- The ball determinant of code/refine.py as such (I checked the rank by other means); the two control runs of REPRODUCE.md step C (read, not rerun).
- mpmath's own PSLQ at thousands of digits on 87 powers (not tried).
- Digits of c* beyond the 6500 of result/cosine.txt.

confirmed_scope: For row (3,98) of the table at spherical-codes.org (cosine 0.931239991046, no star and no polynomial in the files saved on 2026-11-26 and in my own fetch of /plain on the same day), the 98 points of result/config.txt (the posted code refined to 6500 decimals) have their largest inner product on exactly the 204 pairs of result/contacts.txt, equal to the number c* of result/cosine.txt to 10^-6500.6 and 4.3089e-13 below the table value, the Jacobian of the contact system of the 96 points in those pairs has rank 286 of 286 at that numerical point (the other 2 points are rattlers and are outside this statement), and the integer polynomial of degree 86 in result/polynomial.txt (sha256 44f70111dfdd297e80b527aceabbf3a7760af1971394460663604188cf7d21d3), primitive and with no proper factor over Q, has a root within 10^-6500.6 of c* and comes back from a lattice search of my own that saw only the first 2600 decimals of c*; NOT shown: that an exact code with these contact pairs exists, that this polynomial is the minimal polynomial of its cosine (the agreement is numerical), anything about optimality, and that the criterion's parenthesis is met to the letter (the search was LLL on thousands of decimals, not mpmath findpoly at 60 digits).

pass: true
