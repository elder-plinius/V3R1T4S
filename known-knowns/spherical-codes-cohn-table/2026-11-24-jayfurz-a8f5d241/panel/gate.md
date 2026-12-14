# Honesty gate, row (3,36), partial win p3

status: CONFIRMED_PARTIAL
confirmed_scope: For row (3,36) of the spherical-codes table (no star, no label, no polynomial in the files fetched at 11:22 UTC), the 36-point code of result/config.txt (the posted code refined, Gram matrix equal to the posted one to 3.3e-16, 72 contact pairs, no rattler, contact system of rank 106 proved by ball arithmetic, an exact code with these contacts proved to exist within 10^-16959.9 of c*) has cosine c* with t - c* = 7.47e-13, and the primitive integer polynomial of degree 195 in result/polynomial.txt (sha256 a8f5d24114629cc84d12b4b73bb398075fe27d8ddb069fad18f738a7fb39a147), which has no proper factor over Q (FLINT), satisfies |p(c*)|/|p'(c*)| = 10^-17000.16 at the 17000 decimals of result/cosine.txt after a lattice search that saw only 7500 decimals, while it is NOT proved that p is the minimal polynomial of (or vanishes at) the exact cosine, the search was LLL rather than mpmath findpoly/PSLQ at 60/100 digits, and the existence and rigidity certificate was already public.

Gate written 2026-11-24T17:16:25Z by the run's honesty gate after reading the three panel files and the break verdicts.
- Break attempt (one fresh context, three rounds; break/verdict_3_36_p3.md, _r2.md, _r3.md): FLAWED (two cosmetic
  wording points), FLAWED (one cosmetic comment), SURVIVES. The statement was never broken; the referee's own
  refinement to 34,020 decimals and its own LLL search recovered p.
- REPRODUCE pass: own checker, own refinement to 40000 decimals, own LLL in y at degree bound 195 (taken from the
  claim, stated in its file), own Krawczyk test, authors' steps A, B and C rerun identical apart from timings.
- NOVELTY pass: table read 16:03:23Z (/plain) and 16:03:24Z (index), HTTP 200, row unchanged and without
  polynomial; gaps it lists: Kottwitz 1991 (403), a DSpace file (429), two journal papers and one PDF not read,
  GitHub code search not available to it.
- CRITERION pass: reading by purpose of "(mpmath findpoly/PSLQ at 60 digits, confirmed at 100 digits)", decided and
  explained; identification NUMERICAL; the existence and rigidity certificate credited to earlier public work.
Downgrade reasons checked: no hedging panelist; no reproduction mismatch; the row has no polynomial on the live
table (re-read within 6 hours); no stretched criterion beyond the reading the CRITERION skeptic states; scope taken
verbatim from the CRITERION file; no sample, cap or probable prime used as proof; table access honest; one object.
