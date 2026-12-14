# Claim: a polynomial for row (3,33) of the table of spherical codes

target: spherical-codes-cohn-table
partial win claimed: p3, for the single row d = 3, N = 33
labels: NUMERICAL for the configuration, the rank and everything about the polynomial (items 2 to 11); KNOWN for the earlier public work named in item 12

## The claim in one sentence
For row (3,33) of the table at https://spherical-codes.org/ (cosine 0.806397613648, no polynomial and no star in the files fetched on 2026-11-25 at 11:24 UTC), Newton's method on the contact system of the posted code gives 33 unit vectors with 66 contact pairs and no rattler, whose contact system has full rank (97 free unknowns) and whose cosine c* lies 4.3721e-13 below the table value; for c* computed to 7000 decimals, the integer polynomial p of degree 97 in result/polynomial.txt has |p(c*)| / |p'(c*)| = 10^-7000.7, and p has no proper factor over Q and is the factor of degree 97 of the polynomial of degree 104 returned by a lattice search that saw only the first 2800 decimals of c* (the factor was chosen with the same decimals).

Words used: a contact pair is a pair of points whose inner product equals the largest inner product c of the code; a rattler is a point in no contact pair; the contact system is the set of equations <x_i,x_i> = 1 (every point) and <x_i,x_j> = c (every contact pair) in the unknowns (x_1, ..., x_33, c); "full rank" means that its Jacobian has rank 97 = 3 * 33 - 3 + 1, the number of unknowns that remain when the 3 rotations are taken out.

## Criterion (verbatim from the bank entry spherical-codes-cohn-table, partial win p3)
An exact-angle certificate for an unstarred, unlabeled row that has no minimal polynomial listed: a configuration whose minimal-angle cosine is shown (mpmath findpoly/PSLQ at 60 digits, confirmed at 100 digits) to be an algebraic number matching the table value to 1e-12, with the contact structure verified rigid; adds a polynomial the table lacks.

## Where each part is shown
All outputs are in out/. "Check Tn" is a line of out/step3_check_p3.txt, the output of code/check_p3.py (mpmath only; it imports nothing from the search tools).
1. Table row: TABLE_RECORD.md and check T1.
2. Configuration: result/config.txt (33 points, at least 7014 decimals per coordinate; 3 coordinates are fixed at 0 by the choice of axes), result/contacts.txt (66 pairs), result/cosine.txt (c* cut to 7000 decimals). Checks T2a, T2b, T2c: the largest | |x_i|^2 - 1 | is 10^-7014.9 and the largest | <x_i,x_j> - c* | over the contact pairs is 10^-7000.7; the largest inner product of a non-contact pair is c* - 0.0021041717; no rattler.
3. Table match: check T3, t - c* = 4.3721e-13.
4. Rank: check T4 (97 singular values above 1e-12 of the largest, 97 needed) and "rank_ok True" in out/step1_refine.txt (the ball computed for det(J^T J) excludes 0).
5. Polynomial: check T5a (degree 97, height with 37 digits, content 1, no proper factor over Q by factor degrees modulo 6 primes) and out/run_checks/step5.txt (FLINT factorisation: one factor of degree 97).
6. Agreement: check T5b. With c* the 7000-decimal number of result/cosine.txt, |p(c*)| = 10^-6972.4, |p'(c*)| = 10^28.3, delta = |p(c*)| / |p'(c*)| = 10^-7000.7.
7. What the search saw: out/search_3_33.json has "strict": true, "p1_digits": 2800, "deg_bound": 104, "transform": "eq"; code/algdep.py in strict mode cuts c* to that many decimals before anything else. The search variable was y = 2c/(1+c); the lattice row was converted exactly to a polynomial in c, of degree 104, with prime factors in Z[x] of degrees 1, 2, 97, 2 (multiplicity 2) ("factor_degrees" in out/search_3_33.json); p is the factor of degree 97, the one that code/algdep.py found smallest at c* cut to 2800 decimals. In y the polynomial p has degree 97 and a height with 16 digits (out/run_checks/step5.txt).
8. Excess: check T6, E = (P2 - 20) - 12 - log10(2D) - (D+1) log10(2H+1) = 3366.4 with P2 = 7000, D = 97, H the height of p. (D+1) log10(2H+1) = 3599.3 ("info_digits" in out/search_3_33.json).
9. Calibration: step 6 of out/run_checks_default.txt. The same two tools, in strict mode with the same variable, return character for character the polynomials that data/plain.txt lists for rows (3,19), (3,25) and (3,26) (degrees 75, 89, 101; out/run_checks/step6.txt).
10. Controls: out/control_1.json and out/control_2.json. The same strict search on two control numbers (the first 13 decimals of c*, then pseudo-random digits) returns polynomials of degree 104 and 104 whose "log10_at_holdout" (log10 of an upper bound of |p| at the control number cut to 7005 decimals) is -2746.595789779013 and -2745.9613142556477: no agreement beyond the 2800 decimals fed.
11. First sighting, by the authors' account: before the strict run of item 7, a non-strict run of an earlier version of the search tool (not in this folder) had returned the same polynomial, and the parameters of the strict run (degree bound, number of decimals, the variable y) were chosen knowing that result. Its output is out/first_sighting_3_33.json; what the file itself shows is "deg_bound": 200, "digits_fed": 8999, "holdout_digits": 10505, "early_stop": false, no "strict" field, and a "poly" equal to result/polynomial.txt.
12. Earlier public work on this row, credited: the public repository https://github.com/arhancanli/quantavane-spherical-codes holds certify/census/results_v4/d3_n33.json (copy: data/prior_quantavane_census_v4_d3_n33.json) and certify/census/strict_v4/d3_n33.json (copy: data/prior_quantavane_census_strict_v4_d3_n33.json); how and when they were read: data/prior_work_record.txt. The first has "status": "LOCALMIN" and, in the one entry of its "attempts", "krawczyk": true, "contacts": 66, "rattlers": 0 and "c_interval_30": ["806397613647562794335514760860", "806397613647562794335514760861"], where 806397613647562794335514760860 is the first 30 decimals of result/cosine.txt; the second has "status": "no polynomial for the cosine". The last commit that changed each of the two files is dated 2026-11-07T16:13:48Z. This claim does not say what those files prove; what it adds is the polynomial of items 5 to 8.

## What is NOT shown
- That p is the minimal polynomial of the cosine of an exact code. The agreement of item 6 is numerical.
- That an exact code with exactly these contact pairs exists. This folder holds no existence proof of its own; the configuration is a numerical solution of the contact system to the precision of item 2.
- The numbers in the criterion's parenthesis. It names "mpmath findpoly/PSLQ at 60 digits, confirmed at 100 digits". Here the search was LLL (python-flint) on 2800 decimals and the confirmation used 7000 decimals. Whether that meets the criterion is for the reader.
- "Unlabeled" says little today: the words "needs more optimization" occur 0 times in data/index.html.
- That the polynomial is not already published: apart from the two files named in item 12, this folder holds no search of the literature.
