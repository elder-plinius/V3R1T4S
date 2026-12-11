# Verification Receipts

Command: `sh verify-it-yourself/run_checks.sh`
Date (UTC): 2026-12-07T00:31:03Z

```text
cells 90 bins 43 prec 80 | bins cover (0, 2/3]: True
E(R1)^2 in [65/100, 2/3] PASS beta <= 0.188496
E(R1)^2 in [64/100, 65/100] PASS beta <= 0.189090
E(R1)^2 in [63/100, 64/100] PASS beta <= 0.190608
E(R1)^2 in [62/100, 63/100] PASS beta <= 0.192044
E(R1)^2 in [61/100, 62/100] PASS beta <= 0.193407
E(R1)^2 in [60/100, 61/100] PASS beta <= 0.194692
E(R1)^2 in [59/100, 60/100] PASS beta <= 0.195903
E(R1)^2 in [58/100, 59/100] PASS beta <= 0.197046
E(R1)^2 in [115/200, 58/100] PASS beta <= 0.196660
E(R1)^2 in [57/100, 115/200] PASS beta <= 0.197132
E(R1)^2 in [113/200, 57/100] PASS beta <= 0.197588
E(R1)^2 in [56/100, 113/200] PASS beta <= 0.198013
E(R1)^2 in [111/200, 56/100] PASS beta <= 0.198411
E(R1)^2 in [55/100, 111/200] PASS beta <= 0.198782
E(R1)^2 in [109/200, 55/100] PASS beta <= 0.199103
E(R1)^2 in [54/100, 109/200] PASS beta <= 0.199417
E(R1)^2 in [107/200, 54/100] PASS beta <= 0.199641
E(R1)^2 in [53/100, 107/200] PASS beta <= 0.199492
E(R1)^2 in [105/200, 53/100] PASS beta <= 0.198877
E(R1)^2 in [52/100, 105/200] PASS beta <= 0.198076
E(R1)^2 in [103/200, 52/100] PASS beta <= 0.197241
E(R1)^2 in [51/100, 103/200] PASS beta <= 0.196365
E(R1)^2 in [101/200, 51/100] PASS beta <= 0.195456
E(R1)^2 in [50/100, 101/200] PASS beta <= 0.194496
E(R1)^2 in [49/100, 50/100] PASS beta <= 0.194609
E(R1)^2 in [48/100, 49/100] PASS beta <= 0.192425
E(R1)^2 in [47/100, 48/100] PASS beta <= 0.190085
E(R1)^2 in [46/100, 47/100] PASS beta <= 0.187585
E(R1)^2 in [45/100, 46/100] PASS beta <= 0.184943
E(R1)^2 in [44/100, 45/100] PASS beta <= 0.182117
E(R1)^2 in [43/100, 44/100] PASS beta <= 0.179112
E(R1)^2 in [42/100, 43/100] PASS beta <= 0.175507
E(R1)^2 in [41/100, 42/100] PASS beta <= 0.171273
E(R1)^2 in [40/100, 41/100] PASS beta <= 0.166087
E(R1)^2 in [39/100, 40/100] PASS beta <= 0.160084
E(R1)^2 in [38/100, 39/100] PASS beta <= 0.153462
E(R1)^2 in [37/100, 38/100] PASS beta <= 0.146262
E(R1)^2 in [36/100, 37/100] PASS beta <= 0.138636
E(R1)^2 in [35/100, 36/100] PASS beta <= 0.130977
E(R1)^2 in [34/100, 35/100] PASS beta <= 0.123293
E(R1)^2 in [33/100, 34/100] PASS beta <= 0.115535
E(R1)^2 in [32/100, 33/100] PASS beta <= 0.184565
E(R1)^2 in [0, 32/100] PASS EMPTY (floor 0.32257 > eps_hi) after profile 1
total refinement cells certified (0 skipped): 16020
largest certified bin bound: 0.199641 ; B = 1/5 = 0.200000
BOUND CHECK: PASS
=== Part (a): Exact symbolic sp.diff spherical metric verification ===
Metric inverse g * g^{-1} == I (exact): OK
Built spherical Christoffels & Ricci via sp.diff in 5.87 s
Positive control: Schwarzschild vacuum Ric_{ab} == 0 (exact sp.diff): OK
I4 vector unit timelike g(n,n) == -1 (exact): OK
I4 exact (sp.diff, theta=pi/2; h'' cancels): OK
Negative control: I4 sign-flip mutant rejected (nonzero): OK
I1 vector null g(k,k) == 0 (exact): OK
I1 exact G(k,k) == (N/(N - s u)) * form (sp.diff, theta=pi/2): OK
I2 vector null g(k,k) == 0 (exact): OK
I2 exact G(k,k) == (N/(N - s u)) * form (sp.diff, theta=pi/2): OK
I3 exact Ric(d_t,d_t)/E^2 (sp.diff, theta->0): OK
I5 vector null s=+1 (k^0 = 1/E, exact): OK
I5 exact s=+1 (sp.diff, theta->0, k^0 = 1/E): OK
I5 vector null s=-1 (k^0 = 1/E, exact): OK
I5 exact s=-1 (sp.diff, theta->0, k^0 = 1/E): OK
I6 vector null s=+1 (k^0 = 1, exact): OK
I6 vector null s=-1 (k^0 = 1, exact): OK
I6 exact weighted sum (sp.diff, theta->0, k^0 = 1): OK
Sec2 (ln F)' == a''/a' + P (exact sp.diff): OK
Sec2 F' == (r^2 sqrt(h) E^2 X / T)(a'' + P a') (exact sp.diff): OK
Sec3 p(y,h) expansion (exact): OK
Elapsed: 13.12 s
RICCI_SP: PASS
=== Part (b): Independent 40-digit Cartesian sp.diff engine (120 random points) ===
Cartesian engine, Schwarzschild vacuum (axis) max|G| = 7.47e-44: OK
Cartesian engine, Schwarzschild vacuum (equator) max|G| = 7.47e-44: OK
second engine: 120 points, 7 identities each; worst relative difference 1.09e-38
second engine agrees to 1e-10: OK
Total elapsed: 16.56 s
IDENTITIES: PASS
POSITIVE beta=0.0900 E(R1)^2=0.5434
   min W  WEC equator                                    3.773e-09 OK
   min N  NEC alpha                                      6.049e-09 OK
   min N  NEC b                                          1.084e-09 OK
   min A  NEC axis +1                                    4.621e-08 OK
   min A  NEC axis -1                                    4.621e-08 OK
   min R  SEC axis                                       2.521e-09 OK
   min a' >= 0                                           2.087e-14 OK
   min (E/sqrt h) nondecreasing                          5.659e-08 OK
   min E^2 <= h                                          3.775e-14 OK
   min gamma nondecreasing (steps)                       6.352e-09 OK
   min 1-gamma                                           1.011e-13 OK
   min gamma(R2) = 1 (1e-5 - |gamma-1|)                  1.000e-05 OK
   min A' bound + psi'                                  -2.911e-15 OK
   min B' bound + psi'                                  -6.250e-10 OK
   min C' bound + psi'                                   3.992e-07 OK
   min B - beta                                          1.100e-01 OK
POSITIVE, bin [54/100, 109/200], 5 profiles (minimum over all radii, cells, nodes and profiles)
   min Sec1 m' >= 0                                      7.526e-13 OK
   min Sec1 m >= 0                                       1.308e-24 OK
   min Sec1 M - m                                        0.000e+00 OK
   min Sec1 h - (1-2M/r)                                 0.000e+00 OK
   min Sec1 1-2M/r - 1/3                                -5.551e-17 OK
   min Sec1 1 - h                                        0.000e+00 OK
   min Sec1 sigma >= 0                                   2.615e-14 OK
   min Sec2 gamma >= 0 (pointwise)                       3.505e-15 OK
   min Sec2 1 - gamma (pointwise)                       -1.121e-13 OK
   min Sec2 E(r) - E(R1)                                 0.000e+00 OK
   min Sec2 2/3 - E^2                                    1.665e-14 OK
   min Sec2 c - 1                                        0.000e+00 OK
   min (2.1) sqrt(1+v^2)/X - c                          -2.220e-16 OK
   min Sec3 2 - v^2                                      1.985e+00 OK
   min Sec3 p > 0                                        1.000e+00 OK
   min Sec3 T^3-|Delta| > 0                              8.949e-01 OK
   min Sec3 T - q|u| > 0                                 6.526e-01 OK
   min (I6) sum >= 0                                     5.156e-14 OK
   min Sec3 cap m <= r(1-E^2)/2                          1.665e-13 OK
   min (3.2) 2M gamma c/r^2 - (E^2)'                     6.231e-17 OK
   min (3.2) E^2 floor                                  -1.665e-14 OK
   min (4.1) max error (as -|error|)                    -1.388e-17 OK
   min (4.2) Y' inequality                               5.921e-14 OK
   min (4.3) Z' inequality                               1.957e-14 OK
   min Sec4 P>=1 step1: delta - q v tau^2                1.681e-40 OK
   min Sec4 P>=1 step2: -|(tau-qv)(tau+qv)-1|           -6.661e-16 OK
   min Sec4 P>=1 step3: tau^2/(tau+qv) - (tau^3-delta)   0.000e+00 OK
   min Sec4 P>=1 step4: tau - tau^2/(tau+qv)             0.000e+00 OK
   min Sec4 P>=1 step5: sqrt(1+v^2) - tau               -2.220e-16 OK
   min Sec4 P - 1                                        0.000e+00 OK
   min Sec4 P/q - 1                                      1.212e-01 OK
   min Sec4 1/q - 1                                      0.000e+00 OK
   min Sec4 1/E - 1/q                                    1.532e-14 OK
   min Sec4 q a' - h'/(2q) >= 0                          4.736e-14 OK
   min (C') M gamma c q/(r^2 E)+m'/r-m/r^2               3.867e-14 OK
   min Sec4 LemmaA: (M/20 + int s sigma) - M/r           0.000e+00 OK
   min Sec5 node 0 <= gamma                              3.505e-15 OK
   min Sec5 node gamma <= 1                             -1.121e-13 OK
   min Sec5 node 0 <= m <= M                             0.000e+00 OK
   min Sec5 profile - |psi|                              2.468e-03 OK
   min Sec5 tbar_j - |t|                                 2.468e-03 OK
   min Sec5 c_j - c                                      3.116e-06 OK
   min Sec5 E^2 - e_j                                    2.857e-06 OK
   min Sec5 h - hlo_j                                    4.544e-04 OK
   min Sec5 1/sqrt(hlo_j) - 1/q                          4.189e-04 OK
   min Sec5 1/sqrt(e_j) - 1/E                            2.636e-06 OK
   min Sec5 D_j - 1/(q E)                                5.170e-04 OK
   min Sec5 inv_E - q/E                                  4.293e-03 OK
   min Sec5 da_cap_l - int_{cell l} a'                   2.701e-06 OK
   min Sec5 A_0 - int a'                                 3.160e-03 OK
   min Sec5 A_j - int_{s_j}^{20} a'                      7.428e-07 OK
   min Sec5 KY_j - 1                                     1.892e-03 OK
   min Sec5 KZ_j - 1                                     3.453e-06 OK
   min Sec5 KY_j - exp(int_{R1}^r |t| a')                1.891e-03 OK
   min Sec5 KZ_j - exp(int_r^{20} |t| a')                3.453e-06 OK
   min (4.2) Ybar - Y+                                   0.000e+00 OK
   min (4.3) Zbar - Z+                                   5.755e-07 OK
   min Sec4 LemmaA: Zbar_j - KZ_j M/r                   -5.551e-17 OK
   min Sec4 LemmaA: KZ_j M/r - th_j G                    5.755e-07 OK
   min (B') Zbar - th G                                  5.755e-07 OK
   min th_j >= 0                                         8.845e-01 OK
   min 1 - th_j                                          0.000e+00 OK
   min Sec5 LemmaA: KZ_j/c_j - th_j                     -1.110e-16 OK
   min Sec5 every cell has P1, P2 (1 = yes)              1.000e+00 OK
   min Q_j box V_j - v (psi > 0)                         9.893e-03 OK
   min Q_j box v (psi > 0)                               6.175e-40 OK
   min Q_j box h - H_j (psi > 0)                         4.663e-03 OK
   min Q_j box H_j <= hlo_j                              0.000e+00 OK
   min Q_j box 141/100 - V_j                             9.800e-01 OK
   min Sec5 z - 1                                        2.402e-01 OK
   min Sec4 P1 - 1                                       5.599e-03 OK
   min Sec4 P2 - 1                                       1.121e-02 OK
   min P2 - P                                            1.110e-02 OK
   min P1 - P tau^2(..)                                  5.599e-03 OK
   min (C') right side - (M gamma c q/(r^2 E)+m'/r-m/r^2)  2.334e-13 OK
   min A' right side >= 0                                2.195e-16 OK
   min A' right side + psi'                              1.233e-16 OK
   min B' right side >= 0                                4.329e-08 OK
   min B' right side + psi'                              4.329e-08 OK
   min C' right side >= 0                                4.951e-13 OK
   min C' right side + psi'                              4.950e-13 OK
   min LP monotone                                       1.232e-03 OK
   min LP node caps                                      4.509e-03 OK
   min LP eps_hi row                                     1.856e-02 OK
   min Sec5 Ybar_cell - Ybar                             2.794e-05 OK
   min Sec5 rA_cell - rA                                 2.404e-05 OK
   min LP (A) row - int cell rA                          2.601e-05 OK
   min LP (A) row - int cell rA_cell                     5.768e-07 OK
   min LP cell bound (A) - drop in psi+                  6.692e-05 OK
   min LP (B) row - int cell rB                          6.328e-06 OK
   min LP cell bound (B) - drop in psi+                  6.707e-06 OK
   min LP (C) row - int cell rC                          5.785e-07 OK
   min LP cell bound (C) - drop in psi+                  4.975e-04 OK
   min T_l - integral                                    8.489e-07 OK
   min Sec6 psibar_j > 0                                 2.000e-02 OK
   min Sec6 rB >= 0 on the extension                     2.563e-06 OK
   min Sec6 rC >= 0 on the extension                     1.657e-16 OK
   min Sec6 LemmaA ext: Zbar_ext - KZ_j M/s              0.000e+00 OK
   min Sec6 LemmaA ext: KZ_j M/s - th_j M gamma/s        3.407e-05 OK
   min Sec6 c_j - 1                                      2.045e-04 OK
   min Sec6 march rows at extended nodes                 0.000e+00 OK
   min Sec6 T_j - int s sigma on extended cell           1.839e-07 OK
   min Sec6 march (B) row - int rB incl ext              6.419e-06 OK
   min Sec6 march (B) row - int rB actual                6.424e-06 OK
   min Sec6 march (C) row - int rC incl ext              7.046e-07 OK
   min Sec6 march (C) row - int rC actual                2.228e-06 OK
   min Sec6 smallest cell bounds >= 0                    8.011e-06 OK
   min Sec6 sum of smallest cell bounds - psi+(r*)       7.161e-06 OK
   min Sec6 cell j bound - drop in psi+ on [r*, s_j+1]   7.161e-06 OK
   min Sec7 sqrt(eps_hi) sinh(psibar_0) - beta           1.094e-01 OK
NEGATIVE beta=0.199741 violates: ['N  NEC alpha', 'N  NEC b', 'A  NEC axis +1']
NEGATIVE beta=0.200100 violates: ['N  NEC alpha', 'N  NEC b', 'A  NEC axis +1']
NEGATIVE beta=0.220000 violates: ['N  NEC alpha', 'N  NEC b', 'A  NEC axis +1']
NEGATIVE beta=0.250000 violates: ['N  NEC alpha', 'N  NEC b', 'A  NEC axis +1']
NEGATIVE beta=0.300000 violates: ['N  NEC alpha', 'N  NEC b', 'A  NEC axis +1']
CONTROLS: PASS
unmutated: exit 0, last line 'CONTROLS: PASS'
M1 C gamma coeff x0.97               exit 1, 3 VIOLATED rows, last 'CONTROLS: FAIL' -> CAUGHT
      violated: min LP (C) row - int cell rC -3.387e-05
      violated: min Sec6 march (C) row - int rC incl ext -3.463e-05
      violated: min Sec6 march (C) row - int rC actual -3.225e-05
M2 C uses g_j instead of g_{j+1}     exit 1, 3 VIOLATED rows, last 'CONTROLS: FAIL' -> CAUGHT
      violated: min LP (C) row - int cell rC -2.814e-05
      violated: min Sec6 march (C) row - int rC incl ext -1.287e-05
      violated: min Sec6 march (C) row - int rC actual -1.147e-05
M3 C drops (z-1)m term               exit 1, 3 VIOLATED rows, last 'CONTROLS: FAIL' -> CAUGHT
      violated: min LP (C) row - int cell rC -7.700e-04
      violated: min Sec6 march (C) row - int rC incl ext -7.802e-04
      violated: min Sec6 march (C) row - int rC actual -7.680e-04
M4 B constant without K_Z            exit 1, 3 VIOLATED rows, last 'CONTROLS: FAIL' -> CAUGHT
      violated: min LP (B) row - int cell rB -4.523e-05
      violated: min Sec6 march (B) row - int rB incl ext -7.200e-05
      violated: min Sec6 march (B) row - int rB actual -4.523e-05
M5 B uses g_{j+1} instead of g_j     exit 1, 3 VIOLATED rows, last 'CONTROLS: FAIL' -> CAUGHT
      violated: min LP (B) row - int cell rB -2.718e-06
      violated: min Sec6 march (B) row - int rB incl ext -3.294e-06
      violated: min Sec6 march (B) row - int rB actual -2.014e-06
MUTANTS: PASS
PASS
```

Exit status: 0
