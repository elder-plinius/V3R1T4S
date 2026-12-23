# Run it yourself

In a fresh shell, from this package folder:

```sh
sh verify-it-yourself/run_checks.sh
```

Requirements: python3 3.8 or later (standard library only) and a C compiler named cc (the program verify-it-yourself/mdlayer.c applies the full matrix and is compiled by the checker). No network. About 1 GB of memory.

Time: about 20 seconds on a laptop, so no special timeout is needed.

Expected last line: `ALL CHECKS PASS`. Real output of an earlier run is in verify-it-yourself/RECEIPTS.md.

What it does, in order: first it checks that every file in object/ matches SHA256SUMS; then it reproduces the earlier (3,3) claim exactly (ratio 731051554747087/618837374495, 0.7860441) as a known-answer test; then it reassembles the (5,4) certificate from its two parts (checking the sha256 of each part and of the whole), applies the full 1048576 x 1048576 monomer-dimer matrix to the vector expanded from the 52488 orbit values, takes max (T x)_U / x_U over every state by exact cross multiplication (expected 1891821269973664/281869529) and rounds the logarithm divided by 20 up to seven decimals (expected 0.7859681).

## Rebuilding the object

The object was produced by the contributor's C program cubic_md_h3.c in how-we-built-it/ (its main function calls solve_md(5, 4, 50, ...) for this certificate). The snapshot recorded no command lines (see how-we-built-it/README.md), so the sequence below is not the original command; it was written and tested on 2026-12-21.

From this package folder:

```sh
sh how-we-built-it/rebuild.sh ../rebuild-h3
```

The argument is the working directory. It must be empty or not exist yet, and it should be outside the package folder. Without an argument the script makes a new temporary directory and prints its name. It needs a C compiler named cc, python3 and about 1 GB of memory; the program runs on one thread for about two minutes (it also recomputes seven smaller cross-sections) and the check takes about 20 seconds. Expected last line: `REBUILD OK` (exit status 0). Any failed step ends `REBUILD FAILED` with exit status 1.

The script runs the following sequence, which can also be typed by hand, starting in this package folder:

```sh
mkdir ../rebuild-h3 && cd ../rebuild-h3
cc -O2 -o cubic_md_h3 ../2026-10-19-calgulbenkian-4db68440/how-we-built-it/cubic_md_h3.c -lm
mkdir -p results
./cubic_md_h3
test -s results/cert_md_h3_54.txt
grep -c -v '^#' results/cert_md_h3_54.txt
H3_TMP="$PWD/check_tmp" python3 -I ../2026-10-19-calgulbenkian-4db68440/verify-it-yourself/check_h3.py 5 4 results/cert_md_h3_54.txt 1891821269973664 281869529 0.7859681
```

`mkdir -p results` is required. The program opens results/cert_md_h3_54.txt for writing but does not create the folder results/, and when the open fails it skips the write and still ends with status 0. So the output is checked after the run: `test -s` fails when the file is missing or empty; the count printed by grep must be 52488 data rows; and check_h3.py expands the 52488 orbit values, applies the full matrix and must find the exact ratio 1891821269973664/281869529 (expected last line `ALL CHECKS PASS`). The script makes the same checks and also compares the rebuilt file byte for byte with the shipped object. In the test recorded in verify-it-yourself/RECEIPTS.md (macOS on arm64, Apple clang 21.0.0) the rebuilt file had 52488 data rows, gave that ratio and was byte-identical to the object (sha256 4db68440...), and the same sequence without `mkdir -p results` ended `REBUILD FAILED`. The program also writes three smaller certificates into results/, for the cross-sections (3,3), (4,3) and (4,4); they are not part of this claim.

The derivation of why the ratio bounds the constant is in object/DERIVATION.md.
