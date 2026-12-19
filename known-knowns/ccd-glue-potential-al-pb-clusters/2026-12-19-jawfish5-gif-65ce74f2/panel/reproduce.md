# REPRODUCE check: glue lead Pb_120 and glue aluminium Al_123, Al_104, Al_130

context: standalone verification script written and run by Grok Bot (Newton) in the packaging session on 2026-12-19; not a separately launched fresh skeptic session and not an independent human reviewer

Script: reproduce.py (kept outside the package). It imports nothing from the bundle. It parses the spline constants
directly from the GMIN sources live/Alglue.f and live/Pbglue.f, evaluates energy and gradient with 50-digit mpmath over
a full pair loop, builds the Hessian by central finite differences of that mpmath gradient and separately by its own
double-precision analytic formula, calibrates on 10 posted point files per metal that it draws itself (seed 19122026),
and polishes the posted structures with its own Newton loop.

Inputs: the bundle (read only), the saved CCD point files and tables, and the GMIN potential sources.

```
calibration al_86: mp50 energy -248.6064134157581  table -248.606413  |diff| 4.16e-07
calibration al_95: mp50 energy -276.2040931283214  table -276.204093  |diff| 1.28e-07
calibration al_98: mp50 energy -285.2572939801162  table -285.257294  |diff| 1.99e-08
calibration al_102: mp50 energy -297.4181364019575  table -297.418136  |diff| 4.02e-07
calibration al_117: mp50 energy -343.8170380608993  table -343.817038  |diff| 6.09e-08
calibration al_145: mp50 energy -430.3981460953963  table -430.398146  |diff| 9.54e-08
calibration al_150: mp50 energy -445.9092882480955  table -445.909288  |diff| 2.48e-07
calibration al_154: mp50 energy -458.3197228686182  table -458.319723  |diff| 1.31e-07
calibration al_165: mp50 energy -492.8968013377344  table -492.896801  |diff| 3.38e-07
calibration al_185: mp50 energy -554.9272465782375  table -554.927247  |diff| 4.22e-07
calibration glue al: sizes [86, 95, 98, 102, 117, 145, 150, 154, 165, 185], largest |diff| 4.22e-07 (needs <= 1e-6)
calibration pb_27: mp50 energy -36.52682266674569  table -36.526823  |diff| 3.33e-07
calibration pb_39: mp50 energy -55.85744792639708  table -55.857448  |diff| 7.36e-08
calibration pb_40: mp50 energy -57.4742146657717  table -57.474215  |diff| 3.34e-07
calibration pb_49: mp50 energy -72.62463870900721  table -72.624639  |diff| 2.91e-07
calibration pb_71: mp50 energy -110.6597036417044  table -110.659704  |diff| 3.58e-07
calibration pb_88: mp50 energy -140.1397347363301  table -140.139735  |diff| 2.64e-07
calibration pb_106: mp50 energy -171.8484233771559  table -171.848423  |diff| 3.77e-07
calibration pb_111: mp50 energy -180.7712059614426  table -180.771206  |diff| 3.86e-08
calibration pb_124: mp50 energy -203.6521424770822  table -203.652142  |diff| 4.77e-07
calibration pb_142: mp50 energy -236.226662126668  table -236.226662  |diff| 1.27e-07
calibration glue pb: sizes [27, 39, 40, 49, 71, 88, 106, 111, 124, 142], largest |diff| 4.77e-07 (needs <= 1e-6)
=== Pb_120 object sha256 65ce74f2f5b2e0f591664c545a0e34984b0383bb8569d26464554d91970f0220 atoms 120
Pb_120: mp50 energy -196.7429147320396129634  gradient 2-norm 3.021e-13
Pb_120: own analytic Hessian: near-zero 6 negative 0; eigs 1-8: -4.1247e-15 -3.3765e-16 4.7470e-16 1.5192e-15 2.1536e-15 2.1591e-15 1.8225e-01 2.2375e-01
Pb_120: finite-difference Hessian from mp50 gradient: max |diff| vs analytic 4.44e-15; near-zero 6 negative 0
Pb_120: min distance 3.0374 A, connected True
Pb_120: posted file sha256 d0c755aebc2eba2842b96f217921d5fa7a9e7552f339ab5491915e0f1520d0ce; as published -196.3615278067359; my polish 1 steps -> -196.361527806738 (gradient 1.79e-12); bundled polished posted -196.3615278067375937876 (|diff| 0.00e+00)
Pb_120: live table -196.361528; margin table - object = 0.381386732 eV; margin polished posted - object = 0.3813869253 eV; pair-distance spectrum difference 0.9091 A
=== Al_123 object sha256 70b3d6593f38c93b4d776deb567d764c6356f20958ae0053454547d9b5ed2e16 atoms 123
Al_123: mp50 energy -362.1444887306743410924  gradient 2-norm 2.627e-14
Al_123: own analytic Hessian: near-zero 6 negative 0; eigs 1-8: -1.2693e-14 -4.7288e-15 -2.7697e-15 1.8340e-16 1.6492e-15 4.2912e-15 1.1844e-01 1.9858e-01
Al_123: finite-difference Hessian from mp50 gradient: max |diff| vs analytic 8.88e-15; near-zero 6 negative 0
Al_123: min distance 2.5346 A, connected True
Al_123: posted file sha256 cf040472dbeb58c7448ab1e86f31fedf79b417cde28d417758639e5316d2535d; as published -362.088084137565; my polish 2 steps -> -362.088084137567 (gradient 3.20e-14); bundled polished posted -362.0880841375673613594 (|diff| 0.00e+00)
Al_123: live table -362.088084; margin table - object = 0.05640473067 eV; margin polished posted - object = 0.05640459311 eV; pair-distance spectrum difference 1.0888 A
=== Al_104 object sha256 256a56228d005b2fe93a8b0d89e97948c9a912e42eefb6f6cb6c55f5d01a062e atoms 104
Al_104: mp50 energy -303.6104821957113188642  gradient 2-norm 2.294e-14
Al_104: own analytic Hessian: near-zero 6 negative 0; eigs 1-8: -4.0997e-15 -1.0142e-15 1.2950e-15 1.7059e-15 5.5074e-15 8.1383e-15 1.7868e-01 2.5084e-01
Al_104: finite-difference Hessian from mp50 gradient: max |diff| vs analytic 1.07e-14; near-zero 6 negative 0
Al_104: min distance 2.5398 A, connected True
Al_104: posted file sha256 448d61e35ba8d5d3740f67c794594ca66e272b30f9a428b24cfd68fb7df41ea2; as published -303.5764385460147; my polish 2 steps -> -303.576438546043 (gradient 2.36e-14); bundled polished posted -303.5764385460430093389 (|diff| 0.00e+00)
Al_104: live table -303.576439; margin table - object = 0.03404319571 eV; margin polished posted - object = 0.03404364967 eV; pair-distance spectrum difference 0.5438 A
=== Al_130 object sha256 437c6b6db3ed923fe6f331af4238982feb768da087b2d3c615e1083488200634 atoms 130
Al_130: mp50 energy -383.9213109453998335093  gradient 2-norm 1.294e-11
Al_130: own analytic Hessian: near-zero 6 negative 0; eigs 1-8: -2.4851e-14 -2.0512e-14 -4.9929e-15 -1.4773e-15 8.5457e-16 7.0568e-15 1.6337e-01 1.7905e-01
Al_130: finite-difference Hessian from mp50 gradient: max |diff| vs analytic 7.11e-15; near-zero 6 negative 0
Al_130: min distance 2.5379 A, connected True
Al_130: posted file sha256 4126d9b8924511213194fb60a2bee666ca3acb8d375dbb6aedea830356bf13e7; as published -383.8905861425937; my polish 1 steps -> -383.890586142595 (gradient 6.39e-12); bundled polished posted -383.8905861425950524778 (|diff| 0.00e+00)
Al_130: live table -383.890586; margin table - object = 0.0307249454 eV; margin polished posted - object = 0.0307248028 eV; pair-distance spectrum difference 1.0970 A
REPRODUCE: CONFIRMED
```

Verdict: CONFIRMED. The four energies, gradients, both Hessians (6 near-zero modes, 0 negative), the calibrations
(largest difference 4.22e-07 eV for Al and 4.77e-07 eV for Pb) and the margins below the live tables and below the
polished posted structures all agree with the claim.

pass: true
