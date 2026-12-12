# Commands used to build the object

The packaged object is object/Whirlwind_M1_158.slp. The search is randomised; these commands describe the run that first wrote a 158-gate circuit, then converted it to the packaged SLP format.

1. The published 169-gate in-place sequence is how-we-built-it/repo_M1_169.slp (from Xu and Sun, circulant_synth results/size/Whirlwind_M1.txt, each pair (src, dst) meaning x_dst <- x_dst XOR x_src, then expanded one gate per step). The 169 linear forms, with a flag for each output row, are how-we-built-it/M1_169.vals.

2. Compile and run the local search (C, standard compiler; no extra libraries):

```
cc -O2 -o setopt how-we-built-it/setopt.c
./setopt how-we-built-it/M1_169.vals 2 600 out_prefix 3
```

Arguments: starting value file, integer seed, wall-clock seconds, output prefix, maximum helpers removed per move (1-3). A new best of size k is written as out_prefix_k.circ (value-named gates). Seed 2 in this run wrote a 158-gate circuit.

3. Convert to the package SLP format and check:

```
python3 how-we-built-it/circ_to_slp.py out_prefix_158.circ verify-it-yourself/Whirlwind_M1.txt object/Whirlwind_M1_158.slp
python3 verify-it-yourself/check_slp.py object/Whirlwind_M1_158.slp verify-it-yourself/Whirlwind_M1.txt
```

Expected: `gates=158 matches_matrix=True`.

PREREG.md in this folder is the frozen success rule from the run. The packaged SLP is the claim; a later search need not reproduce the same wire names.
