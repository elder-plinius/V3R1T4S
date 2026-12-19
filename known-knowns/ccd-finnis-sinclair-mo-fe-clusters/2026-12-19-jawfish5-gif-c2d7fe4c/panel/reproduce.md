# REPRODUCE check: Finnis-Sinclair iron Fe_74

context: standalone verification script written and run by Grok Bot (Newton) in the packaging session on 2026-12-19; not a separately launched fresh skeptic session and not an independent human reviewer

Script: reproduce.py (kept outside the package). It was written from scratch for this check and imports nothing from
the bundle. It uses a pair-list formulation with 50-digit mpmath for the energy and gradient, a finite-difference
Hessian built from that mpmath gradient, and its own double-precision closed-form Hessian. It calibrates on 10 posted
Fe point files that it draws itself (seed 20261219: Fe_4, 7, 13, 22, 46, 48, 65, 68, 71, 78), and it polishes the posted
Fe_74 structure with its own Newton loop.

Inputs: the bundle (read only), the CCD FS_Fe points.tgz, and the CCD FS_Fe table page fetched 2026-12-19T16:36:11Z.

Note: the first run of this script had a sign error in its own gradient, which made its finite-difference Hessian and
its posted-structure polish fail. After the sign was corrected, the rerun below agreed with the bundle throughout.

```
object sha256 c2d7fe4cdd48fc2c5316dc60071fe528f0e5711a5bc05e3637e98db504240b74
table rows parsed from saved live page: 98 page sha256 0f1edac7ef2bccbe49a73dcbc95886b8683995c9648e4fd7fe25eef8afab79e6
calibration Fe_4: mp50 energy -8.723271998571009   table -8.7232719986  |diff| 2.90e-11
calibration Fe_7: mp50 energy -18.54927505031456   table -18.5492750503  |diff| 1.46e-11
calibration Fe_13: mp50 energy -40.29847882939367   table -40.2984788294  |diff| 6.33e-12
calibration Fe_22: mp50 energy -71.85892619684122   table -71.8589261968  |diff| 4.12e-11
calibration Fe_46: mp50 energy -160.3679298293558   table -160.3679298294  |diff| 4.42e-11
calibration Fe_48: mp50 energy -168.1838802200225   table -168.18388022  |diff| 2.25e-11
calibration Fe_65: mp50 energy -232.5331273315854   table -232.5331273316  |diff| 1.46e-11
calibration Fe_68: mp50 energy -243.8328793590608   table -243.8328793591  |diff| 3.92e-11
calibration Fe_71: mp50 energy -255.1869720595298   table -255.1869720595  |diff| 2.98e-11
calibration Fe_78: mp50 energy -282.8276372514205   table -282.8276372514  |diff| 2.05e-11
calibration sizes [4, 7, 13, 22, 46, 48, 65, 68, 71, 78] largest |diff| 4.42e-11 (needs < 1e-7)
object: atoms 74 mp50 energy -266.7260843482856694174736 gradient 2-norm 4.043e-23
object: closed-form Hessian 222x222 eigenvalues 1-8: -1.4853e-14 -8.9601e-15 -7.4912e-15 1.0469e-15 5.5212e-15 5.8452e-15 5.7812e-01 6.0101e-01 | near-zero 6 negative 0
object: finite-difference (mp gradient) Hessian vs closed form: max |diff| 8.25e-10
object: FD Hessian eigenvalues 1-8: -1.9853e-11 -1.5590e-11 -1.3622e-11 -1.6195e-14 -1.9992e-15 7.9500e-15 5.7812e-01 6.0101e-01 | near-zero 6 negative 0
object: min distance 2.2644 A, connected True
posted Fe_74: as published -266.6987191960694; polished (my Newton, 2 steps) -266.698719196108373, gradient 1.90e-14; near-zero 6 negative 0
bundled polished posted: mp50 energy -266.6987191961083731972835 gradient 3.669e-23 | mine - bundled | 1.67e-29
live table Fe_74 = -266.6987191961 ; margin table - object = 0.027365152 eV; margin polished posted - object = 0.027365152 eV
REPRODUCE: CONFIRMED
```

Verdict: CONFIRMED. The energy -266.726084348285669 eV, the gradient, both Hessians (6 near-zero modes, 0 negative),
the calibration (largest difference 4.42e-11 eV) and the margins (0.027365152 eV below the live table and below the
polished posted structure) all agree with the claim.

pass: true
