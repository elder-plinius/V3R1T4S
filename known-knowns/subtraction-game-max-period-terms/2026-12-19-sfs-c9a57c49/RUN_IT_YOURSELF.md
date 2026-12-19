# Reproduce one entry

Start a fresh shell in a writable copy of this folder. The checks require a POSIX shell, Python 3.10 or later with its standard library, and a C++17 compiler named `c++`. The optional examples use `mktemp` and `cmp`. None of the verification commands requires a network connection.

## Full check

```sh
sh verify-it-yourself/run_checks.sh
```

The full expected output appears in [RECEIPTS.md](verify-it-yourself/RECEIPTS.md). A successful run ends with `PASS` and exits zero. Each search visits 32 contiguous blocks of 1,048,576 move sets. The checker independently computes the witness from the definition. Then it checks the interval counts, maximum, multiplicity and least maximizing mask in the authors' two complete recomputations. Each must yield every count in the file.

## Recreate the file without reading it

The following commands use temporary files outside the package and leave the supplied object intact. The rebuilt files must compare equal to one another and to the object. Each source prints the width, lower and upper mask limits, completed count, maximum, smallest maximizing mask and maximum count on the first line. The rest is one positive frequency per period. Lower mask bit d−1 includes move d for 1 ≤ d ≤ 25. Add move 26 unconditionally.

```sh
set -eu
work=$(mktemp -d)
for engine in window replay
do
    c++ -std=c++17 -O3 "how-we-built-it/$engine.cpp" -o "$work/$engine"
    "$work/$engine" 26 0 33554432 > "$work/$engine.raw"
    python3 -B how-we-built-it/rebuild_object.py "$work/$engine.raw" > "$work/$engine.txt"
    cmp object/A389690_26.txt "$work/$engine.txt"
done
cmp "$work/window.raw" "$work/replay.raw"
echo PASS
```

The expected output is `PASS`. The complete object has SHA-256 `c9a57c49c8a27fedf78fdd716bd28730b3034e6245e0dc97464f8a707c4af488`. The rebuild script uses the original output parser and a direct recurrence. No expected period, table maximum or maximizing set is an input to that script.

## Independent full verification

```sh
set -eu
work=$(mktemp -d)
c++ -std=c++17 -O3 how-we-built-it/stack_verify.cpp -o "$work/stack"
"$work/stack" object/A389690_26.txt
```

The [stack verifier](how-we-built-it/stack-method.md) visits the sets backwards and compares the entire reconstructed byte string. It prints progress on standard error. The last standard output line must be `PASS`. The stack verifier is additional work produced after panel review. It does not import the other two searches.

## Other checks

[Build notes](how-we-built-it/BUILD.md) give the original partitioning, diagnostic checks, interval tests and a deliberate fault.

`CLAIM.md` and `REPRODUCE.md` reproduce the text shown to the independent panel. Their paths are relative to the reviewers' original packet. This package includes the supplied code, object, diagnostic TSV files and original driver under those names. Third-party data remain outside it. The seven captures referenced by `inputs/inspect_status.py` are identified by URL and digest in [the source record](the-record-we-beat/RECORD.md). The older object referenced there is linked from `REPRODUCE.md`. Those local-only source checks require the original captures. The full numerical check above uses none of them. Time-dependent markup can differ on later visits.
