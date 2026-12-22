#!/bin/sh
set -eu
DIR="$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)"
cd "$DIR"

# 1. Positive verification of the standalone order-101 package (INDEX.csv, sha256, core, Bareiss, 14-prime CRT, optional SymPy, Barba bound)
if ! python3 verify-it-yourself/verify.py; then
    echo "FAIL"
    exit 1
fi

# 2. Negative control: duplicate-row copy of object/M101.txt (row 2 := row 1, det = 0) must be rejected with FAIL
TMPDIR_DUP="$(mktemp -d)"
trap 'rm -rf "$TMPDIR_DUP"' EXIT
awk 'NR==1{r1=$0; print; next} NR==2{print r1; next} {print}' "object/M101.txt" > "$TMPDIR_DUP/M101_dup.txt"
if python3 verify-it-yourself/verify.py --matrix "$TMPDIR_DUP/M101_dup.txt" > "$TMPDIR_DUP/dup.out" 2>&1; then
    echo "ERROR: duplicate-row control unexpectedly passed"
    echo "FAIL"
    exit 1
fi
LAST_DUP="$(awk 'NF{line=$0} END{print line}' "$TMPDIR_DUP/dup.out")"
if [ "$LAST_DUP" != "FAIL" ]; then
    echo "ERROR: duplicate-row control did not terminate with FAIL (got: $LAST_DUP)"
    echo "FAIL"
    exit 1
fi
echo "Duplicate-row negative control rejected as expected (det = 0 -> FAIL)."
echo "PASS"
