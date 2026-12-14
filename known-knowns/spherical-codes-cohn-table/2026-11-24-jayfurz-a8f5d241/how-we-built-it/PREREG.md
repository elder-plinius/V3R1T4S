# PREREG (frozen 2026-11-24T11:23:24Z, before claim/ is built and before any output of this run is scored)

Target: spherical-codes-cohn-table, partial win p3 only, the single row (3,36). One table row per claim.

## Criterion (verbatim from the bank entry, data/bank_entry.json)
p3: An exact-angle certificate for an unstarred, unlabeled row that has no minimal polynomial listed: a configuration whose minimal-angle cosine is shown (mpmath findpoly/PSLQ at 60 digits, confirmed at 100 digits) to be an algebraic number matching the table value to 1e-12, with the contact structure verified rigid; adds a polynomial the table lacks.

## What exists before this freeze
Run 2026-11-22-1124 found the candidate polynomial (degree 195) for (3,36); run 2026-11-23-1121 rebuilt it
byte-identically, the break attempt ended SURVIVES and three skeptics passed it, but its package failed the kit's
package check on a never-publish substring, so it was gated PROMISING. Thresholds T1..T8 are reused below
unchanged in substance; only the wording of T5 and of the code's comments and output labels changes. Today the claim is rebuilt from the posted coordinates fetched
today (data/), in this folder, before it is judged. The parameters of the rebuild were chosen knowing yesterday's
result: degree bound 200, P1 = 7500 decimals seen by the search, P2 = 17000 decimals for the holdout, variable
y = 2c/(1+c) (build_claim.sh arguments `3 36 200 7500 17000 eq`).

## The checker that judges the claim (thresholds)
The row (3,36) with polynomial p is a p3 claim only if ALL of these hold, each shown by a command:
T1 row status, on a fresh fetch of /plain and of the index made right before the claim: the row exists, its
   polynomial column is empty, the index row has no star (&ast;), no polynomial, and its reference text does not
   contain "needs more optimization".
T2 configuration: N unit vectors X* saved to at least P2 digits, obtained by Newton refinement from the posted
   coordinates; every equation of the contact system (|x_i|^2 = 1; <x_i,x_j> = c* on contact pairs) holds to
   10^-(P2-10); every non-contact pair has inner product below c* - 1e-8.
T3 table match: with t the 12-decimal table value, |t - c*| <= 1e-12.
T4 rigid contact structure: the Jacobian of the contact system has full column rank in the gauge of
   code/refine.py (free unknowns n = N' d - d(d-1)/2 + 1), shown by a determinant computed in ball arithmetic that
   excludes zero; rattlers counted and named.
T5 polynomial: p has integer coefficients, is primitive and does not factor over Q (exact factorisation), degree D and
   height H. The search may use only the first P1 = 7500 decimal digits of c*. Holdout: with c* to P2 = 17000
   digits, delta := |p(c*)| / |p'(c*)| is at most 10^-(P2-20).
T6 excess: E := (P2 - 20) - 12 - log10(2 D) - (D + 1) log10(2 H + 1) >= 1000.
T7 the same pipeline, unchanged, returns exactly the table's polynomial on (3,19), (3,25) and (3,26).
T8 an independent checker (mpmath only, written from the definition, importing nothing from the search tools)
   confirms T2, T3, T5 and T6 from the saved files.
Extra, not a threshold: the Krawczyk existence test of code/krawczyk_sym.py (an exact code with exactly these
contact pairs exists near X*); reported as PROVED-HERE (computer-assisted) only if the script prints success.
Reading of "(mpmath findpoly/PSLQ at 60 digits, confirmed at 100 digits)": search at one precision, confirm at a
much higher one. Whether that meets the criterion literally is for the CRITERION skeptic; the claim states it.
Label: NUMERICAL for the identification of the polynomial.

## Null design
null_test: not needed because the claimed object is an explicit integer polynomial judged by a deterministic checker (exact factorisation; evaluation at P2 = 17000 digits, 9500 digits beyond what the search saw), and chance agreement is bounded by counting: a real number known only to 12 decimals lies within delta of a root of SOME integer polynomial of degree <= D and height <= H with probability at most 10^-E.
Controls are run anyway as a sanity check of the pipeline, not as the judge: the same strict search on two
control numbers (first 13 decimals of c*, then pseudo-random digits) must return no polynomial that passes T5.

## Ceiling and order of work (decided now, before any result of this run)
1. claim/ is built after this file, with plain cp (no -p) and fresh outputs.
2. Before any panel: a fresh-context break attempt must end SURVIVES. Up to two repair rounds (heavy budget). A
   repair round may only reword, delete or correct text, labels and numbers; it never adds a program or a new
   statement to claim/. Without SURVIVES: no panel, status PROMISING at most.
3. Then three fresh-context skeptics (REPRODUCE, NOVELTY, CRITERION) on a copy of claim/; CONFIRMED_PARTIAL only
   with three `pass: true` and CHECK_RUN: PASS.
4. A row whose cosine equals that of a row with a listed polynomial is not claimed (trivial derivation).
5. Every file of claim/, every panel file and the gate pass code/np_scan.py with 0 hits; the package must pass
   check_run.py --package before a confirmed status is written. If it does not, the status is PROMISING.
6. If the doubter lens finds the polynomial (or the exact cosine) published before this run, the claim stops.
