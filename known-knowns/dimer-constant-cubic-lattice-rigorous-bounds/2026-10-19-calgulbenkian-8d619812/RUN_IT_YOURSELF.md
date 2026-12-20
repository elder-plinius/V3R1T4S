# Run it yourself

In a fresh shell, from this package folder:

```sh
sh verify-it-yourself/run_checks.sh
```

Requirements: python3 3.8 or later, standard library only. With a C compiler (cc, libc and pthreads only) Python checks sector 12 and the C program checks all 13 sectors. Without a working C compiler the script checks all 13 sectors in Python instead (slow, tens of minutes) and says so.

Time: about 8 minutes (8 min 23 s measured by the contributor on a loaded 28-core Mac; about 2 minutes of the checker is the Python check of sector 12, the rest is the C check of all 13 sectors).

Expected last line: `ALL CHECKS PASS`, printed only when all 13 sectors were checked and every check passed; any failure or incomplete run ends with a nonzero exit status. Real output is in verify-it-yourself/RECEIPTS.md.

The certificate vector for sector 12 is stored as three parts (a 1 MB file limit); the checker reassembles it as part1, part2, part3 and checks the sha256 of each part and of the whole (object/PARTS.sha256). To reassemble by hand: `cat object/cert_he_55_converged_sector12.txt.part1 object/cert_he_55_converged_sector12.txt.part2 object/cert_he_55_converged_sector12.txt.part3 > cert12.txt`.

`CW_SMALL=1 sh verify-it-yourself/run_checks.sh` makes Python check all 13 sectors even when a C compiler is found (slow, tens of minutes). `CW_PROCS=n` sets the number of Python worker processes. Run alone, `python3 verify-it-yourself/check_main.py` checks sector 12 only and ends `INCOMPLETE` with exit status 3.

## Rebuilding the object

The object was produced by the contributor's C programs in how-we-built-it/. No command lines were recorded in the snapshot (see how-we-built-it/README.md). The derivation of why the ratio bounds the constant is in object/DERIVATION.md.
