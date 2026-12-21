# How the object was built

Contributor material, copied from the contributor's snapshot of its working folder for the whole target (all cells of the target share one folder). Absolute local paths were replaced by {WORKDIR}; C include lines were rewritten from angle brackets to quotes (so `#include "stdio.h"` stands for the standard header). Compiled binaries, the other programs and certificates in the snapshot, and the downloaded third-party source archives (arXiv sources of He, Friedland-Peled, FKLM and Butera et al.) are not copied; the papers are named and linked in README.md.

## Files

- `cubic_md_h3.c`: exact permanent plus subset-zeta solver and certificate generator for the monomer-dimer entropy h3. Its main function runs several cross-sections; the call solve_md(5, 4, 50, "results/cert_md_h3_54.txt") writes the certificate of this package.
- `rebuild.sh`: the tested rebuild sequence for this package's object (added 2026-12-21; see Commands below).
- `verify_cubic_dimer.py`: the author's own verifier for all four cells of the target (kept for completeness; it is not the package checker, which is in verify-it-yourself/). It requires additional inputs that this package does not ship: it reads nine certificate files, covering all four cells, from a folder results/ under names fixed in the script, and stops with an error at the first one that is missing. So it cannot run to the end from this package alone. A note saying so was added at the top of the file on 2026-12-21; nothing else in it was changed.
- `PREREG.md`: the contributor's pre-registration for the whole target (all four win paths).
- `RESULTS.md`: the contributor's results note for the whole target. It covers all four win paths and several figures that are NOT part of this package's claim. Read README.md section Not claimed first.

## Commands

The snapshot documents no command lines: the C programs take no arguments (their cross-sections and iteration counts are fixed in the source) and the compiler flags are not recorded. So the original build command is not known.

A rebuild sequence was written and tested for this package on 2026-12-21; it is not a recorded original command. From the package folder, `sh how-we-built-it/rebuild.sh ../rebuild-h3` works in the fresh directory named by its argument: it builds with `cc -O2 -o cubic_md_h3 cubic_md_h3.c -lm`, runs `mkdir -p results`, runs the program (about two minutes), and then requires `results/cert_md_h3_54.txt` to exist, to hold 52488 data rows and to give the ratio 1891821269973664/281869529 in the package checker (verify-it-yourself/check_h3.py). `mkdir -p results` is needed because the program does not create that folder, and when it cannot open its output file it skips the write and still ends with status 0; for the same reason a missing output ends the script with `REBUILD FAILED` and exit status 1. The same steps typed by hand are in RUN_IT_YOURSELF.md, and the real output of the tests is in verify-it-yourself/RECEIPTS.md. In the test (macOS on arm64, Apple clang 21.0.0) the rebuilt file was byte-identical to the shipped object (its two parts joined).

`verify_cubic_dimer.py` needs inputs that are not shipped (see Files above), so `python3 -I verify_cubic_dimer.py` stops at the first missing file. The package checker that the panel used is separate and lives in verify-it-yourself/.
