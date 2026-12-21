# How the object was built

Contributor material, copied from the contributor's snapshot of its working folder for the whole target (all four cells of the target share one folder). Absolute local paths were replaced by {WORKDIR}; C include lines were rewritten from angle brackets to quotes (so `#include "stdio.h"` stands for the standard header). Compiled binaries and the downloaded third-party source archives (arXiv sources of He, Friedland-Peled, FKLM and Butera et al.) are not copied; the papers are named and linked in README.md.

## Files

- `hypercubic_d4.c`: exact solver and certificate generator for the four-dimensional dimer constant.
- `rebuild.sh`: the tested rebuild sequence for this package's object (added 2026-12-21; see Commands below).
- `check_rebuilt.py`: the check that `rebuild.sh` runs on the rebuilt file (added 2026-12-21).
- `verify_cubic_dimer.py`: the author's own standalone verifier (kept for completeness; it is not the package checker, which is in verify-it-yourself/).
- `PREREG.md`: the contributor's pre-registration for the whole target (all four win paths).
- `RESULTS.md`: the contributor's results note for the whole target. It covers all four win paths and several figures that are NOT part of this package's claim; it also contains the author's unrounded-down figure issues described in README.md. Read README.md section Not claimed first.

## Commands

The snapshot documents no command lines: the C programs take no arguments (their cross-sections and iteration counts are fixed in the source) and the compiler flags are not recorded. So the original build command is not known.

A rebuild sequence was written and tested for this package on 2026-12-21; it is not a recorded original command. From the package folder, `sh how-we-built-it/rebuild.sh ../rebuild-l4` works in the fresh directory named by its argument: it builds with `cc -O2 -o hypercubic_d4 hypercubic_d4.c -lpthread -lm`, runs `mkdir -p results`, runs the program, and then requires `results/cert_4d_332.txt` to exist, to hold 1404 data rows and to pass the exact check in `check_rebuilt.py`. `mkdir -p results` is needed because the program does not create that folder, and when it cannot open its output file it skips the write and still ends with status 0; for the same reason a missing output ends the script with `REBUILD FAILED` and exit status 1. The same steps typed by hand are in RUN_IT_YOURSELF.md, and the real output of the tests is in verify-it-yourself/RECEIPTS.md. In the test (macOS on arm64, Apple clang 21.0.0) the rebuilt file was byte-identical to object/cert_4d_332.txt.

`verify_cubic_dimer.py` is the author's verifier for all four cells of the target. It needs additional inputs that this package does not ship: certificate files for the other cells, which it reads from a folder results/ under names fixed in the script. It cannot run to the end from this package alone. The package checker that the panel used is separate and lives in verify-it-yourself/.
