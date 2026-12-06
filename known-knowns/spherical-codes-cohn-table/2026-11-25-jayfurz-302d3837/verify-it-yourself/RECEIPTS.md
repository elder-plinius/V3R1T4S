# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder when the package was built:

```
--   T1: not checked here (the table files are not part of the package; see the-record-we-beat/)
ok   files: configuration has 33 points in dimension 3, at least 7014 decimals per coordinate (3 coordinates are written as exactly 0 and not counted); c* has 7000 decimals (P2)
ok   T2a: largest | |x_i|^2 - 1 | = 10^-7014.9, largest | <x_i,x_j> - c* | over 66 contact pairs = 10^-7000.7, tolerance 10^-6990
ok   T2b: non-contact pairs: largest inner product is c* - 0.0021041717 (must be more than 1e-8 below c*); rattlers: []
--   T2c: not checked here (the posted coordinates are not part of the package)
ok   T3: table 0.806397613648, c* = 0.8063976136475627943355148, t - c* = 4.3721e-13
ok   T4: Jacobian 99 x 100: 97 singular values above 1e-12 of the largest (needed for rigidity: 97 = 33*3 - 3 + 1); smallest of them 0.092386, largest 8.4763; next one 1.9418e-31
ok   T5a: degree 97, height has 37 digits, content 1, leading coefficient positive: True, no proper factor over Q by factor degrees modulo 6 primes (last prime 79): True
ok   T5b: |p(c*)| = 10^-6972.4, |p'(c*)| = 10^28.3, delta = 10^-7000.7 (must be at most 10^-6980)
ok   T6: E = (P2 - 20) - 12 - log10(2D) - (D+1) log10(2H+1) = 3366.4 with P2 = 7000, D = 97
CHECK_P3: PASS
PASS
```
