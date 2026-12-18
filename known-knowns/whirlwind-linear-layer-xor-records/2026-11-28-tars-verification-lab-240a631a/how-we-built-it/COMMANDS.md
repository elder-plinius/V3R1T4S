# Commands used to build the object

The packaged object is object/Whirlwind_M0_153.slp. The search is randomised; these commands describe the run that first wrote a 153-gate circuit, then converted it to the packaged SLP format.

1. Expand the published Appendix C in-place sequence and freeze the 159 linear forms (already done in this folder as M0_159.vals). To rebuild the forms from the printed sequence:

```
python3 how-we-built-it/inplace_to_slp.py \
  how-we-built-it/appC_M0_159_inplace.txt \
  how-we-built-it/appC_M0_outputs.txt \
  appC_M0_159.slp
```

Then list each gate's coefficient vector, flagging those that equal a row of the reference matrix, into M0_159.vals (32-bit hex, flag 0 or 1).

2. Compile and run the local search (C, standard compiler; no extra libraries):

```
cc -O2 -o setopt how-we-built-it/setopt.c
./setopt how-we-built-it/M0_159.vals 1 600 out_prefix 3
```

Arguments: starting value file, integer seed, wall-clock seconds, output prefix, maximum helpers removed per move (1-3). A new best of size k is written as out_prefix_k.circ (value-named gates). Seed 1 in this run wrote a 153-gate circuit.

3. Convert to the package SLP format and check:

```
python3 how-we-built-it/circ_to_slp.py out_prefix_153.circ verify-it-yourself/Whirlwind_M0.txt object/Whirlwind_M0_153.slp
python3 verify-it-yourself/check_slp.py object/Whirlwind_M0_153.slp verify-it-yourself/Whirlwind_M0.txt
```

Expected: `gates=153 matches_matrix=True`.

PREREG.md in this folder is the frozen success rule from the run. The packaged SLP is the claim; a later search need not reproduce the same wire names.
