#!/bin/sh
# Verify the S1-10 2D-triangular HP-model claim intrinsically (stdlib Python only).
# Run from the package folder:  sh verify-it-yourself/run_checks.sh
# Last output line: PASS or FAIL; exit status 0 on PASS, 1 on FAIL.
cd "$(dirname "$0")/.." || exit 1
if python3 verify-it-yourself/check_s1_10_tri.py object/exhibit_s1_10_v5.txt the-record-we-beat/cell.txt > verify-it-yourself/RECEIPTS.md 2>&1; then
    cat verify-it-yourself/RECEIPTS.md
else
    cat verify-it-yourself/RECEIPTS.md
    exit 1
fi
