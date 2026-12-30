# Run it yourself (from this folder, fresh shell)

```sh
sh verify-it-yourself/run_checks.sh
```
Expected: `SHA256SUMS` all OK; pinned hashes of `object/p30.g6`, `object/witness.json`, both checker sources and `how-we-built-it/PREREG.md` match; `WITNESS: OK` (30 vertices, 232 edges, bordered Paley structure, E_7 witness); `CALIBRATION: OK` (37/37 cases: complement of C_6, Bae's six 10-vertex graphs, 30 random 7-vertex graphs); both checkers `has_Ek=1` at k = 7 and `has_Ek=0` at k = 8; negative controls NC1 to NC6 each REJECTED; last line `PASS`.

Rough time: about 7 to 8 minutes. The checks run at `nice -n 10` with 3 threads. Compiled binaries and temporary copies go to a temporary directory outside the package.

Individual checks:
```sh
sha256sum -c SHA256SUMS
python3 verify-it-yourself/check_witness.py object/p30.g6 object/witness.json
g++ -O3 -pthread code/cert_bouchet_mt.cpp -o ../vm_m1     # compile outside the package
g++ -O3 -pthread code/cert_subspace_mt.cpp -o ../vm_m2
python3 verify-it-yourself/calibrate.py ../vm_m1 ../vm_m2
../vm_m1 7 "$(cat object/p30.g6)" 3
../vm_m2 7 "$(cat object/p30.g6)" 3
../vm_m1 8 "$(cat object/p30.g6)" 3    # expect has_Ek=0, about 5 minutes
../vm_m2 8 "$(cat object/p30.g6)" 3    # expect has_Ek=0, about 2 minutes
```

Rebuilding the object: `python3 how-we-built-it/gen_p30.py` prints the graph6 string of `object/p30.g6`.
