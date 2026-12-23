#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
set -u
A="--d 7 --n 16 --table 0.29278206 --lb 0.29277002 --best 0.2927726127172"
python3 verify-it-yourself/check_submission.py --file object/7x16_zthr.txt $A --sha256 18159966b742d9983b755987a1853996817fc01e75a77238b86fe7cb094887fc || { echo FAIL; exit 1; }
# Tamper test: a copy with one coordinate changed must be rejected.
T=tampered_copy.tmp
awk 'NR==1{printf "%.17e\n", $1+0.05; next}{print}' object/7x16_zthr.txt > "$T"
if python3 verify-it-yourself/check_submission.py --file "$T" $A > /dev/null; then rm -f "$T"; echo "tampered copy accepted"; echo FAIL; exit 1; fi
rm -f "$T"
echo "tampered copy rejected"
echo PASS
