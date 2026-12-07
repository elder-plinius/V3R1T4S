# REPRODUCE skeptic verdict: Zn107 (Gupta, Cleri-Rosato Zn)

context: subagent (Claude Code Agent tool, fresh context)

## Definition used (quoted from the claim text)
"E = sum_i [ sum_(j!=i) A exp(-p (r_ij/r0 - 1)) - sqrt( sum_(j!=i) xi^2 exp(-2q (r_ij/r0 - 1)) ) ], coordinates in
units of r0 ... energy in eV. Zn (Cleri and Rosato, Phys. Rev. B 48, 22 (1993)): A = 0.1477 eV, xi = 0.8900 eV, p = 9.689, q = 4.602."

Success criterion (quoted from the claim text, certification part): "polish in float128 or mpmath (30 digits) to gradient norm < 1e-10 in reduced units, then the 3N x 3N Hessian in double precision has exactly 6 near-zero modes (|lambda| < 1e-6) and no negative eigenvalue; AND polishing the posted point file gives an energy higher by at least the same margin."

## Method
I wrote my own checker (own scratch folder, separate from the package) from the definition above before looking at any author code (none was shipped to the panel anyway):
- numpy energy and analytic gradient (pair derivative -2p*A e^{-p(r-1)} + q*xi^2 e^{-2q(r-1)}(1/sqrt(rho_i)+1/sqrt(rho_j)));
- an independent mpmath (dps=30) energy+gradient reading the 25-digit coordinate strings directly;
- 321x321 Hessian by central differences of the analytic gradient (step 1e-5, cross-checked with step 1e-4), symmetrized, numpy eigvalsh;
- calibration on ALL 123 point files extracted from the CCD archive https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/Gupta/Zn/points/all.tar (N = 3..125) against energies regex-parsed from the CCD Zn table https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/Gupta/Zn/table.html;
- posted structure: CCD point file 107 (tar member 107) polished with L-BFGS-B then Newton (pseudo-inverse dropping the 6 zero modes).
sha256 of object/Zn107.txt = f3d2d489a948da00ecf9ca0aaf3f0eb92632f1aec6e57425d0b8b52a465b787b (matches the claim).

## Program output (verbatim)
```
sha256 check done separately
table rows parsed: 123 N range 3 125
calib N=  3 E_mine=-3.75129644 table=-3.751296 dev=4.42e-07
calib N= 13 E_mine=-17.03214231 table=-17.032142 dev=3.09e-07
calib N= 38 E_mine=-50.49998335 table=-50.499983 dev=3.48e-07
calib N= 55 E_mine=-73.31003194 table=-73.310032 dev=6.43e-08
calib N= 75 E_mine=-100.20357961 table=-100.203580 dev=3.86e-07
calib N=100 E_mine=-133.88382682 table=-133.883827 dev=1.80e-07
calib N=106 E_mine=-141.92848935 table=-141.928489 dev=3.51e-07
calib N=107 E_mine=-143.27984302 table=-143.279843 dev=1.89e-08
calib N=108 E_mine=-144.63504817 table=-144.635048 dev=1.70e-07
calib N=125 E_mine=-167.54806322 table=-167.548063 dev=2.17e-07
calibration: 123 files, max |dev| = 4.984e-07 at N=62, files with dev>=1e-5: 0 []
result/Zn107.xyz: N=107 E_double=-143.291815546716 max|g|_double=1.187e-12
mpmath30: E = -143.29181554671586928  |g|_2 = 5.8347e-12  max|g| = 1.1868e-12
Hessian 321x321: n(|l|<1e-6) = 6  n(l<-1e-6) = 0  lowest 8 = -9.158e-10 -8.195e-10 -7.942e-10 -5.789e-13 1.428e-11 2.179e-11 9.678e-02 1.576e-01
smallest |l| outside zero modes: 9.6783e-02  largest zero-mode |l|: 9.158e-10
Hessian step 1e-4: n(|l|<1e-6) = 6  n(l<-1e-6) = 0
table N=107: -143.279843  margin = 0.011972547 eV  (>=1e-4: True)
posted_Zn107: E_raw=-143.279843019 E_polished=-143.279843018878 max|g|=5.63e-15 zero=6 neg=0 rmsd_move=3.28e-09
E_polished(posted) - E(claim) = 0.011972528 eV  (>= margin 0.011973: False; >=1e-4: True)
claim re-polished: E=-143.291815546716 max move=6.14e-13
determinism: E repeat identical = True
```
(The output names the object by its working filename, result/Zn107.xyz; it is this package's object/Zn107.txt, same sha256.)
Extra sanity: min interatomic distance 0.9304 r0, max 5.4925 r0 (no overlapping atoms, compact cluster).
Determinism: the full program was run twice; outputs were byte-identical (diff empty).

## Assessment of each property
- Energy of object/Zn107.txt: -143.291815546716 eV (double) and -143.29181554671586928 (30-digit) -- matches the claimed -143.291815546716. PASS.
- Calibration: all 123 posted point files reproduce the table to max |dev| 4.98e-07 eV (< 1e-5 required; ten required, all checked). PASS.
- Table row N = 107 in the CCD Zn table (https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/Gupta/Zn/table.html): -143.279843. Margin = 0.011972547 eV >= 1e-4. PASS.
- 30-digit gradient at the saved coordinates: |g|_2 = 5.83e-12, max|g| = 1.19e-12 (< 1e-10; re-polishing moves coordinates by at most 6e-13 and leaves E unchanged). PASS.
- Hessian (double, 321x321): exactly 6 eigenvalues with |lambda| < 1e-6 (largest 9.2e-10), none < -1e-6, next eigenvalue 9.68e-02 (clear gap); same counts with step 1e-4. PASS.
- Posted structure polished: -143.279843018878 eV (moved rmsd 3.3e-09; itself a minimum, 6 zero / 0 negative), higher than the claim by 0.011972528 eV >= 1e-4 required margin. PASS. (The line "(>= margin 0.011973: False" in the output compares against the table-rounded gap 0.011972547, which differs from the polished gap by 2e-8 only because the table value is rounded to 6 decimals; the criterion's "same margin" is the 1e-4 eV threshold, which is met by a factor ~120.)

## Scope note
Out of my role (no network): re-fetching the live table immediately before claiming, hosted CCD improvement files, and the arXiv/Scholar literature search. The saved table copy (two fetches with identical sha256; see the-record-we-beat/TABLE.md) is what I verified against. Those items are for the other panel members.

All properties in my remit reproduce from the saved files with no mismatch, no missing object and no non-determinism.

pass: true
