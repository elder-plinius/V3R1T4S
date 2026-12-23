#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
set -u
A="--d 7 --n 21 --table 0.31729487 --lb 0.31622777 --best 0.3171340768549"
python3 verify-it-yourself/check_submission.py --file object/7x21_zthr.txt $A --sha256 a749e15c81f4f49da946f58b11408da85a55f438e93db27f107a9b55dba30aaa || { echo FAIL; exit 1; }
# Tamper test: a copy with one coordinate changed must be rejected.
T=tampered_copy.tmp
awk 'NR==1{printf "%.17e\n", $1+0.05; next}{print}' object/7x21_zthr.txt > "$T"
if python3 verify-it-yourself/check_submission.py --file "$T" $A > /dev/null; then rm -f "$T"; echo "tampered copy accepted"; echo FAIL; exit 1; fi
rm -f "$T"
echo "tampered copy rejected"
echo PASS
