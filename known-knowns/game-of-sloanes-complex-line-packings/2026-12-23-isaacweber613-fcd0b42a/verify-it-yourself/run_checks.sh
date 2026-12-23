#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
set -u
A="--d 4 --n 64 --table 0.68716020 --lb 0.60000000 --best 0.6858451926652547"
python3 verify-it-yourself/check_submission.py --file object/4x64_v3z4.txt $A --sha256 fcd0b42a21c92d3456c3788a6a7c6fe39e40baaceb126a65e1ca2c2a5f2c03a9 || { echo FAIL; exit 1; }
# Tamper test: a copy with one coordinate changed must be rejected.
T=tampered_copy.tmp
awk 'NR==1{printf "%.17e\n", $1+0.05; next}{print}' object/4x64_v3z4.txt > "$T"
if python3 verify-it-yourself/check_submission.py --file "$T" $A > /dev/null; then rm -f "$T"; echo "tampered copy accepted"; echo FAIL; exit 1; fi
rm -f "$T"
echo "tampered copy rejected"
echo PASS
