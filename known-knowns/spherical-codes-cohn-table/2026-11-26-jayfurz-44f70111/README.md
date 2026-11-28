# Spherical codes, row (3,98): an integer polynomial of degree 86 for the cosine of the 98-point code (partial win p3)

## What

For row (3,98) of the table at spherical-codes.org (cosine 0.931239991046, no star and no polynomial in the files saved on 2026-11-26 and in my own fetch of /plain on the same day), the 98 points of result/config.txt (the posted code refined to 6500 decimals) have their largest inner product on exactly the 204 pairs of result/contacts.txt, equal to the number c* of result/cosine.txt to 10^-6500.6 and 4.3089e-13 below the table value, the Jacobian of the contact system of the 96 points in those pairs has rank 286 of 286 at that numerical point (the other 2 points are rattlers and are outside this statement), and the integer polynomial of degree 86 in result/polynomial.txt (sha256 44f70111dfdd297e80b527aceabbf3a7760af1971394460663604188cf7d21d3), primitive and with no proper factor over Q, has a root within 10^-6500.6 of c* and comes back from a lattice search of my own that saw only the first 2600 decimals of c*; NOT shown: that an exact code with these contact pairs exists, that this polynomial is the minimal polynomial of its cosine (the agreement is numerical), anything about optimality, and that the criterion's parenthesis is met to the letter (the search was LLL on thousands of decimals, not mpmath findpoly at 60 digits).

The object is `object/polynomial.txt` (sha256 44f70111dfdd297e80b527aceabbf3a7760af1971394460663604188cf7d21d3), in the notation of the table's /plain file, together
with the refined configuration (`object/config_points_000_045.txt`, `object/config_points_046_091.txt`, `object/config_points_092_097.txt`: 98 points, of which 96 are in contact pairs and 2 are rattlers,
one per line, three coordinates), its 204 contact pairs (`object/contacts.txt`) and the cosine c* to 6500
decimals (`object/cosine.txt`). Label: NUMERICAL for the identification of the polynomial (see Not claimed).

## Check it yourself

From this folder, with python3 and mpmath:

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS` (a few minutes on a laptop). It checks the unit vectors, the contact pairs, the cosine
against the table value, the rank of the contact system (numerically), the polynomial (primitive, no proper factor over Q,
|p(c*)| = 10^-6476.7, |p'(c*)| = 10^23.9, delta = 10^-6500.6 (must be at most 10^-6480)) and the excess count (E = (P2 - 20) - 12 - log10(2D) - (D+1) log10(2H+1) = 4087.9 with P2 = 6500, D = 86). The real output is in `verify-it-yourself/RECEIPTS.md`; more in
`RUN_IT_YOURSELF.md`.

## Compared to

| Table | Cell | Value | URL | UTC fetch time |
|---|---|---|---|---|
| Henry Cohn, table of spherical codes | d = 3, N = 98 | 0.931239991046, no minimal polynomial listed, no star | https://spherical-codes.org/plain and https://spherical-codes.org/ | 2026-11-26T11:25:10Z (re-read by the NOVELTY skeptic at 2026-11-26T13:46:48Z) |

Details and page hashes: `the-record-we-beat/README.md`.

## Not claimed

- Not a proof that p is the minimal polynomial of the exact cosine. The agreement to 6500 decimals (the search
  saw the first 5000) is numerical; a chance coincidence is bounded by the count E of check T6.
- Not a proof that an exact code with these contacts exists; the package holds no existence proof of its own.
- Not a better code and not a proof of optimality for N = 98.
- The criterion's parenthesis names "mpmath findpoly/PSLQ at 60 digits, confirmed at 100 digits"; here the search
  was LLL on 5000 decimals and the confirmation used 6500 decimals (how the CRITERION skeptic read that clause is in
  panel/criterion.md).
- Nothing was uploaded to the table; adding the polynomial there is for the table's maintainer.

## Credits

- Henry Cohn, the table of spherical codes and its data: https://spherical-codes.org/ , https://cohn.mit.edu/spherical-codes/
- The code of this row, as credited by the table: N. J. A. Sloane, with the collaboration of R. H. Hardin, W. D. Smith, and others, Tables of spherical codes , 1994–1996.
- The public repository https://github.com/arhancanli/quantavane-spherical-codes (its census files certify/census/results_v4/d3_n98.json and
  certify/census/strict_v4/d3_n98.json for this row: a certificate with a 30-digit enclosure of the cosine, and the
  record that its own search found no polynomial for the cosine), and three further files of that repository
  about this row, which the claim documents name as well (record: how-we-built-it/prior_work_more_record.txt):
  certify/paper_v9/recog/out_all/d3_n98.json ("status": "no polynomial of degree <= 30"); certify/census/exact_v4/strict/d3_n98.json ("status": "coordinates not recognised as exact"); certify/paper_v6/phase2/out_open/d3_n98.json ("status": "reduced system not square (51 equations, 49 unknowns)").
  The first of these prints 60 decimals of the cosine ("bits": 2000, "maxdeg": 30), equal to the first 60 decimals of
  `object/cosine.txt`. A listing of that repository's file paths made on 2026-11-26 (path and size of every
  path that names this row: how-we-built-it/prior_repository_paths.txt) has 8 entries. The listing shows 3 more paths naming the row, not read for this package: certify/paper_v7/verify/out_exact/d3_n98_LOCALMIN_1e-10.json, certify/paper_v8/phase2/out_open/d3_n98.json, certify/paper_v8/verify/out_exact/d3_n98_LOCALMIN_1e-10.json.
  The NOVELTY skeptic read those further files, the repository's table of verdicts, its index of exactly
  described codes and the preprint attached to its release, and reports what they say about this row in
  panel/novelty.md (section 4): no polynomial for the row. We did not open these ourselves.
  The claim documents in how-we-built-it/claim_documents/ are the ones the panel read.
- FLINT / python-flint (ball arithmetic, LLL, factorisation) and mpmath (the independent checker).
