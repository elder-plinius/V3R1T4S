# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder when the package was built:

```
--   T1: not checked here (the table files are not part of the package; see the-record-we-beat/)
ok   files: configuration has 36 points in dimension 3, at least 17014 decimals per coordinate (3 coordinates are written as exactly 0 and not counted); c* has 17000 decimals (P2)
ok   T2a: largest | |x_i|^2 - 1 | = 10^-17014.9, largest | <x_i,x_j> - c* | over 72 contact pairs = 10^-17000.2, tolerance 10^-16990
ok   T2b: non-contact pairs: largest inner product is c* - 0.00056659261 (must be more than 1e-8 below c*); rattlers: []
--   T2c: not checked here (the posted coordinates are not part of the package)
ok   T3: table 0.817248185290, c* = 0.8172481852892531788094606, t - c* = 7.4682e-13
ok   T4: Jacobian 108 x 109: 106 singular values above 1e-12 of the largest (needed for rigidity: 106 = 36*3 - 3 + 1); smallest of them 0.025582, largest 8.8292; next one 1.5055e-31
ok   T5a: degree 195, height has 76 digits, content 1, leading coefficient positive: True, no proper factor over Q by factor degrees modulo 6 primes (last prime 79): True
ok   T5b: |p(c*)| = 10^-16938.0, |p'(c*)| = 10^62.1, delta = 10^-17000.2 (must be at most 10^-16980)
ok   T6: E = (P2 - 20) - 12 - log10(2D) - (D+1) log10(2H+1) = 2073.7 with P2 = 17000, D = 195
CHECK_P3: PASS
PASS
```
