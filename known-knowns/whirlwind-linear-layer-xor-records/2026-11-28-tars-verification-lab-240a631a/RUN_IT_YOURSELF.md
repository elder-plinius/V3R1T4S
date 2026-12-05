# Run it yourself

From this folder, with Python 3 (standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (last line `PASS`):

```
object/Whirlwind_M0_153.slp: OK
verify-it-yourself/Whirlwind_M0.txt: OK
gates=153 matches_matrix=True
xor_gates=153 mismatches=0 -> OK
PASS
```

`check_slp.py` propagates 32-bit coefficient vectors (input i is 1<<i) through every two-input XOR and compares the 32 output wires with the rows of the reference matrix (row = output bit, column = input bit). `check2.py` is a second checker: it feeds each unit vector and compares the resulting matrix entrywise. Re-fetch the matrix from

https://raw.githubusercontent.com/rub-hgi/shorter_linear_slps_for_mds_matrices/master/matrices_bp_format/Whirlwind_M0.txt

and check that its sha256 is 4c62fb3f3f27cc3c385545c5cc50a991ba46b226169437280eea0ba143187718 before relying on the bundled copy.

## Rebuilding the object (optional, stochastic)

The object in object/ is the claim; a rebuild is not required to verify it. The search that found it is a set-based local search (how-we-built-it/setopt.c) warm-started from the 159 linear forms of Xu and Sun, Appendix C Table 6 (how-we-built-it/M0_159.vals, built from appC_M0_159_inplace.txt and appC_M0_outputs.txt via inplace_to_slp.py). Example, from this folder:

```sh
cc -O2 -o setopt how-we-built-it/setopt.c
./setopt how-we-built-it/M0_159.vals 1 600 out_prefix 3
python3 how-we-built-it/circ_to_slp.py out_prefix_153.circ verify-it-yourself/Whirlwind_M0.txt rebuilt.slp
```

The search is randomised and time-capped; it may return 153, a nearby count, or nothing below 159 on a given seed. The packaged file object/Whirlwind_M0_153.slp is the verified object.
