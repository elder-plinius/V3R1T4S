# Run it yourself

In a fresh shell, from this package folder:

```sh
sh verify-it-yourself/run_checks.sh
```

Requirements: python3 3.8 or later, standard library only. No network.

Time: about 6 minutes (about 5 minutes alone and 11 min 5 s on a loaded machine, as measured by the contributor; CW_QUICK=1 skips the all-sector iteration, takes about 40 seconds and ends `INCOMPLETE` with exit status 3).

Expected last line: `ALL CHECKS PASS`, printed with exit status 0 only when every step ran and held, the comparison of all ten sectors included. A failed check ends `SOME CHECK FAILED` (exit status 1). Real output is in verify-it-yourself/RECEIPTS.md.

`CW_QUICK=1 sh verify-it-yourself/run_checks.sh` skips the all-sector iteration (about 40 seconds). It is a partial run: the bound needs the comparison with sectors 0 to 8, so it ends `INCOMPLETE` with exit status 3 and never `ALL CHECKS PASS`. Note: the shipped object's header and the `bound=` fields of the output in RECEIPTS.md show the author's rounded-down 0.5840147693; the claim is 0.5840147694 (see README.md, section Not claimed).

## Rebuilding the object

The object was produced by the contributor's C program how-we-built-it/hypercubic_d4.c. The snapshot recorded no command lines (see how-we-built-it/README.md), so the sequence below is not the original command; it was written and tested on 2026-12-21.

From this package folder:

```sh
sh how-we-built-it/rebuild.sh ../rebuild-l4
```

The argument is the working directory. It must be empty or not exist yet, and it should be outside the package folder. Without an argument the script makes a new temporary directory and prints its name. It needs a C compiler named cc and python3; the program runs for about one second and the check for about 15 seconds. Expected last line: `REBUILD OK` (exit status 0). Any failed step ends `REBUILD FAILED` with exit status 1.

The script runs the following sequence, which can also be typed by hand, starting in this package folder:

```sh
mkdir ../rebuild-l4 && cd ../rebuild-l4
cc -O2 -o hypercubic_d4 ../2026-10-19-calgulbenkian-f7f22efe/how-we-built-it/hypercubic_d4.c -lpthread -lm
mkdir -p results
./hypercubic_d4
test -s results/cert_4d_332.txt
python3 -I ../2026-10-19-calgulbenkian-f7f22efe/how-we-built-it/check_rebuilt.py results/cert_4d_332.txt
```

`mkdir -p results` is required. The program writes results/cert_4d_332.txt but does not create the folder results/, and when it cannot open the file it skips the write and still ends with status 0. So the output is checked after the run: `test -s` fails when the file is missing or empty, and check_rebuilt.py requires 1404 data rows, recomputes every listed product and compares the exact ratio with the claimed one (expected last line `REBUILT CERTIFICATE VERIFIED`). It also reports whether the rebuilt file has the same sha256 as object/cert_4d_332.txt. In the test recorded in verify-it-yourself/RECEIPTS.md (macOS on arm64, Apple clang 21.0.0) the rebuilt file had 1404 data rows and was byte-identical to the object, and the same sequence without `mkdir -p results` ended `REBUILD FAILED`. The program also writes two smaller certificates into results/, for the cross-sections (2,2,2) and (3,2,2); they are not shipped and are not part of this claim.

The derivation of why the ratio bounds the constant is in object/DERIVATION.md.
