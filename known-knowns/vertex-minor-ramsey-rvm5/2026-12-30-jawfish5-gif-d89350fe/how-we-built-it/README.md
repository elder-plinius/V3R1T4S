# How we built it

Contributor notes for the search run. The frozen preregistration is `PREREG.md` (sha256 b6713c8e78defadc6f95be92dd769ea208ed0aab89f1123bc503b86be4da7a16).

## Rebuilding the graph
```sh
python3 how-we-built-it/gen_p30.py
```
prints the graph6 string of `object/p30.g6`.

## Certification commands used in the run
```sh
g++ -O3 -march=native -pthread code/cert_bouchet_mt.cpp -o m1
g++ -O3 -march=native -pthread code/cert_subspace_mt.cpp -o m2
./m1 8 "$(cat object/p30.g6)" 3
./m2 8 "$(cat object/p30.g6)" 3
```
The run's own logs of these commands are `cert_p30_method1.log` and `cert_p30_method2.log`.

## Layout note
The panel's confirmed_scope names `object/p30.g6`, `object/witness.json`, `code/cert_bouchet_mt.cpp` and `code/cert_subspace_mt.cpp`. Those paths are kept exactly as named, relative to this package folder. kit/SUBMIT.md puts checkers under `verify-it-yourself/`; that folder holds the driver `run_checks.sh`, the structural and witness checker `check_witness.py`, and the calibration `calibrate.py`, which compile and call the two checkers in `code/`.

## Search outline
The run first calibrated three exact methods (Bouchet elimination, compatible-subspace branching, and brute-force labelled LC-orbit BFS) and checked published circulants of Danielsen & Parker. It then examined Paley-type graphs. The unbordered Paley graph P_29 on 29 vertices and the bordered graph P_29 + K_1 on 30 vertices both gave beta = 7. Only the 30-vertex graph is the object of this package.
