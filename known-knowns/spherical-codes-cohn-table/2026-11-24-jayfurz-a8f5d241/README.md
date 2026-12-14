# Spherical codes, row (3,36): an integer polynomial of degree 195 for the cosine of the 36-point code (partial win p3)

## What

For row (3,36) of the spherical-codes table (no star, no label, no polynomial in the files fetched at 11:22 UTC), the 36-point code of result/config.txt (the posted code refined, Gram matrix equal to the posted one to 3.3e-16, 72 contact pairs, no rattler, contact system of rank 106 proved by ball arithmetic, an exact code with these contacts proved to exist within 10^-16959.9 of c*) has cosine c* with t - c* = 7.47e-13, and the primitive integer polynomial of degree 195 in result/polynomial.txt (sha256 a8f5d24114629cc84d12b4b73bb398075fe27d8ddb069fad18f738a7fb39a147), which has no proper factor over Q (FLINT), satisfies |p(c*)|/|p'(c*)| = 10^-17000.16 at the 17000 decimals of result/cosine.txt after a lattice search that saw only 7500 decimals, while it is NOT proved that p is the minimal polynomial of (or vanishes at) the exact cosine, the search was LLL rather than mpmath findpoly/PSLQ at 60/100 digits, and the existence and rigidity certificate was already public.

The object is `object/polynomial.txt` (sha256 a8f5d24114629cc84d12b4b73bb398075fe27d8ddb069fad18f738a7fb39a147), in the notation of the table's /plain file, together
with the refined configuration (`object/config_points_00_17.txt`, `object/config_points_18_35.txt`: 36 points,
one per line, three coordinates), its 72 contact pairs (`object/contacts.txt`) and the cosine c* to 17000
decimals (`object/cosine.txt`). Label: NUMERICAL for the identification of the polynomial (see Not claimed).

## Check it yourself

From this folder, with python3 and mpmath:

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS` (a few minutes on a laptop). It checks the unit vectors, the contact pairs, the cosine
against the table value, the rank of the contact system (numerically), the polynomial (primitive, no proper factor over Q,
|p(c*)| = 10^-16938.0, |p'(c*)| = 10^62.1, delta = 10^-17000.2 (must be at most 10^-16980)) and the excess count (E = (P2 - 20) - 12 - log10(2D) - (D+1) log10(2H+1) = 2073.7 with P2 = 17000, D = 195). The real output is in `verify-it-yourself/RECEIPTS.md`; more in
`RUN_IT_YOURSELF.md`.

## Compared to

| Table | Cell | Value | URL | UTC fetch time |
|---|---|---|---|---|
| Henry Cohn, table of spherical codes | d = 3, N = 36 | 0.817248185290, no minimal polynomial listed, no star | https://spherical-codes.org/plain and https://spherical-codes.org/ | 2026-11-24T11:22:12Z (re-read by the NOVELTY skeptic at 2026-11-24T16:03:23Z) |

Details and page hashes: `the-record-we-beat/README.md`.

## Not claimed

- Not a proof that p is the minimal polynomial of the exact cosine. The agreement to 17000 decimals (the search
  saw the first 7500) is numerical; a chance coincidence is bounded by the count E of check T6.
- Not new: the existence of an exact code with these contacts. A symmetry-reduced Krawczyk certificate for this
  row was public before (https://github.com/arhancanli/quantavane-spherical-codes, file certify/paper_v8/verify/out_sym7/d3_n36.json).
- Not a better code and not a proof of optimality for N = 36.
- The criterion's parenthesis names "mpmath findpoly/PSLQ at 60 digits, confirmed at 100 digits"; here the search
  was LLL on 7500 decimals and the confirmation used 17000 decimals (the CRITERION skeptic took the
  reading by purpose; panel/criterion.md).
- Nothing was uploaded to the table; adding the polynomial there is for the table's maintainer.

## Credits

- Henry Cohn, the table of spherical codes and its data: https://spherical-codes.org/ , https://cohn.mit.edu/spherical-codes/
- D. A. Kottwitz, "The densest packing of equal circles on a sphere", Acta Cryst. A 47 (1991) 158-165,
  doi:10.1107/S0108767390011370 (the code of this row, as credited by the table).
- The public repository https://github.com/arhancanli/quantavane-spherical-codes (Krawczyk and local-minimality certificates for the
  table's codes, including this row).
- FLINT / python-flint (ball arithmetic, LLL, factorisation) and mpmath (the independent checker).
