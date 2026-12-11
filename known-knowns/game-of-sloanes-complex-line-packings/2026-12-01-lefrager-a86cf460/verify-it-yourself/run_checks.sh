#!/bin/sh
# Run from the package folder: sh verify-it-yourself/run_checks.sh
set -u
python3 verify-it-yourself/check_submission.py --file object/5x34_lfrg.txt --d 5 --n 34 \
  --table 0.49721217 --lb 0.46732302 --best 0.4969618284249980 \
  --sha256 a86cf4608e18eb4a571a02b7e8099cadb36b6f3b8b7cd80e066ad38b1e0696a1 || { echo FAIL; exit 1; }
# Tamper test: a copy with one coordinate changed by +0.05 must be rejected.
T=$(mktemp)
LC_ALL=C awk 'NR==1{printf "%.20f\n", $1+0.05; next}{print}' object/5x34_lfrg.txt > "$T"
if python3 verify-it-yourself/check_submission.py --file "$T" --d 5 --n 34 --table 0.49721217 --lb 0.46732302 --best 0.4969618284249980 > /dev/null; then rm -f "$T"; echo "tampered copy accepted"; echo FAIL; exit 1; fi
rm -f "$T"
echo "tampered copy rejected"
echo PASS
