# Run it yourself

From this folder, with Python 3 (standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (last line `PASS`):

```
object/Whirlwind_M1_158.slp: OK
verify-it-yourself/Whirlwind_M1.txt: OK
gates=158 matches_matrix=True
xor_gates=158 mismatches=0 -> OK
PASS
```

`check_slp.py` propagates 32-bit coefficient vectors (input i is 1<<i) through every two-input XOR and compares the 32 output wires with the rows of the reference matrix (row = output bit, column = input bit). `check2.py` is a second checker: it feeds each unit vector and compares the resulting matrix entrywise. Re-fetch the matrix from

https://raw.githubusercontent.com/rub-hgi/shorter_linear_slps_for_mds_matrices/master/matrices_bp_format/Whirlwind_M1.txt

and check that its sha256 is d638403f3bef4606cdb323c285101cc2a2cf6146b128e6f40c81d3e64666140a before relying on the bundled copy.

## Rebuilding the object (optional, stochastic)

The object in object/ is the claim; a rebuild is not required to verify it. The search that found it is a set-based local search (how-we-built-it/setopt.c) warm-started from the 169 linear forms of Xu and Sun's circulant_synth M1 sequence (how-we-built-it/M1_169.vals, from repo_M1_169.slp). Example, from this folder:

```sh
cc -O2 -o setopt how-we-built-it/setopt.c
./setopt how-we-built-it/M1_169.vals 2 600 out_prefix 3
python3 how-we-built-it/circ_to_slp.py out_prefix_158.circ verify-it-yourself/Whirlwind_M1.txt rebuilt.slp
```

The search is randomised and time-capped; it may return 158, a nearby count, or nothing below 169 on a given seed. The packaged file object/Whirlwind_M1_158.slp is the verified object.
