# Run it yourself

All commands run from this package folder in a fresh shell. Python 3, standard library only.

## 1. Check the object

```sh
python3 verify-it-yourself/checker.py object/program.bf 176
```

Expected output:

```text
PASS len=18 value=176 steps=1456 ptr=9 minptr=0 maxptr=9 mincell=0 maxcell=176
```

The checker implements the definition directly: unbounded right tape, all-zero start, strict 8-bit non-wrapping semantics (any over/underflow fails), pointer never left of cell 0, step limit `10^7`, and asserts the pointer ends on a cell holding exactly `176`.

## 2. Run the full check script (byte-exactness + expected/metadata check + corruption self-test)

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS` (exit status 0). The script checks exact 18-byte length and `+-<>[]` alphabet of `object/program.bf`, verifies agreement between `checker.py`, `object/expected.txt`, and `object/metadata.json` on every metric, and runs a corruption self-test flipping the leading `>` to `<` in a temporary copy (must fail on moving left of cell 0 at step 1).

## 3. Rebuild the object

The object is the 18-byte program text itself (`>++[>++++<[-<]>>]>`); there is nothing to compile. It was found by the exact search in `how-we-built-it/` (`bf_exact_v2.c`; build with any C compiler, e.g. `gcc -O3 -pthread -o bf_exact_v2 how-we-built-it/bf_exact_v2.c`), run under the frozen rules in `how-we-built-it/PREREG.md`.
