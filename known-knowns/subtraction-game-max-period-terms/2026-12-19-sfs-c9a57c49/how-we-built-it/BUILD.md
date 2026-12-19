# Build and audit notes

All commands start in the package root. The two original searches use only C++17. The driver and independent witness interpreter use only the Python standard library. A failed check or an interrupted interval is never evidence of exclusion.

## Original search

The original code is in `window.cpp` and `replay.cpp`. Each program takes the largest move and a half-open interval of lower masks. The original driver, parser and direct interpreter are in `inputs/original/`. The historic driver reads a saved b-file and stops at a dated wall clock limit. It is included for inspection. The commands below reproduce the original 26th-row split without any saved web data or expired clock limit. Keep each engine's output in its own temporary folder.

```sh
set -eu
work=$(mktemp -d)
for engine in window replay
do
    c++ -std=c++17 -O3 "how-we-built-it/$engine.cpp" -o "$work/$engine"
    first=0
    set --
    while [ "$first" -lt 33554432 ]
    do
        next=$((first + 262144))
        part="$work/$engine-$first-$next.txt"
        "$work/$engine" 26 "$first" "$next" > "$part"
        set -- "$@" "$part"
        first=$next
    done
    python3 -B how-we-built-it/rebuild_object.py "$@" > "$work/$engine.txt"
    cmp "$work/$engine.txt" object/A389690_26.txt
done
cmp "$work/window.txt" "$work/replay.txt"
echo PASS
```

These commands should print only `PASS`. The parser requires contiguous coverage, rejects gaps and overlaps, and checks every interval total. It converts the smallest maximizing mask to a sorted set and verifies the period with a direct recurrence. The final object lists each positive bin in increasing order.

## Calibration

```sh
python3 -B how-we-built-it/test_reference.py
python3 -B how-we-built-it/check_calibration.py
```

The last lines are `calibration passed` and `PASS`. The latter program makes 400 predetermined single-set comparisons and rechecks every preceding width from 1 through 25. The comparison values referred to by the frozen rule appear in `CALIBRATION.txt`. For 23 the program also checks the published histogram digest.

## A deliberate fault

```sh
set -eu
work=$(mktemp -d)
c++ -std=c++17 -O3 -Ihow-we-built-it how-we-built-it/check_labels.cpp -o "$work/labels"
"$work/labels" tiny
if "$work/labels" swapped
then
    exit 1
else
    test "$?" -eq 1
fi
"$work/labels" full
```

The tiny comparison must pass. The deliberately swapped tiny case must exit 1 with `equal_counts 1 mismatches 2`. The full run ends with `sets 33554432 bins 1316 equal_counts 1 mismatches 0` and `PASS`. This compares outputs for individual move sets. It supplements the frozen histogram test.
