#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
set -u
A="--d 7 --n 22 --table 0.32172806 --lb 0.31943828 --best 0.3212470867304"
python3 verify-it-yourself/check_submission.py --file object/7x22_zthr.txt $A --sha256 f720c6422ac93a3b1ef93c6e97f5a9d5f3a7055b3f53357027773838c20f831b || { echo FAIL; exit 1; }
# Tamper test: a copy with one coordinate changed must be rejected.
T=tampered_copy.tmp
awk 'NR==1{printf "%.17e\n", $1+0.05; next}{print}' object/7x22_zthr.txt > "$T"
if python3 verify-it-yourself/check_submission.py --file "$T" $A > /dev/null; then rm -f "$T"; echo "tampered copy accepted"; echo FAIL; exit 1; fi
rm -f "$T"
echo "tampered copy rejected"
echo PASS
