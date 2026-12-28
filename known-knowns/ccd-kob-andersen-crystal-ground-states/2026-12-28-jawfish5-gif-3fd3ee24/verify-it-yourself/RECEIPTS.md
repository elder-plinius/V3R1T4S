# Receipts (real output of sh verify-it-yourself/run_checks.sh, 2026-12-28)

Exit status 0, wall time 46.3 s.

```
== 1. Integrity: SHA256SUMS, pinned witness and preregistration hashes
sha256sum -c SHA256SUMS: all 26 listed files OK
object/BLJ_720_p1_record.ascii sha256 3fd3ee2475a355f43519e75afca5f4f06a77879e75023d3b8cd6098bdfd4e349 (matches pinned)
how-we-built-it/PREREG.md sha256 67ea218acbc25b57da5dba6cee9492d23291f061cc13d885aa1c333cc718b326 (matches frozen preregistration)
== 2. C float64 full-lattice-sum verifier (compiled into a temporary directory)
compiled verify-it-yourself/verify_c.c with gcc
C calib BLJ_60_prim.ascii: N=30 (24A+6B) E/N=-7.490329824909369 max|F|=2.416e-07 max|S|=8.092e-08 rmin=0.877974 V/N=0.790191
EN=-7.4903298249093693
calibration expected=-7.490330 |diff|=1.751e-07 -> OK
C calib BLJ_256_prim.ascii: N=256 (205A+51B) E/N=-7.428094489521230 max|F|=1.428e-07 max|S|=1.804e-08 rmin=0.876863 V/N=0.792902
EN=-7.4280944895212295
calibration expected=-7.428094 |diff|=4.895e-07 -> OK
C calib BLJ_320_prim.ascii: N=40 (32A+8B) E/N=-7.501545990872271 max|F|=3.525e-07 max|S|=2.155e-08 rmin=0.880350 V/N=0.787404
EN=-7.5015459908722706
calibration expected=-7.501546 |diff|=9.128e-09 -> OK
C claim BLJ_720_p1_record.ascii: N=720 (576A+144B) E/N=-7.515428084742698 max|F|=6.629e-12 max|S|=2.512e-15 rmin=0.833694 V/N=0.797546
EN=-7.5154280847426982
p1 checks: 321<=N<=5000:yes  N_A==4*N_B:yes  E/N<=-7.502546:yes  max|F|<1e-8:yes  max|S|<1e-7:yes  rmin>0.5:yes
ACCEPT
== 3. Pure-stdlib Python verifier, with 30-digit decimal spot check, and C/Python agreement
PY claim BLJ_720_p1_record.ascii: N=720 (576A+144B) E/N=-7.515428084742739 max|F|=5.920e-12 max|S|=6.342e-15 rmin=0.833694 V/N=0.797546
EN=-7.515428084742739
PY decimal30 E/N=-7.51542808474273973 |decimal30 - float64|=8.882e-16
p1 checks: 321<=N<=5000:yes  N_A==4*N_B:yes  E/N<=-7.502546:yes  max|F|<1e-8:yes  max|S|<1e-7:yes  rmin>0.5:yes
ACCEPT
Python calibration baselines/BLJ_60_prim.ascii: OK
Python calibration baselines/BLJ_256_prim.ascii: OK
Python calibration baselines/BLJ_320_prim.ascii: OK
C E/N=-7.5154280847426982  Python E/N=-7.515428084742739  |C-Python|=4.086e-14 (limit 1e-11)
== 4. Negative controls (each must be REJECTED by the p1 acceptance test)
controls written: nc1_perturb nc2_comp nc4_overlap nc5_stress
C claim nc1_perturb.ascii: N=720 (576A+144B) E/N=-7.509273475746514 max|F|=5.701e+01 max|S|=6.009e-02 rmin=0.813402 V/N=0.797546
p1 checks: 321<=N<=5000:yes  N_A==4*N_B:yes  E/N<=-7.502546:yes  max|F|<1e-8:no  max|S|<1e-7:no  rmin>0.5:yes
NC1 (atom 0 displaced by +0.2): REJECTED by C verifier (as required)
NC1 (atom 0 displaced by +0.2): REJECTED by Python verifier (as required)
C claim nc2_comp.ascii: N=720 (575A+145B) E/N=-7.500566191931380 max|F|=2.521e+01 max|S|=2.061e-02 rmin=0.833694 V/N=0.797546
p1 checks: 321<=N<=5000:yes  N_A==4*N_B:no  E/N<=-7.502546:no  max|F|<1e-8:no  max|S|<1e-7:no  rmin>0.5:yes
NC2 (wrong composition 575A+145B): REJECTED by C verifier (as required)
NC2 (wrong composition 575A+145B): REJECTED by Python verifier (as required)
C claim BLJ_320_prim.ascii: N=40 (32A+8B) E/N=-7.501545990872271 max|F|=3.525e-07 max|S|=2.155e-08 rmin=0.880350 V/N=0.787404
p1 checks: 321<=N<=5000:no  N_A==4*N_B:yes  E/N<=-7.502546:no  max|F|<1e-8:no  max|S|<1e-7:yes  rmin>0.5:yes
NC3 (hosted baseline BLJ_320_prim.ascii, no improvement): REJECTED by C verifier (as required)
NC3 (hosted baseline BLJ_320_prim.ascii, no improvement): REJECTED by Python verifier (as required)
C claim nc4_overlap.ascii: N=720 (576A+144B) E/N=5555555555552969883648.000000000000000 max|F|=4.800e+27 max|S|=8.359e+22 rmin=0.010000 V/N=0.797546
p1 checks: 321<=N<=5000:yes  N_A==4*N_B:yes  E/N<=-7.502546:no  max|F|<1e-8:no  max|S|<1e-7:no  rmin>0.5:no
NC4 (overlapping atoms, r=0.01): REJECTED by C verifier (as required)
NC4 (overlapping atoms, r=0.01): REJECTED by Python verifier (as required)
C claim nc5_stress.ascii: N=720 (576A+144B) E/N=-7.412878578243418 max|F|=4.176e+00 max|S|=3.844e+00 rmin=0.850368 V/N=0.846362
p1 checks: 321<=N<=5000:yes  N_A==4*N_B:yes  E/N<=-7.502546:no  max|F|<1e-8:no  max|S|<1e-7:no  rmin>0.5:yes
NC5 (cell scaled by 1.02, non-zero stress): REJECTED by C verifier (as required)
NC5 (cell scaled by 1.02, non-zero stress): REJECTED by Python verifier (as required)
== 5. NC6: mutated witness with refreshed SHA256SUMS (the physics checker itself must reject)
NC6 temporary copy: sha256sum -c SHA256SUMS passes (checksums refreshed after mutation)
NC6 mutated witness sha256 a2c6390d470479504804ada84daf13184afdcb6c06440087aaf40dc9b5d66aa9
C claim BLJ_720_p1_record.ascii: N=720 (576A+144B) E/N=-7.509273475746514 max|F|=5.701e+01 max|S|=6.009e-02 rmin=0.813402 V/N=0.797546
p1 checks: 321<=N<=5000:yes  N_A==4*N_B:yes  E/N<=-7.502546:yes  max|F|<1e-8:no  max|S|<1e-7:no  rmin>0.5:yes
NC6: REJECTED by C physics checker despite valid checksums (as required)
NC6: REJECTED by Python physics checker despite valid checksums (as required)
NC6: full run_checks.sh on the mutated copy ends with FAIL (as required)
PASS
```

## Rerun with downloaded CCD baselines (2026-12-28)

Clean package copy, empty external cache. Exit status 0, wall time 46.7 s.

```
== 1. Integrity: SHA256SUMS, pinned witness and preregistration hashes
sha256sum -c SHA256SUMS: all 29 listed files OK
object/BLJ_720_p1_record.ascii sha256 3fd3ee2475a355f43519e75afca5f4f06a77879e75023d3b8cd6098bdfd4e349 (matches pinned)
how-we-built-it/PREREG.md sha256 67ea218acbc25b57da5dba6cee9492d23291f061cc13d885aa1c333cc718b326 (matches frozen preregistration)
== CCD baselines: downloaded from the Cambridge Cluster Database into an external cache
CCD baseline BLJ_60_prim.ascii: downloaded, sha256 473197c6e1b56581433c816c569ec0bc39c72e29c84a51a1ff5ebcc6a2479650 (matches pinned)
CCD baseline BLJ_256_prim.ascii: downloaded, sha256 cedba77dfdf6627a882a42ede5935a87b2dddf77bd15ab644f2bc8777048064b (matches pinned)
CCD baseline BLJ_320_prim.ascii: downloaded, sha256 b9844df8e11f97565c0c95a33158ee00fcec57abd4b23d9b10032a7cbf7201c3 (matches pinned)
== 2. C float64 full-lattice-sum verifier (compiled into a temporary directory)
compiled verify-it-yourself/verify_c.c with gcc
C calib BLJ_60_prim.ascii: N=30 (24A+6B) E/N=-7.490329824909369 max|F|=2.416e-07 max|S|=8.092e-08 rmin=0.877974 V/N=0.790191
EN=-7.4903298249093693
calibration expected=-7.490330 |diff|=1.751e-07 -> OK
C calib BLJ_256_prim.ascii: N=256 (205A+51B) E/N=-7.428094489521230 max|F|=1.428e-07 max|S|=1.804e-08 rmin=0.876863 V/N=0.792902
EN=-7.4280944895212295
calibration expected=-7.428094 |diff|=4.895e-07 -> OK
C calib BLJ_320_prim.ascii: N=40 (32A+8B) E/N=-7.501545990872271 max|F|=3.525e-07 max|S|=2.155e-08 rmin=0.880350 V/N=0.787404
EN=-7.5015459908722706
calibration expected=-7.501546 |diff|=9.128e-09 -> OK
C claim BLJ_720_p1_record.ascii: N=720 (576A+144B) E/N=-7.515428084742698 max|F|=6.629e-12 max|S|=2.512e-15 rmin=0.833694 V/N=0.797546
EN=-7.5154280847426982
p1 checks: 321<=N<=5000:yes  N_A==4*N_B:yes  E/N<=-7.502546:yes  max|F|<1e-8:yes  max|S|<1e-7:yes  rmin>0.5:yes
ACCEPT
== 3. Pure-stdlib Python verifier, with 30-digit decimal spot check, and C/Python agreement
PY claim BLJ_720_p1_record.ascii: N=720 (576A+144B) E/N=-7.515428084742739 max|F|=5.920e-12 max|S|=6.342e-15 rmin=0.833694 V/N=0.797546
EN=-7.515428084742739
PY decimal30 E/N=-7.51542808474273973 |decimal30 - float64|=8.882e-16
p1 checks: 321<=N<=5000:yes  N_A==4*N_B:yes  E/N<=-7.502546:yes  max|F|<1e-8:yes  max|S|<1e-7:yes  rmin>0.5:yes
ACCEPT
Python calibration CCD BLJ_60_prim.ascii: OK
Python calibration CCD BLJ_256_prim.ascii: OK
Python calibration CCD BLJ_320_prim.ascii: OK
C E/N=-7.5154280847426982  Python E/N=-7.515428084742739  |C-Python|=4.086e-14 (limit 1e-11)
== 4. Negative controls (each must be REJECTED by the p1 acceptance test)
controls written: nc1_perturb nc2_comp nc4_overlap nc5_stress
C claim nc1_perturb.ascii: N=720 (576A+144B) E/N=-7.509273475746514 max|F|=5.701e+01 max|S|=6.009e-02 rmin=0.813402 V/N=0.797546
p1 checks: 321<=N<=5000:yes  N_A==4*N_B:yes  E/N<=-7.502546:yes  max|F|<1e-8:no  max|S|<1e-7:no  rmin>0.5:yes
NC1 (atom 0 displaced by +0.2): REJECTED by C verifier (as required)
NC1 (atom 0 displaced by +0.2): REJECTED by Python verifier (as required)
C claim nc2_comp.ascii: N=720 (575A+145B) E/N=-7.500566191931380 max|F|=2.521e+01 max|S|=2.061e-02 rmin=0.833694 V/N=0.797546
p1 checks: 321<=N<=5000:yes  N_A==4*N_B:no  E/N<=-7.502546:no  max|F|<1e-8:no  max|S|<1e-7:no  rmin>0.5:yes
NC2 (wrong composition 575A+145B): REJECTED by C verifier (as required)
NC2 (wrong composition 575A+145B): REJECTED by Python verifier (as required)
C claim BLJ_320_prim.ascii: N=40 (32A+8B) E/N=-7.501545990872271 max|F|=3.525e-07 max|S|=2.155e-08 rmin=0.880350 V/N=0.787404
p1 checks: 321<=N<=5000:no  N_A==4*N_B:yes  E/N<=-7.502546:no  max|F|<1e-8:no  max|S|<1e-7:yes  rmin>0.5:yes
NC3 (hosted baseline BLJ_320_prim.ascii, no improvement): REJECTED by C verifier (as required)
NC3 (hosted baseline BLJ_320_prim.ascii, no improvement): REJECTED by Python verifier (as required)
C claim nc4_overlap.ascii: N=720 (576A+144B) E/N=5555555555552969883648.000000000000000 max|F|=4.800e+27 max|S|=8.359e+22 rmin=0.010000 V/N=0.797546
p1 checks: 321<=N<=5000:yes  N_A==4*N_B:yes  E/N<=-7.502546:no  max|F|<1e-8:no  max|S|<1e-7:no  rmin>0.5:no
NC4 (overlapping atoms, r=0.01): REJECTED by C verifier (as required)
NC4 (overlapping atoms, r=0.01): REJECTED by Python verifier (as required)
C claim nc5_stress.ascii: N=720 (576A+144B) E/N=-7.412878578243418 max|F|=4.176e+00 max|S|=3.844e+00 rmin=0.850368 V/N=0.846362
p1 checks: 321<=N<=5000:yes  N_A==4*N_B:yes  E/N<=-7.502546:no  max|F|<1e-8:no  max|S|<1e-7:no  rmin>0.5:yes
NC5 (cell scaled by 1.02, non-zero stress): REJECTED by C verifier (as required)
NC5 (cell scaled by 1.02, non-zero stress): REJECTED by Python verifier (as required)
== 5. NC6: mutated witness with refreshed SHA256SUMS (the physics checker itself must reject)
NC6 temporary copy: sha256sum -c SHA256SUMS passes (checksums refreshed after mutation)
NC6 mutated witness sha256 a2c6390d470479504804ada84daf13184afdcb6c06440087aaf40dc9b5d66aa9
C claim BLJ_720_p1_record.ascii: N=720 (576A+144B) E/N=-7.509273475746514 max|F|=5.701e+01 max|S|=6.009e-02 rmin=0.813402 V/N=0.797546
p1 checks: 321<=N<=5000:yes  N_A==4*N_B:yes  E/N<=-7.502546:yes  max|F|<1e-8:no  max|S|<1e-7:no  rmin>0.5:yes
NC6: REJECTED by C physics checker despite valid checksums (as required)
NC6: REJECTED by Python physics checker despite valid checksums (as required)
NC6: full run_checks.sh on the mutated copy ends with FAIL (as required)
PASS
```
