# Run it yourself

## Check the object (under a second, Python 3 standard library only)

From this folder, in a fresh shell:

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. The checker reads `object/4x44_new.txt` (352 numbers, one per line: the 176 real parts
vector by vector, then the 176 imaginary parts), normalises each vector, and computes the coherence with
`decimal.Decimal` at 80 digits. It also checks that a copy with one coordinate changed by 0.05 is rejected.
Full output: `verify-it-yourself/RECEIPTS.md`.

## Rebuild the object (about a minute)

Needs `g++` with OpenMP, `curl`, and Python 3 with `numpy` and `scipy` (tested with numpy 2.5.5, scipy 1.18.1):

```sh
sh how-we-built-it/reproduce.sh
```

It downloads the upstream record `4x44_hlc.txt` (checking its sha256), rebuilds the starting point
(`how-we-built-it/make_start.py`: the record plus Gaussian noise of amplitude 0.03), polishes it
(`how-we-built-it/gos_polish.cpp`, log-sum-exp smoothing then an augmented-Lagrangian minimax, mode `fine`), runs
an active-set SLSQP polish (`how-we-built-it/slsqp_polish.py`), applies one global unitary rotation
(`how-we-built-it/rotate.py`, which leaves every overlap unchanged), and runs the checker on the result.
The intermediate files are included (`start_4x44.txt`, `alm_output_4x44.txt`, `slsqp_output_4x44.txt`) and the
script compares against them.

The SLSQP step is sensitive to floating-point details: with `OPENBLAS_CORETYPE=Haswell` (set by the script) it
reproduced the object bit for bit on two different machines. With another BLAS kernel it can land in a nearby
basin of higher coherence; `how-we-built-it/slsqp_output_4x44.txt` is the exact SLSQP output we obtained.
