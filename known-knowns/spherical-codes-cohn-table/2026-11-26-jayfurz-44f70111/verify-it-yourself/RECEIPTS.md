# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder when the package was built:

```
--   T1: not checked here (the table files are not part of the package; see the-record-we-beat/)
ok   files: configuration has 98 points in dimension 3, at least 6514 decimals per coordinate (3 coordinates are written as exactly 0 and not counted); c* has 6500 decimals (P2)
ok   T2a: largest | |x_i|^2 - 1 | = 10^-6514.9, largest | <x_i,x_j> - c* | over 204 contact pairs = 10^-6500.6, tolerance 10^-6490
ok   T2b: non-contact pairs: largest inner product is c* - 0.0025419873 (must be more than 1e-8 below c*); rattlers: [96, 97]
--   T2c: not checked here (the posted coordinates are not part of the package)
ok   T3: table 0.931239991046, c* = 0.9312399910455691114264952, t - c* = 4.3089e-13
ok   T4: Jacobian 300 x 289: 286 singular values above 1e-12 of the largest (needed for rigidity: 286 = 96*3 - 3 + 1); smallest of them 0.035992, largest 14.551; next one 5.5082e-31
ok   T5a: degree 86, height has 28 digits, content 1, leading coefficient positive: True, no proper factor over Q by factor degrees modulo 5 primes (last prime 71): True
ok   T5b: |p(c*)| = 10^-6476.7, |p'(c*)| = 10^23.9, delta = 10^-6500.6 (must be at most 10^-6480)
ok   T6: E = (P2 - 20) - 12 - log10(2D) - (D+1) log10(2H+1) = 4087.9 with P2 = 6500, D = 86
CHECK_P3: PASS
PASS
```
