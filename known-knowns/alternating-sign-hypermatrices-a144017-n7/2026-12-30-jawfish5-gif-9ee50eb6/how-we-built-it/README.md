# How we built it

Contributor notes for the search run. The frozen preregistration is `PREREG.md` (sha256 67650dce16f51ebd64db302ffe414e6d1e54e97a84879588e2d047932a29b63f). The claim as given to the panel is `CLAIM.md`, and the panel's reproduction instructions are `REPRODUCE.md`.

## Commands used in the run
```sh
g++ -O3 -march=native -std=c++20 -pthread code/ashm_m1.cpp -o m1
g++ -O3 -march=native -std=c++20 -pthread code/ashm_m2.cpp -o m2
nice -n 10 ./m1 7 3
nice -n 10 ./m2 7 3
```
Each command prints A144017(n) for n from 0 up to the first argument, using the number of threads given as the second argument. Use 6 instead of 7 for a sub-second calibration run.

## Layout note
The panel's confirmed_scope names `claim/code/ashm_m1.cpp` and `claim/code/ashm_m2.cpp`, paths relative to the reviewed claim folder. In this package those files are `code/ashm_m1.cpp` and `code/ashm_m2.cpp`, byte for byte the same. `verify-it-yourself/` holds the driver `run_checks.sh`, the witness checker `check_witness.py`, and the independent brute-force checker `brute_ashm.cpp`, which compile and call the two programs in `code/`.
