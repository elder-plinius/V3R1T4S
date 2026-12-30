# Run it yourself (from this folder, fresh shell)

```sh
sh verify-it-yourself/run_checks.sh
```
Expected: `SHA256SUMS` all OK; pinned hashes of `object/witness.json`, both program sources and `how-we-built-it/PREREG.md` match; `WITNESS: OK`; both programs reproduce A144017(0..6) = 1, 1, 2, 14, 924, 852960, 27729279360; `BRUTE: OK` (independent brute force for n <= 5); negative controls NC1 to NC5 each REJECTED; method 1 reproduces A144017(0..7) with A144017(7) = 57106401448859236 and the n = 7 layer invariants match the witness; `RECORDED METHOD 2: OK`; last line `PASS`.

Rough time: about 10 to 11 minutes. The checks run at `nice -n 10` with 3 threads. Compiled binaries and temporary copies go to a temporary directory outside the package. If an integrity or content check fails, the script prints `FAIL` and exits within seconds.

Individual checks:
```sh
sha256sum -c SHA256SUMS
python3 verify-it-yourself/check_witness.py object/witness.json
g++ -O3 -march=native -std=c++20 -pthread code/ashm_m1.cpp -o ../ashm_m1     # compile outside the package
g++ -O3 -march=native -std=c++20 -pthread code/ashm_m2.cpp -o ../ashm_m2
../ashm_m1 6 3          # calibration, under a second
../ashm_m2 6 3          # calibration, under a second
../ashm_m1 7 3          # expect A144017(7) = 57106401448859236, about 10 minutes
../ashm_m2 7 3          # expect A144017(7) = 57106401448859236, about 10 minutes
g++ -O2 -std=c++20 verify-it-yourself/brute_ashm.cpp -o ../ashm_brute
../ashm_brute 5         # expect BRUTE: OK
```

Rebuilding the object: the object is the record `object/witness.json` of the two runs. Its value is rebuilt by running either program at n = 7 as above.
