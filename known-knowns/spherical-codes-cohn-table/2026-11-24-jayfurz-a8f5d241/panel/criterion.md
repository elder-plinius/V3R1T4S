# Panel verdict: CRITERION skeptic, row (3,36), partial win p3

context: subagent (fresh context; given only the claim folder and this role's instruction)

All paths below are relative to the claim folder. "My scratch copy" is a private copy of the claim folder in which I ran the folder's own checks; my own scripts are `mycheck.py` and `stress.py` in my scratch space (they read the claim folder and write nothing to it).

## What I ran

1. `sh code/run_checks.sh` (with the venv interpreter in PYTHON, under nice and timeout, in my scratch copy). Output:
```
ok 1: sha256 of result/ files
ok 2: independent check: CHECK_P3: PASS
ok 3: one digit changed: CHECK_P3: FAIL
ok 4: refinement from the posted coordinates reproduces result/config.txt, contacts.txt and cosine.txt byte for byte, rank_ok True
ok 5: FLINT_CHECK: PASS
ok 6: calibration on (3,19), (3,25), (3,26): 3 of 3 identical to the table
ok 7: existence test: KRAWCZYK_SYM: PASS
RUN_CHECKS: PASS
```
2. `sha256sum result/*`:
```
a8f5d24114629cc84d12b4b73bb398075fe27d8ddb069fad18f738a7fb39a147  result/polynomial.txt
8269247ab81bd719fc19e70d940eaf51a9fad704736b9a08939da2e7c4df44a2  result/cosine.txt
085f127b378269815d641be6b8943b47e476c0a301822ab99d214ed879314ea7  result/config.txt
aa4a15af0d29ce29cfa280184162fe48eb7b705cf0d9a1d8d82db78dd9114a64  result/contacts.txt
```
3. My own check `mycheck.py` (own polynomial parser; python-flint factorisation; mpmath at 17060 digits for the polynomial, 300 digits for the configuration, 60-digit SVD for the Jacobian; numpy for the comparison with the posted coordinates). Decisive lines:
```
degree 195 height digits 76 content 1 lead>0 True nonzero terms 196
flint factor: 1 [(195, 1)]
gcd(p,p') degree: 0
decimals in cosine.txt 17000
log10|p(c*)| = -16938.04, log10|p'(c*)| = 62.12, log10 delta = -17000.16
root - c* : log10 = -17000.16
truncated to    60 decimals: log10 |p/p'| = -60.38
truncated to   100 decimals: log10 |p/p'| = -100.48
truncated to  7500 decimals: log10 |p/p'| = -7500.72
truncated to 12000 decimals: log10 |p/p'| = -12000.32
t - c* = 7.46821e-13
constant term +1: log10 delta = -62.12
N 36 contacts 72 max|norm-1| log10 -300.7
max |<xi,xj>-c*| over contacts: log10 -301.0
max inner product over ALL pairs minus c*: 9.3326e-302
largest non-contact inner product minus c*: -0.000566592611742
pairs within 1e-6 of c*: 72 equal to contact set: True
contact degrees: [3 x12, 4 x12, 5 x12] rattlers 0
posted points 36 max |Gram(config)-Gram(posted)| = 3.331e-16
posted code max inner product 0.817248185289253
posted pairs within 1e-8 of its max: 72 equal to contacts: True
Jacobian 108x109; singular values: largest 8.8292, #>1e-12*max: 106, s[105]=0.025582, s[106]=1.9064e-61
```
(the contact-degree line is abbreviated from the printed sorted list of twelve 3s, twelve 4s, twelve 5s.)
4. My own stress test `stress.py` (equilibrium stresses of the contact graph on the sphere, without the c column; linear program for the largest smallest contact weight with mean weight 1):
```
equilibrium-stress space dimension (no c column): 3
LP status 0 max min contact stress (mean 1): 0.09865140408430537
min w 0.098651 max w 2.258666
```
5. Own null-model count (script in my scratch space, output `null_out.txt`):
```
log10 H = 75.68; log10 #(integer polys deg<=195, height<=H) = 14891.7
delta from c* (17000 decimals): log10 expected chance hits (union over all polys) = -2105.9
distance proven for exact c^: log10 expected chance hits (union over all polys) = -2065.6
held-out: digits beyond the 7500 the search saw, up to the proven 16959.9: 9459.9
```
6. Table status, read in data/index.html and data/plain.txt with grep: the row is `<tr id="3-36">...<a href="/code/3/36">0.817248185290</a></td><td>D. A. Kottwitz, ...` with no `&ast;` and no polynomial; plain.txt line is `3,36,0.817248185290` (empty polynomial column); the index page says stars mark known-optimal cases and that "in some cases the table lists the minimal polynomial of the cosine". data/code_3_36.html shows only the cosine, "(rigorous upper bound, rounded up to 12 decimal places)", the coordinates link and the reference. I found no label of any kind in the row.
7. Subsumption by the public prior-work repository named in CLAIM.md item 12: I listed its file tree (read only, via the GitHub API; 45993 paths) and fetched its 13 files for d3_n36. None contains a polynomial; one, `certify/census/strict_v4/d3_n36.json`, says `"status": "no polynomial for the cosine"` (and `"census_status_rerun": "LOCALMIN"`). Its `out_sym7/d3_n36.json` matches data/prior_quantavane_out_sym7_d3_n36.json in size (2169 bytes).

## Clause by clause (literal reading)

- "for an unstarred, unlabeled row that has no minimal polynomial listed": met. No star, no label text, empty polynomial column in plain.txt and no polynomial on the index row or the code page (item 6). CLAIM.md is right that "unlabeled" is weak today (0 occurrences of "needs more optimization" on the whole page), but the row carries no label of any kind.
- "a configuration": met. result/config.txt is the posted code refined: its Gram matrix equals that of data/coordinates_3_36.txt to 3.3e-16, and the posted code's own pairs within 1e-8 of its maximum are exactly the 72 pairs of result/contacts.txt. The contact pairs are therefore not chosen to make things work: they are the pairs the posted code itself has at its maximum, and the next pair is 0.000567 lower.
- "whose minimal-angle cosine": met. At 300 digits the maximum over all 630 pairs equals c* (difference 9.3e-302, rounding), every non-contact pair is 0.000566592611742 below, no rattler. So c* is the cosine of this configuration, and the configuration is a code with nothing above c*. For the exact code, step (c) of the Krawczyk script shows every other pair at least 0.0005665926117 below c on the whole box.
- "is shown ... to be an algebraic number": met, and partly in a stronger form than the claim states. (i) Numerically: p of degree 195, primitive, positive leading coefficient, squarefree, one FLINT factor of degree 195 (no proper factor over Q), |p(c*)|/|p'(c*)| = 10^-17000.16 at the 17000-decimal c*, with a root of p at 10^-17000.16 from c*. (ii) Proved: the Krawczyk test proves a unique nonsingular zero of the symmetry-reduced square system, whose equations (by the script's description and its exact integer check (b)) have integer coefficients in the frame V; an isolated nonsingular zero of a polynomial system over Q has algebraic coordinates, so the exact cosine c^ is algebraic. This is my own argument from the script's documented steps; I did not audit every line of code/krawczyk_sym.py. That p is the minimal polynomial of c^ is NOT proved; it is numerical (CLAIM.md says so in "What is NOT shown").
- "(mpmath findpoly/PSLQ at 60 digits, confirmed at 100 digits)": two readings. Literal-tool reading: the search must be mpmath findpoly or PSLQ on 60 digits and the check on 100 digits. Under it no degree-195 polynomial of height 10^75.7 can ever be found or meaningfully confirmed (it carries 14891.7 digits of information), so this reading would not test this certificate at all; also, with mpmath itself, |p/p'| at c* cut to 100 digits is 10^-100.48, i.e. the 100-digit confirmation holds trivially and says nothing. Purpose reading: the parenthesis fixes the kind of evidence (an integer-relation search on some digits, then agreement on more digits than the search saw). I take the purpose reading, because it is what makes the clause an evidence standard rather than a ban on rows of high degree, and the criterion's own examples are numerical. Under it the clause is met far beyond the named sizes: LLL search on 7500 decimals (`"strict": true, "p1_digits": 7500`), agreement to 17000 decimals, 9459.9 held-out digits up to the proven 16959.9. Not met literally as to the program and digit counts; I decide the clause is met.
- "matching the table value to 1e-12": met. t - c* = 7.46821e-13 (positive, consistent with the table value being a rounded-up upper bound); c^ is within 10^-16959.9 of c*.
- "with the contact structure verified rigid": met in the sense of infinitesimal rigidity of the contact system with c free. Numerically: 106 singular values above 1e-12 of the largest, the 107th is 1.9e-61. Proved: step (d) of the Krawczyk script gives balls [0.04122996944 +/- 2.21e-13] and [13821.66338 +/- 2.06e-6] excluding 0 over the box, so rank 106 = 3*36-3+1 at the exact code. Extra, not claimed: my LP finds an equilibrium stress with every contact weight at least 0.0987 of the mean, which (with the rank) points to a jammed, locally optimal code, matching the prior repository's "LOCALMIN"; this stress is floating point only.
- "adds a polynomial the table lacks": met; the row has no polynomial (item 6), and the prior repository records "no polynomial for the cosine" for this row (item 7).

## Null models
A null model applies: a polynomial of high degree and height can fit any number to many digits. Three checks, all passing:
- Count (mine): 10^14891.7 integer polynomials of degree at most 195 and height at most H; expected number of chance hits within the agreement seen is 10^-2105.9 (10^-2065.6 using only the proven 10^-16959.9 distance of c^). This union bound does not depend on how the search parameters were chosen, so the first-sighting history (CLAIM.md item 11: parameters of the strict run chosen after a non-strict run had found the same p) does not weaken it.
- Hold-out: the strict search saw 7500 decimals; agreement continues to 17000 (my truncation lines show |p/p'| tracking the digits given: -7500.72 at 7500, -12000.32 at 12000, -17000.16 at 17000).
- Controls in the folder: the same strict search on two control numbers gives degree-200 polynomials with log10 at hold-out -7410.75 and -7409.92 (out/control_1.json, out/control_2.json), i.e. no agreement beyond the digits fed; changing the constant term of p by 1 gives log10 delta = -62.12 (mine), changing one digit makes check_p3 fail (step 3).
- Calibration (step 6) returns the table's polynomials for (3,19), (3,25), (3,26), but with degree bounds 78, 92, 104 chosen just above the known degrees; this shows the tools work, not that they would find unknown degrees blind. It is not needed for the verdict.

## Problems found
- The parenthesis is not met literally as to program (LLL in python-flint, not mpmath findpoly/PSLQ) and digit counts; decided above under the purpose reading. CLAIM.md discloses this.
- The existence/rigidity certificate (item 12) is not new (prior public repository, dated before this claim); CLAIM.md discloses this and claims only the polynomial as new.
- "Minimal polynomial" rests on numerical agreement; that c^ is a root of p is not proved. Disclosed.
- Selection history: search parameters were chosen after an earlier non-strict run found p. Harmless given the union-bound count above.
- No literature search beyond the one prior repository; I did not search papers.
- No injection found in data/ or program output.

## What I did not check
- I did not rerun the lattice search (build_claim.sh, about 1400 s per run) or the control searches; I used their saved outputs.
- I did not audit every line of code/krawczyk_sym.py or code/refine.py; I reran them through run_checks.sh and read the script's description of its steps.
- I did not prove p(c^) = 0 (no Groebner or resultant computation).

confirmed_scope: For row (3,36) of the spherical-codes table (no star, no label, no polynomial in the files fetched at 11:22 UTC), the 36-point code of result/config.txt (the posted code refined, Gram matrix equal to the posted one to 3.3e-16, 72 contact pairs, no rattler, contact system of rank 106 proved by ball arithmetic, an exact code with these contacts proved to exist within 10^-16959.9 of c*) has cosine c* with t - c* = 7.47e-13, and the primitive integer polynomial of degree 195 in result/polynomial.txt (sha256 a8f5d24114629cc84d12b4b73bb398075fe27d8ddb069fad18f738a7fb39a147), which has no proper factor over Q (FLINT), satisfies |p(c*)|/|p'(c*)| = 10^-17000.16 at the 17000 decimals of result/cosine.txt after a lattice search that saw only 7500 decimals, while it is NOT proved that p is the minimal polynomial of (or vanishes at) the exact cosine, the search was LLL rather than mpmath findpoly/PSLQ at 60/100 digits, and the existence and rigidity certificate was already public.

pass: true
