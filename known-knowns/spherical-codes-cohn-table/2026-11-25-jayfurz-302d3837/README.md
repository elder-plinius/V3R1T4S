# Spherical codes, row (3,33): an integer polynomial of degree 97 for the cosine of the 33-point code (partial win p3)

## What

For row (3,33) of the table at https://spherical-codes.org/ (cosine 0.806397613648, with no star, no label and no polynomial both in the saved files and in my own fetch at 12:16 to 12:17 UTC on 2026-11-25), the integer polynomial p of degree 97 in result/polynomial.txt (sha256 302d38379ec9c2222e3164996875a41ce0f5cfb42f99b5a42744531a4888d921), which is primitive and has no proper factor over Q, satisfies |p(c*)| / |p'(c*)| = 10^-7000.7 at the 7000-decimal number c* of result/cosine.txt, where c* is, to 10^-7000, the largest inner product of the 33 vectors of result/config.txt, which are unit to 10^-7014.9, have the Gram matrix of the posted code to 3.2064e-16, have exactly 66 contact pairs, no rattler and every other pair at least 0.0021 lower, give a contact system whose Jacobian has rank 97 at that numerical point, and give t - c* = 4.3721e-13 for the table value t, and p is returned unchanged by a lattice search that saw only the first 2800 decimals of c* (the folder's tool, variable y = 2c/(1+c), degree bound 104) and by my own lattice search that saw only the first 4200 decimals (variable c, degree bound 97), while control numbers give no agreement beyond the decimals fed; it is NOT shown that the cosine of an exact code is exactly a root of p (the agreement is numerical, to about 7000 decimals), the folder holds no proof that an exact code with these contact pairs exists, the search was LLL with python-flint on 2800 decimals and not mpmath findpoly/PSLQ at 60 digits, and nothing is shown about optimality of the code or about the literature beyond the table and one public repository.

The object is `object/polynomial.txt` (sha256 302d38379ec9c2222e3164996875a41ce0f5cfb42f99b5a42744531a4888d921), in the notation of the table's /plain file, together
with the refined configuration (`object/config_points_000_031.txt`, `object/config_points_032_032.txt`: 33 points,
one per line, three coordinates), its 66 contact pairs (`object/contacts.txt`) and the cosine c* to 7000
decimals (`object/cosine.txt`). Label: NUMERICAL for the identification of the polynomial (see Not claimed).

## Check it yourself

From this folder, with python3 and mpmath:

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS` (a few minutes on a laptop). It checks the unit vectors, the contact pairs, the cosine
against the table value, the rank of the contact system (numerically), the polynomial (primitive, no proper factor over Q,
|p(c*)| = 10^-6972.4, |p'(c*)| = 10^28.3, delta = 10^-7000.7 (must be at most 10^-6980)) and the excess count (E = (P2 - 20) - 12 - log10(2D) - (D+1) log10(2H+1) = 3366.4 with P2 = 7000, D = 97). The real output is in `verify-it-yourself/RECEIPTS.md`; more in
`RUN_IT_YOURSELF.md`.

## Compared to

| Table | Cell | Value | URL | UTC fetch time |
|---|---|---|---|---|
| Henry Cohn, table of spherical codes | d = 3, N = 33 | 0.806397613648, no minimal polynomial listed, no star | https://spherical-codes.org/plain and https://spherical-codes.org/ | 2026-11-25T11:24:21Z (re-read by the NOVELTY skeptic at 2026-11-25T12:09:36Z) |

Details and page hashes: `the-record-we-beat/README.md`.

## Not claimed

- Not a proof that p is the minimal polynomial of the exact cosine. The agreement to 7000 decimals (the search
  saw the first 2800) is numerical; a chance coincidence is bounded by the count E of check T6.
- Not a proof that an exact code with these contacts exists; the package holds no existence proof of its own.
- Not a better code and not a proof of optimality for N = 33.
- The criterion's parenthesis names "mpmath findpoly/PSLQ at 60 digits, confirmed at 100 digits"; here the search
  was LLL on 2800 decimals and the confirmation used 7000 decimals (how the CRITERION skeptic read that clause is in
  panel/criterion.md).
- Nothing was uploaded to the table; adding the polynomial there is for the table's maintainer.

## Credits

- Henry Cohn, the table of spherical codes and its data: https://spherical-codes.org/ , https://cohn.mit.edu/spherical-codes/
- The code of this row, as credited by the table: D. A. Kottwitz, The densest packing of equal circles on a sphere , Acta Cryst. Sect. A 47 (1991), 158–165, doi: 10.1107/S0108767390011370 .
- The public repository https://github.com/arhancanli/quantavane-spherical-codes (its census files certify/census/results_v4/d3_n33.json and
  certify/census/strict_v4/d3_n33.json for this row: a certificate with a 30-digit enclosure of the cosine, and the
  record that its own search found no polynomial for the cosine). The NOVELTY skeptic found further files of that
  repository about this row (panel/novelty.md); we opened them after the panel (record:
  how-we-built-it/prior_work_more_record.txt): certify/paper_v9/recog/out_all/d3_n33.json ("status": "no polynomial of degree <= 30"); certify/census/exact_v4/strict/d3_n33.json ("status": "coordinates not recognised as exact"); certify/paper_v6/phase2/out_open/d3_n33.json ("status": "no symmetry").
  The first of these prints 60 decimals of the cosine ("bits": 2000, "maxdeg": 30), equal to the first 60 decimals of
  `object/cosine.txt`. The claim documents in how-we-built-it/claim_documents/ are the ones the panel read and name
  only the two census files.
- FLINT / python-flint (ball arithmetic, LLL, factorisation) and mpmath (the independent checker).
