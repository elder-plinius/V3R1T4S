#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
set -u
A="--d 5 --n 48 --table 0.54097140 --lb 0.50578054 --best 0.5347052349736"
python3 verify-it-yourself/check_submission.py --file object/5x48_zthr.txt $A --sha256 9637387d9fc12cb40dd560796bba4955fe2867614298df5d5545cbf01c6beadc || { echo FAIL; exit 1; }
# Tamper test: a copy with one coordinate changed must be rejected.
T=tampered_copy.tmp
awk 'NR==1{printf "%.17e\n", $1+0.05; next}{print}' object/5x48_zthr.txt > "$T"
if python3 verify-it-yourself/check_submission.py --file "$T" $A > /dev/null; then rm -f "$T"; echo "tampered copy accepted"; echo FAIL; exit 1; fi
rm -f "$T"
echo "tampered copy rejected"
echo PASS
